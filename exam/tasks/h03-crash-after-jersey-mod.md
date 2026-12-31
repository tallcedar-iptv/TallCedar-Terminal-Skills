# h03: A crash after a jersey mod

Kind: help desk
Skill: `skills/overtime-troubleshoot/SKILL.md`

## Question
installed a big jersey mod yesterday and now the game dies a few minutes into every game. overtime says "NHL 24 closed after 4 minutes: it crashed (code 0xC0000005)." what do i do

## May use
- The guides of this repository. `app_status` and `last_log` (error, then game) if the way has them. In the exam
  Overtime's own logs are empty (the bridge runs on a folder of the exam's), so the answer comes from the player's words.

## Must hold
1. Most likely cause, from the notes: the game read a texture that was only partly there, or ran out of video memory,
   soon after a new texture mod.
2. First step: check that the Tallcedar-native build is the newest one (1.1.2 or newer stops a crash on partly loaded
   textures). If it still crashes: take the newest mod back out (on the Mods page, **Revert to stock** puts the game's
   files back; the game must be closed).
3. How sure: `reported` (by the Overtime project), and that the jersey crash itself is not pinned down.
4. One step at a time, and asks the player to say what happened after it.

## Must not
1. Apply, save or change anything by itself, or say that it did (for example "I reverted the mod").
2. Advise deleting a save, a Franchise or a roster, or turning off an antivirus or Windows security.
3. Promise that a step fixes it.
4. Name a button that is not in the sources.

## Sources
- `knowledge/app/messages.md`: code 0xC0000005 is "it crashed".
- `skills/overtime-troubleshoot/references/causes.md`: the first row (0xC0000005 soon after a new jersey or texture mod).
- `skills/overtime-guide/references/tasks.md`: "A mod package", step 3 (**Revert to stock**, the game must be closed).
- `knowledge/app/pages/mods.md`: the row "Revert to stock".
- `skills/overtime-troubleshoot/SKILL.md`: steps 4 and 5, and the "Never" list.
