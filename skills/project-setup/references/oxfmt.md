# oxfmt

Prefer [oxfmt](https://oxc.rs/docs/guide/usage/formatter.html) for JS, TS, Svelte, CSS, HTML, JSON, YAML, TOML, and Markdown. Svelte and Tailwind CSS plugins are built in.

## Install and run

- In a project with a JS toolchain, add `oxfmt` to `devDependencies` and run `bun run oxfmt`, so the version is locked.
- Elsewhere, including Rust, Python, and documentation projects, run `bunx oxfmt`.
- Add `--check` to validate without writing.

## Configuration

Put the configuration in `.oxfmtrc.json` at the repository root. Point `$schema` at `./node_modules/oxfmt/configuration_schema.json` when the package is installed, because it matches the running version, and at `https://cdn.jsdelivr.net/npm/oxfmt/configuration_schema.json` otherwise.

Leave `printWidth` unset. Check the schema and set only options that differ from the defaults:

- `svelte`: `{}` enables `.svelte` files and needs the `svelte` package.
- `sortTailwindcss`: `{ "stylesheet": "src/app.css" }` sorts classes for Tailwind CSS v4.
- `ignorePatterns`: gitignore-style globs rooted at the config's directory.
- `proseWrap`: set `"never"`, which puts each Markdown paragraph and list item on one line, because `"always"` rewraps a whole paragraph after a one-word edit and the default `"preserve"` keeps hand-wrapping.

## Ignores

oxfmt already skips `node_modules` and reads `.gitignore` and `.prettierignore`. Put the rest in `ignorePatterns` instead of a `.prettierignore`, and ignore only these tracked files, because an ignored file is not formatted on save either:

- Files that another formatter handles, because two formatters can try to write the same file in parallel.
- Vendored files that must stay byte-identical to upstream, such as skills installed with `bunx skills add`.

## Migration from Tombi formatting

- Remove the `**/*.toml` pattern from `ignorePatterns` so oxfmt can format TOML.
- Remove `tombi format` from justfile recipes and CI. Keep existing `tombi lint` checks and their settings.
- Follow the [Zed setup](zed.md#formatting-with-oxfmt) for TOML.

## Agent use

- Fix formatting by running the formatter on the files `--check` lists, never by hand.
- Format only the files you changed, such as `bunx oxfmt <file>...`, so unrelated files stay out of the diff.
- Re-read a file after formatting it before editing it again.

## Migration from Prettier

- Start from a clean worktree where the Prettier check passes, run `bunx oxfmt --migrate=prettier`, and port `overrides` by hand.
- Replace Prettier and its plugins, keeping `svelte` where needed, and update recipes, CI, agent instructions, and editor settings. Keep ESLint presets that disable conflicting formatting rules.
- Format tracked files only, with `git ls-files -z | xargs -0 bun run oxfmt --no-error-on-unmatched-pattern`, or `bunx oxfmt` without a local dependency, and inspect every diff against the clean baseline. `objectWrap` keeps trial-expanded objects expanded.
- For a suspected oxfmt bug, ignore the file and draft an upstream issue for approval.
- Commit the tooling as `build` and the reformat separately as `style`.
