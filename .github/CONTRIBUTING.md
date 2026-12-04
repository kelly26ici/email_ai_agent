
# Contributing Guidelines

Thank you for contributing to Email AI Agent.

## Development workflow

1. Check existing issues before starting work.
2. Discuss significant architectural changes before implementation.
3. Create or select an issue for the work.
4. Create a dedicated branch from `main`.
5. Implement focused changes with appropriate tests.
6. Run relevant tests and checks, recording their results.
7. Commit using Conventional Commits.
8. Push the branch and open a pull request.
9. Address review feedback and resolve conversations.
10. Merge after required checks and review are complete.

Do not develop directly on `main`.

## Branch naming

Use these prefixes:

- `feat/` - new functionality
- `fix/` - bug fixes
- `chore/` - maintenance and repository tasks
- `refactor/` - restructuring without intended behavior changes
- `docs/` - documentation
- `test/` - test-only changes
- `perf/` - performance improvements
- `ci/` - continuous integration
- `build/` - build system and dependency changes

Examples:
- `feat/email-classification`
- `fix/oauth-refresh`
- `chore/github-workflow`

## Commit conventions

Use Conventional Commits:

`type(scope): description`

Examples:

- `feat(email): add classification`
- `fix(auth): handle expired OAuth tokens`
- `refactor(core): separate email services`
- `test(rag): add embedding tests`
- `docs(readme): update setup instructions`

Keep commit messages concise and describe the change, not the process.

## Pull requests

- Every substantial PR should reference an issue.
- Keep each PR focused on one issue or closely related changes.
- Use `Closes #123` when the PR fully resolves an issue.
- Explain important design decisions and trade-offs.
- Include testing evidence or explain why tests are not applicable.
- Document behavior and configuration changes.
- Never include credentials, tokens, private keys, or real user data.

## Engineering standards

- Prefer readable, maintainable code over unnecessary abstractions.
- Keep responsibilities separated and interfaces explicit.
- Add or update tests when behavior changes.
- Handle errors deliberately; do not silently swallow failures.
- Keep dependencies justified and avoid unnecessary additions.
- Update documentation when setup, usage, or behavior changes.
- Never commit secrets. Use environment variables and provide safe example configuration.

## Review expectations

Reviews should focus on:

- Correctness and reliability
- Security and privacy
- Maintainability and code quality
- Test coverage
- Scope and architectural consistency

Explain requested changes clearly and distinguish blocking issues from suggestions.
