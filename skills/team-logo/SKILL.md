---
name: team-logo
description: Use when the player wants a team's logo changed in menus, in the score or on cards, or asks about a crest.
---

# A team's logo

Checked with Overtime 0.2.0, game version 1.60. The places and sizes were read from the untouched game.

## Inputs
Paths are from the repository's top.
- `skills/design-basics/SKILL.md`: how every design is started, drawn, looked at and handed over
- `knowledge/textures/logos-and-menus.md`: where one logo is, in which sizes and looks

## Steps
1. Read both files above.
2. Ask for a logo file. Without one, design from their words.
3. Make one drawing, then use it for each size. Start with `extrasmall`, `small`, `medium`, `large` and the two glossy ones: six slots. "Everywhere" is all of the team's slots under `teamlogos`, 14 to 23 of them.
4. Very small sizes need fewer details: drop thin lines and small words at 128 and below.
5. One-colour versions show only the shape. Look at the original's colour and use that.
6. More than ten slots do not fit in one design. Make a second and third: the cards, then the tilted (`stylized`) and rare ones. Rare cards keep their bronze, silver and gold.
   `hutcardplayoffs` is a Stanley Cup badge with a small team logo in it, and `hutcardfreeagency` a tile with the team's name: change only the logo, the name and the colours there.
7. Draw, look and hand over as `design-basics` says.

## Done when
- Every size shows the same logo, with a see-through background where the original has one.
- The draft passes `check_design`, and the player knows where to apply it.

## Never
- Try to draw a crest of the create zone in full colour. Say why it cannot work.
