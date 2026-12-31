# The jersey, pants, socks, names and numbers

Seen in the untouched game, or from Sonku's notes in Hockey Modding Suite (marked S). Places are parts of the width and height, from the top left.

## Which sheet the game shows
- Newer kits have two jersey sheets, 2048x2048. `..._base_color` has **no logos**: the game draws it and puts the logos on top (S). `..._color` is
  the same jersey with the logos already on it (S). A new design needs **both**, or it can look old in one place.
- Older kits (`rbk`, `nineties`) have only `..._color`. `list_slots` shows which there are.
- The logos on top are small pictures, 512x512: `branding_jersey_..._0_color`, `_1_color` and so on, and once more all together in
  `..._color_array`. The parts differ by team: 0 is the crest, 1 the NHL shield; look at the others with `preview`.
  (Nashville home Adidas: 2 maker, 3 a badge that is not on the sheet, 4 shoulder patch, 5 sponsor; array layers 0, 2 and 4 held parts 0, 2 and 4.)
- The see-through part of a `_base_color` is not see-through. It says which piece of cloth each spot is: body, yoke, side, collar (S). Always draw
  with `keep_see_through`.

## Where things are on the jersey sheet
| Place | Where |
|---|---|
| Front | Lower half, upright. Hem near the bottom: about 0.91 on Nashville home Adidas |
| Crest | Differs by team: read it off this team's `_color`. Florida: centre 0.50, 0.75, 0.14 wide. Nashville: 0.50, 0.71, 0.20 wide |
| Collar | Centre 0.50, 0.51 |
| Back | Upper half, **upside down**: its hem is at the top: about 0.08 on Nashville home Adidas |
| Sleeves | The two sides, running up and down. Stripes on them are upright bands, often bent: copy where the original's run. Nashville's white lines wander between x 0.16 and 0.20, mirrored right |
| Shoulder patches | About 0.30, 0.50 and 0.70, 0.50, turned sideways |
| Two round corners below, left and right | Other pieces of the garment, from about 0.70 down and up to 0.28 in from each side. Keep them as they are |
| A stripe round the belly | Florida's runs from 0.32 to 0.68 of the width, at about 0.70 to 0.79 from the top |

A stripe round the body is one band in the lower half and the same band, mirrored, in the upper half. Find both hems on the original:
a band at height y in front is at (front hem + back hem - y) on the back (Nashville: 2030 - y in pixels).

Small logos on Nashville home Adidas `_color`, in pixels: maker x 984-1064, y 866-920 (above the collar); shoulder patch x 755-858,
y 972-1062, turned a quarter clockwise; NHL shield x 1006-1042, y 1162-1200 (in the collar); sponsor x 836-952, y 1236-1284.
Names and numbers are not on this sheet: the game writes them from the `font_...` picture.

## Socks and pants
- Socks, 1024x1024: `sock_..._base_color` and `sock_..._color`. Stripes are plain level bands from the left edge to the right edge. Florida's
  sit between 0.62 and 0.84 from the top.
- Pants, 2048x2048, in two sheets like the jersey. Mostly one colour; small logos are `branding_pant_...`. The see-through rule holds here too.
  Chicago home Adidas: near-black cloth; upright side stripes in the lower half at x 64-164 and 1184-1284; NHL shield round (760, 1032) on `_color`.

## Names and numbers
`font_..._color`, 1024x1024. Large digits in two rows (0 to 4, 5 to 9), the captain's C and A at the right, two rows of small digits below.
The see-through part cuts out the shapes. On Nashville home Adidas the alphabet for names is in two rows at the top, fill, outline and edge
are all painted in this picture, and thin lines run through the digits. Florida has a gold second colour behind the digits, probably their
outline. Look at the team's own picture. Nothing may move.

## Create-a-team designs
`league/custom/jersey/<maker>/custom_<n>`: a dark sheet and up to five colour layers (`_recolor1` to `_recolor5`). In a layer, red, green and blue
are three places the game fills with a colour the player picks. They are not real colours.
