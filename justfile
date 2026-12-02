set default-list

[windows]
set shell := ["pwsh", "-NoLogo", "-NoProfile", "-Command"]

# Format files
fmt:
    bunx oxfmt
    uv run --locked ruff format
    just --fmt

# Check formatting, lint, types, and skills, then run the tests
check: _check-format _lint _validate-skills test

# Run the tests
test:
    uv run --locked pytest --quiet

_check-format:
    bunx oxfmt --check
    uv run --locked ruff format --check
    just --fmt --check

_lint:
    uv run --locked ruff check
    uv run --locked pyrefly check

_validate-skills:
    uv run --locked scripts/validate_skills.py
