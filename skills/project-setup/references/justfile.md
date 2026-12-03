# Justfile

## Scope

Add a justfile to most development projects. The package manager runs the tools, and the justfile gives consistent names to recurring dev tasks, including common ways to start an app or service. Skip the justfile if the project has no recurring dev tasks worth naming. See the [Just manual](https://just.systems/man/en/) for syntax.

- Run other project CLIs and scripts directly through their normal launcher, such as Bun, uv, or Pixi. Document the direct commands.
- Make CLIs and scripts self-contained for common usage, while still allowing advanced usage.
- Keep tool settings, such as which paths to lint, in the tool config or project manifest. Keep shared defaults and validation in config or code so commands behave the same without `just`.

## Setup

- Use `set default-list` to make public recipes discoverable.
- Add a description for each recipe.
- Allow `set unstable` and other unstable features.

## Naming

- Use conventional names where they fit: `fmt`, `fix`, `lint`, `typecheck`, `test`, `check`, `build`, `dev`, and `prod`. Prefer `dev` and `prod` over `start` and `run`.
- Add `install` or `ci` when the project needs a shared entry point.
- Name custom recipes like `<verb>-<object>-<suffix>`, such as `gen-docs`.
- Avoid `[private]`. Use a leading `_` for private helpers.
- Leave conventional recipes without a suffix for the primary language and fast suites. Add the `-all` suffix to variants that also cover the other languages and slow suites.
- Suffix recipes with a language abbreviation for secondary languages (`_lint-py`), a tool name for specific tools (`_fmt-oxfmt`), or a scope for slow suites (`test-e2e`).

## Standard recipes

- Keep `dev` and `prod` flexible, and prefer the app's own config and launcher. Developers can pass complex arguments to the app directly.
- Reserve `fmt` for formatting. Let `fix` run `fmt`, then the linters' automatic fixes.
- Use the same formatters in `fmt` and the format step of `check`, including `just --fmt` and `just --fmt --check` for the justfile.
- Treat warnings as errors in `lint` when the tool supports it.
- Make `check` the fast local gate, with format checks, linters, and other fast checks the project needs.
- In a `ci` recipe, compose `check`, `test`, and `build` when the project needs it.
- Leave source files unchanged in `typecheck`, `lint`, `check`, and `test`.
- Keep `check` and `ci` non-interactive.

## CI

- Run the same checks locally and in CI.
- Use conventional dev recipes or call the tools directly in CI, whichever is clearer.

## Composition

- Prefer native Just features, such as functions, lists, dependencies, and attributes, over shell commands.
- Don't nest command runners in a recipe. Run project tools, including formatters, linters, and type checkers from a dev group, with the package manager's plain runner, such as `uv run`, `pixi run`, or `bun run`. Use `uvx` or `bunx` only for a tool the project doesn't declare.
- Compose recipe steps with dependencies, not `just` calls. `just --fmt` is the exception, because it formats the justfile itself.
- Use mapped dependencies for a fixed list instead of a shell loop.
- Have scripts call tools directly, not through `just`.
- Move multi-line shell logic into a standalone CLI or script.

## Execution

- Use `[parallel]` for recipes that can run in any order and don't write the same files.
- Keep parallel output readable with each tool's quiet flag. Failures must still show useful diagnostics.
- Optionally use `[confirm("...")]` for irreversible work, such as a deploy, release, migration, or deletion.

## Arguments

- Recipe arguments are usually a bad interface, because `{{ args }}` loses argument boundaries. Parse arguments with the argument parser of a CLI or script, and run that CLI or script directly.
- If a recipe still needs a simple option of its own, declare a named one with a default, such as `[arg("name", long, help="...")]`. Avoid positional options.
- Omit `*args` by default. Add it when convenient for a private helper or a simple pass-through recipe, and forward it as `{{ args }}`. Don't use `positional-arguments`, `quote(args)`, or `-CommandWithArgs`.
- Keep aggregate recipes free of arguments. Run a recipe with a variadic parameter alone, because the parameter also takes later recipe names.
- Quote a scalar `{{ parameter }}` with double quotes, which both PowerShell and `sh` accept.

## Environment and portability

- Use `[env]` for variables that apply to every run. It overrides a value that the shell already set.
- When the setup gets more complex, use a dotenv file or a standalone launcher.
- Use `[working-directory]` to set the starting directory instead of calling `cd`.
- Keep recipes portable unless the project targets one platform. Scope platform-specific shell settings and recipes with `[windows]` or `[unix]`, and select PowerShell explicitly on Windows.

## Examples

### Format and check

Group format checks in a private helper without adding a public recipe:

```just
set default-list

# Format source files and the justfile.
fmt:
    bun run oxfmt
    just --fmt

# Check formatting and lint without changing files.
[parallel]
check: _check-format lint

# Lint source files.
lint:
    bun run oxlint --deny-warnings

_check-format:
    bun run oxfmt --check
    just --fmt --check
```

### Mapped dependencies

Use mapped dependencies when each item in a fixed list needs its own invocation. `*(_lint-doc *documents)` runs `_lint-doc` once for each document:

```just
set minimum-version := "1.53.0"
set unstable
set lists

documents := ["docs/guide.typ", "docs/reference.typ"]

# Lint each Typst document.
[parallel]
lint: *(_lint-doc *documents)

_lint-doc document:
    tinymist lint "{{ document }}"
```

### Environment variables

If an app in `web/` needs `PORT`, set the variable for every run of the recipe:

```just
# Start the local server on port 3000.
[env("PORT", "3000")]
[working-directory("web")]
dev:
    bun run src/server.ts
```

### Windows shell

Select PowerShell explicitly, and scope the setting to Windows:

```just
[windows]
set shell := ["pwsh", "-NoLogo", "-NoProfile", "-Command"]
```

### Confirmation

Use `[confirm]` before deleting build output. This recipe relies on the PowerShell setting above. Automation can opt in with `just --yes clean`:

```just
# Remove build artifacts.
[confirm("Remove build artifacts?")]
[windows]
clean:
    Remove-Item -Recurse -Force ./build
```
