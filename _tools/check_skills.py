"""Check every skill in skills/ against the shelf's rules.

Each skills/<name>/SKILL.md must have:
- front matter with `name` equal to the folder's name, and a `description` that says when to use it ("Use when ...");
- a line "Checked with Overtime <version>";
- an "## Inputs" section whose paths (in backticks) all exist, read from the repository's top;
- a "## Done when" section;
- under 8,000 tokens together with everything in its references/ folder (counted as characters / 4).

Usage: python _tools/check_skills.py [repository folder]
Exit code 0 when every skill passes, 1 otherwise.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

TOKEN_LIMIT = 8000
CHECKED = re.compile(r"^Checked with Overtime \d+\.\d+\.\d+", re.MULTILINE)


def _front_matter(text: str) -> dict[str, str] | None:
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 4)
    if end < 0:
        return None
    fields: dict[str, str] = {}
    for line in text[4:end].splitlines():
        key, sep, value = line.partition(":")
        if sep:
            fields[key.strip()] = value.strip()
    return fields


def _section(text: str, title: str) -> str | None:
    match = re.search(rf"^## {re.escape(title)}\s*$(.*?)(?=^## |\Z)", text, re.MULTILINE | re.DOTALL)
    return match.group(1) if match else None


def check_skill(root: Path, folder: Path) -> list[str]:
    where = folder.relative_to(root).as_posix()
    skill_file = folder / "SKILL.md"
    if not skill_file.is_file():
        return [f"{where}: no SKILL.md"]
    text = skill_file.read_text(encoding="utf-8")
    problems: list[str] = []

    fields = _front_matter(text)
    if fields is None:
        problems.append(f"{where}: no front matter between --- lines")
        fields = {}
    if fields.get("name") != folder.name:
        problems.append(f"{where}: name '{fields.get('name')}' is not the folder's name '{folder.name}'")
    description = fields.get("description", "")
    if not re.search(r"\bUse when\b", description):
        problems.append(f"{where}: description does not say when to use it ('Use when ...')")

    if not CHECKED.search(text):
        problems.append(f"{where}: no line 'Checked with Overtime <version>'")

    inputs = _section(text, "Inputs")
    if inputs is None:
        problems.append(f"{where}: no '## Inputs' section")
    else:
        for path in re.findall(r"`([^`\s]+)`", inputs):
            if not (root / path).exists():
                problems.append(f"{where}: input '{path}' does not exist")

    if _section(text, "Done when") is None:
        problems.append(f"{where}: no '## Done when' section")

    size = len(text)
    references = folder / "references"
    if references.is_dir():
        size += sum(len(p.read_text(encoding="utf-8")) for p in references.rglob("*") if p.is_file())
    tokens = size // 4
    if tokens >= TOKEN_LIMIT:
        problems.append(f"{where}: about {tokens} tokens with references, limit {TOKEN_LIMIT}")
    return problems


def check_all(root: Path) -> tuple[int, list[str]]:
    shelf = root / "skills"
    folders = sorted(p for p in shelf.iterdir() if p.is_dir()) if shelf.is_dir() else []
    problems: list[str] = []
    for folder in folders:
        problems += check_skill(root, folder)
    return len(folders), problems


def main(argv: list[str]) -> int:
    root = Path(argv[1]) if len(argv) > 1 else Path(__file__).resolve().parent.parent
    count, problems = check_all(root)
    for line in problems:
        print(line)
    print(f"skills: {count} checked, " + ("ok" if not problems else f"{len(problems)} problems"))
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
