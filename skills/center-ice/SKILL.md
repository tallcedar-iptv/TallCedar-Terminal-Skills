---
name: center-ice
description: Use when the player wants the logo at center ice changed.
---

# Center ice

Checked with Overtime 0.2.0, game version 1.60. The places and sizes were read from the untouched game.

## Inputs
Paths are from the repository's top.
- `skills/design-basics/SKILL.md`: how every design is started, drawn, looked at and handed over
- `knowledge/textures/rink.md`: the center ice picture: ring, strip and size

## Steps
1. Read both files above.
2. If the player has a finished logo file and wants it as it is, say that Overtime's own Center ice page does that without help. For everything else, make a draft: a photo of a logo, a new idea, other colours.
3. Keep the ring: draw it at centre 0.50, 0.50 with 0.75 across, as a thin line, 1 part in 150 of the width, in the team's dark colour. Nothing of the old art stays: names of arenas and sponsors outside the ring go too, unless the player wants them.
4. Place the art inside the ring, upright, centred, not touching it. Key parts, such as a tower tip or a face, must not lie on the middle line.
5. **Keep the strip from 0.482 to 0.517 of the width empty, from top to bottom;** the ring is broken there too. In SVG: draw the art twice, with a `clipPath` for each half. If something in the middle would be lost, a letter, a face, crossing sticks, move the two halves apart by 0.018 each way instead of cutting. Words: put the gap between two letters or two words.
6. Use strong, dark colours. White art needs a coloured edge, because the ice is white.
7. Look at the preview once more: the strip must be empty. From a photo, its old backing box and grey fringe must be gone: look at the edge
   up close (`design-basics`) over ice white, `#f4f7fa`.
8. Draw, look and hand over as `design-basics` says.

## Done when
- The strip is empty, the ring is in its place and broken only by the strip, the art is upright.
- The draft passes `check_design`, and the player knows where to apply it.

## Never
- Fill the background outside the art. It must be see-through. A round badge with a filled middle is art.
- Use `keep_see_through` for a new logo: it would be cut to the old logo's outline.
