"""Check every line of the tuning notes against the game's settings list.

The settings list is Sonku's tunables-nhl24-1.60.csv (columns name, type, default, min, max, ...). It is game data, so it
is not kept in this repository: give its path.

For each row of each table in knowledge/tuning/notes/*.md:
- the setting exists in the list, once;
- "Game" is the list's default;
- the careful range is inside the list's min and max (for a bool: "true or false"; for 0/1 ints, "0 or 1"), and holds
  the game's value;
- "How sure" starts with seen, reported (with a name in brackets) or guess.

And for each row of knowledge/tuning/realism-set.md (setting, game, realism value, what it does, how sure): the setting
exists once, "Game" is the list's default, the realism value is inside the list's min and max, and "How sure" is given.

Usage: python _tools/check_notes.py <tunables-nhl24-1.60.csv> [repository folder]
Exit code 0 when every row passes, 1 otherwise.
"""

from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

RANGE = re.compile(r"^(-?[0-9.]+) to (-?[0-9.]+)$")
SURE = re.compile(r"^(seen \(.+?\)|reported \(.+?\)|guess)")


def load_settings(path: Path) -> dict[str, list[dict[str, str]]]:
    settings: dict[str, list[dict[str, str]]] = {}
    with path.open(encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            settings.setdefault(row["name"], []).append(row)
    return settings


def note_rows(notes: Path):
    for md in sorted(notes.glob("*.md")):
        for number, line in enumerate(md.read_text(encoding="utf-8").splitlines(), 1):
            if not line.startswith("| g"):
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            yield md.name, number, cells


def check_row(cells: list[str], settings) -> list[str]:
    if len(cells) != 7:
        return [f"has {len(cells)} cells, not 7"]
    name, _plain, _words, _what, game, careful, sure = cells
    found = settings.get(name)
    if not found:
        return [f"'{name}' is not in the settings list"]
    if len(found) > 1:
        return [f"'{name}' is in the list {len(found)} times; say which one"]
    s = found[0]
    problems = []
    if s["type"] == "bool":
        if game != s["default"]:
            problems.append(f"game value '{game}' is not the list's '{s['default']}'")
        if careful != "true or false":
            problems.append("a bool's careful range must be 'true or false'")
    else:
        try:
            if float(game) != float(s["default"]):
                problems.append(f"game value {game} is not the list's {s['default']}")
        except ValueError:
            problems.append(f"game value '{game}' is not a number")
        lo, hi = float(s["min"]), float(s["max"])
        match = RANGE.match(careful)
        if careful == "0 or 1" and lo <= 0 and hi >= 1:
            pass
        elif not match:
            problems.append(f"careful range '{careful}' is not 'A to B'")
        else:
            a, b = float(match.group(1)), float(match.group(2))
            if not (lo <= a <= b <= hi):
                problems.append(f"careful range {careful} is outside the game's {s['min']} to {s['max']}")
            try:
                if not a <= float(game) <= b:
                    problems.append(f"careful range {careful} does not hold the game's value {game}")
            except ValueError:
                pass
    if not SURE.match(sure):
        problems.append("'How sure' must start with seen (who), reported (who) or guess")
    return problems


def check_set_row(cells: list[str], settings) -> list[str]:
    if len(cells) != 5:
        return [f"has {len(cells)} cells, not 5"]
    name, game, value, _what, sure = cells
    found = settings.get(name)
    if not found or len(found) > 1:
        return [f"'{name}' is not in the settings list once"]
    s = found[0]
    problems = []
    try:
        if float(game) != float(s["default"]):
            problems.append(f"game value {game} is not the list's {s['default']}")
        if not float(s["min"]) <= float(value) <= float(s["max"]):
            problems.append(f"value {value} is outside the game's {s['min']} to {s['max']}")
    except ValueError:
        problems.append("game and realism values must be numbers")
    if not SURE.match(sure):
        problems.append("'How sure' must start with seen (who), reported (who) or guess")
    return problems


def check(csv_path: Path, root: Path) -> tuple[int, list[str]]:
    settings = load_settings(csv_path)
    count, problems = 0, []
    for file, number, cells in note_rows(root / "knowledge" / "tuning" / "notes"):
        count += 1
        problems += [f"{file}:{number}: {p}" for p in check_row(cells, settings)]
    realism = root / "knowledge" / "tuning" / "realism-set.md"
    if realism.is_file():
        for number, line in enumerate(realism.read_text(encoding="utf-8").splitlines(), 1):
            if line.startswith("| g"):
                count += 1
                cells = [c.strip() for c in line.strip().strip("|").split("|")]
                problems += [f"realism-set.md:{number}: {p}" for p in check_set_row(cells, settings)]
    return count, problems


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print(__doc__.strip().splitlines()[-2])
        return 2
    root = Path(argv[2]) if len(argv) > 2 else Path(__file__).resolve().parent.parent
    count, problems = check(Path(argv[1]), root)
    for line in problems:
        print(line)
    print(f"notes: {count} settings checked, " + ("ok" if not problems else f"{len(problems)} problems"))
    return 0 if not problems and count else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
