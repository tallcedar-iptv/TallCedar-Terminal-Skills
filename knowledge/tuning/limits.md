# Limits for every tuning draft

- **At most 25 changes in one draft.** Copying 438 values from NHL 27 into NHL 24 at once broke the game, and nobody
  knows which values did it. Small groups have worked. Start smaller still: 3 to 8 changes, one area at a time.
- **Reported values.** For a line reported by The Ice House, their value is in the line. For a line reported by Sonku,
  the value Sonku used is the end of the careful range away from the game's value.
- **Half steps.** For a first try, move a setting about half of the way from the game's value to the far edge of its
  careful range, in the direction the player wants. When the game's value is already at the edge they want to go past,
  say so and leave the setting out. When nobody knows which way gives more of what the player wants, step toward the
  reported value, and say the direction is unknown. A value that was reported by someone may be used as it was reported.
- **Stay inside the careful range** in `notes/`. Never go past the game's own range: Overtime moves such a value back
  into its range anyway.
- **One area at a time,** so the player can tell what changed what.
- **Never suggest** a setting the notes say the game holds at zero in code (fatigue on shots, charging, hip check
  interference): changing it may do nothing.
- **Curves are out of reach.** The Tuner reads on/off, whole and decimal values only. Hit
  power is one. Say so instead of picking something close.
- **Four names on The Ice House's card are matched by their values only:** "first-stride push", "burst kick", "turning" and
  "drive up ice". The likely settings are in `notes/skating.md`. All four are guesses: offer them one at a time, each in a
  draft of its own, never as part of the Realism set.
- **Game version 01.00 differs.** The notes are for 01.60. On 01.00 there is no `gAllowStumbleInterferenceOnIncidental`, and
  `gGlassBreakCheckProbability` and `gGlassBreakPuckProbability` are both 0.15. With `find_settings`, believe the value it
  gives for the player's own game over the notes.
