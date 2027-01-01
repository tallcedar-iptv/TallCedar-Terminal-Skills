Made by `_tools/app_pages.py` from Overtime 0.2.1. Do not edit by hand; make it again.

# Page: Suite - Game

| Control | What it says or does | Where |
|---|---|---|
| Sub-navigation page buttons (all Suite pages) | Pages from `pages[]` (Game, Settings, Textures, Jerseys, Center Ice, Scorebug, Teams & DB, Tuner, Mods & restore, Package); active page marked `aria-current=page` | Same page (second look) |
| Cancel (condition u.busy, strip) | "Cancel" | Same page (second look) |
| Game folder path | PathText `game.root`; unset "No game folder was found. Set the game on Setup first." | Same page (second look) |
| Go to Setup | "Go to Setup" (navigates to Setup) | Same page (second look) |
| Check game / Game checked | "Check game"; becomes "Game checked" (ghost, disabled) once checked; title "Reads the game folder again." / "The game folder is already checked…" |  |
| Backups folder path | PathText `u.backups_dir`; unset "No backups yet." | Same page (second look) |
| Open backup folder | "Open backup folder" | Same page (second look) |
| Not-in-this-version notes (condition u.notes) | Each note from `u.notes` | Same page (second look) |
| Update source path (condition not installed) | PathText `src.path`; unset "No US 1.60 update package or game-UPDATE folder was found. Choose the fake-signed US 1.60 PKG or the extracted game-UPDATE folder." | Same page (second look) |
| Choose PKG… | "Choose PKG…" (condition not installed; disabled when cannot pick/busy) | Same page (second look) |
| Choose game-UPDATE folder… | "Choose game-UPDATE folder…" (condition not installed) | Same page (second look) |
| Typed update path (condition pickKind after choose) | Placeholder "Full path to the US 1.60 .pkg" or "Full path to the extracted game-UPDATE folder" | Same page (second look) |
| Use this path | "Use this path" | Same page (second look) |
| Close | "Close" (typed path row) | Same page (second look) |
| Roll back update (installed branch) | "Roll back update"; condition canRollback; title "Puts the previous game-UPDATE folder back, or removes the one Overtime installed" | Same page (second look) |
| Check update (not-installed branch) | "Check update"; title "Checks the package info or the extracted folder without changing the game" | Same page (second look) |
| Install update (not-installed branch) | "Install update" (primary); title "Extracts to a temporary folder, verifies every stock hash, then swaps game-UPDATE into place. The game must be closed and about 6 GB ... | Same page (second look) |
| Roll back update (not-installed branch) | "Roll back update" (condition canRollback) | Same page (second look) |
| Open Setup | "Open Setup" (navigates to Setup) | Same page (second look) |
