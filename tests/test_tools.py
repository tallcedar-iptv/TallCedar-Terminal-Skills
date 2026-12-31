"""The two checks pass on this repository and fail on broken copies of it.

Run: python -m unittest discover -s tests   (from the repository's top)
"""

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def run(tool: str, root: Path) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, "-I", str(ROOT / "_tools" / tool), str(root)],
                          capture_output=True, text=True)


class ToolsTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp())
        self.copy = self.tmp / "repo"
        shutil.copytree(ROOT, self.copy, ignore=shutil.ignore_patterns("tests", "__pycache__", ".git"))
        self.skill = self.copy / "skills" / "model-check" / "SKILL.md"

    def tearDown(self) -> None:
        shutil.rmtree(self.tmp)

    def edit(self, path: Path, old: str, new: str) -> None:
        text = path.read_text(encoding="utf-8")
        self.assertIn(old, text)
        path.write_text(text.replace(old, new, 1), encoding="utf-8")

    def test_repository_passes(self) -> None:
        self.assertEqual(run("links.py", ROOT).returncode, 0)
        self.assertEqual(run("check_skills.py", ROOT).returncode, 0)

    def test_broken_link_fails(self) -> None:
        self.edit(self.copy / "AGENTS.md", "skills/model-check/SKILL.md", "skills/model-chek/SKILL.md")
        result = run("links.py", self.copy)
        self.assertEqual(result.returncode, 1)
        self.assertIn("model-chek", result.stdout)

    def test_name_not_folder_fails(self) -> None:
        self.edit(self.skill, "name: model-check", "name: model")
        self.assertIn("not the folder's name", run("check_skills.py", self.copy).stdout)

    def test_description_without_when_fails(self) -> None:
        self.edit(self.skill, "description: Use when", "description: For")
        self.assertIn("does not say when", run("check_skills.py", self.copy).stdout)

    def test_missing_input_fails(self) -> None:
        self.edit(self.skill, "`models.md`", "`model.md`")
        self.assertIn("input 'model.md' does not exist", run("check_skills.py", self.copy).stdout)

    def test_no_done_when_fails(self) -> None:
        self.edit(self.skill, "## Done when", "## Finished")
        self.assertIn("no '## Done when'", run("check_skills.py", self.copy).stdout)

    def test_no_version_line_fails(self) -> None:
        self.edit(self.skill, "Checked with Overtime 0.2.0", "Checked recently")
        self.assertIn("Checked with Overtime", run("check_skills.py", self.copy).stdout)

    def test_too_long_fails(self) -> None:
        (self.skill.parent / "references" / "long.md").write_text("x" * 32000, encoding="utf-8")
        self.assertIn("tokens with references", run("check_skills.py", self.copy).stdout)


class PagesTest(unittest.TestCase):
    """The page facts are made from the app's own list, and a button that is not on a page is found."""

    def test_an_invented_button_fails(self) -> None:
        self.assertEqual(run("check_buttons.py", ROOT).returncode, 0)
        with tempfile.TemporaryDirectory() as tmp:
            copy = Path(tmp) / "repo"
            shutil.copytree(ROOT, copy, ignore=shutil.ignore_patterns("tests", "__pycache__", ".git"))
            tasks = copy / "skills" / "overtime-guide" / "references" / "tasks.md"
            tasks.write_text(tasks.read_text(encoding="utf-8") + "\nPress **Make me coffee**.\n", encoding="utf-8")
            result = run("check_buttons.py", copy)
            self.assertEqual(result.returncode, 1)
            self.assertIn("make me coffee", result.stdout)

    def test_pages_are_made_from_the_apps_list(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            src, repo = Path(tmp) / "src", Path(tmp) / "repo"
            (src / "docs").mkdir(parents=True)
            (src / "overtime_roster").mkdir()
            (src / "overtime_roster" / "__init__.py").write_text("VERSION = '9.9.9'\n")
            pages = "".join(f"## Page: Suite - P{chr(97 + i)}\n| Go {i} | button | Goes | go | keep | Top | 0 -> 0 |\n"
                            "| Gone | button | Old | go | drop | - | - |\n" for i in range(12))
            (src / "docs" / "UI-INVENTORY.md").write_text(pages, encoding="utf-8")
            done = subprocess.run([sys.executable, str(ROOT / "_tools" / "app_pages.py"), str(src), str(repo)],
                                  capture_output=True, text=True)
            self.assertEqual(done.returncode, 0, done.stderr)
            text = (repo / "knowledge" / "app" / "pages" / "suite-pa.md").read_text(encoding="utf-8")
            self.assertIn("| Go 0 | Goes | Top |", text)
            self.assertIn("9.9.9", text)
            self.assertNotIn("Gone", text)


class NotesTest(unittest.TestCase):
    """check_notes.py against a small made-up settings list that holds the notes' names."""

    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp())
        self.copy = self.tmp / "repo"
        shutil.copytree(ROOT, self.copy, ignore=shutil.ignore_patterns("tests", "__pycache__", ".git"))
        self.csv = self.tmp / "list.csv"
        rows = ["name,type,default,min,max,group,label,site"]
        for md in sorted((ROOT / "knowledge" / "tuning" / "notes").glob("*.md")):
            for line in md.read_text(encoding="utf-8").splitlines():
                if line.startswith("| g"):
                    cells = [c.strip() for c in line.strip("|").split("|")]
                    kind = "bool" if cells[4] in ("true", "false") else "float"
                    lo, hi = ("", "") if kind == "bool" else ("-100", "10000")
                    rows.append(f"{cells[0]},{kind},{cells[4]},{lo},{hi},g,,0x0")
        self.csv.write_text("\n".join(rows) + "\n", encoding="utf-8")
        self.skating = self.copy / "knowledge" / "tuning" / "notes" / "skating.md"

    def tearDown(self) -> None:
        shutil.rmtree(self.tmp)

    def notes(self) -> subprocess.CompletedProcess:
        return subprocess.run([sys.executable, "-I", str(ROOT / "_tools" / "check_notes.py"), str(self.csv),
                               str(self.copy)], capture_output=True, text=True)

    def edit(self, old: str, new: str) -> None:
        text = self.skating.read_text(encoding="utf-8")
        self.assertIn(old, text)
        self.skating.write_text(text.replace(old, new, 1), encoding="utf-8")

    def test_passes(self) -> None:
        self.assertEqual(self.notes().returncode, 0)

    def test_unknown_name_fails(self) -> None:
        self.edit("| gSkateModelMaxSpeed |", "| gSkateModelTopSpeed |")
        self.assertIn("not in the settings list", self.notes().stdout)

    def test_wrong_game_value_fails(self) -> None:
        self.edit("| 0.29 | 0.26 to 0.31 |", "| 0.3 | 0.26 to 0.31 |")
        self.assertIn("is not the list's", self.notes().stdout)

    def test_range_outside_the_game_fails(self) -> None:
        self.edit("| 0.29 | 0.26 to 0.31 |", "| 0.29 | 0.26 to 20000 |")
        self.assertIn("outside the game's", self.notes().stdout)

    def test_realism_value_outside_the_game_fails(self) -> None:
        realism = self.copy / "knowledge" / "tuning" / "realism-set.md"
        text = realism.read_text(encoding="utf-8")
        old = "| gPickupStickRadius | 0.75 | 0.55 |"
        self.assertIn(old, text)
        realism.write_text(text.replace(old, "| gPickupStickRadius | 0.75 | 99999 |"), encoding="utf-8")
        self.assertIn("realism-set.md", self.notes().stdout)

    def test_no_certainty_fails(self) -> None:
        self.edit("| guess |", "| probably |")
        self.assertIn("How sure", self.notes().stdout)


class MessagesTest(unittest.TestCase):
    def test_reads_crash_codes_without_running_the_app(self) -> None:
        tmp = Path(tempfile.mkdtemp())
        try:
            app = tmp / "src" / "overtime_roster" / "app"
            app.mkdir(parents=True)
            (tmp / "src" / "overtime_roster" / "__init__.py").write_text("VERSION = '9.9.9'\n")
            (app / "launch.py").write_text(
                "raise SystemExit('must not run')\n"
                "CRASHED = {0xC0000005: 'it crashed'}\n"
                "def problems(build):\n"
                "    add(f'{build} is gone.', True)\n"
                "    add('A warning.')\n")
            repo = tmp / "repo"
            (repo / "knowledge" / "app").mkdir(parents=True)
            done = subprocess.run([sys.executable, "-I", str(ROOT / "_tools" / "app_messages.py"), str(tmp / "src"),
                                   str(repo)], capture_output=True, text=True)
            self.assertEqual(done.returncode, 0, done.stderr)
            text = (repo / "knowledge" / "app" / "messages.md").read_text(encoding="utf-8")
            for want in ("9.9.9", "0xC0000005 | it crashed", "- <...> is gone.", "- A warning."):
                self.assertIn(want, text)
        finally:
            shutil.rmtree(tmp)


if __name__ == "__main__":
    unittest.main()
