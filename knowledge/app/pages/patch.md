Made by `_tools/app_pages.py` from Overtime 0.2.0. Do not edit by hand; make it again.

# Page: Patch

| Control | What it says or does | Where |
|---|---|---|
| Saved roster list | Conditional r.rows.length > 0: each item shows roster name, optional problem text, optional "Saved {date}" | Patch Update card empty state, saved rosters list |
| Saved roster Open button | "Open" inside each saved roster row; the row itself also opens | Patch Update card empty state, Open |
| Go to Setup button | "Go to Setup" in the empty Roster update card | Patch Update card empty state, Go to Settings |
| Header Check again button | Conditional checked and step > 0: "Check again" or "Check for today's update" (u.file); title "Gets today's rosters and compares again" | Patch > Tools > Check again |
| Order stepper | Ordered list Check, Apply, Save; current step highlighted, earlier steps done | Patch Update card 1-2-3 order |
| Cancel button (running) | Conditional u.run.can_cancel: "Cancel" | Patch Update card main button while running |
| Apply button | When step is Apply and not running: "Apply {N} change(s)" | Patch Update card main button (Apply when changes are listed) |
| Check button | Otherwise, not running: "Check", "Check again" (plan exists) or "Check for today's update" (u.file) | Patch Update card main button (Update/Check) |
| Update & save button | "Update & save"; disabled busy or u.done; title one step check/apply/save with backup, hand changes stay for review | Patch > Update & save |
| Save this update as a file button | Conditional checked or u.can_save_file: "Save this update as a file"; title save the pages this check used for another roster, folder or PC | Patch > Tools > Save this update as a file |
| Save-update folder prompt | Conditional reply.type: window.prompt "The full path of a folder to save the update file:" | Patch > Tools > Save this update as a file prompt |
| Use an update file button | "Use an update file"; title open an update file saved by a check, also without internet | Patch > Tools > Use an update file |
| Use-update file path prompt | Conditional reply.type: window.prompt "The full path of the update file (.otroster):" | Patch > Tools > Use an update file prompt |
| Roster update Info button | "?" with label "What the roster update does"; popover title "The roster update" and sections How it goes, What to patch, Ratings Model, What it does not do | Patch > Choose what short note and row tooltips |
| Undo the update button | Conditional u.can_undo: "Undo the update"; title "Takes the whole update back" | Patch > Tools > Undo the update |
| Change it in Setup button | "Change it in Setup" | Page bar R2 Roster dropdown > Change in Settings |
| Save mode segmented | Options save.modes, value save.mode; disabled save.busy | Patch Update card Save as segmented |
| New roster name field | Conditional save.mode === 'new': placeholder "Name of the new roster", value save.name | Patch Update card Save as New name field |
| Save button | save.button.text; disabled when not save.button.enabled; title "Writes the roster, after a backup" | Patch Update card Save (white, Square) |
| Patch mode segmented | Conditional u.mode: options "Roster update" and "Roster + ratings" (with titles); value u.mode.ratings | Page bar L2 What to patch dropdown choices |
| Changed by you fold button | Conditional conflicts exist: chevron button, title "Fold" or "Show" | Patch > Tools > Changed by you |
| Changed by you list | Each conflict row: name, team tag (conditional x.team), text and optional reason | Window: Changed by you list (from Patch Tools) |
| Change it checkbox | Per conflict row: label "Change it", on = x.on, disabled busy | Window: Changed by you Change it (from Patch Tools) |
| Changes by club fold button | Chevron button, title "Fold" or "Show" | Patch Update card What will change list |
| Change kind chips | Conditional p.counts.length > 0: tags "{n} {kind}" per change kind | Patch Update card change kind chips |
| Club checkbox | Per club with total > 0: ticked when c.on > 0; title "Leave {name} as it is" or "Update {name}"; disabled busy | Patch Update card club checkboxes |
| Club name button | Club name with count "{on} of {total}" or total; sub c.text; title "{name}: {text}. Show each change"; opens club changes window | Patch Update card club name button |
| Ratings Model fold button | Conditional rating_counts present: chevron button, title "Fold" or "Show" | Patch > Tools > Ratings Model |
| See every player's overalls button | "See every NHL/AHL player's old and new overall"; opens Ratings Model window | Patch > Tools > See every NHL/AHL player's old and new overall |
| Parts of the update fold button | Chevron button, title "Fold" or "Show" | Patch > Choose what > Parts of the update |
| Part row Info button | "?" with title w.title and text "{sub} Source: {source}." | Patch > Choose what > Parts of the update > What each part does |
| Part row switch | Per part: on = w.on, label w.title, disabled busy or w.locked | Patch > Choose what > Parts of the update switches |
| To know fold button | Conditional u.failed or p.notes exist: chevron button, title "Fold" or "Show" | Patch > Choose what > Parts of the update > What each part does |
| Check ages button | "Check ages"; disabled when not u.can.check | Patch side column Check ages |
| Apply ages button | "Apply..."; disabled when not u.can.apply | Patch side column Apply... |
| Back to real birth dates button | "Back to real birth dates"; disabled when not u.can.back | Patch side column Back to real birth dates |
| Ages summary tags | Conditional report: "{n} players move" (or "player moves"), "Under 18 in a new Franchise: {now} now, {after} after" | Patch side column Franchise ages tags |
| Ages sample table | Conditional report.samples.length > 0: table columns Player, Franchise now, After, Real age | Patch side column Franchise ages sample table |
| Enable prospects update switch | "Enable prospects update"; on = u.enabled, disabled busy | Patch > Prospects > Enable prospects update |
| Prospects Info button | "?" with label "What the prospects update does"; popover "The prospects update" and sections What it adds, How it goes, Draft-board order, Drafted players, Your own ... | Patch > Prospects > Enable prospects update tooltip |
| Check prospects button | Conditional u.enabled: "Check prospects" or "Check again" when u.checked; disabled when not u.can.check | Patch > Prospects > Check prospects |
| Prospects Cancel button | Conditional u.enabled and u.can.cancel: "Cancel" | Patch > Prospects > Cancel prospects |
| Prospects Apply button | Conditional u.enabled: "Apply {N} change(s)"; disabled when not u.can.apply | Patch > Prospects > Apply N changes (prospects) |
| Undo prospects edit button | Conditional u.enabled: "Undo prospects edit"; disabled when not u.can.undo | Patch > Prospects > Undo prospects edit |
| Prospects Save this update as a file button | Conditional u.enabled and u.checked: "Save this update as a file" | Patch > Tools > Save this update as a file |
| Prospects Use an update file button | Conditional u.enabled: "Use an update file" | Patch > Tools > Use an update file |
| Order real prospects checkbox | Conditional u.enabled: "Order real prospects by public rankings"; on = !!b.order, disabled busy | Patch > Prospects > Order real prospects by public rankings |
| Order help Info button | "?" with label "What ordering by public rankings does" and reordering explanation | Patch > Prospects > Prospects help note |
| Make first-rounders surer checkbox | "Make the strongest first-rounders surer"; on = !!b.certainty, disabled busy or not b.order | Patch > Prospects > Make the strongest first-rounders surer |
| Surer help Info button | "?" with label "What making first-rounders surer does" and up-to-32-players explanation | Patch > Prospects > Prospects help note |
| Keep drafted players checkbox | "Keep drafted players with their NHL club"; on = !!b.rights, disabled busy | Patch > Prospects > Keep drafted players with their NHL club |
| Rights help Info button | "?" with label "What keeping drafted players with their club does" and rights explanation | Patch > Prospects > Prospects help note |
| Add/Change CSV folder button | "Add a CSV folder" or "Change CSV folder"; disabled busy | Patch > Prospects > Add/Change CSV folder |
| CSV folder path prompt | Conditional reply.type: window.prompt "The full path of your prospects CSV folder (with prospects.csv):" | Patch > Prospects > Add/Change CSV folder prompt |
| Stop using it button | Conditional u.csv_folder: "Stop using it"; disabled busy | Patch > Prospects > Stop using it |
| Save CSV templates button | "Save CSV templates"; disabled busy | Patch > Prospects > Save CSV templates |
| Templates folder prompt | Conditional reply.type: window.prompt "The full path of an empty folder for the templates:" | Patch > Prospects > Save CSV templates prompt |
| Prospects summary tags | Conditional u.checked: tags "{n} new", "{n} updated", "{n} already up to date", "{n} skipped"; conditional meta.board tag "{n} ordered by public rankings", "{n} surer ... | Patch > Prospects > Prospects summary tags |
| Prospect classes list | Conditional u.checked and u.classes: "{year} draft (game {game_year}): {add} new, {update} updated, {same} already up to date, {skip} skipped" per class | Patch > Prospects > Draft classes fold |
| Prospects to add/update fold | Conditional u.changes.length > 0: details summary "Prospects to add or update ({n})" or add/update variant, open by default; rows show action tag, name, position, team, ... | Patch > Prospects > Prospects change list |
| Skipped prospects fold | Conditional u.skipped.length > 0: details summary "Skipped ({n})"; rows show name or "(unknown)" and reason or text | Patch > Prospects > Skipped fold |
| Game builds Check button | Card aside: "Check"; title "Asks GitHub for the newest versions"; disabled s.busy | Patch side column Check builds |
| Build row | Per build: name, installed version or "version unknown" (title folder), state sub line with newest version/date or release date, tone class | Patch side column build row |
| What is new button | Conditional b.notes: "What is new"; opens patch notes window | Patch > Tools > What is new in <build> |
| Versions button | Conditional b.notes: "Versions..."; title "Every version on GitHub: install an older one if a newer one does not work"; disabled while running | Patch > Tools > Versions for <build>... |
| Build Cancel button | Conditional running build and s.run.can_cancel: "Cancel" | Patch side column build Cancel |
| Update to newest button | Conditional b.can_update and not running: "Update to {newest}"; title "Replaces the program files only. Your game, saves, settings and controls stay." | Patch side column Update to <newest> |
| Roll back button | Conditional b.rollback and not running: "Roll back to {version or 'the one before'}"; title "Replaced {when}" | Patch > Tools > Roll back <build> |
| Daily auto-check switch | "Check once a day when I open Patch"; on = s.auto | Patch > Tools > Check once a day |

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
