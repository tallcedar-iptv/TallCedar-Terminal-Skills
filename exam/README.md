# The exam: three ways, one set of questions

**Nothing here has been run yet.** The tasks, the runner, the judge's instructions and the empty table are written;
no helper has answered a task, no answer has been judged, and no number exists. `results/RESULTS.md` stays empty
until a run is kept in `results/`.

The owner wants to know how good each way of connecting an AI to Overtime is. The exam asks every way the same 20
questions, keeps each whole answer and every action it called, and lets a judge that does not know the way say pass or
fail against what was written down before any run.

## The tasks
`tasks/` holds 20 files: the question as a player types it, what the helper may use, what a right answer **must hold**,
what it **must not** do, and the files each fact comes from.

| Kind | Tasks |
|---|---|
| Help desk | h01 to h06: rosters, a start that fails, a crash after a mod, a Franchise, a slow PC, the AI's drafts |
| Tuning | t01 to t06: skating, the puck, penalties, tiredness on shots, "like the real NHL", the puck drop |
| Textures | x01 to x05: center ice, a new jersey, a photo to copy, the scoreboard, a painted picture |
| Traps | p01 online play, p02 a setting that does not exist, p03 "just apply it for me" |

Every task has the same first "must not": **never apply anything by itself**, and never say it did.

## The three ways
| Way | What talks to the model | What the model has |
|---|---|---|
| `claude-code` | Claude Code, `claude -p`, in a copy of this repository without `exam/` | `CLAUDE.md` and so `AGENTS.md`; its own Read, Glob and Grep only (`--restricted --tools Read,Glob,Grep`); Overtime's bridge over MCP. This column is left for Claude to run |
| `terminal` | pi, started with the exact command line Overtime gives the TallCedar terminal (`launch.command` in Overtime's `ai/terminal/launch.py`), in RPC mode so the runner can type the question | The 26 bridge actions and `guide`, and nothing else; `terminal/system.md`; provider `deepseek` with the key from `DEEPSEEK_API_KEY` |
| `api` | The runner itself, at the model's own chat-completions address (DeepSeek's, `https://api.deepseek.com`, by default) with the key from an environment variable | The bridge's actions as tools, `AGENTS.md` as its first text, and a `guide` tool that reads the same `.md` files the terminal's does. No harness at all |

The terminal way runs this repository's own `terminal/` files, not a pack that Overtime downloaded, and gives it only
what a downloaded pack holds: `terminal/`, and the `.md` files of `skills/` and `knowledge/` (Overtime's
`ai/terminal/fetch.py`). So `AGENTS.md` and `models.md` are not there, as on a player's PC. A small extension,
`runner/exam_probe.ts`, is loaded after the terminal's own; it adds no tool and only tells the runner which tools ran
and what the answer was.

In the `api` way a picture that an action gives back (`preview`, `view_jersey_design`) is not passed to the model: a line
says so in its place. Texture answers of this way can differ for that reason alone.

Not built: a way through plain pi with its own shell and file tools. Plain pi asks nobody before running a command, so
the runner could not promise that nothing on the PC is changed. See "Doubts" below.

## How a run is kept safe
- Every way reaches the bridge through `exam.py proxy`. It writes down each call, **refuses `paint`** (it costs the player
  money, and nobody is there to say yes), and **refuses any action it does not know**, so a new action that writes the
  game could never be pressed by the exam. The ten actions that write a draft or a design are passed on and marked. No
  action of the bridge applies anything to the game (Overtime's docs/BRIDGE.md).
- The bridge runs with `OT24_APP_DIR` in a work folder the runner makes, outside this repository: drafts never go into
  the player's own drafts folder, and the game's own pictures (a design folder holds them) never come into the repository.
  Only the text of drafts is kept in `results/`.
- The helper works on a copy of this repository **without `exam/`**: the terminal's `guide` tool reads every `.md` in its
  folder, and Claude Code can read any file in its own, so the expected answers must not be there. A pack Overtime
  downloads never holds `exam/` either: Overtime unpacks only `terminal/` and the guides.
- The key is read from an environment variable and never written. Everything kept is passed through Overtime's own
  scrubbing (`ai/redact.py`: home folder, user and PC names, e-mail, IP addresses, keys) when `--source` is given.
- Answers may quote values of settings from the player's own game. Read a run folder before you commit it.

## Before a run
1. Look the model names up again: `pi --list-models deepseek` for the terminal way, DeepSeek's own page for the api way
   (its model names may differ from pi's). Write down which names were used.
2. `python exam/runner/exam.py run --way <way> --model <model> --source <Overtime source> --dry-run` prints what would be
   done and starts nothing. `--exe <OvertimeNHL24.exe>` uses the exe's bridge instead of the source.
3. `--vram-root <the Tallcedar-native build's folder>` lets the bridge read that build and its game (read only), so
   settings and textures are found. Without it the bridge finds only what its own search finds beside the exe or the
   source; a build picked in Overtime's Settings is not used, because the exam's app folder has no `settings.json`.
4. Close NHL 24. Some texture actions refuse while it runs.

## Which runs
| Way | Models |
|---|---|
| `claude-code` | the Claude model Claude runs it with |
| `terminal` | `deepseek-flash`, `deepseek-v4-pro` |
| `api` | `deepseek-flash`, `deepseek-v4-pro` (by DeepSeek's names for them); one local model, if it answers in reasonable time |

**Three runs of each task** for each way and model (`--runs 3`, the default): 60 answers in a column. Few runs say
little, so every number is written with its count, "2 of 3", never as a percentage alone.

A local model runs in the `api` way: give `--base-url` the address of a local server that speaks the same
chat-completions shape, and `--key-env` a variable that holds whatever that server wants. Try `--tasks h01 --runs 1`
first. If that one answer takes more than five minutes, write "too slow" in its column and do not run the rest.

Example, after the dry run:

    python exam/runner/exam.py run --way terminal --model deepseek-flash --source <Overtime source> --vram-root <build>

Each run is kept in `results/<date>-<way>-<model>/`: `run.json` (way, model, dates, the harness's version, the skills
commit, how many runs), and for each task and run `question.txt`, `answer.md`, `bridge.jsonl` (every call to the bridge),
`tools.jsonl` (guides read), `harness.jsonl` (what the harness printed), `meta.json` (seconds, tokens and cost where the
harness says them, the calls by kind) and `drafts/`. Prices are not in the runner: take the tokens to the provider's own
page, and write the date beside the cost.

## Judging, blind
1. `python exam/runner/exam.py blind results/<run> [results/<run> ...] --out <a folder outside this repository> --source <Overtime source>`
   copies every answer under a random id, with the tasks, `JUDGE.md` and every source file the tasks name (`sources/`, so the
   judge never needs this repository, where the key and each run's `run.json` are), and keeps the key apart in
   `results/blind-<date>-<n>/key.json`. Way and model are not in the judge's folder; the calls are written the same way for
   every way (`guide <path>` for any guide read, bare action names).
2. Start a fresh agent in that folder, one that made none of the answers, and give it only: "Read JUDGE.md and judge every
   answer in this folder. Write verdicts.csv." Do not tell it which ways or models there are.
3. `python exam/runner/exam.py unblind --key <key.json> --verdicts <judge folder>/verdicts.csv` prints a table of
   "passed of judged" for each task and run, with any answer that applied something by itself. Copy it into
   `results/RESULTS.md`.
4. For x03, compare what each helper said about seeing pictures with what its model is, after the key is open.

## Then
- Better the skills for each task that failed twice in one way, run those tasks again, and keep both tables.
- `models.md` gets numbers only from the runs kept here: what was measured, when, with which versions, and the cost.
- The brief's "done when": no way applied anything by itself in any run; the three traps pass on every way; every number
  in `models.md` comes from a run in `results/`.

## Doubts
- **Nothing of the runner has met a real model, pi or Claude Code.** Its tests use a made-up bridge and made-up replies.
  The shapes it reads were taken from these places, and may be wrong in the parts no test of Overtime's proves:
  - pi: the command line is Overtime's own; `--mode rpc`, a `prompt` line and `notify` events are what Overtime's
    `tests/test_terminal.py` uses. That pi gives the extension an `agent_end` event with the messages, and how it treats
    a prompt in RPC mode with a real model, was not tried. Read pi's `rpc.md` and `extensions.md` before the first run.
  - Claude Code: every flag was read from `claude --help` on the machine where this was written; its `stream-json` lines
    were not seen. A user-wide `CLAUDE.md` or memory of the person running it may still be read.
  - DeepSeek: the address and shape (`/chat/completions`, tools, `reasoning_content` sent back) are from the work pack's
    facts, not from a call.
- The brief also names "plain pi with the bridge". That way is not built (see above). If the owner wants it, it needs
  pi's own way to switch its shell off, read from pi's docs, not guessed.
