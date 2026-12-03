---
name: python
description: Python project conventions for coding, pyproject, uv, ruff, and pyrefly. Use when writing, reviewing, or setting up Python code or a uv project.
---

# Python

## Projects

- Look up the latest version before editing a version constraint, or let `uv` edit it.

```toml
[project]
# Bound below the next major version, or the next minor one before 1.0.
# Write both bounds rather than `~=`, whose upper bound depends on the digits.
dependencies = ["foo>=1.2.3,<2", "bar>=0.17.6,<0.18"]

# Prefer `uv_build`.
[build-system]
requires = ["uv_build>=0.13.12,<0.14"]
build-backend = "uv_build"

[dependency-groups]
# Use the dev group for tests, formatters, and type checkers.
dev = ["pytest", "ruff", "pyrefly"]
```

## Tools

- Run tools with `uv run` in uv-managed projects.
- Use the `ruff` formatter and linter, starting with all rules, Google-style docstrings, and LF output.
- Use the `pyrefly` type checker, starting with the strict preset.

```toml
[tool.uv]
package = false

[tool.ruff.lint]
select = ["ALL"]
ignore = [
  "COM812", # conflicts with the formatter
]

[tool.ruff.lint.pydocstyle]
convention = "google"

[tool.ruff.format]
line-ending = "lf"

[tool.pyrefly]
preset = "strict"
```

## Quality

- Use the latest syntax that the version in `.python-version` or `requires-python` supports.
- Avoid `from __future__` imports.
- Don't edit `sys.path`; make the code a project.
- Use a `src` layout with a `tests` directory.
- Default to `argparse` for CLIs and scripts instead of reading `sys.argv`.

## Others

- In `.gitattributes`, configure `uv.lock`:

```gitattributes
uv.lock merge=binary linguist-language=TOML linguist-generated=true -diff
```

- An example justfile. Don't pass `--locked`. Use `uv run` in projects and `uvx <tool>@latest` elsewhere, and configure tools in the manifest rather than with flags:

```just
fmt:
    uv run ruff format

check: _check-format lint test

_check-format:
    uv run ruff format --check

lint:
    uv run ruff check

typecheck:
    uv run pyrefly check

test:
    uv run pytest --quiet
```

- In a pixi-managed environment, prefer the manifest fields that pixi shares with uv, such as dependencies and dependency groups. Some uv conventions apply to pixi as well; for example, run dev tools with `pixi run`.
