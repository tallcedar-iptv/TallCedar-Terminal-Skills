Made by `_tools/app_pages.py` from Overtime 0.2.1. Do not edit by hand; make it again.

# Page: Suite - Textures

| Control | What it says or does | Where |
|---|---|---|
| Scan again (condition scan.state is ready, card aside) | "Scan again"; title "Reads the list of textures from the game again." | Same page (second look) |
| Open Suite settings (condition Oodle skipped) | "Open Suite settings" | Same page (second look) |
| Scan the game's textures (condition scan.state idle) | "Scan the game's textures" (primary) | Same page (second look) |
| Try scanning again (condition scan.state error) | "Try scanning again" | Same page (second look) |
| Texture search field | Placeholder "Search in {where}" or "Search all textures"; aria-label "Search textures (words, part*, kind:texturearray)" | Same page (second look) |
| Show technical maps | "Show technical maps"; tooltip "Also list the helper pictures the game uses for shine and shape (normal, coeff, mask, roughness)." | Same page (second look) |
| Breadcrumb: All textures | "All textures" | Same page (second look) |
| Breadcrumb: category (condition filt.cat) | `{catName}` | Same page (second look) |
| All teams | "All teams" | Same page (second look) |
| Team buttons (list) | One per facet team: label and count; selected marked | Same page (second look) |
| Team suggestions group (condition searching and res.suggest non-empty) | "Team:" + button per suggested team with title "Everything of {label} that matches \"{text}\"" | Same page (second look) |
| Narrow-down chips (condition chips present) | "All" (when in a category) + group or category chip buttons with labels and counts | Same page (second look) |
| Try again (condition failed) | "Try again" | Same page (second look) |
| Category tiles (condition tiles and fresh) | Tile per category: preview pictures, label, count; click opens category | Same page (second look) |
| Texture pictures grid | Picture tile per row: thumbnail (or "no picture" / size and format fallback), `label` or file leaf, file leaf; title is `row.slot`; selected state | Same page (second look) |
| Search everything / Show everything (condition empty and team or cat set) | "Search everything" when searching else "Show everything" | Same page (second look) |
| Show more (condition rows < total) | "Loading…" or "Show {n} more" | Same page (second look) |
| Selected slot path | PathText `picked.slot`; unset "No texture slot." | Same page (second look) |
| Layer field (condition picked.slices > 1) | Label "Layer"; Select options "Whole texture (layer 0)" and "Layer {i}" | Same page (second look) |
| Design it yourself | "Design it yourself": a folder with this picture opens, to paint on | same page (0.2.0) |
| Export PNG… | "Export PNG…" | Same page (second look) |
| Export folder typed field (condition exportTyping) | Placeholder "Full path to an existing folder" | Same page (second look) |
| Export to this folder | "Export to this folder" | Same page (second look) |
| Export typed Close | "Close" | Same page (second look) |
| Replacement picture field | Label "Replacement picture"; PathText `replacement.path`; unset "No replacement picked." | Same page (second look) |
| Choose replacement… | "Choose replacement…" | Same page (second look) |
| Replacement Clear | "Clear" | Same page (second look) |
| Replacement typed field (condition replTyping) | Placeholder "Full path to a PNG, DDS, BMP or TGA picture" | Same page (second look) |
| Use this picture | "Use this picture" | Same page (second look) |
| Replacement typed Close | "Close" | Same page (second look) |
| Mod name field | Label "Mod name"; TextField placeholder "Texture replacements"; aria-label "Texture mod name (defaults to Texture replacements)" | Same page (second look) |
| Add to mod list | "Add to mod list" (primary); disabled when no replacement or busy | Same page (second look) |
