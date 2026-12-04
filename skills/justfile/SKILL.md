---
name: justfile
description: Use when creating, editing, or reviewing a justfile or .justfile, including recipe changes during project setup. Skip when only running an existing recipe.
---

# Justfile

Before writing or changing a recipe, read the [Just repository README](https://github.com/casey/just/blob/master/README.md).

## Decide whether to add a recipe

Run scripts and app commands through their usual launcher, such as Bun, uv, or Pixi. Document the direct command instead of giving it a recipe name. Let a maintenance script parse its own flags and ask before deleting data.

Keep shared development tasks such as `fmt`, `check`, and `test`. A conventional name helps contributors find the same task across projects even when it runs one tool. Add a custom recipe if it combines steps or sets required environment variables. Skip the justfile if the project has no shared development tasks.

Keep defaults and validation in the tool's config, manifest, or script so direct calls behave the same as recipes.

## Name shared tasks

- Use `set default-list` and give each recipe a description. Use a leading underscore for private helpers rather than `[private]`.
- Use conventional names where they fit: `fmt`, `fix`, `lint`, `typecheck`, `test`, `check`, and `build`. Use `dev` and `prod` for startup that needs shared setup. Add `install` or `ci` only if the project needs that entry point.
- Name custom recipes with a verb and object, such as `gen-docs`. Use suffixes for tools, secondary languages, or slower suites, such as `_fmt-oxfmt`, `_lint-py`, or `test-e2e`. Use `-all` for broader variants of the default fast task.

## Compose and check recipes

- Reserve `fmt` for formatting. Have `fix` run `fmt` before applying linter fixes.
- Make `check` the fast, non-interactive local gate. Check formatting with the same tools that `fmt` uses. Leave source files unchanged in `lint`, `typecheck`, `check`, and `test`. Treat lint warnings as errors when the tool supports it.
- Run the same checks locally and in CI. Call the tools or existing recipes directly in CI. Do not maintain a second set of checks.
- Use recipe dependencies instead of invoking `just` from a recipe. The exception is `just --fmt` for the justfile itself. Prefer native lists and mapped dependencies over shell loops for a fixed set of inputs. Opt in to unstable features when they help.
- Use the package manager's plain runner for project tools. Use `uvx` or `bunx` only for tools the project does not declare. Do not stack command runners.
- Use `[parallel]` for independent recipes that do not write the same files. Keep output quiet enough to read and retain failure details.
- Put multi-line shell logic in a script. Have scripts call tools directly rather than invoking `just`.
- Check the file with `just --fmt --check` and use `just --list` to verify its public entry points.

## Arguments and environment

- Let scripts parse complex arguments. `{{ args }}` loses argument boundaries. For a simple recipe option, use a named `[arg(...)]` with a default rather than a positional option.
- Omit `*args` unless a private helper or a simple pass-through needs it. Keep aggregate recipes free of parameters. Run a variadic recipe on its own because it can consume later recipe names. Avoid `positional-arguments`, `quote(args)`, and `-CommandWithArgs`.
- Double-quote scalar substitutions such as `"{{ parameter }}"` for PowerShell and `sh`.
- Use `[env]` for values that should override the shell on every run and `[working-directory]` instead of `cd`. Use a dotenv file or launcher for more involved setup.
- Use `[windows]` and `[unix]` for platform-specific recipes. Select PowerShell explicitly for Windows recipes that need it.
- Use `[confirm("...")]` for irreversible work only when the underlying tool does not already ask. Do not prompt from `check` or `ci`.

## Examples

### Format and check

```just
set default-list

# Format source files and the justfile.
fmt:
    bun run oxfmt
    just --fmt

# Check formatting and lint without changing files.
[parallel]
check: _check-format lint

# Treat lint warnings as errors.
lint:
    bun run oxlint --deny-warnings

_check-format:
    bun run oxfmt --check
    just --fmt --check
```

### Start an app that needs shared setup

```just
# Start the web app on the development port.
[env("PORT", "3000")]
[working-directory("web")]
dev:
    bun run src/server.ts
```
