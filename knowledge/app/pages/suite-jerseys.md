Made by `_tools/app_pages.py` from Overtime 0.2.1. Do not edit by hand; make it again.

# Page: Suite - Jerseys

| Control | What it says or does | Where |
|---|---|---|
| Read the game's jerseys (condition state idle and game) | "Read the game's jerseys" (primary) | Same page (second look) |
| Go to Setup (condition idle and no game) | "Go to Setup" | Same page (second look) |
| Try again (condition error) | "Try again" | Same page (second look) |
| Open Suite settings (condition error) | "Open Suite settings" | Same page (second look) |
| Search teams field | Placeholder "Search teams"; aria-label "Search teams" | Same page (second look) |
| League filter select | "All leagues" or league names with "(N new)" | Same page (second look) |
| Unused button | "Unused" with `u.unused` count; aria-pressed when active | Same page (second look) |
| Team list | Team button per team: name and "{n} new" when new; selected marked | Same page (second look) |
| Read again | "Read again"; title "Reads the list of jerseys from the game again." | Same page (second look) |
| Jersey cards | Card per jersey: thumbnail or "no picture", `j.title`, `j.sub`; click picks jersey | Same page (second look) |
| Jersey Add checkbox (condition j.status is new) | "Add" or "Always added" (fixed home/away); title when fixed "A home or away jersey always comes in: a team must never be without one." | Same page (second look) |
| 3D view Front / Side / Back | "Front", "Side", "Back" (disabled until model ready; sets view angle) | Same page (second look) |
| Name and number toggle (condition JerseyView ready and has letters) | "Name and number" (default on) | Same page (second look) |
| Add to a team… | "Add to a team…" (primary); disabled without roster/problem or busy; title `picked.why` or "Open a roster on Setup first." | Same page (second look) |
| Design your own… | "Design your own…" beside "Add to a team…": opens the Jersey Studio on the picked jersey | same page (0.2.0) |
| Start or go on | Jersey Studio: a name and a first pattern, or one of your designs of this make | same page (0.2.0) |
| Delete a design | "Delete", then "Delete for good" | same page (0.2.0) |
| Layers | Stripe, Part, Picture; Up, Down, Remove; Undo, Redo. The design is kept as you go | same page (0.2.0) |
| Picture… | "Picture…": a picture of yours on the chest, the shoulders or anywhere | same page (0.2.0) |
| Layer and colours | Place, height in cm, width, edge; colours for home, away and third; name and number colours. A slider goes down and up by drag on its bar, a click left or right of its ... | same page (0.2.0) |
| Pants, socks and helmet | "Paint them too", Pants and Socks colour, "Stripes from the sleeves", "Crest on the helmet"; a part left alone stays the team's | same page (0.2.0) |
| Name lower, Number lower, Digits closer | Three sliders under Name and numbers; -6 to 10 cm, 0 to 40% | same page (0.2.0) |
| Hard to see | "{Look} and {look} look alike." for the first two looks whose main colours are close (Home and away, Home and third, Away and third) and "The numbers are hard to read on ... | same page (0.2.0) |
| Use it… | "Use it…" (primary): a draft with the finished pictures opens in Drafts; the game changes only from there | same page (0.2.0) |
| Remove from this team (condition status own) | "Remove from this team" | Same page (second look) |
| Picture row (main file) | Thumbnail or "no picture", `f.label`, `f.size`, "Replaced" tag when changed; title `f.slot` | Same page (second look) |
| Picture Replace | "Replace"; title `f.why` or write_problem or "Put your own picture into the game" | Same page (second look) |
| Picture Export | "Export"; title "Save this picture as a file" | Same page (second look) |
| Picture Restore (condition f.changed) | "Restore"; title write_problem or "Put the old picture back" | Same page (second look) |
| More files fold (condition more than main files) | Summary "More files ({n})" with remaining picture rows inside | Same page (second look) |
| Open in Textures | "Open in Textures"; title "The Textures page with only this jersey's files"; may also trigger texture scan when needed | Same page (second look) |
| Go to Setup (no roster bar) | "Go to Setup" | Same page (second look) |
| Add ticked jerseys (N) (condition total.new > 0) | "Add ticked jerseys ({u.ticked})" (primary); title "Only the new jerseys of {shown.name}" | Same page (second look) |
| Add all teams' new jerseys (N) (condition total.new > 0) | "Add all teams' new jerseys ({total.ticked})"; title "The new jerseys of every team, without the ones you unticked" | Same page (second look) |
| Match the game's jerseys (condition total.new 0 and old) | "Match the game's jerseys" (primary); title "Copies the installed game's whole jersey list into the open roster" | Same page (second look) |
| Go to Mods (condition total.new 0 and not old) | "Go to Mods" (navigates to Mods) | Same page (second look) |
| Go to Roster | "Go to Roster" (navigates to Roster) | Same page (second look) |

# Window: Add this jersey to a team

| Control | What it says or does | Where |
|---|---|---|
| League select | League options from `u.teams` leagues; changes team to first of league | Same window |
| Team select | Team options in chosen league: `t.name` | Same window |
| Add it as select | Options from `u.names` (jersey kinds, default id 2) | Same window |
| It is a light jersey | Checkbox "It is a light jersey"; default `jersey.light` | Same window |
| Add | "Add" (primary) | Same window |
| Cancel | "Cancel" | Same window |

# Window: Suite path/save dialog

| Control | What it says or does | Where |
|---|---|---|
| Update path field (Game page, condition pickKind after suite_update_pick) | Placeholder "Full path to the US 1.60 .pkg" or "Full path to the extracted game-UPDATE folder" | Same window |
| Update path Use this path | "Use this path" | Same window |
| Update path Close | "Close" | Same window |
| Settings path field (Settings page, condition typing; Oodle or style folder) | Placeholder "Full path to oo2core_9_win64.dll" or "Full path to the folder" | Same window |
| Settings path Use this path | "Use this path" | Same window |
| Settings path Close | "Close" | Same window |
| Texture export folder field (Textures page, condition exportTyping) | Placeholder "Full path to an existing folder" | Same window |
| Texture export confirm | "Export to this folder" | Same window |
| Texture export Close | "Close" | Same window |
| Texture replacement picture field (Textures page, condition replTyping) | Placeholder "Full path to a PNG, DDS, BMP or TGA picture"; aria-label "Full path to a replacement picture" | Same window |
| Texture replacement confirm | "Use this picture" | Same window |
| Texture replacement Close | "Close" | Same window |
| Jersey picture path field (Jerseys page, condition typing) | Placeholder "Path of your picture" (replace) or "Folder to save it in" (export) | Same window |
| Jersey picture confirm | "Use" | Same window |
| Jersey picture Cancel | "Cancel" | Same window |
| Center ice picture path field (Center Ice page, condition fileTyping) | Placeholder "Full path to a PNG, JPG, JPEG, DDS, TGA or BMP picture"; aria-label "Full path to a center ice picture" | Same window |
| Center ice picture confirm | "Use this picture" | Same window |
| Center ice picture Close | "Close" | Same window |
| Scorebug pack path field (Scorebug page, condition packTyping) | Placeholder "Full path to a .nhl24bug pack" | Same window |
| Scorebug pack confirm | "Import this pack" | Same window |
| Scorebug pack Close | "Close" | Same window |
| Scorebug export folder field (Scorebug page, condition expTyping) | Placeholder "Full path to an existing folder" | Same window |
| Scorebug export confirm | "Export to this folder" | Same window |
| Scorebug export Close | "Close" | Same window |
| Database file path field (Teams & DB page, condition fileTyping) | Placeholder "Full path to a .db file" | Same window |
| Database file confirm | "Open this file" | Same window |
| Database file Close | "Close" | Same window |
| Meta XML path field (Teams & DB page, condition metaTyping) | Placeholder "Full path to nhl_game-meta.xml"; aria-label "Full path to nhl_game-meta.xml" | Same window |
| Meta XML confirm | "Use this file" | Same window |
| Meta XML Close | "Close" | Same window |
| CSV folder field (Teams & DB page, condition csvMode) | Placeholder "Full path to an existing folder" | Same window |
| CSV confirm | "Export to this folder" or "Import this folder" | Same window |
| CSV Close | "Close" | Same window |
| Team picture folder/path field (Teams view, condition asking) | Placeholder "Full path of the folder" or "Full path of the picture" | Same window |
| Team picture confirm | "Use this path" | Same window |
| Team picture Close | "Close" | Same window |
| Tuner save/load path field (Tuner page, condition typing) | Placeholder "Full path to a folder" (save) or "Full path to a tuning file (.json)" (load) | Same window |
| Tuner path confirm | "Use this path" | Same window |
| Tuner path Close | "Close" | Same window |
| Package folder path field (Package page, condition FolderRow typing) | Placeholder "Full path to the folder"; aria-label "{label} full path" | Same window |
| Package folder confirm | "Use this path" | Same window |
| Package folder Close | "Close" | Same window |
| Package inspect path field (Package page, condition inspectTyping) | Placeholder "Full path to a .cimspkg package" | Same window |
| Package inspect confirm | "Inspect this package" | Same window |
| Package inspect Close | "Close" | Same window |
