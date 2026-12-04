# Contribution guide

## Checks

Install [just](https://just.systems/), [Bun](https://bun.sh/) for oxfmt, and [uv](https://docs.astral.sh/uv/). Run `just check` before committing to check formatting, validate skill metadata, and run the script tests.

## Commit conventions

Use unscoped Conventional Commit subjects, because the repository itself is the scope. Type a change to skills or instructions by its effect on agent behavior:

- `feat`: add, change, or remove guidance.
- `fix`: correct wrong or misleading guidance.
- `refactor`: restructure without changing behavior, such as moving a reference.
- `style`: change only wording, headings, or formatting.
- `docs`: change repository documentation.
- `build`: change repository tooling, such as formatter or editor settings.
