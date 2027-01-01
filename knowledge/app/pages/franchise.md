Made by `_tools/app_pages.py` from Overtime 0.2.1. Do not edit by hand; make it again.

# Page: Roster - Franchise view

| Control | What it says or does | Where |
|---|---|---|
| Mode switch | Segmented "Roster" / "Franchise" (titles "The open roster" / "Look at a Franchise save"); switches back to the open roster | Page bar subpages (Roster / Franchise) |
| Field "Franchise save" (when there are saves) | Select of saves labelled "<slot name> · <date>"; save list is read when the view opens; picking a save opens it | Page bar Roster/Franchise row Franchise save picker |
| Field "Club" (only when a save is loaded) | Select of the save's clubs by name; picking one shows that club | Franchise page Club picker and L2 Team dropdown |
| Button "Export CSV..." (only when a save is loaded) | title "Write every player of this Franchise to a CSV file in a folder you pick"; disabled while busy; in browser mode Python asks for a typed path and the Export to CSV ... | Franchise > Tools > Export CSV... |
| Changes not saved yet region (loaded and changes exist) | region aria-label "Changes not saved yet": heading "Changes not saved yet" + count, one row per changed player (name, what changed, Undo) | Franchise changes block |
| Button "Undo" (per change) | ghost; drops that pending change; disabled while busy | Franchise changes block Undo |
| Button "Save as a copy..." (in the changes header) | primary; title "Save these changes into a new Franchise save"; disabled while busy; opens the Save as a copy window | Franchise changes header Save as a copy... |
| Button "Change..." | title "Change this player's contract years, amount or rights in a new copy"; disabled while busy or no player picked; opens the Change player window | Card beside the rows: Change contract... |
| Search box | input placeholder "Find a player in any club", aria-label "Find a player in any club"; Enter / ArrowDown flush and focus the list; Escape clears | Franchise white search box |
| Scope switch (only when no search query) | Segmented "Club" / "Prospects" / "Rights" (titles "This club's current players" / "Drafted by this club, not on its roster" / "Players whose rights this club holds") | Franchise search row scope choices |
| Franchise players table | virtual table; columns Player, Club ("Club now" in Prospects / Rights), Draft, Age, OVR, Contract, Years; sortable headers; row click picks; Enter opens Change player | Franchise table |
| Info "?" button on a likely value or draft | title "How this is known", aria-label "Why this value is likely" or "Why this draft is likely"; opens a tooltip | Franchise likely value tooltip |

# Window: Change player (franchise)

| Control | What it says or does | Where |
|---|---|---|
| Field "Contract years" | numeric input, focused first, hint "0 to 255"; Enter saves | Same window |
| Field "Contract amount ($)" | numeric input, hint "Whole steps of $5,000"; Enter saves | Same window |
| Field "Rights club" | Select "No club" plus clubs numbered up to 32 | Same window |
| Button "Save change" | primary; disabled while working | Same window |
| Button "Cancel" | disabled while working; closes the window | Same window |

# Window: Save as a copy

| Control | What it says or does | Where |
|---|---|---|
| Changed players list | one row per change: player name + what changes (Years / Contract / Rights summary) |  |
| Button "Save as a copy" / "Saving..." | primary; disabled while busy or nothing changed; text is "Saving..." while busy; the window closes by itself after the save when no changes are left | Same window |
| Button "Cancel" | disabled while busy; closes the window | Same window |
