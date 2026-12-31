---
name: arena-screens
description: Use when the player wants the ribbon round the arena or the scoreboard's pictures changed.
---

# Ribbon and scoreboard

Checked with Overtime 0.2.0, game version 1.60. The places and sizes were read from the untouched game.

## Inputs
Paths are from the repository's top.
- `skills/design-basics/SKILL.md`: how every design is started, drawn, looked at and handed over
- `knowledge/textures/rink.md`: the small films and their picture sizes

## Steps
1. Read both files above.
2. Work out the pictures inside the slot: 256x1024 is 32 of 256x32; 256x4096 is 32 of 256x128. Look at the original to be sure. A preview of a narrow slot is small: look at one or two of the 32 by drawing them larger first.
   A team's ribbon has several slots (`logo`, `cheer` and others), and when each one plays is not known. Take the logo and cheer ones, and say so.
3. Draw one picture as a `<symbol>` or group, and place it 32 times with `<use>`, each moved down by one height.
4. Movement: shift the words by the same amount from picture to picture. The width of the words and their gap, divided by 32, makes picture 32 lead back into picture 1. The speed in the game is not known.
   Keep the thin strip of light along the lower edge of each picture if the original has one.
5. Letters in a ribbon are at most 32 high. Two or three words, bold.
6. Draw, look and hand over as `design-basics` says.

## Done when
- Each of the 32 pictures is whole and none runs into the next.
- The draft passes `check_design`, and the player knows where to apply it.

## Never
- Draw one large picture over the whole slot. The game shows it in slices.
- Promise a change to the score shown on TV.
