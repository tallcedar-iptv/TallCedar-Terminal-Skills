"""Make knowledge/app/messages.md from the Overtime source: the texts the app shows when a game closes or will not start.

It reads overtime_roster/app/launch.py with Python's own parser and runs none of it, so it can be made again for each
version. Text found there is copied as it is.

Usage: python _tools/app_messages.py <Overtime's source folder> [repository folder]
"""

from __future__ import annotations

import ast
import sys
from pathlib import Path


def _version(source: Path) -> str:
    tree = ast.parse((source / "overtime_roster" / "__init__.py").read_text(encoding="utf-8"))
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(getattr(t, "id", "") == "VERSION" for t in node.targets):
            return ast.literal_eval(node.value)
    return "unknown"


def _texts(node: ast.AST) -> list[str]:
    """The text a call passes, as the player sees it, with <...> where the app fills in a name."""
    if isinstance(node, ast.IfExp):
        return _texts(node.body) + _texts(node.orelse)
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return [node.value]
    if isinstance(node, ast.JoinedStr):
        return ["".join(v.value if isinstance(v, ast.Constant) else "<...>" for v in node.values)]
    return [ast.unparse(node)]


def read(source: Path) -> tuple[str, dict[int, str], list[str], list[str]]:
    tree = ast.parse((source / "overtime_roster" / "app" / "launch.py").read_text(encoding="utf-8"))
    crashed: dict[int, str] = {}
    stops: list[str] = []
    cautions: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign) and any(getattr(t, "id", "") == "CRASHED" for t in node.targets):
            crashed = ast.literal_eval(node.value)
        if isinstance(node, ast.FunctionDef) and node.name == "problems":
            for call in ast.walk(node):
                if isinstance(call, ast.Call) and getattr(call.func, "id", "") == "add" and call.args:
                    stop = any(ast.unparse(a) == "True" for a in call.args[1:])
                    (stops if stop else cautions).extend(_texts(call.args[0]))
    return _version(source), crashed, stops, cautions


def render(version: str, crashed: dict[int, str], stops: list[str], cautions: list[str]) -> str:
    lines = [
        "# What Overtime says when the game closes or will not start",
        "",
        f"Made by `_tools/app_messages.py` from Overtime {version}'s `launch.py`. Do not edit by hand; make it again.",
        "",
        "## When NHL 24 closes",
        "Overtime says: \"NHL 24 closed after <time>: <why> (code <code>).\" Or, when it closed in its first seconds with no",
        "code: \"NHL 24 closed <time> after its start, before its first picture, and did not say why.\"",
        "",
        "| Code | Overtime's words |",
        "|---|---|",
    ]
    lines += [f"| 0x{code:08X} | {why} |" for code, why in crashed.items()]
    lines += ["| any other | it stopped with an error |", "",
              "## When Overtime will not start the game",
              "These stop the start. Where it says <...>, the app fills in a name from the player's PC.", ""]
    lines += [f"- {t}" for t in stops]
    lines += ["", "## Warnings that do not stop the start", ""]
    lines += [f"- {t}" for t in cautions]
    return "\n".join(lines) + "\n"


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print("Usage: python _tools/app_messages.py <Overtime's source folder> [repository folder]")
        return 2
    root = Path(argv[2]) if len(argv) > 2 else Path(__file__).resolve().parent.parent
    out = root / "knowledge" / "app" / "messages.md"
    out.write_text(render(*read(Path(argv[1]))), encoding="utf-8")
    print(f"wrote {out.relative_to(root).as_posix()}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
