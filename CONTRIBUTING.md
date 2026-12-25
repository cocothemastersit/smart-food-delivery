# Contributing

Thanks for helping improve Smart Food Delivery. Contributions in code, tests, documentation, accessibility, and project design are welcome.

## Before you start

- Check existing issues and pull requests to avoid duplicate work.
- For substantial changes, open an issue first to agree on scope and API behavior.
- Keep changes focused and explain user impact, design choices, and known limitations.
- Use synthetic data; do not add personal data, real addresses, or production location traces.

## Local development

1. Install Python 3.11 or newer.
2. Create and activate a virtual environment.
3. Run `python -m pip install -e ".[dev]"`.
4. Start the API with `uvicorn app.main:app --reload --app-dir backend`.
5. Run checks with `pytest` and `ruff check .`.

## Pull requests

- Add or update focused tests for behavior changes.
- Update the API contract or architecture docs when interfaces or design change.
- Keep secrets out of commits and do not add dependencies without explaining why.
- Ensure CI passes and describe any compatibility or migration impact.

By participating, you agree to follow our [Code of Conduct](CODE_OF_CONDUCT.md).
