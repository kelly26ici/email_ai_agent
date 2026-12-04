# Email AI Agent

An experimental Python application for organizing and assisting with email workflows.

The project is under active development. The current foundation focuses on email retrieval and MIME parsing. Agent orchestration, persistence, and automated replies are not implemented yet.

## Requirements

- Python 3.15 or newer
- uv

## Setup

    uv sync

Create a .env file for your email and model configuration. Never commit credentials or real email data. See the configuration module for supported environment variables.

## Run

    uv run email-ai-agent

The command currently exposes the application CLI scaffold.

## Tests

    uv run python -m unittest discover -s tests -v

The test suite uses Python's standard library and does not require live email credentials or an IMAP connection.

## Project structure

- src/email_ai_agent/email/: email models, parsing, ingestion, and provider adapters
- src/email_ai_agent/agents/: planned agent responsibilities
- src/email_ai_agent/workflow/: planned workflow state and orchestration
- src/email_ai_agent/utils/: shared utilities
- tests/: automated tests

## Security

Use dedicated app passwords or OAuth where supported. Do not commit .env files, credentials, access tokens, or real mailbox contents.
