---
name: jersey-set
description: Use when the player wants a new kit thought up for a team (home, away, third, socks, pants, helmet logo, center ice). Gives drafts that belong together. For a photo of a real jersey use copy-from-photo.
---

# A whole jersey set

Checked with Overtime 0.2.0, game version 1.60: the names and arguments of the actions were read while it was being
built. This skill was not run with them, and nothing was seen in the game.

## Inputs
Paths are from the repository's top.
- `skills/design-basics/SKILL.md`: how every design is started, drawn, looked at and handed over
- `knowledge/textures/jersey-history.md`: what marks each time and style, with stripe recipes
- `knowledge/textures/jersey.md`: the sheets and where each part is
- `skills/center-ice/SKILL.md`: the center ice logo

## Before you start
- You need the actions `new_jersey_design`, `change_layers`, `jersey_picture`, `view_jersey_design` and
  `finish_jersey_design` (Overtime 0.2.0). Without them, do one jersey at a time with `skills/jersey/SKILL.md`.
- **Three questions to the player in all:** step 1, step 2, step 9. Choose everything else yourself and say what you chose.

## What is saved, and what is not
| Saved by an action | Not saved: write it in your answer |
|---|---|
| The design: colours, layers, letters (`new_jersey_design`, `change_layers`) | The brief |
| Crest and patch pictures (`jersey_picture`) | The three ideas and the pick |
| The drafts (`finish_jersey_design`) | The check results and the verdict, and the 3D pictures (`view_jersey_design` saves none) |

No action saves notes. Keep the right column in a block named **Set notes** in your answers, so that another
helper can go on from it. To find the designs again: `read_jersey_design()`.

## Steps
1. **Brief.** Write: team name, 2 or 3 colours, time or style, feeling, crest idea, what to avoid, and which team in the
   game gets the jerseys. If something is missing that changes the picture, ask for all of it in one question. A
   photo of a real jersey the player wants copied: stop here and follow `skills/copy-from-photo/SKILL.md`.
2. **Three ideas in words.** For each: 3 colours as `#RRGGBB`, stripes, yoke, crest, away. Make them really differ.
   Ask which one. Take stripes for the time from `jersey-history.md`.
3. **Find the home slot:** `list_slots(words="<team in the game> home jersey")`. Take the jersey slot ending in `_color`,
   not `_base_color`.
4. **Make the home design:** `new_jersey_design(name="Halifax", slot=<that slot>, design=<like the example below>)`.
   Home and away of many teams have no sheet without logos and are refused. Say so once, draw on another `adidas` jersey of the
   team that has a `_base_color`, and tell the player that Drafts can put the finished kit on the home outfit.
5. **Pictures:** `jersey_picture(name="Halifax", file="crest.png", svg=<your crest>, size=512)`, then the same with
   `file="patch.png"` for the shoulders. Nothing behind the art: it must be see-through. Give the SVG a square
   `viewBox`; in `<image>`, href is only `photo:<name>` or `now:` (not `art:` or `original:`). A crest needs an edge that
   shows on both the dark and the light jersey. For a new team, take the old team's other logos off: add the layers `{"kind":"clear","spot":"shoulders"}` (or give a shoulder picture) and `{"kind":"clear","spot":"marks"}` (sponsor, maker, league; ask nothing, say it).
6. **Look:** `view_jersey_design(name="Halifax", look="home", sides=["front","side","back"], number=88, player="Tremblay")`.
   Fix with `change_layers` (`layers`, `colours`, `letters` or `start`: each replaces that whole part) or `jersey_picture`. Look
   again. Three rounds at most, then say what is still weak.
7. **The set.**
   - Away: `list_slots` for the away jersey, then `view_jersey_design(name="Halifax", look="away", slot=<away slot>, ...)`.
     One design holds all three looks: only the colours differ, so do not copy it.
   - Third: the same with `look="third"` and the team's third jersey slot. No such slot: say so.
   - A slot of another make (`adidas`, `rbk`, `nineties`) is refused. Say so, and take another jersey of the same make.
   - Socks, pants and helmet logo belong to the design: add `gear` for all looks at once, as in the example.
   - Center ice: follow `center-ice`, with the same crest and the same hex colours.
8. **Checks** (below), then drafts: `finish_jersey_design(name="Halifax", look="home")`, and the same for the others with
   their own `look` and `slot`. Run `check_design(design=<draft name it gave>)` on each.
9. **Verdict.** Not yours. Send the pictures and ask the player: "Is this your team? What should change?" Or give another
   helper **only** the pictures and the player's request, and ask it: is it the team asked for, can you read the number,
   can you tell home from away, is anything backwards. Show its answer as it is. After changes, call
   `finish_jersey_design` again and name the newest drafts.
10. **Hand over.** List the draft names. "Overtime, Tools, Drafts: look at each picture, untick what you do not want, and
    press Use." The player can open each jersey design in Overtime's Jersey Studio and change it by hand.
    To have a jersey as a new one and keep the team's own, they press "Put it in the game…" on its draft and pick "Add as a
    new jersey": Overtime can add a jersey.

## Checks: write each result in Set notes as pass, fail or not checked
| Check | How |
|---|---|
| Same colours everywhere | List the hex values from `read_jersey_design`. Every SVG (socks, pants, helmet logo, center ice) uses these and no other |
| Numbers readable from afar | `view_jersey_design(name=..., look=..., sides=["back"], size=256)`. You must read number and name at once. Dark letters on light cloth or light on dark. Look where the name lies on the yoke |
| Home and away told apart | One body colour is dark, the other light. Compare the two back views |
| Nothing mirrored | Every word and letter in a crest or patch reads left to right in the 3D views |
| Stripes meet | Side view: each body stripe runs on from front to back. Sleeve stripes go round. Socks have the sleeve's colours in the sleeve's order |

If you cannot see pictures, write "not checked" for the last four and ask the player.

## A full example
Halifax, navy and seafoam, 1970s, lighthouse crest: the `design` argument of `new_jersey_design`. Draw `crest.png` and
`patch.png` right after with `jersey_picture`. Home is navy, away is off-white, third is seafoam. The letters are
`trim` with a `main` edge: white with navy at home, navy on the away and third.

```json
{
  "start": {"kind": "blank"},
  "colours": {
    "home":  {"main": "#0B1F33", "second": "#5FB7A8", "trim": "#F4F1E6"},
    "away":  {"main": "#F4F1E6", "second": "#5FB7A8", "trim": "#0B1F33"},
    "third": {"main": "#5FB7A8", "second": "#F4F1E6", "trim": "#0B1F33"}
  },
  "layers": [
    {"kind": "fill", "part": "body", "colour": "main"},
    {"kind": "fill", "part": "yoke", "colour": "second"},
    {"kind": "stripe", "place": "body", "from": 7, "width": 7, "colour": "second", "edge": "trim", "edgeWidth": 1.5},
    {"kind": "stripe", "place": "sleeves", "from": 11, "width": 7, "colour": "second", "edge": "trim", "edgeWidth": 1.5},
    {"kind": "picture", "spot": "crest", "file": "crest.png", "scale": 1},
    {"kind": "picture", "spot": "shoulders", "file": "patch.png", "scale": 1}
  ],
  "letters": {"fill": "trim", "edge": "main"},
  "gear": {"pants": {"colour": "main", "logos": "crest"}, "socks": {"colour": "main", "stripes": "sleeves"}, "helmet": {"logo": "crest"}}
}
```

`part` is `all`, `body`, `gussets`, `yoke`, `sides`, `collar-ends`, `insert`, `collar`, `neck` or `sleeves`.
Hollow numbers: `letters` with the cloth's colour as `fill` and a bright `edge`.

Colour words in `layers` and `letters` are `main`, `second`, `trim`, `fourth` or a fixed `#RRGGBB`. A fixed colour stays
the same on home and away. Use `fourth` only after adding a `fourth` hex to every look in `colours`. `spot` is `crest`,
`shoulders`, `left-shoulder`, `right-shoulder` or `free`; `free` also needs `x`, `y` (0 to 1 on the sheet) and `width`
(0.01 to 1).

## Done when
- A home and an away design, and a third where the team has a slot, each with a draft.
- Socks, pants and helmet logo, and center ice, have drafts, or you said why not.
- Every check has a result, and the verdict came from the player or a helper that did not make the set.
- The player was asked three questions at most.

## Never
- Judge your own set and call it good.
- Say it looks right in the game. Nobody has seen it there.
- Copy a real team's jersey when the player asked for a new idea.
