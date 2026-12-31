Made by `_tools/app_pages.py` from Overtime 0.2.0. Do not edit by hand; make it again.

# Page: Suite - Scorebug

| Control | What it says or does | Where |
|---|---|---|
| Style select | Options from `u.styles` (EA default, ESPN+, NHL on Prime Video style ids/names) | Same page (second look) |
| Reset to defaults | "Reset to defaults" | Same page (second look) |
| Import pack… | "Import pack…" | Same page (second look) |
| Export pack… | "Export pack…" | Same page (second look) |
| Read from game | "Read from game" | Same page (second look) |
| Write to game / Restore EA default / Write it again | "Write to game" (primary); "Restore EA default" when style is EA; "Write it again" when an older custom write matches; titles describe backup and game closed | Same page (second look) |
| Pack typed field (condition packTyping) | Placeholder "Full path to a .nhl24bug pack"; aria-label "Full path to a .nhl24bug pack" | Same page (second look) |
| Import this pack | "Import this pack" | Same page (second look) |
| Pack typed Close | "Close" | Same page (second look) |
| Export typed field (condition expTyping) | Placeholder "Full path to an existing folder" | Same page (second look) |
| Export to this folder | "Export to this folder" | Same page (second look) |
| Export typed Close | "Close" | Same page (second look) |
| Power play checkbox | "Power play" | Same page (second look) |
| Penalty kill checkbox | "Penalty kill" | Same page (second look) |
| Shots checkbox | "Shots" | Same page (second look) |
| Player info checkbox | "Player info" | Same page (second look) |
| Goal checkbox | "Goal" | Same page (second look) |
| Message checkbox | "Message" | Same page (second look) |
| Animate checkbox | "Animate" | Same page (second look) |
| Whole screen checkbox | "Whole screen" | Same page (second look) |
| Dark background checkbox | "Dark background" | Same page (second look) |
| Away team select | Team options "{abbr} — {name}" or abbr | Same page (second look) |
| Away score field | TextField aria-label "Away score" | Same page (second look) |
| Home team select | Team options "{abbr} — {name}" or abbr | Same page (second look) |
| Home score field | TextField aria-label "Home score" | Same page (second look) |
| Period field | TextField aria-label "Period" | Same page (second look) |
| Clock field | TextField aria-label "Clock" | Same page (second look) |
| Setting group folds (condition not EA) | `<details>` per settings group, summary is group name; first group open by default; items are SettingRow | Same page (second look) |
| Setting row control: Flag (per Flag item) | Checkbox checked when value is 1; aria-label `item.label` | Same page (second look) |
| Setting row control: Colour (per Colour item) | TextField value placeholder "RRGGBB" with colour swatch | Same page (second look) |
| Setting row control: text (other items) | TextField value; aria-label `item.label` | Same page (second look) |
| Setting reset (condition item.changed) | "↺"; title "Default" | Same page (second look) |
| Colour row (per team) | Team abbr, primary colour TextField placeholder "RRGGBB", swatch, secondary colour TextField, swatch | Same page (second look) |
| Style template path | PathText `template.path` when not EA; unset "EA default uses no style movie file." or "No style movie file needs to be picked: Overtime finds it automatically." | Same page (second look) |
