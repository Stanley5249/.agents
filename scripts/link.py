"""Link ~/.agents/AGENTS.md to the global instructions of this repository.

Creates ~/.claude/CLAUDE.md with the import if the file is missing.
Existing instructions are left alone.
"""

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
    if path.read_text(encoding="utf-8").rstrip("\n") == CLAUDE_IMPORT:
        return f"ok      {path}"
    return f"skipped {path}: check for the import {CLAUDE_IMPORT}"


def main() -> None:
    home = Path.home()
    print(link(home / ".agents" / "AGENTS.md", REPO / "global" / "AGENTS.md"))
    print(claude_import(home / ".claude" / "CLAUDE.md"))


if __name__ == "__main__":
    main()
