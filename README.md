# Agents

Shared instructions and skills for Claude Code, Codex, and Pi.

## Prerequisites

- [uv](https://docs.astral.sh/uv/)
- [Bun](https://bun.sh/)

## Installation

1. Clone the repository.

2. Link `AGENTS.md`.

On Windows, enable Developer Mode or run the command from an elevated shell to create symlinks.

```bash
uv run scripts/link.py
```

3. Add skills.

Run [Vercel Skills](https://github.com/vercel-labs/skills) and choose which skills to install.

```bash
bunx skills add ./skills --global --agent claude-code codex pi
```

### Disabling skill invocation

In each skill directory:

- For Claude Code and Pi, set `disable-model-invocation: true` in `./SKILL.md`.
- For Codex, set `policy.allow_implicit_invocation: false` in `./agents/openai.yaml`.

## Contributing

See the [contribution guide](CONTRIBUTING.md).

## License

[MIT](LICENSE)
