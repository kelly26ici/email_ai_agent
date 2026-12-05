# Email AI Agent

An experimental, LLM-powered email assistant that helps process incoming messages, understand their intent, and prepare replies. The project is being developed in Python with LangChain-based agent orchestration and DeepSeek as the language-model provider.

> **Project status: Work in progress.** The repository is under active development. The current `main` branch still has integration gaps in startup wiring, configuration names, and dependency declarations. End-to-end execution is not yet verified, so do not connect it to a mailbox containing important or sensitive email.

## What it is designed to do

The intended workflow brings several focused email-processing tasks together under a supervisor agent:

- **Retrieve emails:** Fetch messages from an inbox over IMAP (Gmail is the current default).
- **Classify messages:** Identify spam, urgent, informational, and messages that need review.
- **Summarize content:** Produce a concise summary to give the response-generation step useful context.
- **Draft replies:** Generate a contextual response based on the original email and its summary.
- **Human review:** Pause for interactive review when a message needs attention or the generated response is ambiguous.
- **Handle the result:** Let the user choose between sending a reply through SMTP or delivering the prepared draft to a specified Gmail address.

## Processing flow

```mermaid
flowchart TD
    A[Fetch inbox messages over IMAP] --> B[Supervisor agent]
    B --> C[Classify email]
    C -->|Spam| D[Stop processing]
    C -->|Not spam| E[Summarize email]
    E --> F[Generate reply]
    F --> G{Needs review?}
    G -->|Yes| H[Interactive human review]
    G -->|No| I[Present generated reply]
    H --> I
    I --> J{User choice}
    J -->|Send| K[Send reply over SMTP]
    J -->|Draft| L[Deliver draft to Gmail address]
```

## Architecture

The source code is organized around a small set of responsibilities:

| Component | Responsibility |
| --- | --- |
| `agents/filtering_agent.py` | Classifies an email using an LLM |
| `agents/summarization_agent.py` | Creates a short email summary |
| `agents/response_agent.py` | Generates a reply |
| `agents/human_review_agent.py` | Collects user feedback on a draft |
| `core/supervisor.py` | Exposes the agent tools and coordinates processing |
| `core/email_imap.py` | Retrieves messages through IMAP |
| `core/email_sender.py` | Sends replies or delivers drafts through SMTP |
| `core/state.py` | Holds the current email, processing history, and metadata |
| `config.py` | Loads model and mail configuration from environment variables |

## Technology stack

- **Python 3.15+**
- **LangChain** for LLM and tool-based agent workflows
- **LangGraph** as part of the agent-orchestration stack
- **DeepSeek** through an OpenAI-compatible chat API
- **Pydantic** and **pydantic-settings** for data and configuration support
- **python-dotenv** for loading local environment variables
- **uv** for dependency and project management

The declared project dependencies and Python requirement are maintained in `pyproject.toml`.

## Getting started

### Prerequisites

- Python 3.15 or later
- [uv](https://docs.astral.sh/uv/)
- A DeepSeek API key
- An email account with IMAP and SMTP access enabled

### Clone the repository

```bash
git clone https://github.com/kelly26ici/email_ai_agent.git
cd email_ai_agent
```

### Install declared dependencies

```bash
uv sync
```

### Configure environment variables

Create a `.env` file in the repository root. The following is the intended configuration shape:

```dotenv
# LLM provider
DEEPSEEK_API_KEY=your_deepseek_api_key

# SMTP (outgoing mail)
EMAIL_SERVER=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USERNAME=your_email@gmail.com
EMAIL_PASSWORD=your_email_app_password

# IMAP (incoming mail)
IMAP_SERVER=imap.gmail.com
IMAP_PORT=993
IMAP_USERNAME=your_email@gmail.com
IMAP_PASSWORD=your_email_app_password
```

Use a provider-supported app password or authentication method where required. Never put real credentials in source code or commit your `.env` file.

> **Configuration note:** The current source has inconsistent DeepSeek key names (`DEEPSEEK_API_KEY` vs. `DEEPSEEK_PI_KEY`) and the startup/import wiring is still being reconciled. Treat the example above as the intended variable naming, not as a guarantee that the current branch runs without code changes.

## Current development status

This project is a learning and development codebase, not a production email client yet.

Known areas still being worked on include:

- Aligning package imports and the application entry point.
- Unifying environment-variable names and completing dependency declarations.
- Verifying the full IMAP → agent → review → SMTP workflow.
- Adding automated tests for email parsing, classification, response generation, and sending.

Until those pieces are complete, use test accounts and non-sensitive sample messages only. Review generated replies before sending them.

## Contributing

Contributions are welcome. Please read the [contributing guidelines](.github/CONTRIBUTING.md) before opening an issue or pull request.

The project uses a branch-based workflow and Conventional Commit messages. Examples:

```text
feat(email): add attachment handling
fix(imap): handle malformed messages
docs(readme): improve setup instructions
test(supervisor): cover spam classification
```

## Security

- Keep API keys, passwords, tokens, and private email content out of commits and issue reports.
- Store secrets in environment variables or a local, ignored `.env` file.
- Use a dedicated test mailbox while the project is experimental.
- Do not automatically send generated responses without reviewing them.

## License

No license has been added to the repository yet. Until one is added, the project should not be assumed to grant permission for reuse, modification, or redistribution.
