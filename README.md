# Overtime AI skills

Guides that let your own AI helper work with [Overtime NHL 24](https://github.com/tallcedar-iptv/Overtime-NHL24) 0.2.0,
and the TallCedar terminal, which Overtime downloads only when you ask for it.
Point your coding agent (Claude Code, pi, or another that reads `AGENTS.md` and `SKILL.md` folders) at this folder.

**Your AI reads and drafts. Only you apply.** Nothing here changes your game, saves or settings.

## What is here
| Path | What |
|---|---|
| `AGENTS.md` | Start here. The rules and where to go |
| `skills/` | One folder for each kind of help, listed in `skills/CATALOG.md` |
| `knowledge/` | Facts, once each. Skills point here |
| `terminal/` | The TallCedar terminal. Overtime downloads it from here and runs only the files it knows |
| `models.md` | Which kind of model can do which job |
| `_templates/skill.md` | The shape of a new skill |
| `exam/` | The exam for AI helpers: 20 tasks, a runner, the judge's instructions and the result table. Not run yet |
| `_tools/` | Checks: `links.py`, `check_skills.py`, `check_buttons.py`, `check_notes.py`; and `app_messages.py` and `app_pages.py`, which make `knowledge/app/`; `make_pack.py` makes the list of terminal files Overtime accepts |

## Using it
- **Claude Code:** start it in this folder; it reads `CLAUDE.md`, which points to `AGENTS.md`. To let it look things up
  and save drafts, add Overtime's bridge: in Overtime, **Tools**, **Assistant** has the line to copy.
- **pi:** start it in this folder; it reads `AGENTS.md`. **Tools**, **Assistant** has its line too. Skills can also be loaded by path, for example
  `--skill skills/tuning-coach`.
- **Any other agent:** tell it to read `AGENTS.md` first. The skills are plain Markdown, so an agent that does not load
  skills by itself can still follow the routes.

Not tried yet with any of them: these are the steps they document, not results.

## Checks
```
python _tools/links.py
python _tools/check_skills.py
python _tools/check_buttons.py
python _tools/check_notes.py <path to tunables-nhl24-1.60.csv>
python -m unittest discover -s tests
```
All need only Python 3.12. `check_notes.py` checks every setting name, value and range in `knowledge/tuning/notes/`
against Sonku's settings list for game version 1.60, which is not kept here. `_tools/app_messages.py <Overtime source>` and
`_tools/app_pages.py <Overtime source>` make `knowledge/app/` again for a new version.

## Made the ICM way
Built after [ICM Architect](https://github.com/RinDig/icm-architect) (MIT): `skills/` is a shelf of same-shaped folders,
and `skills/CATALOG.md` points into it.

## Credits
- **Sonku**, for the NHL 24 notes in Hockey Modding Suite and the 1.60 settings list the notes are checked against.
- **The Ice House**, for their tuner list of 22 December 2026.
- Every line that uses their work names them. Used with permission.

No game files, team art or anyone's private files are kept here.

## Licence
MIT, see `LICENSE`.
