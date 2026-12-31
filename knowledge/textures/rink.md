# Ice, boards and screens

Seen in the untouched game. Places are parts of the width and height, from the top left.

## Center ice
- `ice_centerlogo_<n>_color`, 1024x1024, see-through round the art. The number is the team's; for Detroit it is 10.
- The face-off circle is part of the picture: a thin ring in the middle, 0.75 across, centre 0.50, 0.50.
- **An empty strip runs down the middle, from 0.482 to 0.517 of the width.** The red line shows through it. Art there must be cut away.
- The logo stands upright and may fill the ring. Some rinks have the arena's name outside the ring, set round it.
- The ice softens colours. Overtime's own Center ice page makes them stronger; in a drawn design, choose them stronger and darker yourself.
- `ice_centerline_<n>_color`, 64x4096, is the red line itself.

## Other ice
- `ice_lines_<n>_color`, 2048x4096: the whole rink, lines included. Moving a line makes the ice lie about where the rules are.
- Marks on the ice: `ice_hotspot_1_<n>_color`, 512x256, and the square `ice_hotspot_0_<n>_color`, 512x512. See-through round the art. One mark is used in many rinks.

## Boards
- `boards_ads_decal_...`, 1024x256: an advert on near-white, in some drawn three times side by side, in others once over the whole picture. `boards_ads_glass_...`, 1024x1024. `adboard_...`, 512x128.
- The moving boards: `nhl_dasher_logo_...`, 2560x256, see-through; `nhl_dasher_wrap_...`, 2048x256.

## Screens that move
- Ribbon, `powerring_<team>_...`: 256x1024 is a small film of **32 pictures of 256x32**, one under the other. `..._official_color`, 1024x128, is one still picture.
- Scoreboard, `scoreboard_<team>_clap_color` and others: 256x4096 is **32 pictures of 256x128**, one under the other.
  `scoreboard_<team>_signs_color`, 1024x2048, is four still pictures of 1024x512.
- A still design goes into all 32 pictures. For movement, change a little from one to the next, and make the last fit the first.
- The score shown on TV is a film, not a texture. Overtime has a page of its own for it.
