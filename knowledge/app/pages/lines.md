Made by `_tools/app_pages.py` from Overtime 0.2.1. Do not edit by hand; make it again.

# Page: Lines

| Control | What it says or does | Where |
|---|---|---|
| Page switcher (when s.shown) | Segmented control over s.pages from Python: Even strength, Power play, Penalty kill, 4 on 4, 3 on 3, Extra attackers, Shootout, Letters; the picked value is s.page | Page bar R2 Lines dropdown |
| Repair lines button (b.can_repair; caution button, small when not full) | "Repair lines", title "One edit: Undo takes it back", disabled while s.busy | Lines > Tools > Repair lines |
| Deal all lines again button (not b.can_repair, full, b.can_deal) | "Deal all lines again", disabled while s.busy | Lines > Tools > Deal all lines again |
| Slot button (one per slot in each unit) | Place button with label K (LW, C, RW, LD, RD, G or letter slot label), player name or "Empty", and faint "{position} · catches/shoots {hand} · {overall ?? 'no rating'}" ... | Lines dark slot blocks |
| Escape key on a picked place | Releases the picked place (calls lines_slot with no player) and returns focus to its slot when it was picked by keyboard | Lines page, Circle/Escape clears the picked place |
| Up/Down arrow in the player list | Moves focus to the previous/next enabled player row | Lines player list, D-pad/arrow moves |
| Player list (on any page except the letters page) | Scroll list of player row buttons: name, faint "{position} · catches/shoots {hand} · {overall ?? 'no rating'}", letter badge when p.letter, places as "{unit title} · ... | Lines side column player list |
| Letters list (when s.page === 'letters') | Scroll list of letter rows: player name and faint details, faint "Changed" when p.letter_changed else "Scratched" when not dressed, and the letter choice; row classes ... | Lines full-width Letters list |
| Letter choice per player (letters page) | Segmented with fixed options C, A, None; value is p.letter; picking calls lines_letter for p.id | Lines Letters C / A / None segmented row |
| Apply button (footer, primary) | "Apply", disabled when not s.can_apply or s.busy | Lines pinned footer Apply (white) |
| Enter key Apply | Applies when s.can_apply and not s.busy (enter action, label "Apply") | Lines pinned footer Enter action |
| Take back my lines button (footer) | "Take back my lines", title "Drop your changes and put back the lines the roster had", disabled when not s.can_undo or s.busy | Lines > Tools > Take back my lines |
| Fill from Daily Faceoff button (footer, when s.can_fill) | "Fill from Daily Faceoff", title "Looks up this team's announced lines at dailyfaceoff.com and asks before it changes anything", disabled while s.busy | Lines > Tools > Fill from Daily Faceoff |
| Page deal button (footer, when s.shown and s.deal) | Label s.deal from Python, e.g. "Deal all lines again" on the even page, "Deal the power play again", "Deal the penalty kill again", "Deal 4 on 4 again", "Deal 3 on 3 ... | Lines > Tools > Deal all lines again |
