from config import IMAP_PASSWORD, IMAP_SERVER, IMAP_USERNAME
from core.state import EmailState
from langgraph.graph import END, START, StateGraph
from utils.logger import get_logger

from email_ai_agent.agents import (
    filtering_agent,
    human_review_agent,
    response_agent,
    summarization_agent,
)
from email_ai_agent.core.email_imap import fetch_imap_emails
from email_ai_agent.core.email_sender import send_draft_to_email, send_email
from email_ai_agent.core.supervisor import supervisor_langgraph

logger = get_logger(__name__)

def process_email_action(email, your_name):
    action = input("Do ou want to (s)end the email or (d)raft it to Gmail? (s/d): ").strip().lower()
    if action == 's':
        if send_email(email, your_name):
            logger.success("Email sent successfully.")
        else:
            logger.error("Failed to send the email.")
    elif action == 'd':
        gmail_address = input("Enter your Gmail address to send the draft: ").strip()
        if send_draft_to_email(email, your_name, gmail_address):
            logger.success("Draft sent to Gmail successfully.")
        else:
            logger.error("Failed to send the draft to Gmail.")
    else:
        logger.error("Invalid action. Please choose 's' to send or 'd' to draft.")

def main():
    logger.info("Starting Email AI Agent...")
    your_name = input("Enter your name: ").strip()
    recipient_name = input("Enter the recipient's name: ").strip()
    emails = fetch_imap_emails(IMAP_SERVER, IMAP_USERNAME, IMAP_PASSWORD)
    logger.debug(f"Fetched {len(emails)} emails from IMAP server.")
    
    if not emails:
        logger.warning("No emails found. Exiting.")

    print("\nSelect an email to process:")
    for idx, email in enumerate(latest_emails):
        print(f"{idx + 1}. From: {email.get('from', 'Unknown')}, Subject: {email.get('subject', 'No Subject')}")

    choice = int(input("Enter the number of the email you want to process: ")) - 1
    if choice < 0 or choice >= len(latest_emails):
        logger.error("Invalid choice. Exiting."):
        return

    selected_email = latest_emails[choice]

    state = EmailState()
    state.emails = [selected_email]
    state.current_email = selected_email
    state = supervisor_langgraph(selected_email, state, your_name, recipient_name)

    print("\nGenerated Response:\n")
    print(selected_email.get("response", "No response generated."))

    changes = input("Do you want to make any changes to the response? (y/n): ").strip().lower()
    if changes == 'y':
        modified_response = input("Enter the corrected response: ")
        selected_email["response"] = modified_response

    process_email_action(selected_email, your_name)
    logger.success("Email processing completed.")
    logger.debug(f"Final State: {state}")

if __name__ == "__main__":
    main()

