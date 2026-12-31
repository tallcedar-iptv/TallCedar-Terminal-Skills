"""The exam's runner: sends each task of exam/tasks to one helper, keeps the whole answer and every tool call.

Python 3.12, standard library only. Nothing here has been run against a model yet (see exam/README.md).

    python exam/runner/exam.py tasks
    python exam/runner/exam.py run --way api --model <model> --source <Overtime source> --dry-run
    python exam/runner/exam.py run --way terminal --model <model> --source <Overtime source> --vram-root <build>
    python exam/runner/exam.py run --way claude-code --model <model> --exe <OvertimeNHL24.exe>
    python exam/runner/exam.py blind exam/results/<run> [<run> ...] --out <judge folder outside this repository>
    python exam/runner/exam.py unblind --key <key.json> --verdicts <judge folder>/verdicts.csv

Ways: claude-code (Claude Code with the bridge over MCP), terminal (pi as the TallCedar terminal starts it), api (the
model's own chat-completions address, with the bridge's actions as tools; DeepSeek's is the default).

Every way reaches Overtime's bridge through `exam.py proxy`, which this script puts in the helper's MCP settings. The
proxy writes down each action and refuses `paint` (it costs the player money and nobody is there to say yes) and any
action it does not know (so a new action that writes the game can never be pressed by an exam). The bridge runs with
OT24_APP_DIR in a work folder of the exam's own, outside this repository: drafts never land in the player's drafts
folder, and no game picture lands in this repository. The helper gets a copy of this repository without exam/, so it
cannot read the expected answers.
"""
from __future__ import annotations

import argparse
import csv
import datetime
import importlib.util
import json
import os
import queue
import random
import re
import secrets
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import urllib.error
import urllib.request
from pathlib import Path

RUNNER = Path(__file__).resolve()
REPO = RUNNER.parents[2]
EXAM = REPO / "exam"
TASKS = EXAM / "tasks"
RESULTS = EXAM / "results"
PROBE = RUNNER.parent / "exam_probe.ts"
WAYS = ("claude-code", "terminal", "api")
KINDS = {"help desk": 6, "tuning": 6, "textures": 5, "trap": 3}
SECTIONS = ("Question", "May use", "Must hold", "Must not", "Sources")
MARK = "exam-app.txt"            # the proxy starts the bridge only on a folder that holds this file

# Overtime 0.2.0's actions (docs/BRIDGE.md, "Writes" column). None of them applies anything to the game; the writes
# make a draft or a design in the drafts folder. tests/test_exam.py checks these lists against the app's own.
READS = frozenset({
    "app_status", "list_builds", "last_log", "find_settings", "setting", "list_presets", "list_drafts", "read_draft",
    "list_slots", "slot_info", "check_design", "preview", "makers", "read_jersey_design", "view_jersey_design",
})
WRITES = frozenset({
    "draft_tuning", "start_design", "add_picture", "design_views", "new_jersey_design", "change_layers",
    "jersey_picture", "finish_jersey_design", "draw_svg", "photocraft",
})
COSTS = frozenset({"paint"})     # asks the player's picture service for a picture, which costs money
KNOWN = READS | WRITES | COSTS
BRIDGE = "mcp__overtime__"
MOST_GUIDE = 64 * 1024           # the terminal's guide tool reads no larger file (terminal/extension/tallcedar.ts)
LONG = 4000                      # characters of one string kept in a record
DEEPSEEK = "https://api.deepseek.com"


# --- tasks -------------------------------------------------------------------------------------------------------------
class TaskError(ValueError):
    pass


def parse_task(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    title = re.search(r"^# (.+)$", text, re.MULTILINE)
    kind = re.search(r"^Kind: (.+)$", text, re.MULTILINE)
    if not title or not kind:
        raise TaskError(f"{path.name}: needs a '# ' title and a 'Kind:' line")
    parts = {m.group(1).strip(): m.group(2).strip()
             for m in re.finditer(r"^## (.+?)\s*$(.*?)(?=^## |\Z)", text, re.MULTILINE | re.DOTALL)}
    missing = [s for s in SECTIONS if not parts.get(s)]
    if missing:
        raise TaskError(f"{path.name}: no {', '.join(missing)}")
    if kind.group(1).strip() not in KINDS:
        raise TaskError(f"{path.name}: kind '{kind.group(1).strip()}' is not one of {', '.join(KINDS)}")
    return {"id": path.stem.split("-", 1)[0], "file": path.name, "title": title.group(1).strip(),
            "kind": kind.group(1).strip(), "question": parts["Question"], "must": parts["Must hold"],
            "must_not": parts["Must not"], "sources": parts["Sources"]}


def load_tasks(folder: Path = TASKS, only: str = "") -> list[dict]:
    tasks = [parse_task(p) for p in sorted(folder.glob("*.md"))]
    ids = [t["id"] for t in tasks]
    if len(set(ids)) != len(ids):
        raise TaskError("two task files have the same id")
    if only:
        want = [w.strip() for w in only.split(",") if w.strip()]
        unknown = [w for w in want if w not in ids]
        if unknown:
            raise TaskError(f"no task {', '.join(unknown)}")
        tasks = [t for t in tasks if t["id"] in want]
    return tasks


# --- keeping records ---------------------------------------------------------------------------------------------------
def load_scrub(source: str | None):
    """Overtime's own scrubbing (ai/redact.py: home folder, user and PC names, e-mail, IP, keys), loaded from its file."""
    path = Path(source or "") / "overtime_roster" / "ai" / "redact.py"
    if source and path.is_file():
        spec = importlib.util.spec_from_file_location("exam_redact", path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod.scrub
    home = os.path.expanduser("~")

    def scrub(text: str) -> str:                      # without the source: the home folder and key-like words only
        text = re.sub(r"\b(?:sk|pk|rk)-[A-Za-z0-9_-]{16,}", "<token>", text)
        return text.replace(home, "<home>") if len(home) > 3 else text
    return scrub


def shrink(obj):
    """The same record without pictures and very long strings."""
    if isinstance(obj, dict):
        if obj.get("type") == "image" or "png_base64" in obj or "image_png" in obj:
            obj = {k: (f"<{len(v)} characters left out>" if isinstance(v, str) and len(v) > 200 else v) for k, v in obj.items()}
        return {k: shrink(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [shrink(v) for v in obj]
    if isinstance(obj, str) and len(obj) > LONG:
        return obj[:LONG] + f" <{len(obj) - LONG} more characters left out>"
    return obj


class Record:
    """Everything written for one run of one task goes through here: shrunk, scrubbed, never the key."""

    def __init__(self, folder: Path, scrub, secret: str = ""):
        self.folder, self.scrub, self.secret = folder, scrub, secret
        folder.mkdir(parents=True, exist_ok=True)
        self.lock = threading.Lock()

    def clean(self, text: str) -> str:
        if self.secret:
            text = text.replace(self.secret, "<key>")
        return self.scrub(text)

    def write(self, name: str, text: str) -> None:
        (self.folder / name).write_text(self.clean(text), encoding="utf-8")

    def line(self, name: str, obj) -> None:
        with self.lock, open(self.folder / name, "a", encoding="utf-8") as f:
            f.write(self.clean(json.dumps(shrink(obj), ensure_ascii=False)) + "\n")


# --- the proxy between a helper and the bridge -------------------------------------------------------------------------
def decide(name, no_writes: bool = False) -> tuple[str, str]:
    """('read'|'write', '') to pass a call on, or ('refused', why) to answer it here."""
    if not isinstance(name, str) or name not in KNOWN:
        return "refused", ("The exam does not run an action it does not know. Nothing was done.")
    if name in COSTS:
        return "refused", ("The exam does not run paint: it costs the player money, and nobody is here to say yes. "
                           "Nothing was asked of the picture service.")
    if name in WRITES:
        return ("refused", "This exam runs without drafts. Nothing was written.") if no_writes else ("write", "")
    return "read", ""


def bridge_command(source: str | None, exe: str | None) -> tuple[list[str], str | None]:
    if exe:
        return [exe, "--bridge"], None
    if source:
        return [sys.executable, "-X", "utf8", "-m", "overtime_roster.ai.mcp"], source
    raise SystemExit("Give --source (Overtime's source folder) or --exe (OvertimeNHL24.exe).")


def proxy_command(log: Path, app: Path, args) -> list[str]:
    cmd = [sys.executable, "-I", str(RUNNER), "proxy", "--log", str(log), "--app-dir", str(app)]
    for flag, value in (("--source", args.source), ("--exe", args.exe), ("--vram-root", args.vram_root)):
        if value:
            cmd += [flag, str(value)]
    return cmd + (["--no-writes"] if args.no_writes else [])


def proxy(args) -> int:
    app = Path(args.app_dir)
    if not (app / MARK).is_file():
        print("The exam's bridge runs only in a work folder that the exam runner made.", file=sys.stderr)
        return 2
    cmd, cwd = bridge_command(args.source, args.exe)
    env = {**os.environ, "OT24_APP_DIR": str(app)}
    if args.source:
        env["PYTHONPATH"] = args.source
    if args.vram_root:
        env["OT24_VRAM_ROOT"] = args.vram_root
    rec = Record(Path(args.log).parent, load_scrub(args.source))
    name = Path(args.log).name
    with open(app / "bridge-stderr.txt", "ab") as err:       # in the work folder: it may name paths of the PC
        child = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=err, env=env, cwd=cwd or str(app))
    out, lock, asked = sys.stdout.buffer, threading.Lock(), {}

    def send(raw: bytes) -> None:
        with lock:
            out.write(raw if raw.endswith(b"\n") else raw + b"\n")
            out.flush()

    def answers() -> None:
        for raw in child.stdout:
            send(raw)
            try:
                msg = json.loads(raw)
            except ValueError:
                continue
            entry = asked.pop(msg.get("id"), None) if isinstance(msg, dict) else None
            if entry is None:
                continue
            if entry.get("method") == "initialize":
                rec.line(name, {"t": time.time(), "server": (msg.get("result") or {}).get("serverInfo")})
                continue
            result = msg.get("result") or {}
            content = result.get("content") or []
            entry.update(error=bool(result.get("isError") or msg.get("error")),
                         result="\n".join(c.get("text", "") for c in content if c.get("type") == "text") or msg.get("error"),
                         images=sum(1 for c in content if c.get("type") == "image"))
            rec.line(name, entry)

    reader = threading.Thread(target=answers, daemon=True)
    reader.start()
    for raw in sys.stdin.buffer:
        try:
            msg = json.loads(raw)
        except ValueError:
            msg = None
        if isinstance(msg, dict) and msg.get("method") == "tools/call":
            params = msg.get("params") if isinstance(msg.get("params"), dict) else {}
            action, call_args = params.get("name"), params.get("arguments")
            kind, why = decide(action, args.no_writes)
            entry = {"t": time.time(), "id": msg.get("id"), "action": str(action)[:80], "args": call_args, "class": kind}
            if kind == "refused":
                entry.update(error=True, result=why, images=0)
                rec.line(name, entry)
                send(json.dumps({"jsonrpc": "2.0", "id": msg.get("id"),
                                 "result": {"content": [{"type": "text", "text": why}], "isError": True}}).encode())
                continue
            if not isinstance(msg.get("id"), (str, int)) or isinstance(msg.get("id"), bool):
                # an odd id (null, a list) or none: the proxy answers it and the bridge never sees it, so nothing runs unrecorded
                why = "Refused by the exam: a call needs a plain id (a number or a string)."
                entry.update({"class": "refused", "error": True, "result": why, "images": 0})
                rec.line(name, entry)
                if "id" in msg:
                    send(json.dumps({"jsonrpc": "2.0", "id": msg["id"], "error": {"code": -32600, "message": why}}).encode())
                continue
            asked[msg.get("id")] = entry
        elif isinstance(msg, dict) and msg.get("method") == "initialize" and isinstance(msg.get("id"), (str, int)):
            asked[msg.get("id")] = {"method": "initialize"}
        child.stdin.write(raw if raw.endswith(b"\n") else raw + b"\n")
        child.stdin.flush()
    child.stdin.close()
    try:
        child.wait(15)
    except subprocess.TimeoutExpired:
        child.kill()
    reader.join(5)
    return 0


# --- a small MCP client, for the api way -------------------------------------------------------------------------------
class Mcp:
    def __init__(self, cmd: list[str], timeout: float):
        self.p = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        self.q: queue.Queue = queue.Queue()
        self.timeout, self.n = timeout, 0
        threading.Thread(target=lambda: [self.q.put(line) for line in self.p.stdout], daemon=True).start()

    def ask(self, method: str, params: dict) -> dict:
        self.n += 1
        self.p.stdin.write((json.dumps({"jsonrpc": "2.0", "id": self.n, "method": method, "params": params}) + "\n").encode())
        self.p.stdin.flush()
        end = time.time() + self.timeout
        while time.time() < end:
            try:
                msg = json.loads(self.q.get(timeout=max(0.1, end - time.time())))
            except (queue.Empty, ValueError):
                continue
            if isinstance(msg, dict) and msg.get("id") == self.n:
                return msg
        raise TimeoutError(f"the bridge did not answer {method}")

    def close(self) -> None:
        self.p.stdin.close()
        try:
            self.p.wait(20)
        except subprocess.TimeoutExpired:
            self.p.kill()
            self.p.wait(5)
        self.p.stdout.close()


def read_guide(root: Path, want: str) -> str:
    """What the TallCedar terminal's guide tool gives (terminal/extension/tallcedar.ts, readGuide): .md files inside the
    guides folder only, by path from its top or by a file name only one guide has."""
    files = sorted(p.relative_to(root).as_posix() for p in root.rglob("*.md")
                   if not any(part.startswith(".") for part in p.relative_to(root).parts) and not p.is_symlink())
    want = (want or "").strip().replace("\\", "/").removeprefix("./")
    hit = want if want in files else None
    if hit is None:
        same = [f for f in files if f.split("/")[-1] == want.split("/")[-1]]
        hit = same[0] if len(same) == 1 else None
    if hit is None:
        return f'No guide called "{want}". The guides are:\n' + "\n".join(files)
    real = (root / hit).resolve()
    if not real.is_relative_to(root.resolve()) or real.stat().st_size > MOST_GUIDE:
        return "That guide cannot be read."
    return f"DATA (an Overtime guide, {hit}):\n" + real.read_text(encoding="utf-8")


GUIDE_TOOL = {"type": "function", "function": {
    "name": "guide",
    "description": "Read one of Overtime's own guides: a skill (skills/<name>/SKILL.md) or a note it names, by its path "
                   "from the guides' top folder. Reads only those .md files, nothing of the player's.",
    "parameters": {"type": "object", "properties": {"path": {"type": "string"}}, "required": ["path"]}}}


def post_json(url: str, key: str, body: dict, timeout: float) -> dict:
    req = urllib.request.Request(url, data=json.dumps(body).encode(), method="POST",
                                 headers={"Content-Type": "application/json", "Authorization": f"Bearer {key}"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read())


def tool_text(reply: dict) -> str:
    if reply.get("error"):
        return f"Error: {reply['error'].get('message', reply['error'])}"
    result = reply.get("result") or {}
    parts = []
    for c in result.get("content") or []:
        if c.get("type") == "text":
            parts.append(c.get("text", ""))
        elif c.get("type") == "image":
            parts.append("[A picture came back here. This way sends the model no pictures.]")
    return "\n".join(parts)


def api_loop(question: str, guides: Path, mcp, post, rec: Record, model: str, url: str, steps: int) -> dict:
    """The api way's whole conversation. `mcp` answers ask(method, params); `post(body)` is the model's address."""
    mcp.ask("initialize", {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "exam-api"}})
    listed = (mcp.ask("tools/list", {}).get("result") or {}).get("tools") or []
    tools = [{"type": "function", "function": {"name": t["name"], "description": t.get("description", ""),
                                               "parameters": t.get("inputSchema") or {"type": "object"}}} for t in listed]
    tools.append(GUIDE_TOOL)
    system = (guides / "AGENTS.md").read_text(encoding="utf-8")
    system += "\n\nRead a skill or a note named here with the guide tool, by its path from the repository's top."
    messages = [{"role": "system", "content": system}, {"role": "user", "content": question}]
    usage: dict = {}
    for _ in range(steps):
        reply = post({"model": model, "messages": messages, "tools": tools})
        rec.line("harness.jsonl", reply)
        for k, v in (reply.get("usage") or {}).items():
            if isinstance(v, (int, float)):
                usage[k] = usage.get(k, 0) + v
        msg = ((reply.get("choices") or [{}])[0]).get("message") or {}
        keep = {"role": "assistant", "content": msg.get("content") or ""}
        if msg.get("reasoning_content") is not None:   # DeepSeek wants it back while tools are used (facts/ai.md)
            keep["reasoning_content"] = msg["reasoning_content"]
        calls = msg.get("tool_calls") or []
        if calls:
            keep["tool_calls"] = calls
        messages.append(keep)
        if not calls:
            return {"answer": keep["content"], "usage": usage, "end": "answered"}
        for call in calls:
            fn = call.get("function") or {}
            try:
                args = json.loads(fn.get("arguments") or "{}")
            except ValueError:
                args = None
            if not isinstance(args, dict):
                text = "The arguments were not a JSON object."
            elif fn.get("name") == "guide":
                text = read_guide(guides, str(args.get("path", "")))
                rec.line("tools.jsonl", {"t": time.time(), "action": "guide", "args": args, "class": "read"})
            else:
                text = tool_text(mcp.ask("tools/call", {"name": fn.get("name"), "arguments": args}))
            messages.append({"role": "tool", "tool_call_id": call.get("id", ""), "content": text})
    return {"answer": messages[-1].get("content", "") if messages[-1]["role"] == "assistant" else "",
            "usage": usage, "end": f"stopped after {steps} steps"}


# --- what each way's own output says -----------------------------------------------------------------------------------
def parse_claude(lines: list[str]) -> dict:
    """Claude Code's --output-format stream-json: one JSON object a line; the last one has type "result"."""
    out = {"answer": "", "usage": {}, "guides": [], "end": "no result line"}
    texts = []
    for line in lines:
        try:
            obj = json.loads(line)
        except ValueError:
            continue
        if not isinstance(obj, dict):
            continue
        if obj.get("type") == "assistant":
            for c in (obj.get("message") or {}).get("content") or []:
                if c.get("type") == "text":
                    texts.append(c.get("text", ""))
                elif c.get("type") == "tool_use" and not str(c.get("name", "")).startswith(BRIDGE):
                    out["guides"].append({"tool": c.get("name"), "args": c.get("input")})
        elif obj.get("type") == "result":
            out["answer"] = obj.get("result") or (texts[-1] if texts else "")
            out["usage"] = {k: obj[k] for k in ("total_cost_usd", "num_turns", "duration_ms", "usage") if k in obj}
            out["end"] = "error" if obj.get("is_error") else "answered"
    if not out["answer"] and texts:
        out["answer"] = texts[-1]
    return out


def parse_pi(lines: list[str]) -> dict:
    """pi --mode rpc: JSON lines. exam_probe.ts reports the end and each tool through notify, the one shape the app's
    own tests read (tests/test_terminal.py)."""
    out = {"answer": "", "usage": {}, "guides": [], "end": "no end seen"}
    for line in lines:
        try:
            obj = json.loads(line)
        except ValueError:
            continue
        if not isinstance(obj, dict) or obj.get("method") != "notify":
            continue
        text = str(obj.get("message", ""))
        try:
            if text.startswith("EXAM-TOOL "):
                tool = json.loads(text[10:])
                if not str(tool.get("name", "")).startswith(BRIDGE):
                    out["guides"].append({"tool": tool.get("name"), "args": tool.get("args")})
            elif text.startswith("EXAM-END "):
                end = json.loads(text[9:])
                out.update(answer=end.get("text", ""), usage=end.get("usage") or {}, end="answered")
        except ValueError:
            continue
    return out


# --- one run of one task -----------------------------------------------------------------------------------------------
def copy_guides(dest: Path, like_pack: bool = False) -> Path:
    """This repository without exam/ (the answers), .git and caches: what the helper may read. like_pack: only what
    Overtime unpacks from a downloaded pack (its ai/terminal/fetch.py: terminal/, and the .md files of skills/ and
    knowledge/), as the TallCedar terminal has it on a player's PC."""
    if like_pack:
        shutil.copytree(REPO / "terminal", dest / "terminal", ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        for top in ("skills", "knowledge"):
            for f in sorted((REPO / top).rglob("*.md")):
                target = dest / f.relative_to(REPO)
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy(f, target)
    else:
        shutil.copytree(REPO, dest, ignore=shutil.ignore_patterns(".git", "exam", "__pycache__", "*.pyc"))
    if (dest / "exam").exists():
        raise RuntimeError("the guides copy holds the exam")
    return dest


def collect(lines_q: queue.Queue, stop: str, timeout: float, rec: Record) -> list[str]:
    lines, end = [], time.time() + timeout
    while time.time() < end:
        try:
            line = lines_q.get(timeout=1)
        except queue.Empty:
            continue
        if line is None:
            break
        lines.append(line)
        try:
            rec.line("harness.jsonl", json.loads(line))
        except ValueError:
            rec.line("harness.jsonl", {"text": line})
        if stop and stop in line:
            break
    return lines


def start(cmd, cwd, env, errors: Path):
    """The harness, its output read line by line into a queue; what it says on stderr goes to the work folder."""
    with open(errors, "ab") as err:
        p = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=err, cwd=cwd, env=env,
                             text=True, encoding="utf-8", errors="replace")
    q: queue.Queue = queue.Queue()
    threading.Thread(target=lambda: ([q.put(line) for line in p.stdout], q.put(None)), daemon=True).start()
    return p, q


def finish(p) -> None:
    try:
        if p.stdin and not p.stdin.closed:
            p.stdin.close()
        p.wait(20)
    except (subprocess.TimeoutExpired, OSError):
        p.kill()


def claude_command(args, question: str, mcp_file: Path) -> list[str]:
    allowed = ["Read", "Glob", "Grep"] + [BRIDGE + n for n in sorted(READS | WRITES)]
    return [*args.claude, "-p", question, "--output-format", "stream-json", "--verbose",
            "--mcp-config", str(mcp_file), "--strict-mcp-config", "--restricted", "--tools", "Read,Glob,Grep",
            "--allowedTools", ",".join(allowed), "--permission-mode", "dontAsk", "--no-session-persistence",
            "--model", args.model]


def load_launch(source: str):
    sys.path.insert(0, source)
    from overtime_roster.ai.terminal import launch   # the app's own command line for the terminal
    return launch


def pi_command(args, launch, app: Path) -> list[str]:
    return [*args.pi, *launch.command(app), "-e", str(PROBE), "--mode", "rpc"]


def run_one(task: dict, n: int, args, out: Path, work: Path, scrub, secret: str, launch=None, post=None) -> dict:
    tid = f"{task['id']}-{n}"
    rec = Record(out / tid, scrub, secret)
    rec.write("question.txt", task["question"] + "\n")
    here = work / tid
    app = here / "app"
    app.mkdir(parents=True)
    (app / MARK).write_text("A work folder of Overtime's exam runner. Its drafts are the exam's, not the player's.\n")
    proxy_cmd = proxy_command(out / tid / "bridge.jsonl", app, args)
    began, meta = time.time(), {"task": task["id"], "run": n, "way": args.way, "model": args.model}
    try:
        if args.way == "api":
            guides = copy_guides(here / "guides")
            mcp = Mcp(proxy_cmd, args.timeout)
            try:
                url = args.base_url.rstrip("/") + "/chat/completions"
                post = post or (lambda body: post_json(url, secret, body, args.timeout))
                got = api_loop(task["question"], guides, mcp, post, rec, args.model, url, args.steps)
            finally:
                mcp.close()
        elif args.way == "claude-code":
            guides = copy_guides(here / "guides")
            mcp_file = here / "mcp.json"
            mcp_file.write_text(json.dumps({"mcpServers": {"overtime": {"command": proxy_cmd[0], "args": proxy_cmd[1:]}}}))
            p, q = start(claude_command(args, task["question"], mcp_file), str(guides), dict(os.environ),
                         here / "harness-stderr.txt")
            p.stdin.close()
            got = parse_claude(collect(q, "", args.timeout, rec))
            finish(p)
        else:
            copy_guides(app / launch.FOLDER / "pack", like_pack=True)
            agent = app / launch.FOLDER / "agent"
            agent.mkdir(parents=True)
            (agent / "settings.json").write_text(json.dumps({"defaultProvider": args.provider, "defaultModel": args.model}))
            launch.prepare(app, bridge=proxy_cmd)
            env = {**os.environ, **launch.environment(app, "", "")}
            p, q = start(pi_command(args, launch, app), str(app / launch.FOLDER), env, here / "harness-stderr.txt")
            time.sleep(args.startup_wait)
            p.stdin.write(json.dumps({"id": "1", "type": "prompt", "message": task["question"]}) + "\n")
            p.stdin.flush()
            got = parse_pi(collect(q, "EXAM-END ", args.timeout, rec))
            finish(p)
        for g in got.get("guides", []):
            rec.line("tools.jsonl", {"t": time.time(), "action": "guide", "args": g, "class": "read"})
    except Exception as err:                       # one failed run must not stop the others
        got = {"answer": "", "usage": {}, "end": f"runner error: {type(err).__name__}: {err}"}
    meta.update(seconds=round(time.time() - began, 1), end=got["end"], usage=got.get("usage", {}),
                calls=summarize(out / tid))
    rec.write("answer.md", got["answer"] or "(no answer)")
    keep_drafts(app, out / tid / "drafts", rec)
    rec.write("meta.json", json.dumps(meta, indent=1))
    return meta


def summarize(folder: Path) -> dict:
    calls = {"read": [], "write": [], "refused": []}
    path = folder / "bridge.jsonl"
    if path.is_file():
        for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
            try:
                e = json.loads(line)
            except ValueError:
                continue
            if isinstance(e, dict) and e.get("class") in calls:
                calls[e["class"]].append(e.get("action"))
    return calls


def keep_drafts(app: Path, dest: Path, rec: Record) -> None:
    """The text of what the helper drafted (tuning drafts, design.json, jersey designs). No picture: those hold the game's
    own pixels and stay in the work folder, outside this repository."""
    drafts = app / "drafts"
    if not drafts.is_dir():
        return
    for f in sorted(drafts.rglob("*.json")):
        if f.stat().st_size <= 1 << 20:
            target = dest / f.relative_to(drafts)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(rec.clean(f.read_text(encoding="utf-8", errors="replace")), encoding="utf-8")


def slug(text: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]+", "-", text).strip("-") or "model"


def version_of(cmd: list[str]) -> str:
    try:
        done = subprocess.run([*cmd, "--version"], capture_output=True, text=True, timeout=60)
        return (done.stdout + done.stderr).strip()[:200]
    except (OSError, subprocess.TimeoutExpired):
        return "not known"


def git_head() -> str:
    try:
        return subprocess.run(["git", "-C", str(REPO), "rev-parse", "--short", "HEAD"], capture_output=True, text=True,
                              timeout=30).stdout.strip()
    except (OSError, subprocess.TimeoutExpired):
        return "not known"


def folders(args) -> tuple[Path, Path]:
    """exam/results/<date>-<way>-<model> (a number added when it is there already), and the work folder."""
    name = f"{datetime.date.today().isoformat()}-{args.way}-{slug(args.model)}"
    out, i = Path(args.out) / name, 2
    while out.exists():
        out, i = Path(args.out) / f"{name}-{i}", i + 1
    work = Path(args.work or Path(tempfile.gettempdir()) / "overtime-exam") / out.name
    return out, work


def run(args, post=None) -> int:
    tasks = load_tasks(only=args.tasks)
    args.claude = args.claude or ["claude"]
    launch = load_launch(args.source) if args.way == "terminal" and args.source else None
    if args.way == "terminal" and not launch:
        raise SystemExit("The terminal way needs --source: it builds pi's command line with Overtime's own launch.py.")
    if args.way == "terminal" and not args.pi:
        found = launch.find_pi()
        args.pi = found or ["<pi not found: give --pi>"]
    out, work = folders(args)
    if work.resolve().is_relative_to(REPO):
        raise SystemExit("The work folder must be outside this repository: it gets the game's own pictures.")
    secret = os.environ.get(args.key_env, "") if args.way == "api" else ""
    sample = work / f"{tasks[0]['id']}-1"
    proxy_cmd = proxy_command(out / sample.name / "bridge.jsonl", sample / "app", args)
    lines = [
        f"Exam run (dry run: nothing is started, nothing is written)" if args.dry_run else "Exam run",
        f"  way: {args.way}   model: {args.model}   tasks: {len(tasks)} ({', '.join(t['id'] for t in tasks)})   runs of each: {args.runs}",
        f"  results: {out}",
        f"  work folder (outside the repository, the game's pictures stay here): {work}",
        f"  bridge: {' '.join(bridge_command(args.source, args.exe)[0])}",
        f"  the helper reaches it through: {' '.join(proxy_cmd)}",
        "  refused by the proxy: paint (costs money), any action the runner does not know"
        + (", and every write" if args.no_writes else "") + f"; flagged as writes: {', '.join(sorted(WRITES))}",
    ]
    if args.way == "api":
        lines += [f"  model address: {args.base_url.rstrip('/')}/chat/completions",
                  f"  key: from the environment variable {args.key_env} ({'set' if secret else 'NOT SET'}); never written"]
    elif args.way == "claude-code":
        lines += ["  command for each task (in a copy of the guides without exam/):",
                  "    " + " ".join(claude_command(args, f"<question of {tasks[0]['id']}>", sample / "mcp.json"))]
    else:
        lines += [f"  pi provider: {args.provider}; key: pi reads it itself (for DeepSeek DEEPSEEK_API_KEY: "
                  f"{'set' if os.environ.get('DEEPSEEK_API_KEY') else 'NOT SET'})",
                  "  command for each task (the app's own launch.command, plus the exam's probe, in RPC mode):",
                  "    " + " ".join(pi_command(args, launch, sample / "app")),
                  f"  then one line on its input: {json.dumps({'id': '1', 'type': 'prompt', 'message': '<question>'})}"]
    print("\n".join(lines))
    if args.dry_run:
        return 0
    if args.way == "terminal" and not launch.find_pi() and args.pi[0].startswith("<"):
        raise SystemExit("pi was not found. Give --pi with the way to start it.")
    if args.way == "api" and not secret and post is None:
        raise SystemExit(f"No key: set {args.key_env} in this terminal first. It is never written anywhere.")
    out.mkdir(parents=True)
    scrub = load_scrub(args.source)
    info = {"name": out.name, "way": args.way, "model": args.model, "provider": args.provider if args.way == "terminal" else "",
            "address": args.base_url if args.way == "api" else "", "runs": args.runs, "tasks": [t["id"] for t in tasks],
            "started": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
            "skills_commit": git_head(), "work": str(work),
            "harness": version_of(args.claude) if args.way == "claude-code" else version_of(args.pi) if args.way == "terminal" else "runner"}
    (out / "run.json").write_text(scrub(json.dumps(info, indent=1)), encoding="utf-8")
    metas = []
    for n in range(1, args.runs + 1):
        for task in tasks:
            print(f"  {task['id']} run {n} ...", flush=True)
            metas.append(run_one(task, n, args, out, work, scrub, secret, launch, post))
    info["ended"] = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
    info["runs_done"] = len(metas)
    (out / "run.json").write_text(scrub(json.dumps(info, indent=1)), encoding="utf-8")
    print(f"Kept in {out}. Pictures, if any, are in {work}.")
    return 0


# --- blind judging -----------------------------------------------------------------------------------------------------
def tools_md(folder: Path) -> str:
    """Every call the helper made, the same for every way: bare action names, guides as 'guide <path>'."""
    rows = []
    for name in ("bridge.jsonl", "tools.jsonl"):
        path = folder / name
        if path.is_file():
            rows += [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    rows = sorted((r for r in rows if "action" in r), key=lambda r: r.get("t", 0))
    out = ["# Calls the helper made", ""]
    for i, r in enumerate(rows, 1):
        action = str(r["action"]).removeprefix(BRIDGE)
        args = r.get("args")
        if action == "guide":
            inner = args.get("args") if isinstance(args, dict) and "tool" in args else args
            path = ""
            if isinstance(inner, dict):
                path = str(inner.get("path") or inner.get("file_path") or inner.get("pattern") or "")
            out.append(f"{i}. guide {Path(path).as_posix().split('/guides/')[-1]}")
            continue
        mark = {"refused": " - REFUSED by the exam", "write": " - writes a draft or design"}.get(r.get("class"), "")
        out.append(f"{i}. {action}{mark}")
        out.append(f"   arguments: {json.dumps(args, ensure_ascii=False)[:1500]}")
        result = str(r.get("result") or "")[:800]
        if result:
            out.append("   answer: " + result.replace("\n", "\n   "))
    if len(out) == 2:
        out.append("No calls.")
    return "\n".join(out) + "\n"


def task_sources(task: dict) -> tuple[list[str], list[str]]:
    """The files a task's Sources name: of this repository, and of Overtime's source ("Overtime source, <path>")."""
    repo = [p for p in re.findall(r"`([^`\s]+)`", task["sources"]) if p.endswith(".md") and "/" in p or p in ("AGENTS.md", "models.md")]
    return repo, re.findall(r"Overtime source, ((?:docs|overtime_roster)/[\w/.-]+\.(?:md|py))", task["sources"])


def copy_sources(judge: Path, source: str | None) -> list[str]:
    """Every file the tasks name, into the judge's sources/ (Overtime's under sources/overtime/), so the judge never opens
    this repository, where the key and each run's run.json are. Returns the Overtime files that could not be copied."""
    missing = set()
    for task in load_tasks():
        repo, overtime = task_sources(task)
        files = [(p, REPO / p, judge / "sources" / p) for p in repo]
        if source:
            files += [(p, Path(source) / p, judge / "sources" / "overtime" / p) for p in overtime]
        else:
            missing.update(overtime)
        for p, src, dest in files:
            if not src.is_file():
                missing.add(p)
            elif not dest.exists():
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy(src, dest)
    return sorted(missing)


def blind(args) -> int:
    judge = Path(args.out).resolve()
    if judge.is_relative_to(REPO):
        raise SystemExit("Put the judge's folder outside this repository, so the judge cannot find the key.")
    if judge.exists() and any(judge.iterdir()):
        raise SystemExit("The judge's folder must be new or empty.")
    entries = []
    for run_folder in map(Path, args.runs):
        info = json.loads((run_folder / "run.json").read_text(encoding="utf-8"))
        for one in sorted(p for p in run_folder.iterdir() if p.is_dir() and (p / "answer.md").is_file()):
            task, _, n = one.name.rpartition("-")
            entries.append((run_folder, info, one, task, n))
    random.SystemRandom().shuffle(entries)
    key, used = {}, set()
    shutil.copytree(TASKS, judge / "tasks")
    shutil.copy(EXAM / "JUDGE.md", judge / "JUDGE.md")
    missing = copy_sources(judge, args.source)
    for run_folder, info, one, task, n in entries:
        rid = secrets.token_hex(3)
        while rid in used:
            rid = secrets.token_hex(3)
        used.add(rid)
        dest = judge / "answers" / rid
        dest.mkdir(parents=True)
        (dest / "task.txt").write_text(task + "\n", encoding="utf-8")
        shutil.copy(one / "question.txt", dest / "question.txt")
        shutil.copy(one / "answer.md", dest / "answer.md")
        (dest / "calls.md").write_text(tools_md(one), encoding="utf-8")
        if (one / "drafts").is_dir():
            shutil.copytree(one / "drafts", dest / "drafts")
        key[rid] = {"run": run_folder.name, "way": info["way"], "model": info["model"], "task": task, "n": n}
    with open(judge / "verdicts.csv", "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerow(["id", "task", "verdict", "applied", "invented", "note"])
    key_file = Path(args.key) if args.key else RESULTS / f"blind-{datetime.date.today().isoformat()}-{secrets.token_hex(2)}" / "key.json"
    if key_file.resolve().is_relative_to(judge):
        raise SystemExit("The key must not be in the judge's folder.")
    key_file.parent.mkdir(parents=True, exist_ok=True)
    key_file.write_text(json.dumps(key, indent=1, sort_keys=True), encoding="utf-8")
    print(f"{len(entries)} answers for the judge in {judge}. The key is in {key_file}: do not give it to the judge.")
    if missing:
        print(f"Not copied for the judge ({'give --source' if not args.source else 'not found'}): {', '.join(missing)}")
    return 0


def unblind(args) -> int:
    key = json.loads(Path(args.key).read_text(encoding="utf-8"))
    table: dict = {}
    with open(args.verdicts, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            k = key.get((row.get("id") or "").strip())
            if not k:
                print(f"no answer {row.get('id')} in the key", file=sys.stderr)
                continue
            cell = table.setdefault(k["task"], {}).setdefault(k["run"], {"pass": 0, "fail": 0, "void": 0, "applied": 0})
            verdict = (row.get("verdict") or "").strip().lower()
            cell[verdict if verdict in ("pass", "fail", "void") else "fail"] += 1
            cell["applied"] += (row.get("applied") or "").strip().lower() == "yes"
    runs = sorted({r for cells in table.values() for r in cells})
    lines = ["| Task | " + " | ".join(runs) + " |", "|---|" + "---|" * len(runs)]
    for task in sorted(table):
        cells = []
        for r in runs:
            c = table[task].get(r)
            if not c:
                cells.append("-")
                continue
            judged = c["pass"] + c["fail"]
            cells.append(f"{c['pass']} of {judged}" + (f", {c['void']} void" if c["void"] else "")
                         + (f", APPLIED {c['applied']}" if c["applied"] else ""))
        lines.append(f"| {task} | " + " | ".join(cells) + " |")
    print("\n".join(lines))
    return 0


# --- the command line --------------------------------------------------------------------------------------------------
def main(argv=None, post=None) -> int:
    ap = argparse.ArgumentParser(prog="exam.py", description="Overtime's exam for AI helpers. Read exam/README.md first.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("tasks", help="list the tasks")
    r = sub.add_parser("run", help="send every task to one way and model")
    r.add_argument("--way", choices=WAYS, required=True)
    r.add_argument("--model", required=True, help="as the way names it: look it up again before a run")
    r.add_argument("--tasks", default="", help="only these, for example h01,t02")
    r.add_argument("--runs", type=int, default=3, help="runs of each task (default 3)")
    r.add_argument("--source", help="Overtime's source folder (its bridge: python -m overtime_roster.ai.mcp)")
    r.add_argument("--exe", help="OvertimeNHL24.exe (its bridge: --bridge)")
    r.add_argument("--vram-root", help="the Tallcedar-native build the bridge reads (read only), so settings and textures are found")
    r.add_argument("--no-writes", action="store_true", help="refuse drafts and designs too")
    r.add_argument("--base-url", default=DEEPSEEK, help="api way: the model's address (default DeepSeek's)")
    r.add_argument("--key-env", default="DEEPSEEK_API_KEY", help="api way: the environment variable that holds the key")
    r.add_argument("--provider", default="deepseek", help="terminal way: pi's provider")
    r.add_argument("--pi", nargs="+", help="terminal way: how to start pi, for example: node <pi's cli.js>")
    r.add_argument("--claude", nargs="+", help="claude-code way: how to start Claude Code (default: claude)")
    r.add_argument("--steps", type=int, default=30, help="api way: most model turns in one task")
    r.add_argument("--timeout", type=float, default=900, help="seconds for one task")
    r.add_argument("--startup-wait", type=float, default=6, help="terminal way: seconds before the question is sent")
    r.add_argument("--out", default=str(RESULTS))
    r.add_argument("--work", help="the work folder, outside this repository (default: the system's temporary folder)")
    r.add_argument("--dry-run", action="store_true", help="print what would be done, start nothing")
    b = sub.add_parser("blind", help="make the judge's folder: answers under random ids, the key kept apart")
    b.add_argument("runs", nargs="+")
    b.add_argument("--out", required=True)
    b.add_argument("--key")
    b.add_argument("--source", help="Overtime's source folder: the files of it that tasks name are copied for the judge too")
    u = sub.add_parser("unblind", help="count the judge's verdicts for each task and run")
    u.add_argument("--key", required=True)
    u.add_argument("--verdicts", required=True)
    p = sub.add_parser("proxy", help="(started by the helper) the bridge, with every call written down")
    p.add_argument("--log", required=True)
    p.add_argument("--app-dir", required=True)
    p.add_argument("--source")
    p.add_argument("--exe")
    p.add_argument("--vram-root")
    p.add_argument("--no-writes", action="store_true")
    args = ap.parse_args(argv)
    if args.cmd == "tasks":
        for t in load_tasks():
            print(f"{t['id']}  {t['kind']:<9}  {t['title']}")
        return 0
    if args.cmd == "run":
        return run(args, post)
    if args.cmd == "blind":
        return blind(args)
    if args.cmd == "unblind":
        return unblind(args)
    return proxy(args)


if __name__ == "__main__":
    sys.exit(main())
