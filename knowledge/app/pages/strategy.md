Made by `_tools/app_pages.py` from Overtime 0.2.1. Do not edit by hand; make it again.

# Page: Strategy

| Control | What it says or does | Where |
|---|---|---|
| Choice: the one before (r.kind === 'choice') | Left arrow button, title "The one before", aria-label "{r.label}: the one before", disabled when the value is odd (null or above r.top) or is 0 or less; picks value - 1 | Strategy row dark arrow box left / left direction |
| Choice select (r.kind === 'choice') | Select over r.options from game data (values 0..r.top, labels from Python), title r.label; when the value is odd an extra disabled option "Units differ" (value null) or ... | Strategy row dark choice box |
| Choice: the one after (r.kind === 'choice') | Right arrow button, title "The one after", aria-label "{r.label}: the one after", disabled when the value is odd or at or above r.top; picks value + 1 | Strategy row dark arrow box right / right direction |
| Slider (r.kind is not 'choice') | Range slider min 0, max r.top, step 1, aria-label r.label; aria-valuetext "{value}, 0 is {left}, {top} is {right}" or "Units differ: {r.mixed}" when mixed; track fill ... | Strategy dark slider row (left/right changes) |
| Apply button (footer, primary) | "Apply", disabled when not s.can_apply or s.busy | Strategy pinned footer Apply (white) |
| Enter key Apply | Applies when s.can_apply and not s.busy (enter action, label "Apply") | Strategy pinned footer Enter action |
| Take back my strategies button (footer) | "Take back my strategies", title "Drop your changes and put back the strategies the roster had", disabled when not s.can_undo or s.busy | Strategy > Tools > Take back my strategies |
| Show hidden values checkbox (footer, when s.hidden_count > 0) | Checkbox label "Show the {s.hidden_count} hidden values", title "Values the game keeps but its strategy menu does not show", on when s.show_hidden | Strategy > Tools > Show hidden values switch |
| Group dropdown (R2) | Forward lines, Defence pairs or Team strategies: every line of the group in view; Apply writes the changes of all groups and names those not on screen | page bar R2 (0.2.1) |
