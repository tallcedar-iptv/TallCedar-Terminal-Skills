# Checking

Sonku's notes: a stumble change together with a hit power change made hits overpowered. Keep hit drafts small (2 to 4
settings from this file) and never add stumble or hit power changes to them. Hit power is a curve the Tuner cannot
change; the two missed-hit stumble rows below (`gMinSpeedForTier2Miss`, `gMinSpeedForTier3Miss`) go in a draft of their own.

| Setting | Plain name | Other words | What it does | Game | Careful range | How sure |
|---|---|---|---|---|---|---|
| gPreContactMotionMaxSpeedPosDelta | Lunge into a hit | one button hit, speed burst | Lower means less lunging before contact | 0.07 | 0.035 to 0.07 | reported (Sonku, Hockey Modding Suite notes for 1.60; tried as part of a group that played well) |
| gPreContactMotionMaxAngleAdjust | Hits steer toward their target | homing, aim | Lower means less steering into the target | 0.3 | 0.15 to 0.3 | reported (Sonku, Hockey Modding Suite notes for 1.60; tried as part of a group that played well) |
| gPreContactMotionMaxCheckSpeed | Lunge top speed | hit speed | Top speed of the lunge | 0.3 | 0.25 to 0.3 | reported (Sonku, Hockey Modding Suite notes for 1.60; tried as part of a group that played well) |
| gCheckPreContactMotionCollisionRadius | Distance where a hit starts aiming | range, reach | How far away a check starts aiming at its target | 0.4 | 0.3 to 0.4 | reported (Sonku, Hockey Modding Suite notes for 1.60; tried as part of a group that played well) |
| gMinSpeedForTier2Miss | Speed for a stumble after a missed hit | whiff, follow-through | Higher means fewer wild stumbles after a miss | 0.25 | 0.25 to 0.35 | reported (Sonku, Hockey Modding Suite notes for 1.60; tried as part of a group that played well) |
| gMinSpeedForTier3Miss | Speed for the biggest missed-hit stumble | whiff, fall | Same, for the biggest stumble | 0.3 | 0.3 to 0.4 | reported (Sonku, Hockey Modding Suite notes for 1.60; tried as part of a group that played well) |
| gPlayerClassMinHitMagnitudeForKnockedOffPuck | Bump needed to knock the puck loose | lose puck, contact | Lower needs a smaller bump | 0.1 | 0.05 to 0.1 | reported (Sonku, Hockey Modding Suite notes for 1.60; tried as part of a group that played well) |
