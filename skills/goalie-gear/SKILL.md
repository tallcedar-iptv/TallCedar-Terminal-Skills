---
name: goalie-gear
description: Use when the player wants goalie pads, a blocker, a trapper or a goalie stick changed.
---

# Goalie gear

Checked with Overtime 0.2.0, game version 1.60. The places and sizes were read from the untouched game.

## Inputs
Paths are from the repository's top.
- `skills/design-basics/SKILL.md`: how every design is started, drawn, looked at and handed over
- `knowledge/textures/gear.md`: the pad, blocker and trapper sheets

## Steps
1. Read both files above.
2. Take what the player asked for. If they said "goalie gear" or "the set": pads, trapper left and right, blocker left and right, stick. Six slots.
3. To make gear darker or another strong colour, lay see-through colour over `original:`, so seams and wear stay. To make dark gear light, that gives grey: put a `feColorMatrix` filter with `color-interpolation-filters="sRGB"` on `original:` that takes its colour out and lifts it, then paint the new shapes over it.
4. Old brand marks and emblems: cover each one, or name to the player what is left.
   Pads: draw one half and mirror it. Turn letters so that they read as in the original.
5. Draw, look and hand over as `design-basics` says.

## Done when
- Left and right match, and seams can still be seen.
- The draft passes `check_design`, and the player knows where to apply it.

## Never
- Change the `_recolor` layers.
