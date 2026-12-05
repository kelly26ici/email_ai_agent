import json
from langchain.agents import create_agent
from langchain.tools import tool
from email_ai_agent.core.state import EmailState
from email_ai_agent.agents import (
    filtering_agent,
    human_review_agent,
    response_agent,
    summarization_agent,
)


@tool
def filter_email_tool(email_json: str) -> str:
    """Classify an email (e.g., spam, needs review, normal)."""
    email = json.loads(email_json)
    return filtering_agent.filter_email(email)


@tool
def summarize_email_tool(email_json: str) -> str:
    """Generate a concise summary of the email."""
    email = json.loads(email_json)
    return summarization_agent.summarize_email(email)


@tool
def generate_response_tool(
    email_json: str, summary: str, user_name: str, recipient_name: str
) -> str:
    """Draft a reply to the email using its summary and sender/recipient names."""
    email = json.loads(email_json)
    return response_agent.generate_response(email, summary, user_name, recipient_name)


@tool
def human_review_tool(email_json: str, draft_response: str) -> str:
    """Review and refine a draft response when classification is 'needs review' or it contains '?'."""
    email = json.loads(email_json)
    return human_review_agent.review_email(email, draft_response)


email_supervisor_agent = create_agent(
    model="openai:gpt-4o",
    tools=[
        filter_email_tool,
        summarize_email_tool,
        generate_response_tool,
        human_review_tool,
    ],
    system_prompt=(
        "You are an email processing supervisor. Follow these steps strictly:\n"
        "1. Call filter_email_tool on the email.\n"
        "2. If the classification is 'spam', stop immediately and return 'SPAM'.\n"
        "3. Otherwise, call summarize_email_tool to get a summary.\n"
        "4. Call generate_response_tool using the email, summary, user_name, and recipient_name.\n"
        "5. If the classification was 'needs review' OR the draft response contains '?', "
        "call human_review_tool to finalize the response.\n"
        "6. Return only the final response text."
    ),
)


def process_email(
    email: dict, state: EmailState, user_name: str, recipient_name: str
) -> EmailState:
    email_id = email.get("id", "unknown")
    email_json = json.dumps(email)

    prompt = (
        f"Process this email:\n"
        f"Email JSON: {email_json}\n"
        f"User Name: {user_name}\n"
        f"Recipient Name: {recipient_name}"
    )

    result = email_supervisor_agent.invoke(
        {"messages": [{"role": "user", "content": prompt}]}
    )
    final_output = result["messages"][-1].content

    state.current_email = email
    if final_output.strip() == "SPAM":
        email["classification"] = "spam"
        state.metadata[email_id] = "spam"
    else:
        email["response"] = final_output
        state.history.append({"email_id": email_id, "response": final_output})

    return state
