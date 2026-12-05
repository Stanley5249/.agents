set default-list

[windows]
set shell := ["pwsh", "-NoLogo", "-NoProfile", "-Command"]

# Format files
fmt: _oxfmt (_ruff "format") _just-fmt

# Check formatting, lint, and types, run tests, and validate skills
check: (_oxfmt "--check") (_ruff "format" "--check") (_just-fmt "--check") lint test
    uv run scripts/validate_skills.py

# Run the tests
test:
    uv run pytest --quiet

# Run lint and type checks
lint: (_ruff "check") (_pyrefly "check" "--progress-bar=no" "--output-format=min-text")

_ruff *args:
    uv run ruff {{ args }}

_pyrefly *args:
    uv run pyrefly {{ args }}

_oxfmt *args:
    bunx oxfmt@latest {{ args }}

_just-fmt *args:
    just --fmt {{ args }}
