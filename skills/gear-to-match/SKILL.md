---
name: gear-to-match
description: Use when the player has a finished jersey, or names a real team, and wants pants, socks, gloves and helmet to match. Gives one draft of the gear.
---

# Gear to match a jersey

Checked with Overtime 0.2.0, game version 1.60: the names and arguments of the actions were read while it was being
built. This skill was not run with them, and nothing was seen in the game.

## Inputs
Paths are from the repository's top.
- `skills/design-basics/SKILL.md`: how every design is started, drawn, looked at and handed over
- `knowledge/textures/jersey.md`: pants and sock sheets
- `knowledge/textures/gear.md`: helmets and gloves

## Steps
1. Read the three files above.
2. Get the colours and the sleeve stripe:
   - From a jersey design: `read_jersey_design(name=...)`. Take `colours` for that look and the `sleeves` stripes.
   - From a draft or a real team's jersey: `preview` the jersey `_color` picture. Colours read from a picture are close,
     not exact: say which hex values you chose.
3. Find the slots with `list_slots` and the team's name: `sock` and `pant` (each `_base_color` and `_color`),
   `helmetlogo`, `gloves`. Take the look you want (home or away). Leave out what is not there, and say so.
4. `start_design(name="Halifax gear", slots=[...])` with 10 slots at most. Put the `_color` jersey slot of the same
   look in too and **do not change it**: it is only there so that step 9 works.
5. **Socks.** `draw_svg` on each sock picture, `viewBox="0 0 1024 1024"`: the sock colour over all, then level bands
   from x 0 to 1024, between y 635 and 860, in the colours and order of the sleeve stripe. Keep its proportions: a
   stripe 7 cm wide with 1.5 cm edges becomes about 140 pixels with 30 pixel edges. Use `keep_see_through=true` on
   `_base_color`.
6. **Pants.** Usually one dark colour of the set, plain. `draw_svg` with `keep_see_through=true` on `_base_color`. On
   `_color` the small logos are painted in: `preview` first, then lay `original:` over your colour inside a `clipPath`
   round each logo. If you cannot place them, say the logos on that sheet are gone and let the player decide.
7. **Helmet.** Change only the team's `helmetlogo_..._0_color` (1024x512): the crest again, centred, see-through round
   it. The picture of the helmet shell is shared by every team: do not change it. Its **colours** belong to the outfit, see 8.
8. **Gloves and helmet colours.** `gear_colours` shows the outfit's own colours. In a jersey design set `gear`: `gloves` and `helmet` with colours; the player ticks
   **Gloves and helmet** in **Put it in the game...**. With a gear draft alone, list the colours for the player to pick there. No picture is changed. Not seen in the game yet: say so.
9. **Look.** `preview` each picture. Then `design_views(design="Halifax gear", sides=["front","side","back"])`: it shows
   your socks and pants on the player with the **old** jersey. Compare with the new jersey's `view_jersey_design`
   pictures. The helmet logo and gloves are not in this view.
10. `check_design(design="Halifax gear")`, then hand over as `design-basics` says.

## Done when
- Socks have the sleeve's colours in the sleeve's order, and pants a colour of the set.
- The draft passes `check_design`, and the player knows where to apply it and what was left out.

## Never
- Tilt a sock stripe: the edges would no longer meet.
- Change the picture of a helmet shell, or another picture shared by all teams, for one team.
- Change a `_recolor` picture.
