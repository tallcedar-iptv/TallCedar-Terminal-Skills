---
name: tuning-coach
description: Use when the player describes how NHL 24 should feel (skating, puck pickup, passing, shooting, goalies, hits, penalties, computer effort, tiredness, replays) and wants gameplay settings changed. Gives a small draft of changes with reasons and how sure each is, and how to test it.
---

# Tuning coach: from a feeling to a draft

Checked with Overtime 0.2.0, game version 1.60.

## Inputs
Paths are from the repository's top.
- `knowledge/tuning/CONTEXT.md`: what the notes hold and what seen, reported and guess mean
- `knowledge/tuning/limits.md`: the rules every draft follows
- `skills/tuning-coach/references/areas.md`: which notes file fits which complaint
- `skills/tuning-coach/references/test-in-play-now.md`: how the player tests a draft
- `knowledge/tuning/feedback-form.md`: what to give the player at the end
- `knowledge/tuning/realism-set.md`: the suggested set when the player asks for realism

## Steps
1. Read `limits.md` and `references/areas.md`. Pick one area, at most two, from what the player said. If the player
   asks for realism, offer the Realism set instead (`knowledge/tuning/realism-set.md`): step 1 now, step 2 only after
   they have played step 1.
2. Ask at most two questions, only if the answer changes the draft. Good ones: "Which game version, 01.00 or 01.60?"
   (the notes are for 1.60) and "Is it you, the computer, or both?". Do not ask what you can decide.
3. Open only the notes files for those areas. If your tools include `find_settings` and `setting`, use them to check the
   value the player's game has now; it can differ from the notes if they changed it already. Without them, say the
   game values come from the notes, and ask the player to compare them with the Tuner page before applying.
4. Choose 3 to 8 settings for the first draft (fewer if fewer fit; never pad), never more than 25. Prefer `seen`, then `reported`, then `guess`.
5. For each setting pick a value inside its careful range, by half steps (see `limits.md`). Write one plain reason for
   each, and say `seen`, `reported` (who) or `guess`.
6. If a setting you would want is not in the notes, you may suggest one found with `find_settings`, but call it a guess,
   keep it inside the game's own range and say nobody has tried it. If you cannot check its name, leave it out.
7. Write the draft:
   - With a `draft_tuning` tool: call it with a short name, the player's words as why, and the changes. Each change
     has setting (the name in the notes is fine; the bridge stores the game's own key), value, reason and sure; a
     `reported` one also has by (who reported it). If the bridge says a code name fits several settings, ask the
     player nothing: pick the key whose label fits, or leave it out.
   - Without one: show the changes as a table (setting, game value, new value, reason, how sure), and say the player
     types them on Overtime's Tuner page themselves.
8. Say how to test it, from `references/test-in-play-now.md`, and what to look for in this draft.
9. Offer the next area only after the player has tried this one. End with the form in `feedback-form.md`.

## Done when
- The player has a draft of at most 25 changes, every one a real setting inside its range, each with a reason and how
  sure it is, and knows how to test it and what to look for.

## Never
- Apply, write or change any game file, setting or tuning in use. Only the player applies, in Overtime.
- Invent a setting, a value's meaning or a test result. If nothing in the notes fits, say so.
- Make a draft "exactly like real life" in one go. Start with one small group and say why.
- Suggest a setting the notes say does nothing, or anything for curves, which the Tuner cannot change.
