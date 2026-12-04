"""Check skill metadata and relative Markdown links in this repository."""

import re
import sys
from pathlib import Path

import yaml

# Agent Skills limits shared by Claude Code, Codex, and Pi.
NAME = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")
MAX_NAME = 64
MAX_DESCRIPTION = 1024

FRONTMATTER = re.compile(r"\A---\n(.*?)\n---\n", re.DOTALL)
REFERENCE = re.compile(r"references/[\w.-]+\.md")
LINK = re.compile(r"\]\(([^)\s#]+)(?:#[^)]*)?\)")
SCHEME = re.compile(r"[a-z]+:", re.IGNORECASE)


def validate_skill(directory: Path) -> list[str]:
    name = directory.name
    path = directory / "SKILL.md"
    if not path.is_file():
        return [f"{name}: missing SKILL.md"]
    text = path.read_text(encoding="utf-8")
    match = FRONTMATTER.match(text)
    if not match:
        return [f"{name}: missing frontmatter"]
    fields = yaml.safe_load(match[1]) or {}

    errors = []
    if fields.get("name") != name:
        errors.append(f"{name}: name must match the directory")
    if not NAME.fullmatch(name) or len(name) > MAX_NAME:
        errors.append(f"{name}: name must be lowercase words joined by hyphens")
    description = fields.get("description", "")
    if not isinstance(description, str) or not description.strip():
        errors.append(f"{name}: description must be a nonempty string")
    elif len(description) > MAX_DESCRIPTION:
        errors.append(f"{name}: description is over {MAX_DESCRIPTION} characters")

    disabled = fields.get("disable-model-invocation", False)
    openai = directory / "agents" / "openai.yaml"
    policy: dict[str, object] = {}
    if openai.is_file():
        policy = (yaml.safe_load(openai.read_text(encoding="utf-8")) or {}).get(
            "policy"
        ) or {}
    allowed = policy.get("allow_implicit_invocation", True)
    if not isinstance(disabled, bool) or not isinstance(allowed, bool):
        errors.append(f"{name}: invocation flags must be booleans")
    elif disabled == allowed:
        errors.append(
            f"{name}: disable-model-invocation and agents/openai.yaml disagree"
        )

    errors.extend(
        f"{name}: missing {reference}"
        for reference in REFERENCE.findall(text)
        if not (directory / reference).is_file()
    )
    return errors


def validate_links(root: Path) -> list[str]:
    errors = []
    for file in sorted(root.rglob("*.md")):
        relative = file.relative_to(root)
        if any(part.startswith(".") for part in relative.parts):
            continue
        errors.extend(
            f"{relative.as_posix()}: broken link {target}"
            for target in LINK.findall(file.read_text(encoding="utf-8"))
            if not SCHEME.match(target) and not (file.parent / target).exists()
        )
    return errors


def validate(root: Path) -> list[str]:
    skills = sorted(path for path in (root / "skills").iterdir() if path.is_dir())
    return [
        error for skill in skills for error in validate_skill(skill)
    ] + validate_links(root)


if __name__ == "__main__":
    errors = validate(Path(__file__).resolve().parent.parent)
    for error in errors:
        print(error, file=sys.stderr)
    sys.exit(1 if errors else 0)
