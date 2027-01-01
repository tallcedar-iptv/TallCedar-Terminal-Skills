Made by `_tools/app_pages.py` from Overtime 0.2.1. Do not edit by hand; make it again.

# Window: Putback notice

| Control | What it says or does | Where |
|---|---|---|
| Putback item checkbox | One per put-back-able item: Checkbox labelled `i.label`, ticked by default, disabled while busy; unticked ids are left out of `putback_apply` | Same window |
| Put back button | Primary "Put back", shown when put-back-able items exist; disabled while busy or nothing ticked; title "Makes each ticked edit again, with a backup. The game must be ... | Same window |
| Cancel button | "Cancel", shown while `u.running` | Same window |
| Leave them off / OK button | "Leave them off" when put-back-able items exist else "OK"; disabled while busy; title "Closes this note. Overtime will not ask again." | Same window |

# Page: Mods

| Control | What it says or does | Where |
|---|---|---|
| Add from link (0.2.1) | Primary; opens a window with the link field, an optional SHA-256 and the known packages | Mods page |
| Pause (0.2.1) | Shown while the file is coming in | Mods page |
| Resume (0.2.1) | Shown after Pause or a broken connection | Mods page |
| Cancel / Choose another (0.2.1) | Stops the download and forgets it | Mods page |
| Use this package (0.2.1) | Shown when the file is complete; disabled when a pasted SHA-256 does not match | Mods page |
| Package file field | Label "Package file"; picked path, or "No mod package picked yet." when none | Mods page (second look) |
| Choose mod package… | Primary button, title "Pick the .cimspkg file you downloaded from your own files"; disabled when cannot pick. Opens the typed-path row after a pick | Mods page (second look) |
| Typed path field | Shown only after Choose mod package returns a file type, until Close; placeholder and aria-label "Full path to the .cimspkg file" | Mods page (second look) |
| Use this package | Shown with typed path field; disabled when cannot pick or path empty; Enter in field also submits | Mods page (second look) |
| Close | Shown with typed path field; clears the typed path and hides the row | Mods page (second look) |
| Package facts list | Shown when a package is picked: Name, Version, Files, Size; Needs shown only when required | Mods page (second look) |
| Scan package | Primary; label "Scanning…" while scanning; disabled when cannot scan; title "Compares the package with your original game files and lists what it changes, by type" | Mods page (second look) |
| Content type checkboxes | Shown when scan ready: one checkbox per recognised content type with its label and count text; disabled when busy, installed or locked; title gives lock reason | Mods page (second look) |
| Even out player portraits | Checkbox shown when scan ready, not installed, and portraits type is ticked; title "Shrinks oversized portraits so the top of the head sits lower. Portraits cut off at ... | Mods page (second look) |
| Scan again | Small link button, shown when scan allowed or scanning; label "Scanning…" while scanning; title "Reads the package again and forgets the remembered list" | Mods page (second look) |
| Game folder field | Label "Game folder"; game root path, or "No game folder found." when unset | Mods page (second look) |
| Game tags | Region tag if known; version tag if known; tag "game-UPDATE" or fallback, else "no game-UPDATE"; "checked" tag shown when check confirmed | Mods page (second look) |
| Check game / Game checked | Shown when check confirmed or checking allowed; label "Game checked" after confirmation else "Check game"; primary unless confirmed or game problem, then ghost; disabled ... | Mods page (second look) |
| PutBack item checkboxes | One checkbox per edited item of the player's, ticked by default; unticking leaves it off; disabled while busy | Mods page (second look) |
| Put back | Primary; shown only when something can be put back; disabled while busy or nothing ticked; title "Makes each ticked edit again, with a backup. The game must be closed. ... | Mods page (second look) |
| Leave them off / OK | Shown when not running; label "Leave them off" if anything can be put back else "OK"; disabled while busy; title "Closes this note. Overtime will not ask again." | Mods page (second look) |
| Change facts list | Files: count (in game, in game-UPDATE); Actions: patch count, add count; Growth: space needed on game drive; Backup: space needed on backup drive | Mods page (second look) |
| Install mod / Install ticked | Primary; label "Install ticked" when scan ready and not all types ticked, else "Install mod"; disabled when cannot apply; title "Backs up the original game bytes first, ... | Mods page (second look) |
| Revert to stock | Gold-line; shown when revert allowed or a backup exists or has status; disabled when cannot revert; title "Puts the stock game files back from Overtime's backup" | Mods page (second look) |
| Open backup folder | Small link button; shown when a backup folder exists | Mods page (second look) |
