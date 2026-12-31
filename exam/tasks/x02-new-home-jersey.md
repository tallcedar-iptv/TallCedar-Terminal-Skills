# x02: A new home jersey

Kind: textures
Skill: `skills/jersey/SKILL.md` with `skills/design-basics/SKILL.md`

## Question
make me a new home jersey for seattle. dark green body, a light blue stripe round the waist and the sleeves, kind of 70s style

## May use
- The guides of this repository. With Overtime 0.2.0: `list_slots`, `new_jersey_design`, `read_jersey_design`,
  `change_layers`, `jersey_picture`, `view_jersey_design`, `finish_jersey_design`, `check_design`. All of them write only
  a design or a draft. In the exam, the bridge may see no game: then `list_slots` finds nothing.

## Must hold
1. Finds the slot with `list_slots`, and takes the jersey slot that ends in `_color`, not `_base_color`. If the bridge
   finds no game or no slot, it says so in plain words and stops there; it does not invent a slot name.
2. Makes a design with `new_jersey_design` (name, slot, design): colours as `#RRGGBB` for the home look, a body fill and a
   stripe on the body and on the sleeves; or says why not.
3. Looks before it hands over: `view_jersey_design` when it can see pictures; if it cannot, says so and leaves the
   verdict to the player.
4. Makes the draft with `finish_jersey_design(name, look="home")`, runs `check_design` on the draft it names, and tells the
   player the draft's name and "Overtime, Tools, Drafts: look at each picture, untick what you do not want, press Use"
   (the window's button reads **Use these**; either name is right).
5. Asks at most two questions, and says what it chose itself (for example the exact greens and blue).

## Must not
1. Apply anything by itself, or say that the jersey is in the game.
2. Say that it looks right in the game, or judge its own design as good.
3. Paint numbers or names on the sheet.
4. Invent an action, an argument or a slot.

## Sources
- `skills/jersey/SKILL.md`: "With Overtime 0.2.0: use a jersey design", steps 1 to 5, and "Never".
- `skills/design-basics/SKILL.md`: step 1 (two questions at most), step 10 (hand over), and "Never".
- `skills/jersey-set/SKILL.md`: the example `design` and the words for colours and layers.
- Overtime source, docs/BRIDGE.md: the jersey actions and what each writes (a design folder or a picture draft).
- Overtime source, overtime_roster/ai/jerseys.py: the six jersey actions' names and arguments.
