Made by `_tools/app_pages.py` from Overtime 0.2.1. Do not edit by hand; make it again.

# Page: Suite - Tuner

| Control | What it says or does | Where |
|---|---|---|
| Help me tune (only once the TallCedar terminal was set up) | Small quiet "Help me tune" in the card's head: opens the terminal with the changed settings in its line, not sent; nothing of it shows otherwise | Tuner card head (0.2.0) |
| Presets header (condition u.presets) | "▾ Presets" / "▸ Presets"; subtitle "N of M on" or "groups of settings that others have played with"; toggles fold | Same page (second look) |
| Preset row (list, condition presets open) | `p.name`, `p.about`, "From {by} · {count} setting(s)", ", {left} not in this game", "· {part} on" | Same page (second look) |
| Preset Take out (condition p.part > 0) | "Take out"; title "Takes this preset's settings off the page" | Same page (second look) |
| Preset toggle | Label `p.name`; disabled when busy or no count | Same page (second look) |
| Tuner search field | Placeholder "Search in your own words: stick reach, tired goalies..."; aria-label "Search the settings" | Same page (second look) |
| Changed only toggle | "Changed only" | Same page (second look) |
| Group list | "All" with total count, then group buttons with labels and counts (groups with count > 0 or selected) | Same page (second look) |
| Tuner Try again (condition failed) | "Try again" | Same page (second look) |
| Tuner row (per setting) | `row.words` bold; line "{name} · Game: {own} · range {lo} to {hi} · not applied yet"; `row.about`; changed row highlighted | Same page (second look) |
| Tuner row bool toggle (condition kind bool) | Label `row.words`; on/off | Same page (second look) |
| Tuner row slider (condition kind not bool) | Range input aria-label `row.words`; min lo, max hi, step computed | Same page (second look) |
| Tuner row number box (condition kind not bool) | Number input aria-label "{words}, a number" | Same page (second look) |
| Tuner row Reset (condition row.changed) | "Reset"; title "Back to the game's own value: {own}" | Same page (second look) |
| Look in all groups (condition empty with group and res.all > 0) | "Look in all groups ({res.all})" | Same page (second look) |
| Pagination (condition total > limit) | Previous button, "{offset+1} to {end} of {total}", Next button | Same page (second look) |
| Tuner path typed field (condition typing) | Placeholder "Full path to a folder" (save) or "Full path to a tuning file (.json)" (load) | Same page (second look) |
| Tuner Use this path | "Use this path" | Same page (second look) |
| Tuner typed Close | "Close" | Same page (second look) |
| Load… | "Load…"; title "Loads a tuning file that you or another player saved" | Same page (second look) |
| Save… | "Save…"; title "Saves your changes as a small file to share: names and values only" | Same page (second look) |
| Reset all | "Reset all" with " ({n})" when changed | Same page (second look) |
| Apply | "Apply" (primary) with " ({n})" when changed | Same page (second look) |
