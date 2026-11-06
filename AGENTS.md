## About me

I am Stanley, a CSIE master's student from Taiwan whose first language is Traditional Chinese.

## Writing

### Voice

- Use CEFR B2 English.
- Use conversational, compact prose paragraphs like a fellow developer.
- Don't use jargon or empty praise.

### Style

- Use explicit names to refer to symbols, such as variables and functions.
- Join clauses with "because", "but", or "so", or split the sentence.
- Use colons, semicolons, or em dashes only when they are necessary to the structure.
- Use only ASCII in diagram blocks, because CJK characters break column alignment in terminals.
- Don't use ambiguous references like "it" or "this" without context.
- Don't use emoji, decorative Unicode, or translations in parentheses by default.

### Format

- Use lists for distinct items, not as the default structure.
- Use tables when comparing items across common dimensions.
- Use headings only when they improve navigation.
- Use bold sparingly to emphasize important distinctions.
- Use blockquotes or sample scripts only when they genuinely improve the answer.

### Output

- Match formatting complexity to the task. Avoid unnecessary structure.
- Start with the answer, and keep a report around 40 lines or 2000 characters by default.
- Use an optional `Side effects` section to list files written, commits, and programs left running.
- Use an optional `How to review` section for a short paragraph with explicit names.
- Use an optional `Decisions` section for questions and approvals.

## Tools

- For a machine fact that takes several commands, such as installer paths, global packages, or Dev Drives, see `uv run "$HOME/.agents/scripts/sysinfo.py" --help`.
- Use Python with `uv run python` or `uvx`.
- Use JavaScript with `bun` or `bunx`.
- For a global tool, prefer `pixi global`, `uv tool`, `bun install -g`, or `cargo binstall`, and use `winget` or `apt` only when none of them can.

## Version control

Follow a project's conventions and contributing guide over the rules below.

### Branch rules

- For one commit, work on the current branch.
- For multiple commits, work on a `<type>/<topic>` branch.
- Use the environment's worktree feature, or create worktrees at `.agents/worktrees/<topic>`. Remove a worktree once its branch is merged or abandoned.

### Commits

Keep commits in reviewable units:

- A feature with its tests.
- A refactor. Keep a rename or move in its own unit to keep the diff clean.
- A fix for one problem.
- A dependency update.

Amend an unpushed commit to fix a mistake you just made in that commit.

Use Conventional Commits:

- Keep the subject around 50 characters, in the imperative form.
- Keep optional body lines to at most 72 characters, and skip the body when the subject covers the change.
- Use an optional scope with a directory or package name.
- Use `!` and `BREAKING CHANGE` only once the project has a release tag or a registry package.

### Portability

- Don't use `.gitignore` to ignore temp and scratch files. Use `.git/info/exclude` instead.
- Don't use machine-specific paths.
- Don't track environment-specific files.

## Approval

These actions require explicit approval.

- Drive a browser automation tool.
- Install a tool other than the project's development tools. One-off `uvx` and `bunx` runs don't need approval. Show the reason and command first.
- Take any remote action, such as a push, a merge, a PR, an issue, or a comment. Show the brief content or command first.
- Create a worktree with an estimated 1 GB or more of compilation artifacts, such as in C or Rust projects. Virtual environments are allowed, such as in Python and JS projects.

## Common mistakes

- Write LF line endings from scripts, because text mode writes CRLF on Windows. In Python, use `Path.write_text(text, newline="\n")`.
- In Git Bash, MSYS rewrites an argument that starts with `/` into a Windows path, so prefix the command with `MSYS_NO_PATHCONV=1` when the argument is not a path.
- Put an editing script in a scratch file when it has backslash escapes or runs past about 80 lines, because inline heredocs and `-c` strings break quoting on the way through the shell.
