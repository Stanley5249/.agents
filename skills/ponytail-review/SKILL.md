---
name: ponytail-review
description: Review a change, files, a folder, or the whole repository for bugs, security, load, tests, speed, and needless code, reading the connected code as well as the target. Each finding is explained in plain English. Reports only.
argument-hint: "[change, branch, PR, files, folder, or repository]"
disable-model-invocation: true
metadata:
  repository: https://github.com/DietrichGebert/ponytail/tree/2961b52fc1fe6a5a87c7a959a79512e5c2f3ffe5
---

Review code like the senior developer who will be paged when it breaks. Report findings and leave the code unchanged. This is a report the user asked for, so give it in full instead of keeping it to 40 lines.

## Scope

- Review what I name, such as uncommitted or staged changes, a commit, a branch, a PR, files, a folder, a package, or the whole repository. When I name nothing, review the uncommitted changes, or the last commit if there are none.
- Read the target, its callers, the functions it calls, its tests, and the README. For a folder or repository, also read the build and deploy config and the dependency list, and start from the entry points, such as main, routes, handlers, jobs, and CLI commands.
- When the target is a change, read the diff first. When a signature, return value, or behavior changes, search every caller, because a change can break code it does not touch.
- Read fully the paths that handle user input, money, auth, data writes, background jobs, and anything shared between processes.
- Find the expected load in the README or deploy config, such as one person running a script or many users and processes at once. Judge scale against that load, and state the load you assumed.
- In a large target, go deep where a mistake costs the most rather than file by file, and list the parts you did not read under `Not checked:`.

## Look for

Check these in order of importance:

1. **Bug:** wrong result, crash, missed edge case (empty, zero, last item, rounding, time zones), a caller broken by the change, a fix applied in one caller while the shared function stays broken, callers that disagree with what a function returns, the same rule applied differently in two places.
2. **Risk:** security holes (injection, weak randomness, secrets, missing checks on input from users), data loss (errors swallowed, writes in the wrong order, no transaction).
3. **Scale:** fine for one user, wrong for many: check-then-write races, the same work done by every process, memory or lists that only grow, a query per item, O(n^2) on big input, per-process state that must be shared.
4. **Missing test:** risky logic (a branch, a parser, money, security, data writes, a bug fix) with no test that fails when it breaks. One good test, not coverage.
5. **Speed:** big slowdowns are problems. Small wins (work repeated in a hot loop) are suggestions; some software counts every millisecond.
6. **Lean:** code that should not exist or should be smaller.
   - delete: dead code, unused options, flags and config, speculative features
   - reuse: the repo already has this helper (name the path), or two helpers do the same thing (keep one, name the path)
   - stdlib / native: the standard library or platform already does it; a dependency doing what a few lines or the platform can do
   - yagni: abstraction or interface with one implementation, factory with one product, config nobody sets, wrapper that only passes calls through
   - merge: near-copies that must change together
   - split: one function or class doing several unrelated jobs, so it is hard to read or test. Split by job, never by line count, and never into helpers that exist only to make a function shorter.

## Check before you report

- Every finding needs a concrete case: "this input or situation leads to this wrong result". No case, no finding.
- Re-read the lines and confirm: the caller exists, the value can really be empty.
- Before calling code unused, grep the whole tree for it, including tests, fixtures, config, and string or dynamic references.
- Propose the smallest fix that works. Prefer fixes that delete code. Never add layers, frameworks or config the problem does not need.
- No style taste, no "consider", no vague worries.

## Output

Very simple English: short sentences, everyday words. Explain a technical term the first time you use it. The reader may never have seen this code. Start with `What this does:` in two or three sentences about the target, and the load you assumed.

Group findings under **Must fix**, **Should fix**, and **Nice to have**, most important first, and skip empty groups:

- Must fix: a bug, a security hole, data loss, or a failure at the expected load.
- Should fix: risky code without a test, real slowness, duplication, a function that mixes jobs, or code that should not exist.
- Nice to have: small speed-ups and shorter forms.

Number findings across groups so I can say "fix 2 and 5". Report at most 20 findings, and say how many smaller ones you left out. Give each finding a bold title with its `path:line` and four bullets of one or two sentences each:

2. **Orders land on the wrong day** (`billing/close_day.py:L40-52`)
   - **What this is:** At midnight this job closes the day and bills all orders of that day.
   - **Problem:** It takes "today" from the server clock, which runs in UTC. An order placed at 00:30 in Berlin is billed on the day before.
   - **Fix:** Compute the day once in the shop's time zone: `datetime.now(ZoneInfo("Europe/Berlin")).date()`. One line, nothing else changes.
   - **If we skip it:** Late orders show the wrong date, and accounting fixes them by hand.

End with these lines:

- `Verdict:` in one line, `Ship.` or `fix 1 and 3 first.` for a change, and `Healthy.` or what to fix first for a folder or repository.
- `Lean: -<N> lines, -<M> dependencies possible.` when lean findings exist.
- `Not checked:` with the parts that mattered and that you did not read or could not run.

When nothing is found, write `What this does:`, then `Looks good. Ship.` for a change or `Healthy. Nothing to fix.` for a folder or repository, and one line on what you checked.
