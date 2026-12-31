# Jersey times and styles

What marks each time and style of hockey jersey, so that a helper can turn words into a design. This is general knowledge
of hockey clothing, **not read from the game**, and rough: teams differed. "Usually" means just that.

**The cm numbers are starting values to draw with. They are not measurements of old jerseys. No recipe here was seen in
the game.** Look at the 3D view and change them.

## How to read a recipe
- A recipe is a `layers` list for a jersey design (the actions of Overtime 0.2.0, see `skills/jersey-set/SKILL.md`).
- `from` is the lower edge of the stripe: cm above the hem (`"place": "body"`) or above the cuff (`"place": "sleeves"`).
- `edge` is a thin line on both sides. With `from` 7, `width` 7 and `edgeWidth` 1.5, the whole band is from 5.5 to 15.5 cm.
- `main`, `second`, `trim` are the design's three colours. A recipe has no crest: add your own `picture` layers.
- `yoke` (the cloth over the shoulders), `sides`, `collar` and `insert` work on the `adidas` make. On `rbk` and `nineties` only
  `body`, `all`, `sleeves`, `neck` and stripes work.
- A design cannot change the cut: no other collar shape, no laces in the model. It draws flat colour, level stripes and
  pictures. Angled or wavy shapes need a picture or a hand-drawn sheet.
- `letters` sets only the colours of names and numbers. Other letter shapes: `skills/names-and-numbers/SKILL.md`.

## Home white or home dark
In the NHL the home jersey was usually **white** from the 1970s until 2003. Since the 2003-04 season it is usually the
dark one. For a set "like the 1970s", tell the player this and ask which they want as home, or keep dark at home and say so.

## 1910s to 1930s: barber pole
- **Stripes:** many level hoops, all the same, round body and sleeves. Usually 2 colours, sometimes 3. Draw 5 to 8 cm
  hoops with the same space between.
- **Yoke and collar:** no yoke. Plain round, roll or turtleneck collar. Some had laces.
- **Colours:** strong and few: red, blue, black, green, maroon, with white or cream.
- **Lettering:** large plain block numbers. Usually no names.
- **Crest:** a simple letter or badge; sometimes none that stands out.
- **Wrong for it:** bright neon, gradients, cartoon crest, curved piping, a name on the back.
- **Not only barber pole:** many jerseys of these years had a few broad bands, or were plain.

```json
[{"kind": "fill", "part": "body", "colour": "main"},
 {"kind": "stripe", "place": "body", "from": 3, "width": 6, "colour": "second"},
 {"kind": "stripe", "place": "body", "from": 15, "width": 6, "colour": "second"},
 {"kind": "stripe", "place": "body", "from": 27, "width": 6, "colour": "second"},
 {"kind": "stripe", "place": "body", "from": 39, "width": 6, "colour": "second"},
 {"kind": "stripe", "place": "body", "from": 51, "width": 6, "colour": "second"},
 {"kind": "stripe", "place": "body", "from": 63, "width": 6, "colour": "second"},
 {"kind": "stripe", "place": "sleeves", "from": 3, "width": 6, "colour": "second"},
 {"kind": "stripe", "place": "sleeves", "from": 15, "width": 6, "colour": "second"},
 {"kind": "stripe", "place": "sleeves", "from": 27, "width": 6, "colour": "second"}]
```

## 1940s to 1960s: classic
- **Stripes:** 1 broad band at the waist and 1 on each sleeve, often with a thin line on each side; or 2 to 3 bands.
  Band 6 to 10 cm, 5 to 10 cm above hem and cuff.
- **Yoke and collar:** often no yoke. V or round collar; laces on many.
- **Colours:** 2 or 3, deep: red, navy, royal blue, black, gold, with white or cream.
- **Lettering:** block numbers, one outline at most. Small numbers on sleeves on many later ones. Usually no names.
- **Crest:** large, centred, a simple shape, a letter or a word.
- **Wrong for it:** side panels, piping, shadowed numbers in 3 colours, teal or purple as the main colour.

```json
[{"kind": "fill", "part": "body", "colour": "main"},
 {"kind": "stripe", "place": "body", "from": 7, "width": 9, "colour": "second", "edge": "trim", "edgeWidth": 1.5},
 {"kind": "stripe", "place": "sleeves", "from": 10, "width": 9, "colour": "second", "edge": "trim", "edgeWidth": 1.5}]
```

## 1970s
- **Stripes:** bold, at waist and sleeves, the same pattern on both. 1 to 3 bands, 4 to 8 cm, 4 to 8 cm above the hem.
- **Yoke and collar:** a coloured shoulder yoke is common. V collar; some laces.
- **Colours:** bright and warm are common: orange, gold, yellow, green, purple, sky blue, red, blue.
- **Lettering:** big block numbers, often outlined. Names on the back became usual in these years.
- **Crest:** large, centred, a round or simple drawn mark.
- **Wrong for it:** grey-black fades, thin curved piping, tiny crest, angled hem stripes.

```json
[{"kind": "fill", "part": "body", "colour": "main"},
 {"kind": "fill", "part": "yoke", "colour": "second"},
 {"kind": "stripe", "place": "body", "from": 7, "width": 7, "colour": "second", "edge": "trim", "edgeWidth": 1.5},
 {"kind": "stripe", "place": "sleeves", "from": 11, "width": 7, "colour": "second", "edge": "trim", "edgeWidth": 1.5}]
```

## 1980s
- **Stripes:** much like the 1970s, often cleaner: 3 bands of 3 to 4 cm, or one broad edged band.
- **Yoke and collar:** yoke common. V collar. Laces are rare.
- **Colours:** bright, 3 colours common.
- **Lettering:** block numbers with an outline; names on the back; numbers on sleeves or shoulders.
- **Crest:** large and flat. Shoulder patches appear more.
- **Wrong for it:** cream "old" white, leather laces as a main sign, painted scenes.

```json
[{"kind": "fill", "part": "body", "colour": "main"},
 {"kind": "fill", "part": "yoke", "colour": "second"},
 {"kind": "stripe", "place": "body", "from": 6, "width": 3.5, "colour": "second"},
 {"kind": "stripe", "place": "body", "from": 10.5, "width": 3.5, "colour": "trim"},
 {"kind": "stripe", "place": "body", "from": 15, "width": 3.5, "colour": "second"},
 {"kind": "stripe", "place": "sleeves", "from": 10, "width": 3.5, "colour": "second"},
 {"kind": "stripe", "place": "sleeves", "from": 14.5, "width": 3.5, "colour": "trim"},
 {"kind": "stripe", "place": "sleeves", "from": 19, "width": 3.5, "colour": "second"}]
```

## 1990s
- **Stripes:** often not level: angled, pointed, wavy or jagged hems. Where level: several of different widths.
- **Yoke and collar:** large shaped shoulder areas. V or round collar with an insert.
- **Colours:** 3 or 4; teal, purple, black, silver, deep red are typical. Third jerseys became common.
- **Lettering:** numbers with 2 outlines or a shadow are common (a design gives 1 edge colour only).
- **Crest:** very large, often an animal or a cartoon figure, with many details. Shoulder patches common.
- **Wrong for it:** only one plain band and cream white.

The recipe shows only the level part. Draw the shapes as pictures, or draw the sheet by hand (`skills/jersey/SKILL.md`).

```json
[{"kind": "fill", "part": "body", "colour": "main"},
 {"kind": "fill", "part": "yoke", "colour": "second"},
 {"kind": "stripe", "place": "body", "from": 3, "width": 10, "colour": "second", "edge": "trim", "edgeWidth": 1},
 {"kind": "stripe", "place": "body", "from": 16, "width": 2, "colour": "trim"},
 {"kind": "stripe", "place": "sleeves", "from": 8, "width": 10, "colour": "second", "edge": "trim", "edgeWidth": 1},
 {"kind": "stripe", "place": "sleeves", "from": 21, "width": 2, "colour": "trim"}]
```

## 2000s to 2010s
- **Stripes:** fewer round the waist, some jerseys have none; thin curved lines ("piping") and side panels are common,
  mostly after 2007, when the NHL changed to a tighter cut.
- **Yoke and collar:** shaped shoulder colour; collar with an insert. Some old-style third jerseys have laces.
- **Colours:** darker and calmer than the 1990s: black, navy, red, silver.
- **Lettering:** clean block or a team's own numbers; small numbers on the front of some.
- **Crest:** medium to large, smooth, with outlines. Shoulder patches common.
- **Wrong for it:** wool look, barber pole.

```json
[{"kind": "fill", "part": "body", "colour": "main"},
 {"kind": "fill", "part": "sides", "colour": "second"},
 {"kind": "fill", "part": "yoke", "colour": "second"},
 {"kind": "stripe", "place": "sleeves", "from": 10, "width": 5, "colour": "second", "edge": "trim", "edgeWidth": 0.5}]
```

## Today
- **Stripes:** level stripes at waist and sleeves are back on many; little piping. 1 to 3 bands.
- **Yoke and collar:** plain or a simple yoke; some old-style collars on third jerseys.
- **Colours:** 2 or 3, clear; alternates sometimes use one unusual colour.
- **Lettering:** clean, one outline, easy to read.
- **Crest:** one clear shape; old marks are often reused.
- **Wrong for it:** many small details, many colours.

```json
[{"kind": "fill", "part": "body", "colour": "main"},
 {"kind": "stripe", "place": "body", "from": 6, "width": 8, "colour": "second"},
 {"kind": "stripe", "place": "body", "from": 16, "width": 2, "colour": "trim"},
 {"kind": "stripe", "place": "sleeves", "from": 10, "width": 8, "colour": "second"},
 {"kind": "stripe", "place": "sleeves", "from": 20, "width": 2, "colour": "trim"}]
```

## Outdoor-game retro
A new jersey made to look old, for a game played outside.
- **Stripes:** 1 or 2 very broad bands, 8 to 14 cm, on body and sleeves.
- **Yoke and collar:** often laces or a lace picture; a yoke is possible.
- **Colours:** cream instead of pure white, with 1 or 2 deep colours.
- **Lettering:** block or script, large, simple.
- **Crest:** very large and simple, often a word or an old mark.
- **Wrong for it:** piping, side panels, silver, neon.

```json
[{"kind": "fill", "part": "body", "colour": "main"},
 {"kind": "stripe", "place": "body", "from": 8, "width": 13, "colour": "second", "edge": "trim", "edgeWidth": 2},
 {"kind": "stripe", "place": "sleeves", "from": 9, "width": 12, "colour": "second", "edge": "trim", "edgeWidth": 2}]
```

## European club
- **Stripes:** vary; often mostly covered by adverts.
- **Yoke and collar:** large colour areas; simple collar.
- **Colours:** bright club colours.
- **Lettering:** large numbers, names; sponsor words.
- **Crest:** often smaller than in the NHL, among **many sponsor patches** on chest, shoulders and sleeves. Pants and
  socks usually carry adverts too.
- **Wrong for it:** a clean jersey with one huge crest and nothing else. In a design the player shares, invent the sponsor names.

```json
[{"kind": "fill", "part": "body", "colour": "main"},
 {"kind": "fill", "part": "yoke", "colour": "second"},
 {"kind": "fill", "part": "sides", "colour": "second"},
 {"kind": "stripe", "place": "sleeves", "from": 6, "width": 12, "colour": "trim"}]
```

Adverts are `picture` layers with `"spot": "free"`, which also need `x`, `y` (0 to 1 on the sheet) and `width` (0.01 to 1).
A design holds 12 picture files at most.

## Junior and college
- **Junior:** usually like the pro jerseys of its time, with a bold crest and bright colours.
- **College:** often the school's name or letters across the chest, sometimes arched, in place of a drawn crest; numbers
  on sleeves or shoulders; 2 school colours; few stripes.
- **Wrong for college:** a cartoon scene, 4 colours.

For a wide word on the chest use `"spot": "crest"` and raise `scale` (up to 2) until it reads.

```json
[{"kind": "fill", "part": "body", "colour": "main"},
 {"kind": "fill", "part": "yoke", "colour": "second"},
 {"kind": "stripe", "place": "sleeves", "from": 12, "width": 5, "colour": "second", "edge": "trim", "edgeWidth": 1}]
```
