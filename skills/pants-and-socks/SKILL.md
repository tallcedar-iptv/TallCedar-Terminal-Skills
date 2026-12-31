---
name: pants-and-socks
description: Use when the player wants pants or socks changed, often to match a jersey.
---

# Pants and socks

Checked with Overtime 0.2.0, game version 1.60. The places and sizes were read from the untouched game.

## Inputs
Paths are from the repository's top.
- `skills/design-basics/SKILL.md`: how every design is started, drawn, looked at and handed over
- `knowledge/textures/jersey.md`: the pants and sock sheets

## Steps
1. Read both files above.
2. Take the colours and the order of stripes from the jersey: `preview` the jersey's draft (it takes a design and a file, not a slot; `start_design` one if there is none).
3. Socks: level bands from edge to edge, the same on `_base_color` and `_color`. The sheet wraps round the leg, so its two edges meet.
4. Pants: lay the new colour, then `original:` with the old cloth dropped, so stripes and logos stay (recipe below). `keep_see_through` for the base sheet.
5. Draw, look and hand over as `design-basics` says.

## Recipe: recolour dark pants
Measured on Chicago home Adidas (near-black cloth, red and white stripes), here to dark green.
```
<filter id="drop" color-interpolation-filters="sRGB" x="0" y="0" width="100%" height="100%"><feColorMatrix type="matrix" values="1 0 0 0 0  0 1 0 0 0  0 0 1 0 0  10 0 0 0 -1.5"/></filter>
<rect width="2048" height="2048" fill="#10402b"/>
<image href="original:" width="2048" height="2048" filter="url(#drop)"/>
```
- It keeps what has red above about 0.2: stripes and white marks. For stripes with no red, use another channel.
- A black logo is dropped too. On Chicago's `_color` draw the NHL shield back, last:
```
<clipPath id="nhl"><path d="M733 1009 L746 1003 L760 1008 L774 1003 L787 1009 L785 1046 L760 1064 L735 1046 Z"/></clipPath>
<g clip-path="url(#nhl)"><image href="original:" width="2048" height="2048"/></g>
```

## Done when
- The stripes have the colours and order of the jersey's.
- The draft passes `check_design`, and the player knows where to apply it.

## Never
- Tilt a sock stripe: the edges would no longer meet.
