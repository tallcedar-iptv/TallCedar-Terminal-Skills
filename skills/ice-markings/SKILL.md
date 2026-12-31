---
name: ice-markings
description: Use when the player wants adverts on the ice or the ice itself changed. Not for the logo at center ice.
---

# Marks on the ice

Checked with Overtime 0.2.0, game version 1.60. The places and sizes were read from the untouched game.

## Inputs
Paths are from the repository's top.
- `skills/design-basics/SKILL.md`: how every design is started, drawn, looked at and handed over
- `knowledge/textures/rink.md`: the ice pictures

## Steps
1. Read both files above.
2. An advert: find it with `list_slots`, and tell the player that the same mark may be in many rinks.
3. Draw it see-through round the art, in the place the old one has.
4. The whole rink: change only colours. Draw over `original:`.
5. Draw, look and hand over as `design-basics` says.

## Done when
- Lines, circles and creases are where they were.
- The draft passes `check_design`, and the player knows where to apply it.

## Never
- Move a line.
