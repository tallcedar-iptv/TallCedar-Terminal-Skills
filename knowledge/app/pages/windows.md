Made by `_tools/app_pages.py` from Overtime 0.2.1. Do not edit by hand; make it again.

# Shell

| Control | What it says or does | Where |
|---|---|---|
| Logs header button | Icon + "Logs", title "Every log in one place" | Tools menu on every page (Options) > Logs |
| About header button | "About", opens the About window | Tools menu on every page (Options) > About |
| Play NHL 24 button | `play.text`, default "Play NHL 24"; a large teal block when play.can, faded and disabled otherwise, title `play.why`; progress fill when `play.progress` is a number | Header on every page (also Home) |
| L1 keycap | PS4 "L1" keycap button, title "Ctrl+Page Up", goes to previous tab | Bottom tab shelf left glyph (also Help bar Tabs) |
| Setup tab | "Setup", title "Ctrl+1"; active tab shown red-orange with sliding bar | Bottom tab shelf, label Settings |
| Patch tab | "Patch", title "Ctrl+2"; active tab shown red-orange with sliding bar | Bottom tab shelf |
| Roster tab | "Roster", title "Ctrl+3"; team tab, shows Rail + SaveBar stage | Bottom tab shelf |
| Lines tab | "Lines", title "Ctrl+4"; team tab, shows Rail + SaveBar stage | Bottom tab shelf |
| Strategy tab | "Strategy", title "Ctrl+5"; team tab, shows Rail + SaveBar stage | Bottom tab shelf |
| Mods tab | "Mods", title "Ctrl+6"; active tab shown red-orange with sliding bar | Bottom tab shelf |
| Suite tab | "Suite", title "Ctrl+7"; active tab shown red-orange with sliding bar | Bottom tab shelf |
| R1 keycap | PS4 "R1" keycap button, title "Ctrl+Page Down", goes to next tab | Bottom tab shelf right glyph (also Help bar Tabs) |
| League select | League list (`s.leagues` options), value `s.league`, aria-label "League", disabled until `s.loaded` | Franchise rail (L2 Team dropdown panel on Roster, Lines, Strategy) |
| Teams listbox | Listbox aria-label "Teams": scrollable team rows with code chip and name, selected row scrolled into view; click, Enter or Space picks the team | Franchise rail (L2 Team dropdown panel on Roster, Lines, Strategy) |
| My edits button | "My edits ({s.edits_count})", gold-line when edits exist else ghost (team tabs, when roster open) | Save bar on team pages (Roster, Lines, Strategy, Franchise) |
| Save mode segmented control | Choices from `s.modes` (e.g. update / new, each with disabled and title), value `s.mode`, disabled while `s.busy` | Window: My edits > Save as (opened from My edits) |
| New roster name field | Condition `s.mode === 'new'`: text input value `s.name`, placeholder "Name of the new roster", disabled while busy | Window: My edits > Save as New |
| Save button | Primary button `s.button.text`, disabled when `!s.button.enabled` or busy, title "Ctrl+S"; also Ctrl+S on team tabs (sends any typed card draft) | Save bar white Save (Square saves) |
| Update check button (HelpBar) | "Share Check for updates" in the bottom bar (Xbox: View); the pad's Share button does it on any page, not while a window is open | Bottom bar key hint and Share on every page; About has the button |
| Update to {latest} button (HelpBar) | "Version {latest} is out." with Install update, on Home under Worth doing now; also About | Home > Worth doing now; About |
| Update cancel button (HelpBar) | "Cancel" while an update is downloading | Tools menu > About |
| Enter action hint | "✕ / Enter {enter label}" from the active tab's `enter(slice)` while ready and not busy, title "✕ or Enter"; click runs the tab's Enter action | Bottom bar key hint (Enter) |
| Back key hint | "○ Back" shown when details are open, title "Esc"; click closes Details | Bottom bar key hint (Circle Back) |
| Details key hint | "D Details" or "D Hide details", title "D"; click toggles Details | Bottom bar key hint (D Details / Hide details) |
| Alt+Up / Alt+Down team shortcut | Keyboard shortcut on team tabs: picks previous/next team; no visible hint in the frame | Team pages, previous/next team |
| Play key hint and L3+R3 | "L3+R3 Play" in the bottom bar (Xbox: LS+RS). Both sticks pressed together start the game from any page through the same gate as the Play button (says why when it ... | bottom bar on every page |
| TallCedar Terminal | "TallCedar Terminal" (opens it) or "Get TallCedar Terminal" (opens the Assistant window) | Tools menu on every page |
| Home tab | "Home", title "Ctrl+1"; active tab teal; first tab | bottom tab shelf |

# Window: About

| Control | What it says or does | Where |
|---|---|---|
| Check for updates / Check again button | "Check again" when already checked, else "Check for updates"; disabled while busy or `!u.can_check` | Same window |
| Update to {latest} button | Condition `u.can_install`: primary small "Update to {u.latest}", disabled while busy; title "Downloads the newer app from its GitHub repository, then the app closes and ... | Same window |
| Update cancel button | Condition `u.can_cancel`: small "Cancel" | Same window |
| Credits list | One row per `meta.credits`: bold name, licence chip, description `c.text` | Same window |
| Open page button | Per credit when `c.url` exists: small "Open page", title `c.url` | Same window |
| Close button | Big pick button "Close"; Escape or clicking beside also closes the window | Same window |

# Window: Assistant

| Control | What it says or does | Where |
|---|---|---|
| Which helper | TallCedar terminal / Claude Code / pi, and whether it is on this PC | Tools menu on every page > Assistant setup |
| Copy the line | "Copy the line": the one line that connects the picked helper | same window |
| Test | "Test": starts the bridge and says "It answers", or that it did not | same window |
| Download, Download again | "Download": gets the TallCedar terminal from GitHub; the exe does not carry it | same window (0.2.0) |
| Open | "Open": opens the TallCedar terminal in its own window; greyed while pi cannot be used | same window (0.2.0) |
| Get pi, Update pi | Only when pi is missing, too old or does not start, and Node.js is there: installs pi from npm into Overtime's folder | same window (0.2.0) |
| Open pi's page, Check again | Only while pi cannot be used: "Open pi's page" opens pi.dev in the browser; "Check again" looks for pi again | same window (0.2.0) |
| Sign out | While the terminal's key file is there (only looked at, never opened), or once the terminal answered well: asks first, then deletes every key typed in the terminal | same window (0.2.0) |
| Picture service | A fold with address, model and key, "Save" and "Remove"; says that each picture costs money | same window (0.2.0) |
| Guides for it | "Guides for it": opens the page of the AI guides in the browser | same window |

# Window: Drafts

| Control | What it says or does | Where |
|---|---|---|
| Drafts list | One row for each draft: title, kind, number of changes, who made it, when | Tools menu on every page > Drafts |
| Changes of a draft | A tick for each change: setting, now, then, why, how sure; what cannot be used and why | same window |
| Open the folder | "Open the folder": shows the pictures of a design, to paint on | same window (0.2.0) |
| Put it in the game… | "Put it in the game…", for a draft with a jersey: a window with two ways, "Add as a new jersey" and "Swap one that is in the game" | same window (0.2.0) |
| Which jersey and team | Window Add as a new jersey: name, team, Third or Older or extra, light, and the unused jerseys; Check it | same window (0.2.0) |
| Add it to the game | "Add it to the game" (primary), after Check it | same window (0.2.0) |
| Team and outfit to swap | Way "Swap one that is in the game": team, then its outfits with a small picture and the style; Check it | same window (0.2.0) |
| Swap | "Swap" (primary), after Check it | same window (0.2.0) |
| Gloves and helmet | Both ways of the window: a box, on when the draft has colours; when on, the colours of gloves and helmet as colour fields with their #RRGGBB text | same window (0.2.0) |
| Place of name and numbers | Both ways of the window, for a draft that says where they go: a box, on | same window (0.2.0) |
| Draft on the player | A draft with a jersey sheet: the kit in 3D beside the changes; "Pants and socks from" when another draft has them; Front, Side, Back, Name and number | same window (0.2.0) |
| Read the jerseys | Shown when they were not read yet | same window (0.2.0) |
| Cancel | "Cancel" | same window (0.2.0) |
| Use these | Puts the ticked changes on the Tuner page, or the ticked pictures on the Suite's mod list; not applied | same window |
| Delete | Asks once, deletes the draft | same window |

# Window: Logs

| Control | What it says or does | Where |
|---|---|---|
| Log file checkbox | One per log file: Checkbox labelled `f.label`, checked per `f.pick` or the player's change, disabled while busy; selection is local and chosen ids go with Save as one zip | Same window |
| Open folder button | Ghost "Open folder" | Same window |
| Copy summary button | Ghost "Copy summary"; calls for a summary then copies it to the clipboard and shows "Copied" for about 1.6 s | Same window |
| Save as one zip button | Primary "Save as one zip", or "Saving..." while zipping; disabled while busy or no files are ticked; sends the ticked file ids | Same window |
| Close button | Ghost "Close"; Escape or clicking beside also closes the window | Same window |

# Window: My edits

| Control | What it says or does | Where |
|---|---|---|
| Edits list | One row per edit, newest last: tab chip `e.tab`, optional code chip `e.code`, label `e.label`; undone edits have no undo button | Same window |
| Undo back to here / Undo button | Per edit when not undone: "Undo back to here ({e.after + 1})" when `e.after` else "Undo"; disabled while busy; title "Takes back this edit and the {e.after} made after ... | Same window |
| Undo the last one button | "Undo the last one", disabled when `!s.can_undo` or busy | Same window |
| Redo button | "Redo", disabled when `!s.can_redo` or busy | Same window |
| Close button | Big pick button "Close"; Escape or clicking beside also closes the window | Same window |

# Window: Question

| Control | What it says or does | Where |
|---|---|---|
| Question buttons | One big button per `dialog.buttons`: label `b.label`, style primary pick / danger / plain ghost, sends answer `b.answer` for `dialog.id`; Escape or click beside answers ... | Same window |
| Ask why (in "NHL 24 closed by itself", only once the TallCedar terminal was set up) | Plain "Ask why" beside OK: opens the terminal with what happened and the last 25 lines of the game's log, without names and paths, in its line, not sent | the question after a crash (0.2.0) |

# Window: Details

| Control | What it says or does | Where |
|---|---|---|
| Close button | Small "Close", closes the drawer (Esc also closes) | Same window |
