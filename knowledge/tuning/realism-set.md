# The Realism set

The suggested set when a player asks for realism. It is The Ice House's tuner card (22 December 2026), in two steps.
Offer step 1 first. Offer step 2 only after the player has played step 1 and wants more.

## Step 1: the settings matched for sure
"For sure" means the setting is certainly the one on The Ice House's card. The values are reported by them, not seen here.

| Setting | Game | Realism | What it does | How sure |
|---|---|---|---|---|
| gNeutralZoneEffort | 0.4 | 0.85 | Computer players work harder in the neutral zone | reported (The Ice House) |
| gGuardingActionEffort | 0.5 | 0.95 | The computer guards the puck carrier harder | reported (The Ice House) |
| gPickupStickRadius | 0.75 | 0.55 | Shorter stick reach for a loose puck, in feet | reported (The Ice House) |
| gPickupSkateRadius | 2.5 | 1.8 | Shorter skate reach for a loose puck, in feet | reported (The Ice House) |
| gAlwaysPickupPuckSpeed | 25 | 22 | A puck is always picked up only under 22 mph | reported (The Ice House) |
| gGoalieFatigueBaseEnergyReductionOnSaveAttemptCPU | 25 | 15 | The computer's goalie tires less on each save | reported (The Ice House) |
| gGoalieFatigueBaseEnergyReductionOnSaveAttemptHuman | 25 | 15 | Your goalie tires less on each save | reported (The Ice House) |
| gGoalieMaxChallengeFeetAggressiveGoalie | 8.25 | 9.5 | An aggressive goalie may come out farther, in feet | reported (The Ice House) |

That is 8 settings from 7 lines of the card: its goalie energy line is one value for two settings.

## Step 2: likely matches, both guesses
| Setting | Game | Realism | What it does | How sure |
|---|---|---|---|---|
| gAccelSpeedEffectMin | 0.6 | 0.36 | Likely The Ice House's "first-stride push" | guess (matched by value only; not tried in the game) |
| gGoalieMedMatCoefRest | 0.005 | 0.35 | Likely The Ice House's "pad bounce": juicier rebounds off the pads | guess (gMediumMatCoefRest has the same game value) |

## How to offer it
- Say it is The Ice House's set, used with permission, and that nobody here has tested it as a whole.
- Step 1 is one draft of 8 changes. Test it as `skills/tuning-coach/references/test-in-play-now.md` says.
- Step 2 is a second draft of 2 changes, after step 1 was played.
- The Ice House changed about 130 settings in all; only these were matched. Do not guess the rest.
