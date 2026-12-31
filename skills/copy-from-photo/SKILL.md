---
name: copy-from-photo
description: Use when the player gives a photo of a real jersey or kit (a shop picture, a player on the ice) and wants it in the game. Gives one draft of the whole outfit that matches the photo.
---

# Copy a real kit from a photo

Checked with Overtime 0.2.0, game version 1.60. The measures were read from the 3D view, not in the game.

## Inputs
Paths are from the repository's top.
- `skills/design-basics/SKILL.md`: how every design is started, looked at and handed over
- `knowledge/textures/jersey.md`: the sheets and where each part is

## The aim
The same kit as in the photo, as near as the sheets allow: do not improve it, simplify it or "take inspiration". One design makes
the jersey, its logos, the lettering, pants, socks, helmet and gloves together.

## Steps
1. **Look at every photo** (`makers` lists them). Best is a shop picture of front and back; a player on the ice shows pants, socks and helmet.
   Where photos differ, the shop picture wins for the jersey. Colours: stage or arena light changes them, so take them from the evenly lit picture.
2. **Fill in the form** below before you draw anything, and keep it in your answer. Write "not seen" where no photo shows it. Never guess in silence.
3. **Choose the outfit to draw on.** `list_slots(words="<team> jersey adidas")`: a slot ending in `_color` of an `adidas` outfit that also has a
   `_base_color`. Home and away of many teams have none and are refused. Then draw on another outfit of the **same team**; the player can put the
   finished kit on the home outfit afterwards (Tools, Drafts, the button that puts it in the game). Of several outfits take the one whose sleeve number stays
   clear of the stripes in the photo, then the one with the nearest lettering. An adidas outfit without places for shoulder patches can carry them as
   `free` pictures: x 0.4 for the right shoulder, 0.6 for the left, y 0.5, turned -90 and 90, width 0.0714; check them with the view `above`.
   The outfit of a design cannot be changed later.
   Trying outfits does not count as a round in step 7.
4. **The crest and patches first**: they decide whether people know the jersey. Take the first way that works:
   a. The game has the same logo in the same colours on that outfit: no `picture` layer for that spot, the game's own stays.
   b. The game has the logo in other colours (another outfit of the team, or the menu logo): recolour that picture with `jersey_logo`, do not redraw it.
   c. A sharp photo of it taken from the front (a circle looks round, not oval), at least 300 pixels wide: `jersey_picture` with `<image href="photo:<name>">` cut out by a `clipPath`
      along its outer edge. Cloth inside the logo must have the jersey's colour.
   d. Draw it as SVG. Count its parts in the photo, draw each, put your picture beside the photo, and correct shape and thickness of line.
   Never use a circle, star or letter as a stand-in. If a patch cannot be made, leave it out and say so.
5. **One design with everything**: `new_jersey_design(name=..., slot=..., design=...)`. Only the look you copy needs colours. Use:
   | In the photo | In the design |
   |---|---|
   | stripes on hem and sleeves | `stripe`, one for each band; `edge` when a thin line touches it on both sides, else a stripe of its own |
   | a solid hem | `stripe` with `from` 0 and the height as `width` |
   | a straight line over chest, back and shoulders | `stripe`, `place` `yoke-line`. The game puts the name at about 60 to 68: put the line where the photo has it, then move the name clear of it with `nameDown` |
   | lines along the forearm | `line`, `place` `sleeves` |
   | coloured panel under the arm | `line`, `place` `sides`; `widthTop` when it gets narrower towards the arm |
   | collar in another colour | `fill` for `collar` and `neck`; add `insert` only if the small front piece under the collar has that colour too |
   | a different patch on each shoulder | `left-shoulder`, `right-shoulder` (the player's left and right). Turn a tilted close-up straight first |
   | emblems down a sleeve | one picture on `left-sleeve` or `right-sleeve` (or both, as in the photo): a square canvas with the emblems in a narrow column, `width` = the column's height in cm |
   | numbers with outlines | `letters`: `fill` inside, then `line`, then `edge` outermost; hollow numbers have the cloth's colour as `fill`. Thickness: `lineWidth` (about 4.9 without it), `edgeWidth` (about 5.9). Compare it with the photo from the same distance |
   | name higher or lower, letters or digits closer together | `letters`: `nameDown`, `numberDown` (cm), `nameCloser`, `closer` (0 to 0.4). Digits on real jerseys nearly touch, and so do the letters of a name |
   | another shape of letters or digits | `letters`: `shapes`, the `font_..._color` of the team's outfit whose shapes are nearest to the photo |
   | name in another colour than the numbers | `letters`: `name` |
   | numbers on a dark sleeve band | `letters`: `sleeve` |
   | pants, socks, helmet, gloves | `gear`; `gloves` and `helmet` take colours, not pictures. Socks: `"sleeves"` only if they really repeat the sleeves, else their own bands. `from` counts from the sock's lower end, which the skates cover in a photo: put bands measured in a photo about 10 cm higher, then compare |
   A new jersey has no old sponsor: add `{"kind":"clear","spot":"sponsor"}`: it leaves the NHL shield on the collar. Use `marks` only when the photo has no shield either. Read what the answer says was not drawn.
6. **Compare.** `view_jersey_design(sides=["front","back","left","right"])`, and `above` when there are shoulder patches, with the name and number of the photo. Helmet and gloves are not in these pictures: say they were not checked. Go through the form line by
   line: same, off, or missing. Order of weight: colours, crest, number and place of stripes, collar and shoulders, numbers, socks and pants, patches.
7. **Correct the largest difference first** with `change_layers` or `jersey_picture`, and look again. Four rounds at most. Stop earlier
   when only small things are left. A stripe that is off by more than 1 cm is a difference.
8. `finish_jersey_design(name=..., look=<the look whose colours you filled in>)`, then `check_design` on the draft it names. Read `left_out` to the player.
9. **Hand over**: the 3D pictures, the draft's name, and three short lists: the same as the photo, not the same, not possible. The player judges.

At hand over also say: "Put it in the game…" on the draft offers "Add as a new jersey" (Overtime can add a jersey) or "Swap
one that is in the game".

## The form
```
Main cloth:            Second colour:         Third colour:        (hex, from the evenly lit photo)
Collar:                Shoulder line or yoke:               Side panel:
Hem, from the bottom:  <colour, height in cm> ...
Sleeve, from the cuff: <colour, height in cm> ...           Lines along the sleeve:
Crest: parts, colours, width compared with the chest        Left shoulder:       Right shoulder:
Numbers: fill, inner line, outer line     Name colour:      Sleeve number colour, and what lies behind it:
Pants:                 Socks, from the bottom:              Helmet shell and logo:
Gloves: main, cuff, trim
```

## From the photo to centimetres (adidas cut)
Heights on the body count from the lowest point of the hem, which is at the **back**. The front hem is at 4.5, the armpit at about 48,
the bottom of the collar at 67, the top of the shoulder at 76. So for a front photo of a jersey hanging straight:
`from = 4.5 + 71.5 x (height above the front hem / height from front hem to top of shoulder)`. The body is about 49 wide at the hem.
In a photo taken at an angle, measure along the middle of the jersey, and check two bands against each other in the 3D view.
Measure all edges of the bands in pixels first, then convert. A solid hem starts at 0, so add the 4.5 to its height.
Sleeves count from the cuff along the cloth; compare a band's distance from the cuff and its width with the elbow and the sleeve number,
and correct it in the side view. Under the arm the sleeve ends early, so a band above about 30 is cut off there by the seam.

## What cannot be copied
- The captain's C, the name and the numbers are put on by the game. Their colours, shapes and places can be changed; that the game follows new
  places has not been seen yet, so say it.
- The height of the name and the size of the numbers: there is no setting for them.
- Small letters in a name: the game has capitals only, so "McDavid" becomes "MCDAVID". Never put a small letter in a capital's cell: it changes every name.
- The pictures of the helmet's shell and the gloves, which all teams share: only their colours belong to the outfit.
- Woven patterns, shine and the shape of the cloth.

## Done when
- One draft holds the jersey, lettering, pants, socks, helmet and gloves, or you said what is left out and why.
- Every line of the form is marked same, off or missing, after the last picture.
- The player has the pictures and the three lists.

## Never
- Call it a match yourself, or say it looks right in the game.
- Leave a stand-in crest without saying so.
