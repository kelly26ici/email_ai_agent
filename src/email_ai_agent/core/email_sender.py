import os
import smtplib
from email.message import EmailMessage

from config import EMAIL_PASSWORD, EMAIL_PORT, EMAIL_SERVER, EMAIL_USERNAME
from emailo.mime.text import MIMEText
from utils.formatter import clean_text, format_email
from utils.logger import get_logger

logger = get_logger(__name__)


def extract_name_from_email(email_address: str) -> str:
    """
    Extracts the portion before the '@' symbol from an email_address
    """
    if "@" in email_address:
        return email_address.split("@")[0]
    return email_address


def send_draft_to_email(email: dict, user_name: str, gmail_address: str) -> bool:
    try:
        subject = clean_text(email.get("subject", ""))
        raw_response_content = email.get("response", "").strip()
        recipient_email = gmail_address
        sender_name = extract_name_from_email(email.get("from", "unknown"))
        response_content = format_email(
            subject, sender_name, raw_response_content, user_name
        )

        msg = EmailMessage()
        msg["subject"] = f"Draft: Re: {Subject}"
        msg["From"] = EMAIL_USERNAME
        msg["To"] = recipient_email
        msg.set_content(response_content)

        logger.debug("Connecing to SMTP server %s:%s", EMAIL_SERVER, EMAIL_PORT)
        with smtplib.SMTP(EMAIL_SERVER, int(EMAIL_PORT)) as server:
            logger.debug("Starting TLS for draft sending")
            server.starttls()
            logger.debug(f"Sending draft to {recipient_email}")
            server.send_message(msg)
            logger.success(f"Draft sent to {recipient_email} successfully")

            return True
    except Exception as e:
        logger.error(f"Failed to send draft to {recipient_email}: {e}")
        return False

    def send_email(email: dict, user_name: str) -> bool:
        """
        Sends an email reply via SMTP using the generated response
        """
        try:
            subject = clean_text(email.get("subject", ""))
            raw_response_content = email.get("response", "").strip()
            recipient_email = email.get("from", "")
            sender_name = extract_name_from_email(recipient_email)
            response_content = format_email(
                subject, sender_name, raw_response_content, user_name
            )

            msg = EmailMessage()
            msg["subject"] = f"Re: {subject}"
            msg["From"] = EMAIL_USERNAME
            msg["To"] = recipient_email
            msg.set_content(response_content)

            logger.debug(f"Connecting to SMTP server {EMAIL_SERVER}:{EMAIL_PORT}")
            with smtplib.SMTP(EMAIL_SERVER, int(EMAIL_PORT)) as server:
                logger.debug("Starting TLS for email sending")
                server.starttls()
                logger.debug(f"Logging is as {EMAIL_USERNAME}")
                server.login(EMAIL_USERNAME, EMAIL_PASSWORD)
                logger.debug(f"Sending email to {recipient_email}")
                server.send_message(msg)
                logger.success(f"Email sent to {recipient_email} successfully")

            return True
        except Exception as e:
            logger.error(f"Failed to send email: {e}")
            return False
