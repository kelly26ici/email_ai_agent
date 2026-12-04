"""Email provider integrations, parsing, and domain models."""

from email_ai_agent.email.models import Email
from email_ai_agent.email.parsing import parse_email

__all__ = ["Email", "parse_email"]
