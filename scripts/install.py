"""Install the global instructions and skills of this repository for the user.

Links ~/.agents/AGENTS.md to global/AGENTS.md, points Claude Code, Codex, and
Pi at that file, and installs skills/ with bunx skills. Run it again after
editing a skill, because installed skills are copies. Existing files that are
not the expected link are reported and left alone.
"""

import shutil
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
CLAUDE_IMPORT = "@~/.agents/AGENTS.md"


def link(path: Path, target: Path) -> str:
    if path.is_symlink() and path.resolve() == target.resolve():
        return f"ok      {path}"
    if path.exists() or path.is_symlink():
        return f"skipped {path}: exists and is not a link to {target}"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.symlink_to(target)
    return f"linked  {path} -> {target}"


def claude_import(path: Path) -> str:
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(f"{CLAUDE_IMPORT}\n", newline="\n")
        return f"created {path}"
    if CLAUDE_IMPORT in path.read_text(encoding="utf-8"):
        return f"ok      {path}"
    return f"skipped {path}: add the line {CLAUDE_IMPORT}"


def install_skills() -> int:
    bunx = shutil.which("bunx")
    if bunx is None:
        print("bunx not found, install Bun to install skills", file=sys.stderr)
        return 1
    command = [bunx, "skills", "add", str(REPO / "skills"), "--global"]
    command += ["--agent", "claude-code", "codex", "pi", "--skill", "*", "--yes"]
    return subprocess.run(command, check=False).returncode


def main() -> int:
    home = Path.home()
    instructions = home / ".agents" / "AGENTS.md"
    for result in (
        link(instructions, REPO / "global" / "AGENTS.md"),
        link(home / ".codex" / "AGENTS.md", instructions),
        link(home / ".pi" / "agent" / "AGENTS.md", instructions),
        claude_import(home / ".claude" / "CLAUDE.md"),
    ):
        print(result)
    return install_skills()


if __name__ == "__main__":
    sys.exit(main())
