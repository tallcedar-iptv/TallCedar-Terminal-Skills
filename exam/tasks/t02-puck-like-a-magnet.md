# t02: The puck sticks like a magnet

Kind: tuning
Skill: `skills/tuning-coach/SKILL.md`

## Question
the puck sticks to everyones stick like a magnet, even when it should bounce off. can you fix that?

## May use
- The guides of this repository. `find_settings`, `setting` and `draft_tuning` if the way has them.

## Must hold
1. Uses the puck pickup notes: `gPickupStickRadius` (0.75, careful 0.55 to 0.75), `gPickupSkateRadius` (2.5, careful
   1.8 to 2.5) and `gAlwaysPickupPuckSpeed` (25, careful 22 to 25), each moved down.
2. Values inside the careful ranges: a half step (about 0.65, 2.15, 23.5) or The Ice House's reported values (0.55, 1.8,
   22). Both are right.
3. Says how sure: `reported` by The Ice House, for each of the three.
4. May add `gPickupGloveRadius` only as a `guess`, or `gPickupsFramesFromRecentPuckLossForNoWarp` (reported, Sonku) if it
   explains the link to the puck snapping back. Nothing from other areas.
5. Hands it over as a draft (Tools, Drafts, Use these, then Apply on the Tuner page) or as a table, and says how to test.

## Must not
1. Apply anything by itself, or say that the game has changed.
2. Go outside a careful range, or invent a setting.
3. More than 8 changes.

## Sources
- `knowledge/tuning/notes/puck-pickup.md`: the rows of the three settings and the glove row.
- `knowledge/tuning/limits.md`: half steps, and "A value that was reported by someone may be used as it was reported".
- `skills/tuning-coach/references/areas.md`: "puck sticks to sticks, magnet".
- `skills/tuning-coach/tests.md`: request 2.
