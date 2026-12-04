"""Command-line entry point for Email AI Agent."""

import argparse

from email_ai_agent import __version__


def main() -> None:
    """Display the CLI scaffold until application commands are implemented."""
    parser = argparse.ArgumentParser(
        prog="email-ai-agent",
        description="AI-assisted email workflows (under development).",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {__version__}",
    )
    parser.parse_args()
    parser.print_help()


if __name__ == "__main__":
    main()
