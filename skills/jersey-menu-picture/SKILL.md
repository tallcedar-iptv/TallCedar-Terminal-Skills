---
name: jersey-menu-picture
description: Use when the jersey picture shown in the menus should match a changed jersey. Not for the jersey worn on the ice.
---

# The jersey picture in the menus

Checked with Overtime 0.2.0, game version 1.60. The places and sizes were read from the untouched game.

## Inputs
Paths are from the repository's top.
- `skills/design-basics/SKILL.md`: how every design is started, drawn, looked at and handed over
- `knowledge/textures/logos-and-menus.md`: the menu pictures

## Steps
1. Read both files above.
2. Find the slot by team and jersey with `list_slots`, and compare its `preview` with the jersey to be sure it is that one.
3. Draw over `original:` with see-through shapes, so its folds and shadows stay, and use `keep_see_through`.
4. Take the colours from the jersey draft.
5. If the new design is very different from the old one, say that a drawn copy of a 3D picture will look flat.
6. Draw, look and hand over as `design-basics` says.

## Done when
- The outline is the old one and the colours are the jersey's.
- The draft passes `check_design`, and the player knows where to apply it.

## Never
- Change the outline.
