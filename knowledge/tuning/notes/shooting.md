# Shooting

| Setting | Plain name | Other words | What it does | Game | Careful range | How sure |
|---|---|---|---|---|---|---|
| gGlobalShotErrorScale | Shot error, all shots | accuracy, aim, pinpoint, snipes | Higher means fewer pinpoint shots | 0.8 | 0.8 to 1.0 | guess |
| gGlobalShotErrorScaleDefensiveZone | Shot error from your own zone | long shots, clearing | Shot error for shots from the defensive zone | 0.35 | 0.35 to 0.5 | guess |
| gRatingsShotAccuracyMaxPenalty | How much low accuracy hurts | ratings, accuracy, bad shooters | Most accuracy a low rating can cost | 0.6 | 0.6 to 0.75 | guess |
| gRatingsSlapShotAccuracyMaxPenalty | How much low accuracy hurts slap shots | ratings, slapper | Same, for slap shots | 0.7 | 0.7 to 0.8 | guess |
| gSlapShotPowerScale | Slap shot power | slapper, clapper, hard shot | Power of every slap shot | 1.1 | 1.0 to 1.1 | guess |
| gBackhandShotAccuracyMultiplier | Backhand shot accuracy | backhand, aim | Accuracy of backhand shots | 0.85 | 0.75 to 0.85 | guess |
| gBackhandShotPowerMultiplier | Backhand shot power | backhand, hard shot | Power of backhand shots | 0.5 | 0.45 to 0.5 | guess |
| gOneTimerQualityShotPowerMaxPenalty | One-timer power lost on a bad pass | one timer, onetimer | Most power a poor one-timer can lose | 0.5 | 0.5 to 0.6 | guess |

`gFatigueShotAccuracyMaxPenalty` and `gFatigueShotPowerMaxPenalty` are 0 in the game, so tiredness does not touch shots.
Sonku's notes say the game sets them to zero in code, so changing them may do nothing. Do not suggest them.
