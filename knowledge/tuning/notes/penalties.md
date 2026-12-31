# Penalties and rules

| Setting | Plain name | Other words | What it does | Game | Careful range | How sure |
|---|---|---|---|---|---|---|
| gPenaltyChancePoke | Penalty chance, poke check | tripping, calls, ref | Lower means fewer tripping calls from pokes | 1 | 0.75 to 1 | reported (Sonku, Hockey Modding Suite notes for 1.60; tried as part of a group that played well) |
| gAllowStumbleInterferenceOnIncidental | Interference on accidental bumps | interference, calls | Off stops interference calls on accidental bumps | true | true or false | reported (Sonku, Hockey Modding Suite notes for 1.60; tried as part of a group that played well) (set to false) |
| gCPU_RepeatedHooksGetDisciplineCheck | Computer's repeated hooks depend on discipline | hooking, cpu penalties | On, the computer takes fewer pointless hooks | false | true or false | reported (Sonku, Hockey Modding Suite notes for 1.60; tried as part of a group that played well) (set to true) |
| gPenaltyChanceDive | Penalty chance, diving | embellishment, dive | Chance a dive is called | 0.75 | 0.5 to 0.75 | guess |
| gDisallowPenaltyForTicksAfterPenalty | Pause between penalty calls | cooldown, calls | Ticks after a call before another can be called | 75 | 60 to 90 | guess |
| gDoubleMinorChanceOnHighStick | Double minor chance, high stick | four minutes, blood | Chance a high stick is a double minor | 0.2 | 0.15 to 0.3 | guess |
| gAIRules_Hybrid_XDistfromPuck | Hybrid icing, distance from puck | icing, race | Distance used to decide a hybrid icing | 22 | 18 to 26 | guess |

`gPenaltyChanceCharging` and `gPenaltyChanceHipCheckInterference` are 0 in the game. Sonku's notes say this needs a code
change, so the Tuner cannot turn them on. Do not suggest them.
