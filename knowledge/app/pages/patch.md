Made by `_tools/app_pages.py` from Overtime 0.2.1. Do not edit by hand; make it again.

# Page: Patch

| Control | What it says or does | Where |
|---|---|---|
| Saved roster list and Open | Per saved roster: name, problem, "Saved {date}", Open | Patch, no-roster card |
| Go to Settings button | "Go to Settings" on the no-roster card | Patch, no-roster card |
| Roster dropdown | "Roster: {name}"; last entry "Change in Settings" | Page bar R2 Roster |
| Include tick | On each of the four cards, "Include" | Patch, card head |
| View changes button | After a check or a run, or a check from Settings | Patch, card line |
| Settings fold | Per card "Settings" with a short summary | Patch, card |
| Update button | "Update all", or "Update selected" when not all are ticked; "Try again" after a failure; checks, applies, saves | Patch, main button |
| Cancel button | The main button while a check or run is at work | Patch, main button |
| Save to row | A custom roster of this build or "New roster"; patched before: "Choose..." and the button waits | Patch, Save to row over the main button |
| New roster name field | Shown when "New roster" is picked | Patch, under the Save to row |
| Copy changes button | "Copy" on the banner: every change as text | Patch, result banner |
| Undo button | "Undo" on the banner after a run | Patch, result banner |
| Check first | "Check first (nothing is saved)"; cards then show View changes with ticks | Patch > Tools > Check first |
| Undo the update button | "Undo the update" | Patch > Tools > Undo the update |
| Save this update as a file button | "Save this update as a file", then a folder | Patch > Tools > Save this update as a file |
| Use an update file button | "Use an update file", then a file path | Patch > Tools > Use an update file |
| Changed by you | The window of what stays as the player made it, ticks after a check | Patch > Tools > Changed by you (also card 1 Settings) |
| Part row switch | The roster update's switches, with a "?" note each | Patch, card 1 Settings |
| Check again button | "Check again" or "Check for today's update" | Patch, card 1 Settings |
| Ratings old and new overall button | "Old and new overall", after a check | Patch, card 2 Settings |
| Check ages button | "Check ages"; the report is in View changes | Patch, card 3 Settings |
| Back to real birth dates button | "Back to real birth dates" | Patch, card 3 Settings |
| Check prospects button | "Check prospects" or "Check again"; switches the prospects part on first | Patch, card 4 Settings |
| Undo prospects edit button | "Undo prospects edit" | Patch, card 4 Settings |
| Order real prospects checkbox | "Order real prospects by public rankings" | Patch, card 4 Settings |
| Make first-rounders surer checkbox | "Make the strongest first-rounders surer" | Patch, card 4 Settings |
| Keep drafted players checkbox | "Keep drafted players with their NHL club" | Patch, card 4 Settings |
| Add/Change CSV folder button | The player's own prospects folder | Patch, card 4 Settings |
| Stop using it button | Shown with a CSV folder | Patch, card 4 Settings |
| Save CSV templates button | "Save CSV templates" | Patch, card 4 Settings |
| View changes window | Rows of the step; after a check the clubs with a tick each and the club's name for its changes | Window from the card's View changes |
| Copy text button | "Copy text" in the View changes window | Window from the card's View changes |
| Notes, draft classes, skipped, ages table | In the View changes window of its card | Window from the card's View changes |
| Save button | Shown only when the roster has unsaved changes (after an Undo or Back), with Save mode and name | Patch, under the main button (Square) |

# Window: {club name}: {n} change(s)

| Control | What it says or does | Where |
|---|---|---|
| Change rows list | Per change row: name, position, text and optional reason after "·" | Same window |
| Per-change checkbox | Ticked when r.on; disabled l.busy; title "Leave this one out" when on, "Make this change" when off | Same window |
| Close button | "Close"; Escape and click outside also close | Same window |

# Window: {build label}: what is new

| Control | What it says or does | Where |
|---|---|---|
| Release notes list | Per version section: heading "{version} · {date}" and preformatted release text (up to 12 entries; fallback "This release has no notes.") | Same window |
| GitHub page button | "GitHub page"; title "Opens GitHub in your browser" | Same window |
| Close button | "Close"; Escape and click outside also close | Same window |

# Window: {build label}: versions on GitHub

| Control | What it says or does | Where |
|---|---|---|
| Version rows list | Per version: version label, date, and "yours" for the installed one | Same window |
| Install version button | "Install {version}"; disabled v.busy or running this build; closes the window and installs that tag | Same window |
| Close button | "Close"; Escape and click outside also close | Same window |

# Window: Ratings Model (MoneyPuck.com + NHL Edge + NHL.com + AHL stats)

| Control | What it says or does | Where |
|---|---|---|
| Player ratings list | Per row: confidence tag, name, league · team · position · type, overall "old → new" or "old (kept)" / "old, no change", groups text, attribute changes or reason note | Same window |
| Close button | "Close"; Escape and click outside also close | Same window |
