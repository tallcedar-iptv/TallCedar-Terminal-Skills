---
name: names-and-numbers
description: Use when the player wants other lettering for names, numbers or the captain's letters on a jersey.
---

# Names and numbers

Checked with Overtime 0.2.0, game version 1.60. The places and sizes were read from the untouched game.

## Inputs
Paths are from the repository's top.
- `skills/design-basics/SKILL.md`: how every design is started, drawn, looked at and handed over
- `knowledge/textures/jersey.md`: the lettering picture

## Steps
1. Read both files above.
2. Only colours: flat colour over the whole picture (`keep_see_through`) makes each digit one colour and loses its edge. To keep fill and edge, recolour `original:` with the recipe below. Names are often on the same picture: if the old colour would vanish on the new jersey, recolour them too and tell the player.
3. New shapes: put `original:` underneath while you measure, and draw every digit in the place of the old one, all in one style.
4. Draw, look and hand over as `design-basics` says.

## Recipe: new fill, new edge
Measured on Nashville home Adidas (dark navy fill; gold and white edge). This makes seafoam #8fd8bf with a white #f4f4ee edge. Draw it with `keep_see_through`.
```
<filter id="digits" color-interpolation-filters="sRGB" x="0" y="0" width="100%" height="100%">
<feMorphology operator="erode" radius="0 3"/><feMorphology operator="dilate" radius="0 3"/>
<feColorMatrix type="matrix" values="0.495 0 0 0 0.506  0.137 0 0 0 0.832  0.230 0 0 0 0.724  0 0 0 1 0"/></filter>
<image href="original:" width="1024" height="1024" filter="url(#digits)"/>
```
- The first three rows are red, green, blue. For each: a = (edge - fill) / 0.8, last number = fill - a x 0.11, with colours as 0 to 1.
- It works because the old fill has little red (0.11) and the old edge much (0.9 to 1). For other colours use the channel that differs.
- The two feMorphology steps take out thin light lines. Leave them out if there are none.

## Done when
- Every digit is where it was, large and small rows alike.
- The draft passes `check_design`, and the player knows where to apply it.

## Never
- Move, turn or leave out a digit. The game cuts them out by place.
