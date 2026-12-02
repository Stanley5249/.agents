# Agents

Follow [CONTRIBUTING.md](CONTRIBUTING.md), and run `just check` before committing.

- `~/.agents/AGENTS.md` links to [global/AGENTS.md](global/AGENTS.md), so an edit there reaches every agent session on this machine at once.
- Installed skills are copies, so run `bunx skills add ./skills --global --agent claude-code codex pi --skill '*' --yes` after editing a skill.
- Verify each review finding before editing, because small reviewers such as Haiku invent numeric thresholds, flag deliberate judgment words such as "non-trivial", and ask to restore deleted defaults.
