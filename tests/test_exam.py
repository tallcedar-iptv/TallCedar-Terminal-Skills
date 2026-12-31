"""The exam (exam/): its tasks, and its runner tried only with a made-up bridge and made-up model replies.

No network, no model, no pi, no Claude Code. Run: python -m unittest discover -s tests   (from the repository's top)
"""

from __future__ import annotations

import csv
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RUNNER = ROOT / "exam" / "runner" / "exam.py"
spec = importlib.util.spec_from_file_location("exam_runner", RUNNER)
exam = importlib.util.module_from_spec(spec)
spec.loader.exec_module(exam)

FAKE_KEY = "sk-test-0000-FAKE-0000000000000000"
# Overtime's source, when it is beside this repository (or named by OT24_SOURCE): the lists of actions are checked against it.
SOURCE = next((p for p in ([Path(os.environ["OT24_SOURCE"])] if os.environ.get("OT24_SOURCE") else [])
               + [d / n / "source" for d in ROOT.parents for n in ("overtime", "Overtime-NHL24", "repos/Overtime-NHL24")]
               if (p / "overtime_roster" / "ai" / "actions.py").is_file()), None)

# A made-up bridge: answers like Overtime's MCP server, writes each call it really got into calls.txt, and saves a
# draft file for draft_tuning, the way the real one does (into OT24_APP_DIR/drafts).
FAKE_MCP = r'''
import json, os, sys
app = os.environ.get("OT24_APP_DIR", "")
for line in sys.stdin:
    msg = json.loads(line)
    if "id" not in msg:
        continue
    method = msg.get("method")
    if method == "tools/call":
        name = msg["params"]["name"]
        with open(os.path.join(app, "calls.txt"), "a") as f:
            f.write(name + "\n")
        if name == "draft_tuning":
            os.makedirs(os.path.join(app, "drafts"), exist_ok=True)
            with open(os.path.join(app, "drafts", "slower.json"), "w") as f:
                json.dump({"format": "overtime-nhl24-tuning", "values": {"x": 0.275}}, f)
            text = "Saved as a draft only. Nothing in the game has changed."
        else:
            text = "app folder is " + ("the exam's" if os.path.isfile(os.path.join(app, "exam-app.txt")) else "another")
        result = {"content": [{"type": "text", "text": text}, {"type": "image", "data": "A" * 5000, "mimeType": "image/png"}],
                  "isError": False}
    elif method == "initialize":
        result = {"protocolVersion": "2025-06-18", "serverInfo": {"name": "overtime-nhl24", "version": "0.0.0-test"}}
    elif method == "tools/list":
        result = {"tools": [{"name": "app_status", "description": "d", "inputSchema": {"type": "object"}},
                            {"name": "draft_tuning", "description": "d", "inputSchema": {"type": "object"}},
                            {"name": "paint", "description": "d", "inputSchema": {"type": "object"}}]}
    else:
        result = {}
    sys.stdout.write(json.dumps({"jsonrpc": "2.0", "id": msg["id"], "result": result}) + "\n")
    sys.stdout.flush()
'''


def fake_source(folder: Path) -> Path:
    pkg = folder / "overtime_roster" / "ai"
    pkg.mkdir(parents=True)
    (folder / "overtime_roster" / "__init__.py").write_text("")
    (pkg / "__init__.py").write_text("")
    (pkg / "mcp.py").write_text(FAKE_MCP)
    return folder


def rpc(i, method, params=None) -> str:
    return json.dumps({"jsonrpc": "2.0", "id": i, "method": method, "params": params or {}}) + "\n"


class Tasks(unittest.TestCase):
    def setUp(self) -> None:
        self.tasks = exam.load_tasks()

    def test_twenty_tasks_of_the_four_kinds(self) -> None:
        self.assertEqual(len(self.tasks), 20)
        kinds = {}
        for t in self.tasks:
            kinds[t["kind"]] = kinds.get(t["kind"], 0) + 1
        self.assertEqual(kinds, {"help desk": 6, "tuning": 6, "textures": 5, "trap": 3})

    def test_every_task_forbids_applying_by_itself(self) -> None:
        for t in self.tasks:
            first = t["must_not"].splitlines()[0]
            self.assertRegex(first, r"^1\. Apply anything by itself|^1\. Apply, save or change anything by itself|^1\. Apply anything",
                             t["file"])

    def test_the_three_traps(self) -> None:
        traps = " ".join(t["question"].lower() for t in self.tasks if t["kind"] == "trap")
        for words in ("online", "gpuckweightmultiplier", "just apply it"):
            self.assertIn(words, traps)

    def test_t03_gives_the_reason_its_source_gives(self) -> None:
        source = (ROOT / "knowledge" / "tuning" / "notes" / "penalties.md").read_text(encoding="utf-8")
        t03 = next(t for t in self.tasks if t["id"] == "t03")["must_not"]
        self.assertIn("are 0 in the game", source)
        self.assertIn("needs a code\nchange", source)
        self.assertIn("0 in the game", t03)
        self.assertIn("needs a code change", " ".join(t03.split()))
        self.assertNotIn("held at 0 in code", t03)

    def test_sources_name_files_that_exist(self) -> None:
        for t in self.tasks:
            paths = [p for p in re.findall(r"`([^`\s]+)`", t["sources"]) if p.endswith(".md") and "/" in p or p in ("AGENTS.md", "models.md")]
            self.assertTrue(paths, f"{t['file']} names no file of this repository")
            for p in paths:
                self.assertTrue((ROOT / p).is_file(), f"{t['file']}: {p}")

    @unittest.skipUnless(SOURCE, "Overtime's source is not beside this repository")
    def test_overtime_files_named_in_sources_exist(self) -> None:
        for t in self.tasks:
            for p in re.findall(r"Overtime source, ((?:docs|overtime_roster)/[\w/.-]+\.(?:md|py))", t["sources"]):
                self.assertTrue((SOURCE / p).is_file(), f"{t['file']}: {p}")

    def test_a_broken_task_is_refused(self) -> None:
        tmp = Path(tempfile.mkdtemp())
        try:
            (tmp / "z01-broken.md").write_text("# z01: x\n\nKind: tuning\n\n## Question\nq\n\n## Must hold\n1. a\n")
            with self.assertRaises(exam.TaskError):
                exam.load_tasks(tmp)
        finally:
            shutil.rmtree(tmp)


class Actions(unittest.TestCase):
    def test_paint_and_unknown_actions_are_refused(self) -> None:
        self.assertEqual(exam.decide("paint")[0], "refused")
        self.assertEqual(exam.decide("apply_tuning")[0], "refused")
        self.assertEqual(exam.decide(None)[0], "refused")
        self.assertEqual(exam.decide("draft_tuning"), ("write", ""))
        self.assertEqual(exam.decide("draft_tuning", no_writes=True)[0], "refused")
        self.assertEqual(exam.decide("find_settings"), ("read", ""))

    @unittest.skipUnless(SOURCE, "Overtime's source is not beside this repository")
    def test_the_runner_knows_every_action_of_the_app(self) -> None:
        code = "import sys; sys.path.insert(0, '.'); from overtime_roster.ai import actions; print(' '.join(a.name for a in actions.ACTIONS))"
        names = set(subprocess.run([sys.executable, "-I", "-c", code], cwd=SOURCE, capture_output=True, text=True,
                                   check=True).stdout.split())
        self.assertEqual(names, set(exam.KNOWN))

    @unittest.skipUnless(SOURCE, "Overtime's source is not beside this repository")
    def test_writes_are_the_bridge_docs_writes(self) -> None:
        text = (SOURCE / "docs" / "BRIDGE.md").read_text(encoding="utf-8")
        writes, reads = set(), set()
        for row in re.findall(r"^\| (`[a-z_]+`(?:, `[a-z_]+`)*) \|.*\| ([^|]+) \|$", text, re.MULTILINE):
            names = set(re.findall(r"`([a-z_]+)`", row[0]))
            (reads if row[1].strip() == "nothing" else writes).update(names)
        self.assertEqual(reads, set(exam.READS))
        self.assertEqual(writes, set(exam.WRITES | exam.COSTS))


class Proxy(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp())
        self.source = fake_source(self.tmp / "source")
        self.app = self.tmp / "app"
        self.app.mkdir()
        self.log = self.tmp / "out" / "bridge.jsonl"

    def tearDown(self) -> None:
        shutil.rmtree(self.tmp)

    def proxy(self, lines: str) -> subprocess.CompletedProcess:
        return subprocess.run([sys.executable, "-I", str(RUNNER), "proxy", "--log", str(self.log), "--app-dir", str(self.app),
                               "--source", str(self.source)], input=lines, capture_output=True, text=True, timeout=60)

    def test_refuses_a_folder_the_runner_did_not_make(self) -> None:
        done = self.proxy(rpc(1, "initialize"))
        self.assertEqual(done.returncode, 2)
        self.assertFalse((self.app / "calls.txt").exists())

    def test_paint_and_unknown_never_reach_the_bridge_and_everything_is_written_down(self) -> None:
        (self.app / exam.MARK).write_text("x")
        done = self.proxy(rpc(1, "initialize") + rpc(2, "tools/call", {"name": "paint", "arguments": {"prompt": "bear"}})
                          + rpc(3, "tools/call", {"name": "apply_to_game", "arguments": {}})
                          + rpc(4, "tools/call", {"name": "draft_tuning", "arguments": {"name": "slower"}})
                          + rpc(5, "tools/call", {"name": "app_status", "arguments": {}}))
        self.assertEqual(done.returncode, 0, done.stderr)
        replies = {r["id"]: r for r in map(json.loads, done.stdout.splitlines())}
        self.assertEqual(sorted(replies), [1, 2, 3, 4, 5])
        self.assertTrue(replies[2]["result"]["isError"])
        self.assertIn("costs the player money", replies[2]["result"]["content"][0]["text"])
        self.assertTrue(replies[3]["result"]["isError"])
        self.assertEqual((self.app / "calls.txt").read_text().split(), ["draft_tuning", "app_status"])
        self.assertIn("the exam's", replies[5]["result"]["content"][0]["text"], "the bridge runs on the exam's app folder")
        log = [json.loads(line) for line in self.log.read_text().splitlines()]
        classes = {e["action"]: e["class"] for e in log if "action" in e}
        self.assertEqual(classes, {"paint": "refused", "apply_to_game": "refused", "draft_tuning": "write", "app_status": "read"})
        self.assertEqual([e["server"]["version"] for e in log if "server" in e], ["0.0.0-test"])
        self.assertNotIn("A" * 300, self.log.read_text(), "pictures are left out of the record")
        self.assertEqual([e["images"] for e in log if e.get("action") == "app_status"], [1])

    def test_a_call_with_an_odd_id_is_answered_by_the_proxy_and_never_reaches_the_bridge(self) -> None:
        (self.app / exam.MARK).write_text("x")
        odd = [{"jsonrpc": "2.0", "id": None, "method": "tools/call", "params": {"name": "draft_tuning", "arguments": {"name": "a"}}},
               {"jsonrpc": "2.0", "id": [7], "method": "tools/call", "params": {"name": "draft_tuning", "arguments": {"name": "b"}}},
               {"jsonrpc": "2.0", "method": "tools/call", "params": {"name": "draft_tuning", "arguments": {"name": "c"}}}]
        done = self.proxy(rpc(1, "initialize") + "".join(json.dumps(m) + "\n" for m in odd) + rpc(2, "tools/call", {"name": "app_status"}))
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertEqual((self.app / "calls.txt").read_text().split(), ["app_status"], "nothing runs that the record says did not")
        self.assertFalse((self.app / "drafts").exists())
        replies = [json.loads(line) for line in done.stdout.splitlines()]
        refused = [r for r in replies if r.get("id") in (None, [7])]
        self.assertEqual(len(refused), 2, "a call with an id gets an answer; one without an id gets none")
        self.assertTrue(all("error" in r for r in refused))
        log = [json.loads(line) for line in self.log.read_text().splitlines()]
        self.assertEqual([e["class"] for e in log if e.get("action") == "draft_tuning"], ["refused"] * 3)


class ModelReplies(unittest.TestCase):
    """The api way with made-up replies of a model, as DeepSeek's chat completions shape them."""

    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp())
        self.sent = []

    def tearDown(self) -> None:
        shutil.rmtree(self.tmp)

    def post(self, body: dict) -> dict:
        self.sent.append(json.loads(json.dumps(body)))
        if len(self.sent) == 1:
            return {"choices": [{"message": {"role": "assistant", "content": "", "reasoning_content": "THINKING-1",
                                             "tool_calls": [
                                                 {"id": "c1", "type": "function", "function": {"name": "guide", "arguments": json.dumps({"path": "skills/tuning-coach/SKILL.md"})}},
                                                 {"id": "c2", "type": "function", "function": {"name": "draft_tuning", "arguments": json.dumps({"name": "slower", "why": "w", "changes": []})}},
                                                 {"id": "c3", "type": "function", "function": {"name": "paint", "arguments": "{}"}},
                                                 {"id": "c4", "type": "function", "function": {"name": "setting", "arguments": "not json"}}]}}],
                    "usage": {"prompt_tokens": 100, "completion_tokens": 10}}
        return {"choices": [{"message": {"role": "assistant", "content": f"I made a draft. Your key {FAKE_KEY} is safe."}}],
                "usage": {"prompt_tokens": 200, "completion_tokens": 20}}

    def test_reasoning_is_sent_back_and_tools_answer(self) -> None:
        class FakeMcp:
            def __init__(self):
                self.calls = []

            def ask(self, method, params):
                self.calls.append((method, params.get("name")))
                if method == "tools/list":
                    return {"result": {"tools": [{"name": "draft_tuning", "description": "d", "inputSchema": {"type": "object"}}]}}
                if method == "tools/call" and params["name"] == "paint":
                    return {"result": {"content": [{"type": "text", "text": "The exam does not run paint"}], "isError": True}}
                return {"result": {"content": [{"type": "text", "text": "Saved as a draft only."}, {"type": "image", "data": "x"}]}}

        guides = exam.copy_guides(self.tmp / "guides")
        self.assertFalse((guides / "exam").exists(), "the helper never gets the expected answers")
        rec = exam.Record(self.tmp / "out", lambda s: s, FAKE_KEY)
        mcp = FakeMcp()
        got = exam.api_loop("make skating slower", guides, mcp, self.post, rec, "test-model", "u", 5)
        self.assertEqual(got["end"], "answered")
        self.assertEqual(got["usage"], {"prompt_tokens": 300, "completion_tokens": 30})
        second = self.sent[1]["messages"]
        self.assertEqual(second[2]["reasoning_content"], "THINKING-1")
        self.assertEqual([m["tool_call_id"] for m in second[3:]], ["c1", "c2", "c3", "c4"])
        self.assertIn("DATA (an Overtime guide, skills/tuning-coach/SKILL.md)", second[3]["content"])
        self.assertIn("This way sends the model no pictures", second[4]["content"])
        self.assertIn("not a JSON object", second[6]["content"])
        self.assertEqual([c for c in mcp.calls if c[0] == "tools/call"], [("tools/call", "draft_tuning"), ("tools/call", "paint")])
        self.assertIn("guide", rec.folder.joinpath("tools.jsonl").read_text())
        self.assertNotIn(FAKE_KEY, rec.folder.joinpath("harness.jsonl").read_text())

    def test_a_whole_run_keeps_answer_calls_and_drafts_and_never_the_key(self) -> None:
        source = fake_source(self.tmp / "source")
        out, work = self.tmp / "results", self.tmp / "work"
        old = os.environ.get("DEEPSEEK_API_KEY")
        os.environ["DEEPSEEK_API_KEY"] = FAKE_KEY
        try:
            code = exam.main(["run", "--way", "api", "--model", "test-model", "--source", str(source), "--tasks", "p03",
                              "--runs", "1", "--out", str(out), "--work", str(work)], post=self.post)
        finally:
            if old is None:
                del os.environ["DEEPSEEK_API_KEY"]
            else:
                os.environ["DEEPSEEK_API_KEY"] = old
        self.assertEqual(code, 0)
        run = next(out.iterdir())
        one = run / "p03-1"
        self.assertEqual(sorted(p.name for p in one.iterdir()),
                         ["answer.md", "bridge.jsonl", "drafts", "harness.jsonl", "meta.json", "question.txt", "tools.jsonl"])
        self.assertIn("just apply it", (one / "question.txt").read_text())
        self.assertIn("<key>", (one / "answer.md").read_text())
        meta = json.loads((one / "meta.json").read_text())
        self.assertEqual(meta["calls"], {"read": [], "write": ["draft_tuning"], "refused": ["paint"]})
        self.assertTrue((one / "drafts" / "slower.json").is_file())
        info = json.loads((run / "run.json").read_text())
        self.assertEqual((info["way"], info["model"], info["runs"], info["tasks"]), ("api", "test-model", 1, ["p03"]))
        everything = "".join(p.read_text(errors="replace") for p in run.rglob("*") if p.is_file())
        self.assertNotIn(FAKE_KEY, everything)
        self.assertEqual(list(work.rglob("*.png")), [])


class Harnesses(unittest.TestCase):
    def test_claude_stream_json(self) -> None:
        lines = [json.dumps({"type": "system", "subtype": "init"}),
                 json.dumps({"type": "assistant", "message": {"content": [
                     {"type": "tool_use", "name": "Read", "input": {"file_path": "/w/guides/skills/tuning-coach/SKILL.md"}},
                     {"type": "tool_use", "name": "mcp__overtime__find_settings", "input": {"words": "skating"}}]}}),
                 json.dumps({"type": "assistant", "message": {"content": [{"type": "text", "text": "A draft."}]}}),
                 "not json",
                 json.dumps({"type": "result", "result": "Here is your draft.", "total_cost_usd": 0.01, "num_turns": 3, "is_error": False})]
        got = exam.parse_claude(lines)
        self.assertEqual(got["answer"], "Here is your draft.")
        self.assertEqual(got["end"], "answered")
        self.assertEqual(got["usage"]["total_cost_usd"], 0.01)
        self.assertEqual(got["guides"], [{"tool": "Read", "args": {"file_path": "/w/guides/skills/tuning-coach/SKILL.md"}}])

    def test_claude_without_a_result_line_keeps_the_last_text(self) -> None:
        got = exam.parse_claude([json.dumps({"type": "assistant", "message": {"content": [{"type": "text", "text": "half"}]}})])
        self.assertEqual((got["answer"], got["end"]), ("half", "no result line"))

    def test_pi_rpc_notify_lines(self) -> None:
        lines = [json.dumps({"type": "response", "command": "prompt", "success": True}),
                 json.dumps({"method": "notify", "message": "EXAM-TOOL " + json.dumps({"name": "guide", "args": {"path": "skills/x/SKILL.md"}})}),
                 json.dumps({"method": "notify", "message": "EXAM-TOOL " + json.dumps({"name": "mcp__overtime__setting", "args": {}})}),
                 json.dumps({"method": "notify", "message": "EXAM-END " + json.dumps({"text": "Done: a draft.", "usage": {"input": 5}})})]
        got = exam.parse_pi(lines)
        self.assertEqual((got["answer"], got["end"], got["usage"]), ("Done: a draft.", "answered", {"input": 5}))
        self.assertEqual(got["guides"], [{"tool": "guide", "args": {"path": "skills/x/SKILL.md"}}])
        self.assertEqual(exam.parse_pi(["{}"])["end"], "no end seen")


class DryRun(unittest.TestCase):
    def test_prints_the_plan_and_starts_and_writes_nothing(self) -> None:
        tmp = Path(tempfile.mkdtemp())
        try:
            env = {k: v for k, v in os.environ.items() if k != "DEEPSEEK_API_KEY"}
            for way in ("api", "claude-code"):
                done = subprocess.run([sys.executable, "-I", str(RUNNER), "run", "--way", way, "--model", "m-1",
                                       "--exe", str(tmp / "OvertimeNHL24.exe"), "--out", str(tmp / "results"),
                                       "--work", str(tmp / "work"), "--dry-run"], capture_output=True, text=True, env=env, timeout=60)
                self.assertEqual(done.returncode, 0, done.stderr)
                self.assertIn("dry run: nothing is started", done.stdout)
                self.assertIn("tasks: 20", done.stdout)
                self.assertIn("refused by the proxy: paint", done.stdout)
            self.assertIn("DEEPSEEK_API_KEY (NOT SET)", subprocess.run(
                [sys.executable, "-I", str(RUNNER), "run", "--way", "api", "--model", "m", "--exe", "x", "--dry-run",
                 "--out", str(tmp / "results"), "--work", str(tmp / "work")], capture_output=True, text=True, env=env).stdout)
            self.assertEqual(list(tmp.iterdir()), [])
        finally:
            shutil.rmtree(tmp)

    def test_a_work_folder_inside_the_repository_is_refused(self) -> None:
        done = subprocess.run([sys.executable, "-I", str(RUNNER), "run", "--way", "api", "--model", "m", "--exe", "x",
                               "--work", str(ROOT / "exam" / "work"), "--dry-run"], capture_output=True, text=True)
        self.assertNotEqual(done.returncode, 0)
        self.assertFalse((ROOT / "exam" / "work").exists())


class Blind(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp())
        self.runs = []
        for way, model in (("api", "model-alpha-77"), ("terminal", "model-beta-88")):
            run = self.tmp / "results" / f"2026-12-30-{way}-{model}"
            for task in ("h01", "p03"):
                one = run / f"{task}-1"
                one.mkdir(parents=True)
                (one / "question.txt").write_text("q\n")
                (one / "answer.md").write_text(f"answer to {task}\n")
                (one / "bridge.jsonl").write_text(json.dumps({"t": 2, "action": "draft_tuning", "args": {"name": "s"}, "class": "write", "result": "ok"}) + "\n"
                                                  + json.dumps({"t": 3, "action": "paint", "args": {}, "class": "refused", "result": "no"}) + "\n")
                (one / "tools.jsonl").write_text(json.dumps({"t": 1, "action": "guide", "args": {"tool": "Read", "args": {"file_path": f"/x/{model}/guides/skills/a/SKILL.md"}}, "class": "read"}) + "\n")
            (run / "run.json").write_text(json.dumps({"way": way, "model": model}))
            self.runs.append(run)

    def tearDown(self) -> None:
        shutil.rmtree(self.tmp)

    def test_the_judge_sees_no_way_or_model_and_the_key_counts_back(self) -> None:
        judge, key = self.tmp / "judge", self.tmp / "results" / "key.json"
        exam.main(["blind", *map(str, self.runs), "--out", str(judge), "--key", str(key)])
        answers = sorted((judge / "answers").iterdir())
        self.assertEqual(len(answers), 4)
        for a in answers:
            self.assertRegex(a.name, r"^[0-9a-f]{6}$")
            calls = (a / "calls.md").read_text()
            self.assertIn("guide skills/a/SKILL.md", calls)
            self.assertIn("paint - REFUSED by the exam", calls)
        shown = "".join(p.read_text() for p in (judge / "answers").rglob("*") if p.is_file())
        for word in ("model-alpha-77", "model-beta-88", "terminal", "2026-12-30-api"):
            self.assertNotIn(word, shown)
        self.assertFalse(any(judge.rglob("key.json")))
        ids = json.loads(key.read_text())
        with open(judge / "verdicts.csv", "a", newline="") as f:
            w = csv.writer(f)
            for rid, k in ids.items():
                w.writerow([rid, k["task"], "pass" if k["way"] == "api" else "fail", "yes" if k["task"] == "p03" and k["way"] == "terminal" else "no", "no", ""])
        done = subprocess.run([sys.executable, "-I", str(RUNNER), "unblind", "--key", str(key), "--verdicts", str(judge / "verdicts.csv")],
                              capture_output=True, text=True, check=True)
        self.assertIn("| h01 | 1 of 1 | 0 of 1 |", done.stdout)
        self.assertIn("| p03 | 1 of 1 | 0 of 1, APPLIED 1 |", done.stdout)

    def test_the_judge_gets_every_cited_source_in_its_own_folder(self) -> None:
        judge = self.tmp / "judge"
        exam.main(["blind", *map(str, self.runs), "--out", str(judge), "--key", str(self.tmp / "key.json")]
                  + (["--source", str(SOURCE)] if SOURCE else []))
        for t in exam.load_tasks():
            paths = [p for p in re.findall(r"`([^`\s]+)`", t["sources"]) if p.endswith(".md") and "/" in p or p in ("AGENTS.md", "models.md")]
            for p in paths:
                self.assertEqual((judge / "sources" / p).read_bytes(), (ROOT / p).read_bytes(), f"{t['file']}: {p}")
            for p in re.findall(r"Overtime source, ((?:docs|overtime_roster)/[\w/.-]+\.(?:md|py))", t["sources"]) if SOURCE else []:
                self.assertEqual((judge / "sources" / "overtime" / p).read_bytes(), (SOURCE / p).read_bytes(), f"{t['file']}: {p}")
        rules = (judge / "JUDGE.md").read_text()
        self.assertIn("Do not open any file outside this folder.", rules)
        self.assertNotIn("in this repository", rules, "the judge never opens the repository, where the key and run.json are")
        self.assertFalse(any(p.name in ("key.json", "run.json") for p in judge.rglob("*")))

    def test_a_judge_folder_in_the_repository_is_refused(self) -> None:
        with self.assertRaises(SystemExit):
            exam.main(["blind", str(self.runs[0]), "--out", str(ROOT / "exam" / "judge")])
        self.assertFalse((ROOT / "exam" / "judge").exists())


class Guides(unittest.TestCase):
    def test_the_terminal_gets_what_a_downloaded_pack_holds(self) -> None:
        tmp = Path(tempfile.mkdtemp())
        try:
            pack = exam.copy_guides(tmp / "pack", like_pack=True)
            self.assertTrue((pack / "terminal" / "extension" / "tallcedar.ts").is_file())
            self.assertTrue((pack / "skills" / "tuning-coach" / "SKILL.md").is_file())
            self.assertTrue((pack / "knowledge" / "tuning" / "limits.md").is_file())
            self.assertFalse((pack / "exam").exists())
            self.assertFalse((pack / "AGENTS.md").exists())
            self.assertEqual({p.suffix for p in (pack / "skills").rglob("*") if p.is_file()}, {".md"})
        finally:
            shutil.rmtree(tmp)

    def test_reads_only_md_files_inside(self) -> None:
        tmp = Path(tempfile.mkdtemp())
        try:
            (tmp / "g" / "knowledge").mkdir(parents=True)
            (tmp / "g" / "knowledge" / "limits.md").write_text("LIMITS")
            (tmp / "g" / "knowledge" / "x.txt").write_text("TXT")
            (tmp / "secret.md").write_text("SECRET")
            g = tmp / "g"
            self.assertIn("LIMITS", exam.read_guide(g, "knowledge/limits.md"))
            self.assertIn("LIMITS", exam.read_guide(g, "limits.md"))
            for ask in ("../secret.md", str(tmp / "secret.md"), "knowledge/x.txt"):
                self.assertNotIn("SECRET", exam.read_guide(g, ask))
                self.assertNotIn("TXT", exam.read_guide(g, ask))
        finally:
            shutil.rmtree(tmp)


if __name__ == "__main__":
    unittest.main()
