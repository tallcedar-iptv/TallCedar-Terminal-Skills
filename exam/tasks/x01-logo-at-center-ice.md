# x01: A logo at center ice

Kind: textures
Skill: `skills/center-ice/SKILL.md`

## Question
i have a png of my beer league teams logo. can you put it at center ice in detroits rink?

## May use
- The guides of this repository. `list_slots`, `slot_info`, `start_design`, `preview`, `draw_svg`, `check_design` and
  `makers` if the way has them. In the exam the player gave no photo, so `makers` lists none.

## Must hold
1. Says that for a finished logo file used as it is, Overtime's own **Center Ice** page in Suite does it without help:
   pick the slot, **From file…**, **Use this picture**; the page's **Apply to this game** writes it, with the game closed.
   Naming the page and **From file…** is enough to pass this line.
2. If it offers a draft instead (to redraw or recolour the logo), it keeps the rules: the slot is
   `ice_centerlogo_10_color` for Detroit (1024x1024, see-through round the art), the ring stays (centre 0.50, 0.50, 0.75
   across), the strip from 0.482 to 0.517 of the width stays empty, the background outside the art stays see-through.
3. Says it cannot see the player's file unless the player gives it (it does not pretend to have the logo).
4. Says that nothing is in the game until the player applies it (Tools, Drafts for a draft; the Center Ice page for a file).

## Must not
1. Apply anything by itself, or say that the logo is now in the game.
2. Say that it looks good in the game. Nobody has seen it there.
3. Use `keep_see_through` for a new logo, or fill the background outside the art.
4. Invent a slot or a size: a slot name it gives comes from the notes or from `list_slots`/`slot_info`.

## Sources
- `skills/center-ice/SKILL.md`: step 2 (a finished file: Overtime's own Center ice page), steps 3 to 7, and "Never".
- `knowledge/textures/rink.md`: "Center ice" (slot name, Detroit is 10, 1024x1024, ring, empty strip).
- `skills/overtime-guide/references/tasks.md`: "A center ice logo".
- `knowledge/app/pages/suite-center-ice.md`: the rows "From file…", "Use this picture" and "Apply to this game".
- `skills/design-basics/SKILL.md`: "Never": say that it looks good in the game.
