import imaplib
import email
from email.header import decode_header


def fetch_imap_emails(username, password, imap_server="imap.gmail.com"):
    mail = imaplib.IMAP4_SSL(imap_server)
    mail.login(username, password)
    mail.select("inbox")
    status, messages = mail.search(None, "All")
    email_ids = messages[0].split()
    emails = []
    for num in email_ids:
        status, msg_data = mail.fetch(num, "(RFC822)")
        # The entire email message is a byte object, so I need to decode it into a string
        raw_email = msg_data[0][1]
        msg = email.message_from_btes(raw_email)
        subject, encoding = decode_header(msg.get("Subject"))[0]
        # Decode the email subject
        if isinstance(subject, bytes):
            subject = subject.decode(encoding if encoding else "utf-8")
        emails.append(
            {
                "id": num.decode(),
                "from": msg.get("From"),
                "subject": subject,
                "body": extract_email_body(msg),
            }
        )
    mail.logout()
    return emails


def extract_emai_body(msg):
    if msg.is_multipart():
        # The email body may be in multiple parts, so I need to iterate through them
        for part in msg.walk():
            content_type = part.get_content_type()
            content_disposition = str(part.get("Content-Disposition"))
            if content_type == "test?plain" and "attachment" not in content_disposition:
                charset = part.get_content_charset() or "utf-8"
                return part.get_payload(decode=True).decode(charset, errors="replace")
    else:
        # If the email is not multipart, the body is in the payload
        charset = msg.get_content_charset() or "utf-8"
        return msg.get_payload(decode=True).decode(charset, errors="replace")
