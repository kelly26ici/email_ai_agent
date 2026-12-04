"""Unit tests for IMAP retrieval using a mocked server."""

import unittest
from unittest.mock import Mock, patch

from email_ai_agent.email.imap import fetch_imap_emails


RAW_MESSAGE = (
    b"From: sender@example.com\r\n"
    b"Subject: Test message\r\n"
    b"Content-Type: text/plain; charset=utf-8\r\n"
    b"\r\n"
    b"Mocked IMAP body."
)


class IMAPRetrievalTests(unittest.TestCase):
    @patch("email_ai_agent.email.imap.imaplib.IMAP4_SSL")
    def test_fetches_only_the_newest_messages_and_logs_out(self, imap_factory) -> None:
        connection = Mock()
        imap_factory.return_value = connection
        connection.login.return_value = ("OK", [b"logged in"])
        connection.select.return_value = ("OK", [b"3"])
        connection.search.return_value = ("OK", [b"1 2 3"])
        connection.fetch.side_effect = [
            ("OK", [(b"2 (RFC822)", RAW_MESSAGE), b")"]),
            ("OK", [(b"3 (RFC822)", RAW_MESSAGE), b")"]),
        ]

        messages = fetch_imap_emails("user", "password", limit=2)

        self.assertEqual([message.id for message in messages], ["2", "3"])
        self.assertEqual(connection.fetch.call_count, 2)
        connection.select.assert_called_once_with("INBOX", readonly=True)
        connection.logout.assert_called_once()

    @patch("email_ai_agent.email.imap.imaplib.IMAP4_SSL")
    def test_login_failure_is_reported_and_connection_is_closed(self, imap_factory) -> None:
        connection = Mock()
        imap_factory.return_value = connection
        connection.login.return_value = ("NO", [b"invalid credentials"])

        with self.assertRaisesRegex(RuntimeError, "IMAP login failed"):
            fetch_imap_emails("user", "wrong-password")

        connection.logout.assert_called_once()
        connection.select.assert_not_called()

    @patch("email_ai_agent.email.imap.imaplib.IMAP4_SSL")
    def test_missing_credentials_fail_before_connecting(self, imap_factory) -> None:
        with self.assertRaisesRegex(ValueError, "username and password are required"):
            fetch_imap_emails("", "")

        imap_factory.assert_not_called()


if __name__ == "__main__":
    unittest.main()
