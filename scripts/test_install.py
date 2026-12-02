from pathlib import Path

from install import link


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
