---
name: texture-guide
description: Use when the player wants any picture in the game changed: jersey, logo, ice, boards, gear or menus. Says which one or two guides to open.
---

# Which texture guide

Checked with Overtime 0.2.0, game version 1.60. The places and sizes were read from the untouched game.

## Inputs
Paths are from the repository's top.
- `knowledge/textures/CONTEXT.md`: what is known about textures
- `skills/design-basics/SKILL.md`: how every design is started, drawn, looked at and handed over

## Steps
1. Find the row that fits what the player said. Open `design-basics` and that guide, and no others.

   | The player says | Guide |
   |---|---|
   | a photo of a real jersey or kit, to be copied | `copy-from-photo` |
   | a whole set, a new team's kit, jerseys and gear together | `jersey-set` |
   | jersey, sweater, home, away, third | `jersey` |
   | gear to match a jersey or a team, gloves | `gear-to-match` |
   | pants, socks | `pants-and-socks` |
   | number or name lettering, captain's C | `names-and-numbers` |
   | jersey picture in the menus | `jersey-menu-picture` |
   | team logo, logo in the score or menus, crest | `team-logo` |
   | center ice | `center-ice` |
   | ads or lines on the ice | `ice-markings` |
   | boards, adverts round the rink | `rink-boards` |
   | ribbon, scoreboard, screens | `arena-screens` |
   | helmet, goalie mask | `helmets-and-masks` |
   | pads, blocker, trapper, goalie stick | `goalie-gear` |
   | stick | `sticks` |
   | menu background, tile, banner | `menu-pictures` |

2. If two kinds are asked for ("a new jersey, also in the menus"), do the first one, hand it over, then the second.
3. If no row fits, call `list_slots` with the player's words and say what there is. Say that no guide covers it.
4. Without Overtime's actions you cannot see or make a texture. Say so, and point to Tools, Assistant in Overtime.

## Done when
- One guide is open and the player's wish is clear.

## Never
- Open every guide to be safe. It only fills your head.
