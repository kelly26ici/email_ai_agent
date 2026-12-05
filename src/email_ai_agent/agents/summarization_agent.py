from langchain.prompts import PromptTemplate
from email_ai_agent.config import DEEPSEEK_API_KEY
from langchain_openai import ChatOpenAI
from email_ai_agent.utils.formatter import clean_text


def summarize_email(email: dict) -> str:
    """
    Uses an LLM to generate a concise summary of the email content.
    """

    prompt_template = PromptTemplate(
        input_var=["content"],
        template="Summarize the following email content in 2 to 3 sentences: {content}",
    )

    prompt = prompt_template.format(content=email.get("body", ""))

    model = ChatOpenAI(
        model_name="deepseek-chat",
        temperature=0.3,
        openai_api_key=DEEPSEEK_API_KEY,
        base_url="https://api.deepseek.com/v1",
    )

    summary = model.invoke(prompt)
    summary_text = summary["messages"][-1].content

    return clean_text(summary_text)
