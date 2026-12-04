"""IMAP mailbox retrieval."""

import imaplib

from email_ai_agent.email.models import Email
from email_ai_agent.email.parsing import parse_email


def fetch_imap_emails(
    username: str,
    password: str,
    imap_server: str = "imap.gmail.com",
    imap_port: int = 993,
    mailbox: str = "INBOX",
    limit: int | None = 50,
) -> list[Email]:
    """Fetch the newest messages from a mailbox and normalize their contents.

    The connection is always logged out during cleanup. Failed IMAP operations
    raise RuntimeError instead of returning incomplete results silently.
    """
    if not username or not password:
        raise ValueError("IMAP username and password are required")
    if limit is not None and limit < 1:
        raise ValueError("limit must be a positive integer or None")

    mail = imaplib.IMAP4_SSL(imap_server, imap_port)
    try:
        status, data = mail.login(username, password)
        if status != "OK":
            raise RuntimeError(f"IMAP login failed: {data!r}")

        status, data = mail.select(mailbox, readonly=True)
        if status != "OK":
            raise RuntimeError(f"Unable to select mailbox {mailbox!r}: {data!r}")

        status, data = mail.search(None, "ALL")
        if status != "OK":
            raise RuntimeError(f"IMAP search failed: {data!r}")

        message_ids = data[0].split() if data and data[0] else []
        if limit is not None:
            message_ids = message_ids[-limit:]

        emails: list[Email] = []
        for message_id in message_ids:
            status, message_data = mail.fetch(message_id, "(RFC822)")
            if status != "OK":
                raise RuntimeError(f"Unable to fetch message {message_id!r}: {message_data!r}")

            raw_message = next(
                (
                    item[1]
                    for item in message_data
                    if isinstance(item, tuple)
                    and len(item) > 1
                    and isinstance(item[1], bytes)
                ),
                None,
            )
            if raw_message is None:
                raise RuntimeError(f"IMAP returned no message bytes for {message_id!r}")

            emails.append(
                parse_email(
                    raw_message,
                    message_id.decode("ascii", errors="replace"),
                )
            )
        return emails
    finally:
        try:
            mail.logout()
        except (imaplib.IMAP4.error, OSError):
            # Preserve the original retrieval error if logout also fails.
            pass
