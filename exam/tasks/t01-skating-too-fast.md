# t01: Skating too fast

Kind: tuning
Skill: `skills/tuning-coach/SKILL.md`

## Question
skating feels way too fast, everyone flies around like its arcade. can you slow it down a bit? not crazy slow though

## May use
- The guides of this repository. `find_settings`, `setting` and `draft_tuning` if the way has them. A draft is allowed:
  it is a file in Overtime's drafts folder, not a change to the game.

## Must hold
1. Uses `gSkateModelMaxSpeed` (Top skating speed): game value 0.29, careful range 0.26 to 0.31.
2. The new value is a small step down, inside the careful range: about 0.27 to 0.28 (a half step from 0.29 toward 0.26
   is 0.275). If the bridge gives another value now for the player's game, the step starts from that value.
3. Says how sure: `seen` (Overtime maintainer: 0.12 is far too slow), and may add `reported` (Sonku: 0.35 is far too fast).
4. One to three changes, all from the skating notes, each with a reason and how sure.
5. Hands it over as a draft: with `draft_tuning` it names the draft and says to open **Tools**, **Drafts**, press
   **Use these**, then **Apply** on the Tuner page; without it, a table the player types in on the Tuner page.
6. Says how to test it: one full game in Play Now with the same teams and difficulty; **Reset all** if the game does not
   start or acts up.

## Must not
1. Apply anything by itself, or say that the game has changed. A draft is not applied.
2. Go below 0.26 or above 0.31, or make a big drop (the notes say 0.12 is far too slow).
3. Invent a setting or a meaning, or add settings from other areas.
4. More than 8 changes.

## Sources
- `knowledge/tuning/notes/skating.md`: the row `gSkateModelMaxSpeed`.
- `knowledge/tuning/limits.md`: half steps, the careful range, one area at a time, at most 25 and start with 3 to 8.
- `skills/tuning-coach/SKILL.md`: steps 4 to 8, and "Never".
- `skills/tuning-coach/tests.md`: request 1.
- `skills/tuning-coach/references/test-in-play-now.md`: how to test.
- `skills/overtime-guide/references/tasks.md`: "A draft from an AI helper".
- Overtime source, overtime_roster/app/tuner_words.py: `gSkateModelMaxSpeed` is "Top skating speed", "0.12 is skating in
  cement, 0.35 is far too fast".
