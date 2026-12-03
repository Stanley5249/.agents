set default-list

[windows]
set shell := ["pwsh", "-NoLogo", "-NoProfile", "-Command"]

# Format files
fmt:
    bunx oxfmt
    uv run ruff format
    just --fmt

# Check formatting, lint, types, and skills, then run the tests
check: _check-format _lint _validate-skills test

# Run the tests
test:
    uv run pytest --quiet

_check-format:
    bunx oxfmt --check
    uv run ruff format --check
    just --fmt --check

_lint:
    uv run ruff check
    uv run pyrefly check

_validate-skills:
    uv run scripts/validate_skills.py
