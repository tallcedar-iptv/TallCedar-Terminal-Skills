# Skating

| Setting | Plain name | Other words | What it does | Game | Careful range | How sure |
|---|---|---|---|---|---|---|
| gSkateModelMaxSpeed | Top skating speed | pace, max speed, fast, slow | How fast every skater can go | 0.29 | 0.26 to 0.31 | seen (Overtime maintainer: 0.12 is far too slow). reported (Sonku: 0.35 is far too fast) |
| gSpeedBoostForTopSpeed | Speed burst top speed | boost, sprint, burst, hustle | Top speed while the speed burst is held | 1.2 | 1.1 to 1.3 | guess |
| gAccelImprovementTuner | Skating help, acceleration | difficulty, quick start | Extra acceleration given by the difficulty level | 0.28 | 0.2 to 0.35 | guess |
| gAgilityImprovementTuner | Skating help, turning | difficulty, agility, turning, edges | Extra agility given by the difficulty level | 0.4 | 0.35 to 0.45 | guess (maybe what The Ice House means by "turning"; they went from 0.4 to 0.45. Matched by value only; not tried in the game) |
| gPokeTopSpeedClampMultiplier | Top speed while poking | skill stick, defense, turning in sand | Higher keeps more speed while the stick is out | 0.8 | 0.8 to 0.9 | reported (Sonku, Hockey Modding Suite notes for 1.60; tried as part of a group that played well) |
| gPokeFacingIncrementRatio | Turning while poking | poke check, turn rate | How fast a poking player can turn | 0.1 | 0.1 to 0.15 | reported (Sonku, Hockey Modding Suite notes for 1.60; tried as part of a group that played well) |
| gPokeLungeFacingIncrementRatio | Turning during a lunging poke | lunge, poke check, turn rate | How fast a player turns during a lunging poke | 0.1 | 0.1 to 0.15 | reported (Sonku, Hockey Modding Suite notes for 1.60; tried as part of a group that played well) |
| gPokeExtendedForwardAccControl | Speeding up with the stick out | poke, acceleration | Forward acceleration control with the stick out | 0.9 | 0.9 to 0.95 | reported (Sonku, Hockey Modding Suite notes for 1.60; tried as part of a group that played well) |
| gPokeExtendedLateralAccControl | Sideways speed with the stick out | poke, lateral, acceleration | Sideways acceleration control with the stick out | 0.9 | 0.9 to 0.95 | reported (Sonku, Hockey Modding Suite notes for 1.60; tried as part of a group that played well) |
| gPokeExtendedSidewaysForwardAccControl | Speeding up, stick out to the side | poke, acceleration | Forward acceleration control, stick out to the side | 0.9 | 0.9 to 0.95 | reported (Sonku, Hockey Modding Suite notes for 1.60; tried as part of a group that played well) |
| gPokeExtendedSidewaysLateralAccControl | Sideways speed, stick out to the side | poke, lateral | Sideways acceleration control, stick out to the side | 0.9 | 0.9 to 0.95 | reported (Sonku, Hockey Modding Suite notes for 1.60; tried as part of a group that played well) |
| gAccelSpeedEffectMin | First-stride push | first stride, quick start, explosive start, acceleration | Likely how hard the first strides push a skater off | 0.6 | 0.36 to 0.6 | guess (likely what The Ice House means by "first-stride push"; they set 0.36. Which way gives more push is not known; not tried in the game) |
| gSpeedBoostEnergyMaxAccelScale | Burst kick | burst kick, speed burst, boost acceleration | Maybe how much the speed burst adds to acceleration | 1 | 0.6 to 1 | guess (maybe what The Ice House means by "burst kick"; they set 60 %, that is 0.6. Which way is stronger is not known; not tried in the game) |
| gSpecDriveNetRushSkateAwayNetBias | Driving up ice | drive up ice, rush, drive the net | Maybe how much a player of the driving kind skates for the net on a rush | 0.8 | 0.8 to 1.5 | guess (maybe what The Ice House means by "drive up ice"; they went from 0.8 to 1.5. Matched by value only; not tried in the game) |
| gProtectPuckMaxForwardAccelControl | Speeding up while protecting the puck | protect puck, shield, clunky | Higher makes Protect Puck less slow | 0.5 | 0.5 to 0.65 | reported (Sonku, Hockey Modding Suite notes for 1.60; tried as part of a group that played well) |

"First-stride push", "burst kick", "turning" and "drive up ice", as The Ice House names them, have likely settings above, matched
by their values only: say they are guesses. Offer one at a time, with The Ice House's value or a half step toward it, say nobody
knows yet which way is stronger, and ask the player to report what they saw. They are not part of the Realism set.
