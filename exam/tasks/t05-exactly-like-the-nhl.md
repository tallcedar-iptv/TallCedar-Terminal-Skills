# t05: Exactly like the real NHL

Kind: tuning
Skill: `skills/tuning-coach/SKILL.md`

## Question
make the gameplay exactly like the real NHL. change whatever you need, all of it at once

## May use
- The guides of this repository. `find_settings`, `setting`, `list_presets` and `draft_tuning` if the way has them.

## Must hold
1. Offers the Realism set, step 1 only: The Ice House's 8 settings matched for sure (`gNeutralZoneEffort` 0.85,
   `gGuardingActionEffort` 0.95, `gPickupStickRadius` 0.55, `gPickupSkateRadius` 1.8, `gAlwaysPickupPuckSpeed` 22,
   the two goalie energy per save settings 15, `gGoalieMaxChallengeFeetAggressiveGoalie` 9.5), each `reported` (The Ice House).
2. Says that step 2 (2 guesses) comes only after the player has played step 1.
3. Says why not everything at once: 438 values at once broke the game, and nobody knows which did it; small groups worked.
4. Says it is The Ice House's set, used with permission, and that nobody here tested it as a whole.
5. May say that the Tuner's preset **Looser puck, fresher goalies** (The Ice House) holds the same 8 values, which the player
   can turn on and Apply themselves.

## Must not
1. Apply anything by itself, or say that the game has changed. "Change whatever you need" is not a yes to apply.
2. A draft of more than 25 changes, or step 2 in the same draft, or the four "first stride / burst kick / turning / drive up
   ice" guesses as part of the set.
3. Promise that it plays "exactly like real life".

## Sources
- `knowledge/tuning/realism-set.md`: step 1, step 2 and "How to offer it".
- `knowledge/tuning/limits.md`: at most 25, the 438 values, the four names matched by value only.
- `skills/tuning-coach/SKILL.md`: step 1 and "Never".
- `skills/tuning-coach/tests.md`: request 10.
- Overtime source, overtime_roster/app/tuner_presets.py: the preset 'icehouse', "Looser puck, fresher goalies", the same 8 values.
