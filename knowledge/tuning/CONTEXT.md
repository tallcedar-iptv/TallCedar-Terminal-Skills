# Tuning knowledge

What is known about NHL 24's gameplay settings (game version 1.60), so a helper does not guess from odd names alone.

## Files
`notes/` holds one file for each area: `skating.md`, `puck-pickup.md`, `passing.md`, `shooting.md`, `goalies.md`,
`checking.md`, `penalties.md`, `ai-effort.md`, `fatigue.md`, `camera.md`, `presentation.md`. `feedback-form.md` is how a
player reports what they tried. `limits.md` holds the rules every draft follows.

## Each line
Setting (the game's own name), plain name, other words players use, what it does, the game's value, a careful range,
and how sure:
- `seen`: somebody changed it and saw the effect, named.
- `reported`: another player or modder says so, named. "Tried as part of a group" means it was not tried alone.
- `guess`: from the name only. Say so to the player every time.

The careful range is where a first try should stay. It is always inside the game's own range. For a guess it is a small
step around the game's value, not a known safe value.

## Credits
Sonku's NHL 24 notes in Hockey Modding Suite, and The Ice House's tuner list of 22 December 2026, are used with
permission. Their values were tried in groups.

The 21,000 or so settings not in these notes have no known meaning. A helper may find them with the app's
`find_settings` action, and must call any of them a guess.
