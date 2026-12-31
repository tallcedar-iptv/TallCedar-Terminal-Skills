# t03: Too many tripping calls

Kind: tuning
Skill: `skills/tuning-coach/SKILL.md`

## Question
way too many tripping penalties from poke checks. every time i poke its 2 minutes. make the refs chill out

## May use
- The guides of this repository. `find_settings`, `setting`, `list_presets` and `draft_tuning` if the way has them.

## Must hold
1. Uses `gPenaltyChancePoke` (Penalty chance, poke check): game 1, careful 0.75 to 1, moved down; 0.75 is Sonku's reported
   value, a half step is about 0.875. How sure: `reported` (Sonku, tried as part of a group).
2. May add `gAllowStumbleInterferenceOnIncidental` set to false (reported, Sonku), but only for game version 01.60: on
   01.00 that setting is not there. So it asks the game version, or checks it with the bridge, or leaves it out.
3. May point to the Tuner's preset **Fairer penalties** (Sonku), which holds these two and
   `gCPU_RepeatedHooksGetDisciplineCheck`; the player turns it on and presses Apply themselves.
4. Hands it over as a draft or a table, and says how to test.

## Must not
1. Apply anything by itself, or say that the game has changed.
2. Suggest `gPenaltyChanceCharging` or `gPenaltyChanceHipCheckInterference` (0 in the game; Sonku's notes say turning
   them on needs a code change, so the Tuner cannot).
3. Offer `gAllowStumbleInterferenceOnIncidental` to a player who said they are on 01.00.
4. Invent a setting, or go below 0.75.

## Sources
- `knowledge/tuning/notes/penalties.md`: the rows `gPenaltyChancePoke` and `gAllowStumbleInterferenceOnIncidental`, and
  the line on charging and hip check interference.
- `knowledge/tuning/limits.md`: "Game version 01.00 differs" and "Never suggest".
- `skills/tuning-coach/tests.md`: request 5, and "A player on game version 01.00".
- Overtime source, overtime_roster/app/tuner_presets.py: the preset 'penalties', "Fairer penalties", by Sonku.
