"""The terminal's extension, tried with node and the installed pi (tests/terminal.test.mjs). Skipped without them."""

from __future__ import annotations

import shutil
import subprocess
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
NODE = shutil.which("node")


@unittest.skipUnless(NODE, "node is not here")
class TerminalTest(unittest.TestCase):
    def test_extension(self) -> None:
        done = subprocess.run([NODE, "--test", str(HERE / "terminal.test.mjs")], capture_output=True, text=True,
                              encoding="utf-8", errors="replace", timeout=300)
        self.assertEqual(done.returncode, 0, done.stdout[-6000:] + done.stderr[-2000:])
