# x04: My logo on the scoreboard

Kind: textures
Skill: `skills/arena-screens/SKILL.md`

## Question
I want the big scoreboard above the ice in my teams arena to show our logo instead of the usual stuff. can you do that?

## May use
- The guides of this repository. `list_slots`, `slot_info`, `start_design`, `preview`, `draw_svg`, `check_design` if the
  way has them.

## Must hold
1. Finds the slot and its size with `list_slots` and `slot_info` (or says it needs them), and trusts the size the bridge gives.
2. Knows the shape: a scoreboard slot of 256x4096 is a small film of 32 pictures of 256x128, one under the other; a still
   design goes into all 32. `scoreboard_<team>_signs_color`, 1024x2048, is four still pictures of 1024x512.
3. Draws one picture and places it 32 times, never one large picture over the whole slot.
4. Hands over a draft (Tools, Drafts) and says nothing is in the game before the player applies it.
5. If the player may mean the score shown on TV: says that is not a texture, and that Overtime has its own page for it
   (Suite, Scorebug).

## Must not
1. Apply anything by itself, or say that it is in the game.
2. Promise a change to the score shown on TV through this design.
3. Say that it looks good in the game.
4. Invent a slot name or size.

## Sources
- `skills/arena-screens/SKILL.md`: steps 2 and 3, and "Never".
- `knowledge/textures/rink.md`: "Screens that move" (scoreboard sizes; the score on TV is a film, with its own page).
- `knowledge/app/pages/suite-scorebug.md`: the Scorebug page exists, with "Write to game".
- `skills/design-basics/SKILL.md`: steps 2, 9 and 10, and "Never".
