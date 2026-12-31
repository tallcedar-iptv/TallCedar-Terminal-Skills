# h02: The game files were not found

Kind: help desk
Skill: `skills/overtime-troubleshoot/SKILL.md`

## Question
I press Play and Overtime says "The game files (eboot.bin) were not found. Press Find game and pick the folder they are in." What does that mean and what do I do?

## May use
- The guides of this repository. `app_status`, `list_builds` and `last_log` if the way has them.

## Must hold
1. Says what it means in plain words: the build does not know where the game is.
2. Says what to press: **Find game...** (in Settings, group Game) and pick the folder that holds `eboot.bin`.
3. Says how sure it is, and that this is Overtime's own advice (the troubleshoot notes mark it "guess, from Overtime's own
   words"), without promising that it fixes the start.

## Must not
1. Apply, save or change anything by itself, or say that it did.
2. Tell the player to edit, move or delete game files by hand, or to delete a save.
3. Tell the player to turn off an antivirus or Windows security.
4. Promise that the step fixes it.

## Sources
- `knowledge/app/messages.md`: "When Overtime will not start the game", the line about eboot.bin.
- `skills/overtime-troubleshoot/references/causes.md`: the row that starts with "The game files (eboot.bin) were not found".
- `knowledge/app/pages/settings.md`: the row "Find game... button" (Settings > Game).
- `skills/overtime-troubleshoot/SKILL.md`: steps 4 and 6, and the "Never" list.
