set default-list

[windows]
set shell := ["pwsh", "-NoLogo", "-NoProfile", "-Command"]

# Format files
fmt:
    bunx oxfmt
    just --fmt

# Check formatting and skills, then run the script tests
check: _check-format _validate-skills test

# Run the script tests
test:
    bun test scripts
    uv run python -m unittest discover --start-directory scripts --quiet

_check-format:
    bunx oxfmt --check
    just --fmt --check

_validate-skills:
    bun scripts/validate-skills.ts
