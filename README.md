# Agents

Shared instructions and skills for Claude Code, Codex, and Pi.

## Installation

Clone this repository anywhere, then run these commands from the clone with [uv](https://docs.astral.sh/uv/) and [Bun](https://bun.sh/):

```sh
uv run scripts/link.py
bunx skills add ./skills --global --agent claude-code codex pi
```

`scripts/link.py` links `~/.agents/AGENTS.md` to [`global/AGENTS.md`](global/AGENTS.md), and adds the line `@~/.agents/AGENTS.md` to `~/.claude/CLAUDE.md` for Claude Code. It reports an existing file that is not the expected link and leaves it alone.

[Vercel Skills](https://github.com/vercel-labs/skills) asks which skills this machine needs, because some only fit one platform, such as `browser` and `ffmpeg-qsv` on Windows. It copies each chosen skill into `~/.agents/skills`, where Codex and Pi read it, and links it for Claude Code. Naming Codex or Pi matters, because with Claude Code alone the CLI copies into `~/.claude/skills` instead.

Installed skills are copies, so reinstall a skill after editing it:

```sh
bunx skills add ./skills --global --agent claude-code codex pi --skill <name> --yes
```

`bunx skills list --global` shows what this machine has, and `bunx skills remove --global --skill <name>` removes a skill. Skills from other sources can live in `~/.agents/skills` too.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE). Parts of the [`code-design`](skills/code-design/SKILL.md) and [`quality-review`](skills/quality-review/SKILL.md) skills are based on [Ponytail](https://github.com/DietrichGebert/ponytail/tree/2961b52fc1fe6a5a87c7a959a79512e5c2f3ffe5) by DietrichGebert, also under MIT.
