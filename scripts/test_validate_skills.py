from pathlib import Path

from validate_skills import validate


def skill(root: Path, name: str, frontmatter: str, body: str = "") -> Path:
    directory = root / "skills" / name
    directory.mkdir(parents=True)
    (directory / "SKILL.md").write_text(
        f"---\n{frontmatter}\n---\n{body}", newline="\n"
    )
    return directory


def codex_manual(directory: Path) -> None:
    (directory / "agents").mkdir()
    (directory / "agents" / "openai.yaml").write_text(
        "policy:\n  allow_implicit_invocation: false\n", newline="\n"
    )


def test_accepts_implicit_and_consistent_manual_skills(tmp_path: Path) -> None:
    skill(tmp_path, "implicit", "name: implicit\ndescription: Use when testing.")
    codex_manual(
        skill(
            tmp_path,
            "manual",
            "name: manual\ndescription: Manual.\ndisable-model-invocation: true",
        )
    )
    assert validate(tmp_path) == []


def test_reports_a_manual_setting_missing_for_codex(tmp_path: Path) -> None:
    skill(
        tmp_path,
        "manual",
        "name: manual\ndescription: Manual.\ndisable-model-invocation: true",
    )
    assert validate(tmp_path) == [
        "manual: disable-model-invocation and agents/openai.yaml disagree"
    ]


def test_reports_a_name_mismatch_and_a_missing_description(tmp_path: Path) -> None:
    skill(tmp_path, "dir-name", "name: other")
    assert validate(tmp_path) == [
        "dir-name: name must match the directory",
        "dir-name: description must be a nonempty string",
    ]


def test_reports_missing_references_and_broken_links(tmp_path: Path) -> None:
    skill(
        tmp_path,
        "refs",
        "name: refs\ndescription: Refs.",
        "Read `references/gone.md` and [docs](../../missing.md).\n",
    )
    assert validate(tmp_path) == [
        "refs: missing references/gone.md",
        "skills/refs/SKILL.md: broken link ../../missing.md",
    ]


def test_rejects_non_string_description_and_quoted_invocation_flag(
    tmp_path: Path,
) -> None:
    skill(
        tmp_path,
        "example",
        'name: example\ndescription: [not, text]\ndisable-model-invocation: "true"',
    )
    assert validate(tmp_path) == [
        "example: description must be a nonempty string",
        "example: invocation flags must be booleans",
    ]
