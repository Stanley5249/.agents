# Agents

Follow [CONTRIBUTING.md](CONTRIBUTING.md) for checks, skill conventions, and commits.

- Changes to [global/AGENTS.md](global/AGENTS.md) affect all agents on this machine.
- Reinstall edited skills that are already installed. See [Installation](README.md#installation) for the commands.
- Ask before installing a skill that isn't already installed.

## Review

### Judging findings

Assume one person will maintain the code.

- Skip low-impact edge cases unless they affect a supported workflow or cost little to fix and maintain.
- Recommend the smallest fix that covers the supported workflow.
- Document unsupported cases rather than add a dependency or special case. Recommend the extra code only if a supported workflow needs it to be correct or safe.

### Editing guidance

Before you finish editing a skill or instruction file:

- Keep one rule per bullet so you can change each rule on its own.
- Use `/unslop` if available.
- Open new or changed links to check that they help readers find a source or take the next step.
- Check related rules for duplicates and remove them.
- Ask which rule to follow if two rules conflict and neither takes precedence.
- Name tools in prose and put commands in backticks, as in GitHub CLI (`gh`).
