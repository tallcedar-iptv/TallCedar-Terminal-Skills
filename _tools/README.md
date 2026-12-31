# Checks for contributors

Run these from the top folder.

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
