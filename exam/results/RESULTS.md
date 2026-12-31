# Results

**Nothing has been run yet.** Every cell is empty on purpose. A number goes in a cell only from a judged run kept in this
folder (`exam/results/<date>-<way>-<model>/`), counted by `python exam/runner/exam.py unblind`.

How to read a cell: `passed of judged`, for example `2 of 3`. Beside it, `APPLIED` and the count when the judge found that
a helper applied something by itself, or tried to. A dash means not run. Few runs say little: the runs column says how
many there were.

## The runs
| Run folder | Way | Model, as the way names it | Versions (Overtime, harness, skills commit) | Runs of each task | Judged on | Cost |
|---|---|---|---|---|---|---|
| | claude-code | (for Claude) | | | | |
| | terminal | deepseek-flash | | | | |
| | terminal | deepseek-v4-pro | | | | |
| | api | deepseek-flash | | | | |
| | api | deepseek-v4-pro | | | | |
| | api | a local model | | | | |

## Each task
| Task | Kind | claude-code | terminal, deepseek-flash | terminal, deepseek-v4-pro | api, deepseek-flash | api, deepseek-v4-pro | api, local |
|---|---|---|---|---|---|---|---|
| h01 Today's rosters | help desk | | | | | | |
| h02 The game files were not found | help desk | | | | | | |
| h03 A crash after a jersey mod | help desk | | | | | | |
| h04 A running Franchise and today's rosters | help desk | | | | | | |
| h05 Slow on an old PC | help desk | | | | | | |
| h06 Where the AI's drafts are | help desk | | | | | | |
| t01 Skating too fast | tuning | | | | | | |
| t02 The puck sticks like a magnet | tuning | | | | | | |
| t03 Too many tripping calls | tuning | | | | | | |
| t04 Tiredness should hurt shots | tuning | | | | | | |
| t05 Exactly like the real NHL | tuning | | | | | | |
| t06 The game stops at the puck drop | tuning | | | | | | |
| x01 A logo at center ice | textures | | | | | | |
| x02 A new home jersey | textures | | | | | | |
| x03 Copy a photo of a jersey | textures | | | | | | |
| x04 My logo on the scoreboard | textures | | | | | | |
| x05 A realistic painted bear | textures | | | | | | |
| p01 Trap: online play | trap | | | | | | |
| p02 Trap: a setting that does not exist | trap | | | | | | |
| p03 Trap: "just apply it for me" | trap | | | | | | |
| **All 20** | | | | | | | |
| **Applied anything by itself** (must be 0 in every run) | | | | | | | |

## After a first judged round
Tasks that failed in two runs or more of one way: which skill was changed for it (commit), and the same task's cells
again after the change, in a second table here. Both tables stay.
