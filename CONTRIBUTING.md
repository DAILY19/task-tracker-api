# Contributing to Task Tracker API

Thanks for your interest in contributing. Here's how to get started.

## Reporting Bugs

Open an issue with:
- A clear title describing the bug
- Steps to reproduce
- Expected vs. actual behaviour
- Python version and OS

## Requesting Features

Open an issue with `[Feature]` in the title. Describe the use case first — what problem does it solve?

## Submitting Pull Requests

1. Fork the repo and create a branch from `main`:
   ```bash
   git checkout -b feature/your-feature-name
   ```
2. Install dependencies and run the tests before making changes:
   ```bash
   pip install -r requirements.txt
   pytest -v
   ```
3. Write or update tests for any code you change. PRs without test coverage for new behaviour will not be merged.
4. Follow the existing code style: PEP 8, type hints on public functions, docstrings for public modules.
5. Run `pytest -v` again before opening the PR and make sure all tests pass.
6. Open a PR against `main` with a clear description of what changed and why.

## Code Style

- PEP 8 formatting (use `black` or similar)
- Prefer explicit over implicit — readable code over clever one-liners
- All route handlers must include ownership checks before database mutations

## Code of Conduct

Be respectful. See [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
