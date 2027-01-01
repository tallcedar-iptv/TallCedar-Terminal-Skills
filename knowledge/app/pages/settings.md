Made by `_tools/app_pages.py` from Overtime 0.2.1. Do not edit by hand; make it again.

# Page: Settings

| Control | What it says or does | Where |
|---|---|---|
| Card 1 info "?" button | "?" help button (aria-label "More about this", title "Where is NHL 24?"); opens the popover | Settings > Game row title tooltips (no ? button) |
| Find game... button | "Find game..." (primary when no game folder yet, ghost otherwise; title "Pick the folder with eboot.bin, or a build's folder"). In a browser with no folder picker it ... | Settings > Game, Find game... |
| Copy saves and settings button | "Copy saves and settings across", on Home under Worth doing now while the `setup` slice has `move` | Home > Worth doing now |
| Game builds rows | Settings > Game, the Game builds card: each build's version and state, Update, Cancel, Put the files back, Check builds, Versions and notes (what is new, versions, roll ... | Settings > Game > Game builds |
| Download build button | "Download <build name>" per missing build (hilals, HajDEO); title explains newest release goes in the app folder, game not copied | Settings > Game, Download <build> |
| Apply Utah update button | "Apply Utah update to all builds"; long title lists textures, 01.60 colours, hilals 01.00 exe swap and backup, rosters untouched | Settings > Game, Apply Utah update to all builds |
| Restore stock Utah files button | "Restore stock Utah files"; disabled when nothing installed and no colours applied; title explains undo through Suite backups, exe not restored | Settings > Game > Tools > Restore stock Utah files |
| Check Utah colours button | "Check Utah colours"; title "Reads the game files of every build and says whether the Utah team colours are in them. It changes nothing." | Settings > Game > Tools > Check Utah colours |
| Folder rows | One row per folder: labels from Python (Build, Game, Settings and controls, Rosters, Overtime's backups); path or "Not there yet" | Settings > Game, Folders fold |
| Open folder button | "Open"; disabled when the folder is not there | Settings > App > Tools > Open roster folder |
| Check again button | "Check again" | Settings > Game, Check again |
| Card 2 info "?" button | "?" help button (aria-label "More about this", title "Boost performance"); opens the popover | Settings > Picture and Performance row title tooltips |
| Build picker | Select of builds (labels from Python; first option "Pick a build" when none current; title from build about) | Settings > Game, Build select |
| Set up build button | "Set it up" (primary) or "Set up again" (ghost when memory fix already ready); opens the "Set up the Tallcedar-native build" window | Settings > Game, Set it up / Set up again |
| Memory fix switch | Label "Memory fix"; switch "Give graphics memory back" | Settings > Performance, Memory fix |
| Render resolution control | "Automatic", "1080p", "1440p" (from 8 GB), "4K" (from 12 GB); shown for the Tallcedar-native build from emulator 1.1.7; new in 0.1.43 | Settings > Performance, Render resolution |
| Settings for a weaker PC button | "Settings for a weaker PC"; asks first and lists what changes; new in 0.1.43 | Settings > Performance, Weaker PC |
| Put my settings back button | Conditional render.weaker: "Put my settings back"; new in 0.1.43 | Settings > Performance, Weaker PC |
| Output size control | Label "Output size"; segmented of sizes from Python | Settings > Picture, Output size |
| Display control | Label "Display"; segmented of modes from Python | Settings > Picture, Display |
| V-Sync switch | "V-Sync" inside the Display row; title varies: "Frame generation keeps V-Sync off" / "Present mode is Immediate (Game settings): frames can tear" / "On: no tearing, a ... | Settings > Picture, V-Sync |
| Frame generation control | Shown only while the file has it on; label "Experimental frame generation (2x)" with the multiple in use; note says it is no longer offered and that V-Sync comes back, ... | Settings > Performance, Experimental frame generation |
| Frame rate control | Shown when the build has frame rate; label "Frame rate"; segmented of rates from Python (e.g. "60 FPS"); above 60 a note: "NHL 24 is made for 60: a higher limit gives ... | Settings > Performance, Frame rate |
| Cutscenes and menus control | Label "Cutscenes and menus"; "Full speed" or "Steady 30, as on the console" ("Half the limit (N)" at another limit), plus "Automatic" only in the Tallcedar-native build ... | Settings > Performance, new row Cutscenes and menus |
| Upscaler control | Label "Upscaler"; segmented of upscalers from Python (DLSS option disabled with its reason as title) | Settings > Picture, Upscaler |
| DLSS quality control | Shown when DLSS is on; label "DLSS quality"; segmented of qualities from Python | Settings > Picture, DLSS quality |
| Sharpness control | Shown for FSR/DLSS; label "Sharpness"; slider 0-1000 shown as "<n> %", written when let go; disabled when ReShade sharpening is on; note "ReShade does the sharpening ... | Settings > Picture, Sharpness |
| Textures control | Shown when the build has texture options; label "Textures"; segmented of LODs from Python | Settings > Picture, Textures |
| 16x filtering switch | "16x filtering" inside the Textures row | Settings > Picture, 16x filtering |
| Stretch to fill switch | "Stretch to fill" inside the Picture row (shown when the build has it); title "No black bars on a screen that is not 16:9, but shapes get wider or taller" | Settings > Picture, Stretch to fill |
| PS4 Pro mode switch | "PS4 Pro mode" inside the Picture row (shown when the build has it); title "Experimental: finer shadows and reflections, needs more graphics memory" | Settings > Performance, PS4 Pro mode |
| F9 overlay switch | Label "F9 overlay"; switch toggles the overlay on/off | Settings > Performance, Overlay (aria-label F9 overlay) |
| Overlay view control | Shown when overlay is on: segmented Off / Compact / Detailed; Off title "Hidden until you press F9" | Settings > Performance, At the start |
| Show FPS switch | Shown when overlay is on: "Show FPS" | Settings > Performance, Show FPS |
| Hide Overtime switch | Label "Overtime window"; switch "Hide Overtime while you play" (shown when the app can hide while playing) | Settings > App, Hide Overtime |
| Game settings button | Gear icon + "Game settings"; disabled when the build has no settings file or it could not be read; opens the Game settings window | Settings > Game, Game settings... |
| Controllers button | Gamepad icon + "Controllers"; same disabled rule; opens the Controllers window | Settings > Controllers, Controllers... |
| Keyboard button | Keyboard icon + "Keyboard"; same disabled rule; opens the Keyboard window | Settings > Controllers, Keyboard... |
| Battery lines | One line per controller from Python: "<name> (wireless): <battery text>", coloured by state; battery text variants: "Full, plugged in", "About <n>%, charging", ... | Settings > Controllers, Battery lines |
| Colours button | "Colours" / "Done" on the first controller line; opens the battery colour picker | Settings > Controllers > Tools > Battery colours... |
| Battery colour inputs | Shown when the colour picker is open: three colour inputs labelled "On battery", "Low (<low>% or less)", "Charging or full"; saved 300 ms after the pick rests | Window: Battery colours (from Settings > Controllers > Tools) |
| Card 3 info "?" button | "?" help button (aria-label "More about this", title "Franchise copies"); opens the popover | Settings |
| Franchise copy list | One row per copy: label from Python (date/name), meta "<when> · <size>" | Settings > App, Franchise copies list |
| Put back button | "Put back" per copy; disabled while busy or game running; title "Copies the Franchise that is there now first, then puts this copy back" or "Close NHL 24 first" | Settings > App > Tools > Put back <copy> |
| Card 4 info "?" button | "?" help button (aria-label "More about this", title "Which roster do you work on?"); opens the popover | Settings > App row title tooltips |
| Roster list | Radio group "Your rosters": one row per roster with name, meta "<place>" (when different from name), "Saved <date>"; picked row is marked; clicking picks it | Settings > App, Your rosters list |
| Open folder button | "Open folder" on a roster row; opens the roster's folder | Settings > App > Tools > Open roster folder |
| Copy... button | Shown on a roster row without a problem when another build exists; disabled while busy or game running; title "Copy this roster to another build" / "Close NHL 24 first"; ... | Settings > App > Tools > Copy roster... |
| App colour | Row "App colour" in Settings > App: Purple / Blue / Teal; saves at once in localStorage and changes the whole app colour | Settings > App step row |

# Window: Game settings

| Control | What it says or does | Where |
|---|---|---|
| Tab strip | Tabs from Python (General, Graphics, Input, Log, Debug; only tabs with fields are sent); one button per tab, picked tab marked | Same window |
| Setting rows | One row per setting from Python on the open tab: label, control by kind (checkbox, select, device, GPU select, slider with value and unit, number field, text field), ... | Same window |
| Restore defaults button | "Restore defaults" (footer, left); disabled while loading, busy or blocked | Same window |
| Yes, restore button | "Yes, restore" (danger, small); fills every unlocked field with its default | Same window |
| No button | "No" (ghost, small); closes the confirm | Same window |
| Close button | "Close" (ghost) | Same window |
| Apply button | "Apply" (ghost); disabled when nothing changed, busy or blocked; saves without closing | Same window |
| Save button | "Save" (primary); disabled while busy or when blocked with unsaved changes; saves and closes; re-reads the settings when refused with changed file | Same window |

# Window: Controllers

| Control | What it says or does | Where |
|---|---|---|
| Button mapping selects | One select per PS4 output from Python (Cross, Circle, Square, Triangle, L1, R1, L2, R2, L3, R3, Options, Touchpad click, D-pad up/down/left/right); options from Python ... | Same window |
| Left stick select | Label "Left stick"; options Left stick / Right stick | Same window |
| Right stick select | Label "Right stick"; options Left stick / Right stick | Same window |
| Deadzone sliders | Label "Left stick" and "Right stick", each with Inner and Outer sliders 1-127 showing the number (aria-label "<side> stick <Inner/Outer>") | Same window |
| Light select | Label "Light"; options "The game's own", "One colour", and "Follow the battery" only when the build supports it | Same window |
| Lightbar colour input | Shown when Light is "One colour": "Colour", colour input | Same window |
| Lightbar battery colours | Shown when Light is "Follow the battery": three colour inputs "On battery", "Low (<low>% or less)", "Charging or full" | Same window |
| Restore defaults button | "Restore defaults" (footer); disabled while loading, busy or blocked | Same window |
| Yes, restore button | "Yes, restore" (danger, small); fills the shipped defaults | Same window |
| No button | "No" (ghost, small) | Same window |
| Close button | "Close" (ghost) | Same window |
| Apply button | "Apply" (ghost); disabled when nothing changed, busy or blocked | Same window |
| Save button | "Save" (primary); disabled while busy or when blocked with unsaved changes; saves and closes; re-reads when refused with changed file | Same window |

# Window: Keyboard

| Control | What it says or does | Where |
|---|---|---|
| Key slot rows | One row per PS4 output from Python (Cross ... Right stick half speed); 3 slots each (more if bound); each slot button shows the pretty key combo or is empty; title ... | Same window |
| Capturing slot | While capturing, the slot button reads "Press a key..."; other slots are disabled; Escape cancels; up to 3 keys or modifiers or mouse buttons or wheel | Same window |
| Mouse moves select | Label "Mouse moves"; options Nothing / The left stick / The right stick | Same window |
| Mouse parameter sliders | Shown when Mouse moves is not Nothing: one slider per mouse parameter from Python with label from map (Deadzone offset, Speed, Speed offset), own range and step, value ... | Same window |
| Emulator key slots | One label + slot button per emulator hotkey from Python (Fullscreen on / off, The emulator's FPS counter, Pause the emulator, Reload these bindings, Quit the game, Mouse ... | Same window |
| Restore defaults button | "Restore defaults" (footer); disabled while loading, busy, capturing or blocked | Same window |
| Yes, restore button | "Yes, restore" (danger, small); fills the shipped default keys | Same window |
| No button | "No" (ghost, small) | Same window |
| Close button | "Close" (ghost); while capturing it cancels the capture instead | Same window |
| Apply button | "Apply" (ghost); disabled when nothing changed, busy, capturing or blocked | Same window |
| Save button | "Save" (primary); disabled while busy, capturing or when blocked with unsaved changes; saves and closes; re-reads when refused with changed file | Same window |

# Window: Copy to another build

| Control | What it says or does | Where |
|---|---|---|
| Target build control | Shown when more than one build is a target: segmented of target build names from Python; first pick defaults to the Tallcedar-native build if present | Same window |
| Slot list | Radio group "Slots": one row per slot of the target build with label from Python (slot label), the roster name under it when taken and not "Custom Roster", and a tag ... | Same window |
| Cancel button | "Cancel" (big) | Same window |
| Copy button | "Copy" (primary, big), or "Write over it..." when the chosen slot is taken; disabled when no slot is picked or the copy is blocked; closes the window and copies | Same window |

# Window: Set up the Tallcedar-native build

| Control | What it says or does | Where |
|---|---|---|
| Game folder list | Radio group "Game folder": one row per game folder from Python with its label and path; "The folder in use" is appended when the current game folder is not already ... | Same window |
| Another folder button | "Another folder..."; opens the folder picker (typed path prompt in a browser); adds the picked folder as the choice | Same window |
| Copy settings checkbox | Shown when a twin build exists: "Copy the settings and controls of <twin build name>" (on by default when the build is not ready yet) | Same window |
| Copy rosters checkbox | Shown when a twin build exists and it has rosters: "Copy its roster too (the originals stay)" or "Copy its <n> rosters too (the originals stay)" | Same window |
| Cancel button | "Cancel" (big) | Same window |
| Set it up button | "Set it up" (primary, big); disabled when no game folder is picked, the game is running or the app is busy; closes on success | Same window |
