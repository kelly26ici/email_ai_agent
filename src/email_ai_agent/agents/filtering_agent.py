from langchain.prompts import PromptTemplate
from email_ai_agent.config import DEEPSEEK_API_KEY
from langchain_openai import ChatOpenai
from email_ai_agent.utils.logger import get_logger

from utils.formatter import clean_text, format_email

logger = get_logger(__name__)


def filter_email(email: dict) -> str:
    """
    Uses an LLM to analyze the email and classify its type.

    The email is classified as one of:
        - "spam"
        - "urgent"
        - "needs_review"
        - "informational"
    Arguments:
        email (dict): A dictionary containing the email's details, including 'from', 'subject', and 'body'.email (dict): The email to be analyzed, Expected kes: "subject", "body".

    Returns:
        str: The classification result.
    """

    prompt_template = PromptTemplate(
        input_variables=["subject", "content"],
        templates=(
            "Analyze the following email with subjects: {subject} and content: {content} "
            "and classify the email type."
            "Classify it as 'spam', 'urgent', 'informational', or 'needs_review'."
        ),
    )
    prompt = prompt_template.format(
        subject=email.get("subject", ""), content=email.get("body", "")
    )

    # init the model with Deepseek's configuration
    model = ChatOpenai(
        base_url="https://api.deepseek.com/v1",
        model="deepseek-chat",
        temperature=0.2,
        openai_api_key=DEEPSEEK_API_KEY,
    )

    classification_result = model.invoke(prompt)
    classification_text = clean_text(str(classification_result))

    logger.debug(f"Raw model output: {classification_text}")

    if "needs review" in classification_text or "needs_review" in classification_text:
        return "needs_review"
    elif "urgent" in classification_text:
        return "urgent"
    elif "spam" in classification_text:
        return "spam"
    else:
        return "informational"
