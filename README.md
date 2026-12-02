# Agents

Shared instructions and skills for Claude Code, Codex, and Pi.

## Installation

Clone this repository anywhere, then run the install script with [uv](https://docs.astral.sh/uv/) and [Bun](https://bun.sh/) available:

```sh
git clone https://github.com/Stanley5249/agents.git
uv run agents/scripts/install.py
```

The script links `~/.agents/AGENTS.md` to [`global/AGENTS.md`](global/AGENTS.md), and points Claude Code, Codex, and Pi at it:

- Claude Code: `~/.claude/CLAUDE.md` holds the line `@~/.agents/AGENTS.md`.
- Codex: `~/.codex/AGENTS.md` links to `~/.agents/AGENTS.md`.
- Pi: `~/.pi/agent/AGENTS.md` links to `~/.agents/AGENTS.md`.

It then installs [`skills/`](skills/) with `bunx skills add`, which copies each skill into `~/.agents/skills` and links it for Claude Code. Run the script again after editing a skill. It leaves an existing file that is not the expected link alone and reports it.

Other skills can live in `~/.agents/skills` too. Install them with [Vercel Skills](https://github.com/vercel-labs/skills), such as `bunx skills add <source> --global --agent claude-code --skill <name> --yes`.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE). Parts of the [`code-design`](skills/code-design/SKILL.md) and [`quality-review`](skills/quality-review/SKILL.md) skills are based on [Ponytail](https://github.com/DietrichGebert/ponytail/tree/2961b52fc1fe6a5a87c7a959a79512e5c2f3ffe5) by DietrichGebert, also under MIT.
