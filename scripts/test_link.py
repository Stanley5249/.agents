from pathlib import Path

from link import CLAUDE_IMPORT, claude_import, link


def test_link_creates_then_keeps_the_link(tmp_path: Path) -> None:
    target = tmp_path / "target.md"
    target.touch()
    path = tmp_path / "home" / "AGENTS.md"
    assert link(path, target).startswith("linked")
    assert link(path, target).startswith("ok")
    assert path.resolve() == target.resolve()


def test_link_leaves_an_existing_file_alone(tmp_path: Path) -> None:
    path = tmp_path / "AGENTS.md"
    path.write_text("local", newline="\n")
    assert link(path, tmp_path / "target.md").startswith("skipped")
    assert path.read_text() == "local"


def test_claude_import_creates_then_keeps_the_import(tmp_path: Path) -> None:
    path = tmp_path / ".claude" / "CLAUDE.md"
    assert claude_import(path).startswith("created")
    assert path.read_text() == f"{CLAUDE_IMPORT}\n"
    assert claude_import(path).startswith("ok")


def test_claude_import_leaves_existing_instructions_alone(tmp_path: Path) -> None:
    path = tmp_path / "CLAUDE.md"
    text = f"<!-- {CLAUDE_IMPORT} -->\nKeep my instructions.\n"
    path.write_text(text, encoding="utf-8", newline="\n")
    assert claude_import(path).startswith("skipped")
    assert path.read_text() == text
