import json
from pathlib import Path


def fetch_email(simulate: bool = True):
    """Fetches emails. If simulate is True, it loads email from a json file."""
    if simulate:
        email_file = Path(__file__).parent.parent / "sample_email.json"

        try:
            with open(email_file, "r") as f:
                emails = json.load(f)
            return emails
        except FileNotFoundError:
            print(f"Error: {email_file} not found.")
            return []
    else:
        # Implement IMAP/POP3 intergration if I want to
        return []
