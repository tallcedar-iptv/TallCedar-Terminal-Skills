"""Check that every link and path named in the repository's Markdown files points at something that exists.

Checked: Markdown links `[text](target)` that are not web addresses, and paths in backticks that start with a known top
folder (skills/, knowledge/, _templates/, _tools/), name a top-level file, or are a
relative path to a .md file. Paths are read from the repository's top,
or from the file's own folder if that is where they exist. A path with `<` or `*` in it is a pattern, not a path.

Usage: python _tools/links.py [repository folder]
Exit code 0 when all resolve, 1 otherwise.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
TICK = re.compile(r"`([^`\s]+)`")
TOP_FOLDERS = ("skills/", "knowledge/", "_templates/", "_tools/")
TOP_FILES = ("AGENTS.md", "README.md", "models.md", "LICENSE")


def _looks_like_path(text: str) -> bool:
    if "<" in text or "*" in text:
        return False
    if text.startswith(TOP_FOLDERS) or text in TOP_FILES:
        return True
    return "/" in text and text.endswith(".md") and "://" not in text


def _resolves(root: Path, here: Path, target: str) -> bool:
    target = target.split("#", 1)[0]
    if not target:
        return True
    for base in (here, root):
        candidate = (base / target).resolve()
        if candidate.is_relative_to(root.resolve()) and candidate.exists():
            return True
    return False


def broken_links(root: Path) -> list[str]:
    problems: list[str] = []
    for md in sorted(root.rglob("*.md")):
        if "tests" in md.relative_to(root).parts:
            continue
        text = md.read_text(encoding="utf-8")
        here = md.parent
        targets = [t for t in LINK.findall(text) if not re.match(r"[a-z]+:", t)]
        targets += [t for t in TICK.findall(text) if _looks_like_path(t)]
        for target in targets:
            if not _resolves(root, here, target):
                problems.append(f"{md.relative_to(root).as_posix()}: '{target}' does not exist")
    return problems


def main(argv: list[str]) -> int:
    root = Path(argv[1]) if len(argv) > 1 else Path(__file__).resolve().parent.parent
    problems = broken_links(root)
    for line in problems:
        print(line)
    print("links: ok" if not problems else f"links: {len(problems)} broken")
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
