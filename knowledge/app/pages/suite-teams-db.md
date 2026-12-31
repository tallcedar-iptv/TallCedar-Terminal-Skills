Made by `_tools/app_pages.py` from Overtime 0.2.0. Do not edit by hand; make it again.

# Page: Suite - Teams & DB

| Control | What it says or does | Where |
|---|---|---|
| View switch | Segmented "Teams" / "Database" (remembered while app open) | Same page (second look) |
| Database source path | PathText `source.path`; unset "No database open." | Same page (second look) |
| Game database select | Options nhl_game, initial_experience, entry_draft, expansion_draft, threes_campaign | Same page (second look) |
| Open game database | "Open game database"; title "Open one of the five game roster databases from the game files" | Same page (second look) |
| Open .db file… | "Open .db file…" | Same page (second look) |
| Close database (condition source.kind not none) | "Close" | Same page (second look) |
| .db file typed field (condition fileTyping) | Placeholder "Full path to a .db file" | Same page (second look) |
| Open this file | "Open this file" | Same page (second look) |
| .db typed Close | "Close" | Same page (second look) |
| Metadata path | PathText `u.meta.path`; unset "No nhl_game-meta.xml picked: fields show their 4-letter names." | Same page (second look) |
| Pick meta XML… | "Pick meta XML…" | Same page (second look) |
| Meta XML typed field (condition metaTyping) | Placeholder "Full path to nhl_game-meta.xml" | Same page (second look) |
| Use this file | "Use this file" | Same page (second look) |
| Meta typed Close | "Close" | Same page (second look) |
| Table filter field | Label "Table filter"; TextField placeholder "Filter tables or rows"; aria-label "Filter tables or rows" | Same page (second look) |
| Tables list | Button per table: "{tag} · {name}" and tag "{used}/{slots}"; selected table marked | Same page (second look) |
| Table row list | Button per row: "#{index}" and first two cells joined with " · "; selected row marked | Same page (second look) |
| Row field readonly value (condition f.readonly) | Code displaying cell value | Same page (second look) |
| Row field editable value (condition not readonly) | TextField value with aria-label `f.name` | Same page (second look) |
| Export CSV… | "Export CSV…" | Same page (second look) |
| Import CSV… | "Import CSV…" | Same page (second look) |
| Revert | "Revert" | Same page (second look) |
| Save… | "Save…" (primary); title "Writes the edits after a backup; in-game saves keep the same size and need the game closed" | Same page (second look) |
| Copy roster tables to the other four (condition can.copy_five) | "Copy roster tables to the other four" | Same page (second look) |
| CSV typed field (condition csvMode) | Placeholder "Full path to an existing folder" | Same page (second look) |
| CSV confirm button | "Export to this folder" or "Import this folder" | Same page (second look) |
| CSV typed Close | "Close" | Same page (second look) |
| Team Read again aside (condition ready, card aside) | "Read again"; title "Reads the teams from the game again." | Same page (second look) |
| Read the game's teams (condition state idle and game) | "Read the game's teams" (primary) | Same page (second look) |
| Teams Go to Setup (condition idle and no game) | "Go to Setup" | Same page (second look) |
| Teams stale Read again (condition stale auto-read allowed) | "Read again" (primary) | Same page (second look) |
| Teams Try again (condition error) | "Try again" | Same page (second look) |
| Teams Open Suite settings (condition error) | "Open Suite settings" | Same page (second look) |
| League select (condition ready) | Options from teams leagues (league_name), title "League"; disabled while searching | Same page (second look) |
| Search all teams field (condition ready) | Placeholder "Search all teams"; aria-label "Search all teams" | Same page (second look) |
| Team list (condition ready) | Team button per team: name; selected marked | Same page (second look) |
| Team picture grid (condition ready) | Picture button per picture: thumbnail or "no picture", title, size "{w} × {h}", "changed" when mine; title attr is file name; selected marked | Same page (second look) |
| Replace… | "Replace…" (primary); title "Puts a picture of yours in the game. The game must be closed." | Same page (second look) |
| Design it yourself | "Design it yourself": a folder with this picture opens, to paint on | same page (0.2.0) |
| Design them all | "Design them all": a folder with every picture of the team opens | same page (0.2.0) |
| Design with AI (only once the TallCedar terminal was set up) | Small quiet "Design with AI" beside "Design them all": opens the terminal with the team, its colours and the picked picture in its line, not sent; nothing of it shows ... | same card head (0.2.0) |
| Export… | "Export…"; title "Saves this picture as a PNG file" | Same page (second look) |
| Restore | "Restore"; disabled unless mine; title "Brings back the picture from before your changes" or "You have not changed this picture" | Same page (second look) |
| Open Center Ice (condition p.ice not null) | "Open Center Ice"; title "Finds or lays out a center ice picture and shows it before it goes in" | Same page (second look) |
| PathAsk field (condition asking) | Placeholder "Full path of the folder" (export) or "Full path of the picture" (replace) | Same page (second look) |
| PathAsk Use this path | "Use this path" | Same page (second look) |
| PathAsk Close | "Close" | Same page (second look) |
| Colour row (per colour) | Native colour input, `c.label`, and text field "six letters and numbers"; aria-label "{group}: {label}" | Same page (second look) |
| Save colours | "Save colours" (primary); title "Writes these colours into the game's own database. The game must be closed." | Same page (second look) |
| Put back | "Put back" (resets unsaved typed colours) | Same page (second look) |
