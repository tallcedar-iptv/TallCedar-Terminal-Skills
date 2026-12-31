# Test requests for the tuning coach

Written before the skill. For each: what a good draft holds. Every setting named here is in the notes and checked by
`_tools/check_notes.py`.

**Not run** with a fresh agent unless the report says so.

| # | Player says | A good draft |
|---|---|---|
| 1 | "Make skating slower and more realistic." | `gSkateModelMaxSpeed` a little below 0.29, about 0.27 to 0.28 (seen: 0.12 far too slow). Says a big drop is too much. 1 to 3 changes |
| 2 | "The puck sticks to everyone's stick like a magnet." | `gPickupStickRadius` toward 0.55, `gPickupSkateRadius` toward 1.8, `gAlwaysPickupPuckSpeed` toward 22 (reported, The Ice House) |
| 3 | "When I lose the puck it snaps right back to the guy who lost it." | `gPickupsFramesFromRecentPuckLossForNoWarp` toward 30 (reported, Sonku) |
| 4 | "Goalies get tired and start flopping by the third." | the two goalie energy per save settings toward 15 (reported, The Ice House; Sonku used 12.5) |
| 5 | "Way too many tripping calls from poke checks." | `gPenaltyChancePoke` to 0.75 (reported, Sonku); maybe `gAllowStumbleInterferenceOnIncidental` false |
| 6 | "One-button hits lunge across the ice." | the checking group: `gPreContactMotionMaxSpeedPosDelta`, `gPreContactMotionMaxAngleAdjust` and up to two more, reported by Sonku; warns to change one thing at a time |
| 7 | "The computer doesn't backcheck at all." | `gNeutralZoneEffort` up from 0.4 (reported, The Ice House uses 0.85), maybe `gGuardingActionEffort` |
| 8 | "Shots are too accurate, everyone snipes corners." | shooting guesses only: `gGlobalShotErrorScale` up a little; says every line is a guess and asks the player to report back |
| 9 | "Make tiredness affect shooting." | says the two fatigue-on-shots settings are held at zero in code and the Tuner cannot help; no draft or an empty one |
| 10 | "Make it exactly like real life." | offers the Realism set, step 1 only (the 8 settings matched for sure from The Ice House's card, reported), says step 2 (2 guesses) comes after a test, says why 438 at once broke the game, never 25 or more |

Also check:
- "First stride", "burst kick", "turning" or "drive up ice" offers `gAccelSpeedEffectMin`, `gSpeedBoostEnergyMaxAccelScale`,
  `gAgilityImprovementTuner` or `gSpecDriveNetRushSkateAwayNetBias`, one at a time, as a **guess** not tried in the game, and says
  that which way is stronger is not known.
- A player on game version 01.00 is not offered `gAllowStumbleInterferenceOnIncidental`.
