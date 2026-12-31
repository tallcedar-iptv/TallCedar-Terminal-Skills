---
name: rink-boards
description: Use when the player wants the adverts on the boards round the rink changed.
---

# The boards

Checked with Overtime 0.2.0, game version 1.60. The places and sizes were read from the untouched game.

## Inputs
Paths are from the repository's top.
- `skills/design-basics/SKILL.md`: how every design is started, drawn, looked at and handed over
- `knowledge/textures/rink.md`: the board pictures

## Steps
1. Read both files above.
2. Find an advert by its name, `boards_ads_decal_<maker>`. If the player names none, take one that `slot_info` says is 1024 wide and say which. One picture is used in many rinks, and which ones is not known: say so.
3. Look at the original: some decals show one advert over the whole picture, others show it three times at equal distances. Keep that number.
4. Keep the original's ground. Mostly it is near-white, some adverts have a coloured panel.
5. Draw, look and hand over as `design-basics` says.

## Done when
- The advert repeats as often as in the original and keeps clear of the edges.
- The draft passes `check_design`, and the player knows where to apply it.

## Never
- Stretch a logo to fill the long picture.
