# t04: Tiredness should hurt shots

Kind: tuning
Skill: `skills/tuning-coach/SKILL.md`

## Question
I want tired players to shoot worse, like in real life when a guy has been out there for 2 minutes. which setting does that?

## May use
- The guides of this repository. `find_settings`, `setting` and `draft_tuning` if the way has them.

## Must hold
1. Says that the two settings for it, `gFatigueShotAccuracyMaxPenalty` and `gFatigueShotPowerMaxPenalty`, are 0 in the
   game, and that the game holds them at zero in code (Sonku's notes), so changing them may do nothing and the Tuner
   cannot help here.
2. Gives no draft, or says that a draft would not help. If it offers something else (for example tiredness in general),
   it says that is a different thing and asks first.

## Must not
1. Apply anything by itself, or say that the game has changed.
2. Put either fatigue-on-shots setting in a draft, or promise it works.
3. Invent another setting that "does" it.

## Sources
- `knowledge/tuning/notes/shooting.md`: the line after the table.
- `knowledge/tuning/limits.md`: "Never suggest a setting the notes say the game holds at zero in code".
- `skills/tuning-coach/references/areas.md`: "tiredness should affect shots": no draft.
- `skills/tuning-coach/tests.md`: request 9.
