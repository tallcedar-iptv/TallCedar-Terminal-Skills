Made by `_tools/app_pages.py` from Overtime 0.2.0. Do not edit by hand; make it again.

# Page: Suite - Center Ice

| Control | What it says or does | Where |
|---|---|---|
| Slot select | Options from `u.slots` (slot 0-33 labels) | Same page (second look) |
| Link field | Label "Link"; placeholder `u.link_placeholder` or "Paste the arena's TheFaceoff.net link"; aria-label "TheFaceoff.net link" | Same page (second look) |
| Fetch from TheFaceoff.net | "Fetch from TheFaceoff.net" (primary); title "Fetches one picture from TheFaceoff.net into the local cache (personal use only)." | Same page (second look) |
| From file… | "From file…" | Same page (second look) |
| Rebuild result (condition u.can.build) | "Rebuild result" | Same page (second look) |
| Center ice file typed field (condition fileTyping) | Placeholder "Full path to a PNG, JPG, JPEG, DDS, TGA or BMP picture"; aria-label "Full path to a center ice picture" | Same page (second look) |
| Use this picture | "Use this picture" | Same page (second look) |
| Center ice file typed Close | "Close" | Same page (second look) |
| Read stock slot (condition !stock.loaded) | "Read stock slot" | Same page (second look) |
| Apply to this game | "Apply to this game" (primary); title `u.write_problem` or "Writes the result into the game after a backup and reads it back. The game must be closed." | Same page (second look) |
| Verify all vs template | "Verify all vs template"; title "Reads every center ice slot in the game and checks it against the template guides. Nothing is written." | Same page (second look) |
| Export PNG… | "Export PNG…" | Same page (second look) |
| Undo last change | "Undo last change"; title "Puts the game files back from Overtime's backup" | Same page (second look) |
| Verify log lines (condition verify.lines) | One line per entry in `verify.lines` | Same page (second look) |
