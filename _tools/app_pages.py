"""Make knowledge/app/pages/*.md from the Overtime source: every button, switch and field of each page, and where it is.

It reads source/docs/UI-INVENTORY.md, the list the app's own tests keep true, so it can be made again for each version.

Usage: python _tools/app_pages.py <Overtime's source folder> [repository folder]
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from app_messages import _version  # noqa: E402

SHOWN = {"button", "switch", "field", "list", "warning"}
LONGEST = 170
# which of the inventory's windows belong to which page's file; the others go to windows.md
HOMES = {
    "settings": ("Page: Setup", "Window: Game settings", "Window: Controllers", "Window: Keyboard",
                 "Window: Copy to another build", "Window: Set up the Tallcedar-native build"),
    "patch": ("Page: Patch", "Window: {club name}", "Window: {build label}", "Window: Ratings Model"),
    "roster": ("Page: Roster", "Window: Move / trade", "Window: Release player", "Window: New player",
               "Window: Check roster", "Window: Export", "Window: Import"),
    "franchise": ("Page: Roster - Franchise view", "Window: Change player (franchise)", "Window: Save as a copy"),
    "lines": ("Page: Lines",),
    "strategy": ("Page: Strategy",),
    "mods": ("Page: Mods", "Window: Putback"),
}


def _slug(heading: str) -> str:
    best = ("", "windows")
    for slug, starts in HOMES.items():
        for start in starts:
            if heading.startswith(start) and len(start) > len(best[0]):
                best = (start, slug)
    if heading.startswith("Page: Suite - "):
        return "suite-" + re.sub(r"[^a-z]+", "-", heading[14:].lower()).strip("-")
    if heading.startswith(("Window: Add this jersey", "Window: Suite")):
        return "suite-jerseys"
    return best[1]


def _short(text: str) -> str:
    text = " ".join(text.split())
    return text if len(text) <= LONGEST else text[:LONGEST].rsplit(" ", 1)[0] + " ..."


def read(source: Path) -> dict[str, list[tuple[str, list[list[str]]]]]:
    pages: dict[str, list[tuple[str, list[list[str]]]]] = {}
    heading, rows = "", []

    def keep() -> None:
        if rows:
            pages.setdefault(_slug(heading), []).append((heading, list(rows)))

    for line in (source / "docs" / "UI-INVENTORY.md").read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            keep()
            heading, rows = line[3:].strip(), []
        elif line.startswith("| ") and (heading == "Shell" or heading.startswith(("Page: ", "Window: "))):
            cells = [c.strip() for c in line.strip()[1:-1].split("|")]
            if len(cells) == 7 and cells[1] in SHOWN and cells[4] in ("keep", "more", "auto"):
                rows.append([cells[0], _short(cells[2]), "" if cells[5] == "—" else re.sub(r"^New:?\s+", "", cells[5])])
    keep()
    return pages


def render(version: str, parts: list[tuple[str, list[list[str]]]]) -> str:
    lines = [f"Made by `_tools/app_pages.py` from Overtime {version}. Do not edit by hand; make it again.", ""]
    for heading, rows in parts:
        title = heading.replace("Page: Setup", "Page: Settings")
        lines += [f"# {title}", "", "| Control | What it says or does | Where |", "|---|---|---|"]
        lines += ["| " + " | ".join(r) + " |" for r in rows] + [""]
    return "\n".join(lines).rstrip() + "\n"


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print("Usage: python _tools/app_pages.py <Overtime's source folder> [repository folder]")
        return 2
    source = Path(argv[1])
    root = Path(argv[2]) if len(argv) > 2 else Path(__file__).resolve().parent.parent
    out = root / "knowledge" / "app" / "pages"
    out.mkdir(parents=True, exist_ok=True)
    pages = read(source)
    if len(pages) < 10:
        print("The page list was not understood; nothing was written.")
        return 1
    for old in out.glob("*.md"):
        old.unlink()
    for slug, parts in pages.items():
        (out / f"{slug}.md").write_text(render(_version(source), parts), encoding="utf-8", newline="\n")
    print(f"wrote {len(pages)} pages, {sum(len(r) for p in pages.values() for _h, r in p)} controls")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
