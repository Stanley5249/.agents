# Agents

Follow the [contribution guide](CONTRIBUTING.md) for commits.

## Convention

### Scope

- Put rules that apply to most tasks in `global/AGENTS.md`.
- Skills are for specific topics and instructions.

### Skills

- Descriptions should say when to load each skill.
- Use relative paths for references and scripts.

## Writing

- Use one rule per bullet to make updating rules easy.
- Keep each bullet simple and easy to understand.
- Name tools in prose (GitHub CLI) and put commands in backticks (`gh`).

### Scripts

- Prefer Python instead of shell scripts.
- Skip and document edge cases that are expensive to support, and omit tests for those cases.

## How to review

Before you finish changes:

- Review your changes against the conventions.
- Check related rules for duplicates and remove them.
- Ask the user which rule to follow if two rules conflict and neither takes precedence.
- Use `/unslop` if available.
