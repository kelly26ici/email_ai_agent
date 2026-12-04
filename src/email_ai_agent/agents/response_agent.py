from langchain.prompts import PromptTemplate
from email_ai_agent.config import DEEPSEEK_API_KEY
from langchain_openai import ChatOpenAI

from utils.formatter import clean_text, format_email

from email_ai_agent.email.utils import parseaddr


def generate_response(
    email: dict, summary: str, recipient_name: str, your_name: str
) -> str:
    prompt_template = PromptTemplate(
        input_variables=[
            "sender",
            "subject",
            "content",
            "summary",
            "user_name",
            "recipient_name",
        ],
        # TODO: Update the prompt template to be more specific and detailed, providing clear instructions for the agent
        template=("You are an"),
    )

    prompt = prompt_template.format(
        sender=recipient_name,
        subject=email.get("subject", ""),
        content=email.get("body", ""),
        summary=summary,
        user_name=your_name,
    )

    model = ChatOpenAI(
        base_url="https://api.deepseek.com/v1",
        model="deepseek-chat",
        temperature=0.5,
        openai_api_key=DEEPSEEK_API_KEY,
    )

    response = model.invoke(prompt)
    response_text = response.content if hasattr(response, "content") else str(response)
    formatted_response = format_email(
        email.get("subject", ""), recipient_name, response_text, your_name
    )
    return formatted_response.strip()
