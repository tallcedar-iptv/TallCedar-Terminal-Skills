---
name: helmets-and-masks
description: Use when the player wants a helmet, a helmet logo or a goalie mask changed.
---

# Helmets and masks

Checked with Overtime 0.2.0, game version 1.60. The places and sizes were read from the untouched game.

## Inputs
Paths are from the repository's top.
- `skills/design-basics/SKILL.md`: how every design is started, drawn, looked at and handed over
- `knowledge/textures/gear.md`: how shells are laid flat

## Steps
1. Read both files above.
2. A helmet for one team: change that team's `helmetlogo_...`, not the shell. The shell's picture is shared by all teams: say so before you touch it. Its colours belong to each outfit (`gear_colours`).
3. A mask: `list_slots` with `goalie_helmet` lists them by maker's model and number, and nothing says which goalie wears which. If the player names none, take one, say its name, and say that you cannot tell who wears it.
4. Look at the original first: models differ. Some have one large face opening with the chin below it, older ones only many small holes. Keep the openings, the holes and the padding: lay `original:` over your art there with a `clipPath`, because holes that are painted black are not see-through and `keep_see_through` misses them. Large art goes on the two sides.
5. Shapes near the edge get stretched on the round shell. Keep faces and letters away from it.
6. Draw, look and hand over as `design-basics` says.

## Done when
- Opening, holes and padding are as before.
- The draft passes `check_design`, and the player knows where to apply it.

## Never
- Say which goalie will wear a mask.
