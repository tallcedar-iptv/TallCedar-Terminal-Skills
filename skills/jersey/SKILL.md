---
name: jersey
description: Use when the player wants a new or changed jersey as worn on the ice (home, away, third). Gives a draft of the jersey sheets.
---

# A jersey on the ice

Checked with Overtime 0.2.0, game version 1.60. The places and sizes were read from the untouched game.

## Inputs
Paths are from the repository's top.
- `skills/design-basics/SKILL.md`: how every design is started, drawn, looked at and handed over
- `knowledge/textures/jersey.md`: the jersey sheets and where each part is
- `knowledge/textures/jersey-history.md`: what marks each time and style, with stripe recipes

## With Overtime 0.2.0: use a jersey design
If you have the action `new_jersey_design`, use it instead of the steps below. It was not run with this skill yet, and
nothing was seen in the game.

1. `list_slots` for the jersey; take the slot ending in `_color`, not `_base_color`.
2. `new_jersey_design(name, slot, design)`. `design` is optional and may hold `colours`, `layers`, `letters`, `start`;
   what it leaves out comes from the Studio's blank design (`start` blank, all three looks in navy, seafoam and off-white,
   no layers). There is a full example
   in `skills/jersey-set/SKILL.md`. `start` is `{"kind": "blank"}`, or `{"kind": "jersey"}` to paint over the jersey.
3. `jersey_picture(name, "crest.png", svg)` for a crest, and a `picture` layer for it on `"spot": "crest"`. Give the SVG a
   square `viewBox`; in `<image>`, href is only `photo:<name>` or `now:` (not `art:` or `original:`).
4. `view_jersey_design(name, look, sides=["front","side","back"])`; `look` is `home`, `away` or `third`. Change with
   `change_layers`.
5. `finish_jersey_design(name, look)`, then `check_design` on the draft it names. It paints both sheets and the
   lettering colours. Hand over as `design-basics` says.

Draw by hand instead when the action refuses the jersey, or the design needs angled or wavy shapes that no picture
layer can give.

## Steps without those actions
1. Read the files above.
2. Find both sheets, `..._base_color` and `..._color`. If only `_color` exists, that is the one.
3. Draw the new colour over the whole sheet, then bring back the two round corners and the collar with the recipes below. Draw the body first: colour, then the stripe round the body in the lower half and mirrored in the upper half, then the sleeve bands, then the yoke.
4. Draw the same picture for both sheets, with `keep_see_through` for the base sheet. On `_color` also draw the crest and every small logo the original has there (maker, league, sponsor, shoulder patch); on `_base_color` draw no logo.
5. A new crest goes into the `branding_jersey_...` picture that holds the crest now, and into the same layer of `..._color_array`.
6. Everything on the back is upside down on the sheet. Lettering there is turned by 180 degrees.
7. Draw, look and hand over as `design-basics` says.

## Recipes
Measured on Nashville's home Adidas jersey (2048). Other jerseys differ: zoom in (`design-basics`) and move the numbers.

**Corners.** Last thing on both sheets. The filter makes them solid: without it they mix with your new colour.
```
<filter id="solid" color-interpolation-filters="sRGB" x="0" y="0" width="100%" height="100%"><feColorMatrix type="matrix" values="1 0 0 0 0  0 1 0 0 0  0 0 1 0 0  0 0 0 0 1"/></filter>
<clipPath id="corners"><path d="M0 1452 L240 1448 L498 1510 Q542 1570 558 1640 Q572 1720 568 1770 L556 2048 L0 2048 Z M1566 2048 L1566 1688 L1608 1608 L1678 1540 L1806 1488 L2048 1446 L2048 2048 Z"/></clipPath>
<g clip-path="url(#corners)"><image href="original:" width="2048" height="2048" filter="url(#solid)"/></g>
```
**Collar without the old cloth.** A rough ellipse, and a filter that drops the old colour. Nashville's gold has no blue and its navy collar has some, so blue decides (third number from the end is how hard, the last is the cut). For other colours pick the channel that is low in the old cloth and higher in the collar.
```
<filter id="collar" color-interpolation-filters="sRGB" x="0" y="0" width="100%" height="100%"><feColorMatrix type="matrix" values="1 0 0 0 0  0 1 0 0 0  0 0 1 0 0  0 0 12 0 -0.8"/></filter>
<clipPath id="ring"><ellipse cx="1023" cy="1072" rx="125" ry="145"/></clipPath>
<g clip-path="url(#ring)"><image href="original:" width="2048" height="2048" filter="url(#collar)"/></g>
```
A small logo on `_color` comes back the same way: a clipPath round it and a filter that drops the old cloth.
The corners keep their old colour (on Nashville one is gold). If the jersey changes colour, tell the player it may show.

Overtime **can add** a jersey, not only change one: in Tools, Drafts, "Put it in the game…" on the finished draft offers
"Add as a new jersey" (an unused jersey of the game, put on a team in the open roster; then the player saves) or "Swap one
that is in the game". Tell the player both. Never say a new jersey cannot be added.

## Done when
- The two round corners below and the collar band are the original's.
- Both sheets carry the same design, and only `_color` has the logos.
- Stripes on front and back are at the same height.
- The draft passes `check_design`, and the player knows where to apply it.

## Never
- Paint numbers or names on the sheet. The game writes them.
- Paint over the two round corners below.
