---
name: sysinfo
description: Collect machine facts that take several platform-specific commands, such as OS and WSL details, CPU, memory, GPUs, installer and cache paths of uv, pixi, cargo, and bun, their global packages, disk volumes, Dev Drives, and Developer Mode. Use before guessing a path or running several commands to learn about the machine.
---

# Machine facts

Run `uv run scripts/sysinfo.py <section>...` from this skill's directory. It prints UTF-8 JSON, and `--help` lists the sections.

Paths in the output are native to the Python process, so convert them with `cygpath` or `wslpath` before using them in Git Bash or across Windows and WSL.
