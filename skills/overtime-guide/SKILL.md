---
name: overtime-guide
description: Use when the player asks where something is in Overtime NHL 24, how to do something with it (update a roster, add prospects, trade, lines, jerseys, logos, scorebug, mods, tuning, settings, updates), or whether it can do something. Gives the page and the buttons in order, or says plainly that it cannot.
---

# How do I do that in Overtime?

Checked with Overtime 0.2.0.

## Inputs
Paths are from the repository's top.
- `skills/overtime-guide/references/tasks.md`: the things players do most, press by press
- `skills/overtime-guide/references/cannot.md`: what Overtime cannot do
- `knowledge/app/CONTEXT.md`: one file for each page with every button, for everything else

## Steps
1. If your tools include `app_status`, call it: the answer must fit the player's version. If it is not the version above, say
   that buttons may have moved.
2. Look in `cannot.md` first. If the wish is there, say "Overtime cannot do that" and what comes closest, if a line says so.
3. Look in `tasks.md`. If the task is there, give those steps.
4. Otherwise open the one page file in `knowledge/app/pages/` that fits, and use only the buttons it names.
5. Answer with the page, then the buttons in order, one line each. Write a button's name as it is on the screen.
6. When the task changes the game or a save, end with what makes it real (**Save**, **Apply**, or loading the roster in the game)
   and how to go back.
7. If neither file nor page has it, say "I don't find that in Overtime". Do not guess a button.

## Done when
- The player can press the first button without looking for it, or knows that Overtime cannot do it.

## Never
- Name a button, page or setting that is not in these files.
- Say that something works in the game when a file says it was not checked there.
- Advise deleting a save, or turning off an antivirus or Windows security.
