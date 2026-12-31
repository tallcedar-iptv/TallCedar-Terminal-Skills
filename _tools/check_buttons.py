"""Check that every name in **bold** in the guide and troubleshooting skills is really on Overtime's screen: it must stand in
knowledge/app/pages/ or knowledge/app/messages.md, which are made from the app.

Usage: python _tools/check_buttons.py [repository folder]
Exit code 0 when all are found, 1 otherwise.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

SKILLS = ("overtime-guide", "overtime-troubleshoot")
NOT_BUTTONS = {"not asked of a fresh agent yet", "not run"}


def _plain(text: str) -> str:
    return " ".join(text.replace("…", "...").replace("’", "'").lower().split())


def unknown(root: Path) -> tuple[int, list[str]]:
    app = root / "knowledge" / "app"
    known = _plain(" ".join(p.read_text(encoding="utf-8") for p in [*sorted((app / "pages").glob("*.md")), app / "messages.md"]))
    count, problems = 0, []
    for skill in SKILLS:
        for md in sorted((root / "skills" / skill).rglob("*.md")):
            for name in re.findall(r"\*\*([^*]+)\*\*", md.read_text(encoding="utf-8")):
                name = _plain(name)
                if name in NOT_BUTTONS:
                    continue
                count += 1
                if name not in known:
                    problems.append(f"{md.relative_to(root).as_posix()}: '{name}' is on no page")
    return count, problems


def main(argv: list[str]) -> int:
    root = Path(argv[1]) if len(argv) > 1 else Path(__file__).resolve().parent.parent
    count, problems = unknown(root)
    for line in problems:
        print(line)
    print(f"buttons: {count} checked, " + ("ok" if not problems else f"{len(problems)} not found"))
    return 0 if not problems and count else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
