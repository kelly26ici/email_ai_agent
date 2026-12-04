"""Unit tests for MIME parsing without network access or mailbox credentials."""

import unittest

from email_ai_agent.email.parsing import parse_email


class EmailParsingTests(unittest.TestCase):
    def test_parses_plain_text_message_and_headers(self) -> None:
        raw = (
            b"From: sender@example.com\r\n"
            b"Subject: Project update\r\n"
            b"Content-Type: text/plain; charset=utf-8\r\n"
            b"\r\n"
            b"The deployment is ready."
        )
        message = parse_email(raw, "42")
        self.assertEqual(message.id, "42")
        self.assertEqual(message.sender, "sender@example.com")
        self.assertEqual(message.subject, "Project update")
        self.assertEqual(message.body, "The deployment is ready.")

    def test_decodes_encoded_subject(self) -> None:
        raw = (
            b"From: sender@example.com\r\n"
            b"Subject: =?utf-8?b?SMOpbGxv?=\r\n"
            b"Content-Type: text/plain; charset=utf-8\r\n"
            b"\r\n"
            b"Hello"
        )
        message = parse_email(raw)
        self.assertEqual(message.subject, "Héllo")

    def test_prefers_plain_text_and_ignores_attachments(self) -> None:
        raw = (
            b"From: sender@example.com\r\n"
            b"MIME-Version: 1.0\r\n"
            b'Content-Type: multipart/mixed; boundary="BOUNDARY"\r\n'
            b"\r\n"
            b"--BOUNDARY\r\n"
            b"Content-Type: text/plain; charset=utf-8\r\n"
            b"\r\n"
            b"Readable message\r\n"
            b"--BOUNDARY\r\n"
            b'Content-Type: text/plain; name="secret.txt"\r\n'
            b'Content-Disposition: attachment; filename="secret.txt"\r\n'
            b"\r\n"
            b"Attachment contents must not appear\r\n"
            b"--BOUNDARY--\r\n"
        )
        message = parse_email(raw)
        self.assertEqual(message.body, "Readable message")
        self.assertNotIn("Attachment contents", message.body)

    def test_extracts_text_from_html_only_message(self) -> None:
        raw = (
            b"Content-Type: text/html; charset=utf-8\r\n"
            b"\r\n"
            b"<html><body><h1>Notice</h1><p>Meeting at 10.</p>"
            b"<script>ignore_this()</script></body></html>"
        )
        message = parse_email(raw)
        self.assertEqual(message.body, "Notice\nMeeting at 10.")

    def test_handles_missing_headers_and_empty_body(self) -> None:
        message = parse_email(b"\r\n")
        self.assertIsNone(message.sender)
        self.assertEqual(message.subject, "")
        self.assertEqual(message.body, "")

    def test_rejects_non_byte_input(self) -> None:
        with self.assertRaises(TypeError):
            parse_email("not bytes")  # type: ignore[arg-type]


if __name__ == "__main__":
    unittest.main()
