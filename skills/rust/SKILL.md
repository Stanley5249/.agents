---
name: rust
description: Rust conventions. Use when writing, reviewing, or setting up Rust projects.
---

# Rust

## Code

- In `expect` messages, state the invariant, such as `expect("worker never exits before the app does")`.
- Clone a value only when another owner needs a copy. Otherwise borrow or move the value. Cloning an `Arc` or `Rc` is allowed because the clone shares the underlying value.
- Use a guard for synchronous cleanup, and log cleanup failures inside the guard. Await async cleanup in the function that owns the resource, because `Drop` cannot await or return an error.

### Modules and imports

- Import types and traits by name. Allow glob imports only for a `prelude` module.
- For functions in another module of the same crate, use the module path at the call site instead of importing the function.
- Give each module with child files its own directory. Put module documentation and child module declarations in `mod.rs`, and put definitions in named child files.
- When tests take more space than the code they test, move the tests to `<module>/tests.rs`. Declare the test module with `#[cfg(test)] mod tests;`.

### Tracing

- Add `#[instrument(skip_all, fields(...))]` to the function that runs each unit of work, such as a request, job, or child process. Add `err` only where the error is handled, not where the error is passed to the caller.
- Use `level = "debug"` for spans created frequently, such as a query that runs on every screen refresh.
- Write fixed lowercase messages, such as `failed to <verb> <object>` or `worker started`. Put variable values in fields, and use the same field name for the same value across events and spans.

## Project setup

### Workspace

- Put workspace members under `crates/` or in sibling directories listed in the root `Cargo.toml`. Start with a workspace even for one crate when a second crate is likely, because restructuring later is more disruptive.
- Keep the `-core` crate free of UI or framework dependencies, so `cargo test` can test the core logic on its own. Use the app or CLI crate only to connect the core to the UI or framework.

### Lints and formatting

- Suppress a lint in Rust code with `#[expect(..., reason = "...")]`, not `#[allow]`.
- Use these workspace lints in the root `Cargo.toml`. The negative priority lets individual lint settings override `pedantic`.

```toml
[workspace.lints.clippy]
pedantic = { level = "warn", priority = -1 }
allow_attributes = "warn"
allow_attributes_without_reason = "warn"
```

- In each member's `Cargo.toml`, add `workspace = true` under `[lints]` to inherit the workspace settings.
- If a lint does not fit the project, set the lint to `"allow"` in `[workspace.lints.clippy]`, not in Rust code.
- Use rustfmt's defaults unless a setting has a stated reason.

### Toolchain

In `rust-toolchain.toml`, select the channel and required components. Use an exact Rust version only to avoid a specific regression.

```toml
[toolchain]
channel = "stable"
components = ["rustfmt", "clippy"]
```

### Lockfile metadata

Configure `Cargo.lock` in `.gitattributes`:

```gitattributes
Cargo.lock merge=binary linguist-language=TOML linguist-generated=true -diff
```

## Validation

When checking code during development, prefer `cargo clippy` to `cargo check`. Add only the justfile recipes the project needs:

- `fmt`: `cargo fmt --all`
- Format step of `check`: `cargo fmt --all --check`
- `typecheck`: `cargo check --locked --workspace --all-targets`
- `lint`: `cargo clippy --locked --workspace --all-targets -- -D warnings`
- `test`: `cargo test --locked --workspace`
- Docs check: `cargo doc --workspace` with `RUSTDOCFLAGS=-D warnings`

Have `check` and `ci` run the applicable recipes that leave source files unchanged. Add `build` or `install` only when the workflow needs those recipes.

- The commands above use `--locked` to catch lockfiles that need updating, so no separate `lock-check` recipe is needed.
- Do not add `--all-targets` to `cargo test` without a separate doctest command, because the flag skips doctests. Use `cargo test --locked --workspace --doc` to run doctests separately.

## Tools

Choose development tools to fit the project. These are options, not requirements:

- [`cargo-nextest`](https://nexte.st/) to run tests. If using nextest, run doctests separately with Cargo.
- [`cargo-llvm-cov`](https://github.com/taiki-e/cargo-llvm-cov) to measure test coverage.
- [`cargo-sweep`](https://github.com/holmgr/cargo-sweep) to remove old build files.

Once the project ships releases, add:

- [`cargo-deny`](https://embarkstudios.github.io/cargo-deny/) with a `deny.toml` for dependency, license, and advisory checks.
- `release-plz` for version bumps and release PRs.

## Common mistakes

- Ignore Rust incremental compilation OS error 5 warnings on Windows/ReFS.
