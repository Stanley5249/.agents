# Agents

Follow [CONTRIBUTING.md](CONTRIBUTING.md) for checks, skill conventions, and commits.

- `~/.agents/AGENTS.md` links to [global/AGENTS.md](global/AGENTS.md), so an edit there reaches every agent session on this machine at once.
- Installed skills are copies, so reinstall an edited skill that `bunx skills list --global` shows with `bunx skills add ./skills --global --agent claude-code codex pi --skill <name> --yes`. Ask before installing a skill the machine doesn't have.

## Review

Before you finish editing a skill or instruction file:

- Prefer one rule per bullet so you can change or remove it on its own.
- If `/unslop` is available, use it to cut filler and clarify awkward wording.
- Open the links you add or change. Keep a link if it helps the reader find a source or take the next step.
- Read the related rules. Remove repeats. If two rules disagree and you can't tell which should win, ask.
- Name the tool in prose and put commands in backticks. Write Bun for the tool and `bun` for the command. Use both when it helps, as in GitHub CLI (`gh`).
