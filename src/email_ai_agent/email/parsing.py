"""Decode RFC-compliant email messages into normalized application data."""

from email import policy
from email.parser import BytesParser
from html.parser import HTMLParser

from email_ai_agent.email.models import Email


class _HTMLTextExtractor(HTMLParser):
    """Extract readable text from an HTML-only email body."""

    _BLOCK_TAGS = {
        "address", "article", "br", "div", "footer", "h1", "h2", "h3",
        "header", "li", "ol", "p", "section", "table", "tr", "ul",
    }

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.parts: list[str] = []
        self._ignored_depth = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag in {"script", "style"}:
            self._ignored_depth += 1
        elif self._ignored_depth == 0 and tag in self._BLOCK_TAGS:
            self.parts.append("\n")

    def handle_endtag(self, tag: str) -> None:
        if tag in {"script", "style"} and self._ignored_depth:
            self._ignored_depth -= 1
        elif self._ignored_depth == 0 and tag in self._BLOCK_TAGS:
            self.parts.append("\n")

    def handle_data(self, data: str) -> None:
        if self._ignored_depth == 0:
            self.parts.append(data)


def _decode_part(part) -> str:
    """Decode a MIME text part while tolerating unknown or malformed charsets."""
    payload = part.get_payload(decode=True)
    if payload is None:
        try:
            content = part.get_content()
        except (LookupError, UnicodeError):
            content = part.get_payload()
        return content if isinstance(content, str) else ""

    charset = part.get_content_charset() or "utf-8"
    try:
        return payload.decode(charset, errors="replace")
    except LookupError:
        return payload.decode("utf-8", errors="replace")


def _html_to_text(html: str) -> str:
    extractor = _HTMLTextExtractor()
    extractor.feed(html)
    extractor.close()
    return "\n".join(
        line.strip()
        for line in "".join(extractor.parts).splitlines()
        if line.strip()
    )


def _extract_body(message) -> str:
    """Prefer text/plain, fall back to readable text from text/html."""
    plain_bodies: list[str] = []
    html_bodies: list[str] = []

    parts = message.walk() if message.is_multipart() else [message]
    for part in parts:
        if part.is_multipart():
            continue
        if part.get_content_disposition() == "attachment" or part.get_filename():
            continue

        content_type = part.get_content_type()
        if content_type == "text/plain":
            plain_bodies.append(_decode_part(part))
        elif content_type == "text/html":
            html_bodies.append(_decode_part(part))

    if plain_bodies:
        return plain_bodies[0]
    if html_bodies:
        return _html_to_text(html_bodies[0])
    return ""


def parse_email(raw_email: bytes, message_id: str = "") -> Email:
    """Parse raw RFC 5322 message bytes into an Email value object."""
    if not isinstance(raw_email, bytes):
        raise TypeError("raw_email must be bytes")

    message = BytesParser(policy=policy.default).parsebytes(raw_email)
    sender_header = message.get("From")
    subject_header = message.get("Subject")

    return Email(
        id=message_id,
        sender=str(sender_header) if sender_header is not None else None,
        subject=str(subject_header) if subject_header is not None else "",
        body=_extract_body(message),
    )
