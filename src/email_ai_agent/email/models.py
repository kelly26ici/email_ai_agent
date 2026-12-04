"""Domain models shared by email providers and agents."""

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Email:
    """A normalized email message independent of its provider."""

    id: str
    sender: str | None
    subject: str
    body: str
