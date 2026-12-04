"""Provider-neutral email ingestion entry point."""

from email_ai_agent.email.imap import fetch_imap_emails
from email_ai_agent.email.models import Email


def fetch_emails(
    username: str,
    password: str,
    imap_server: str = "imap.gmail.com",
    imap_port: int = 993,
    mailbox: str = "INBOX",
    limit: int | None = 50,
) -> list[Email]:
    """Fetch and normalize email messages from an IMAP mailbox."""
    return fetch_imap_emails(
        username=username,
        password=password,
        imap_server=imap_server,
        imap_port=imap_port,
        mailbox=mailbox,
        limit=limit,
    )
