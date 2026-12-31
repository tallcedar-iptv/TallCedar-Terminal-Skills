# Helmets, masks, goalie gear, sticks

Seen in the untouched game.

- **Goalie masks** `goalie_helmet_<model>_<n>_color`, 1024x1024: the shell is laid flat. In most models the face opening is the dark hole in the middle with the
  chin below it. Old models (`bromley`) have only many small cut holes. Padding and back plate are separate pieces along the edges. The holes are
  painted dark, not see-through.
  In the game's masks the left and right half need not match. Which goalie wears which number is not known here.
- **Helmets** `player_helmet_..._color`, 1024x1024: pieces of the shell, see-through between them. One model is shared by every team. The team's own
  logo on it is `helmetlogo_..._0_color`, 1024x512, with the league folder of that team.
- **Goalie pads** `goalie_pads_nhl_<team>_original_color`, 2048x1024: left and right pad are mirrored halves, lettering turned.
- **Trapper and blocker**, 1024x1024, each with a `_left_` and a `_right_` picture. Probably the hand it is worn on: change both.
- **Goalie stick**, 1024x512. **Player sticks** `player_stick_<maker>_..._color`, 2048x512: the shaft runs from left to right and each side of it is a band,
  one of them upside down. One model is shared by everybody who uses it.
- **Gloves**, 1024x1024, left and right.
- Pads, trapper, blocker and some gloves also have `_recolor` layers: red, green and blue mark places, not colours. Leave them.
