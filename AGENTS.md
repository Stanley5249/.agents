# Agents

Follow the [contribution guide](CONTRIBUTING.md) for checks and commits.

- Changes to [global/AGENTS.md](global/AGENTS.md) affect all agents on this machine.
- Reinstall edited skills that are already installed. See [Installation](README.md#installation) for the commands.
- Ask before installing a skill that isn't already installed.

## Review

### Judging findings

Assume one person will maintain the code.

- Skip low-impact edge cases unless they affect a supported workflow or cost little to fix and maintain.
- Recommend the smallest fix that covers the supported workflow.
- Document unsupported cases rather than add a dependency or special case. Recommend the extra code only if a supported workflow needs it to be correct or safe.

## Editing instructions and skills

- Keep `global/AGENTS.md` for rules that apply to most tasks and that agents cannot infer or would otherwise have to rediscover.
- Put topic-specific guidance in a skill whose description says when to use it.
- Delete instructions that agents already follow by default.
- Keep the reason next to any rule that stays.
- Enforce rules that need no exceptions with a check, formatter, or agent configuration when possible.

Before you finish editing a skill or instruction file:

- Keep one rule per bullet so you can change each rule on its own.
- Use `/unslop` if available.
- Open new or changed links to check that they help readers find a source or take the next step.
- Check related rules for duplicates and remove them.
- Ask which rule to follow if two rules conflict and neither takes precedence.
- Name tools in prose and put commands in backticks, as in GitHub CLI (`gh`).

### Skill conventions

- Use relative paths to refer to files within a skill and skill names to refer to other skills.
- For manual-only skills in Claude Code and Pi, set `disable-model-invocation: true` in `SKILL.md`.
- For manual-only skills in Codex, set `policy.allow_implicit_invocation: false` in `agents/openai.yaml`.

The [skill validator](scripts/validate_skills.py) checks that both settings agree.
