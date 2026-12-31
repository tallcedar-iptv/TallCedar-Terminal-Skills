# Seen, means, do, how sure

"Overtime project" means what the people who make Overtime found while fixing it in December 2026.

| What is seen | What it likely means | What to do | How sure |
|---|---|---|---|
| "NHL 24 closed after ... it crashed (code 0xC0000005)" soon after a new jersey or texture mod went in | The game read a texture whose memory was only partly there, or ran out of video memory | Check the Tallcedar-native build is the newest one (1.1.2 or newer stops a crash on partly loaded textures). If it still crashes, take the newest mod back out and try again | reported (Overtime project: three crashes in December had this cause; the jersey crash itself is not pinned down) |
| The same crash code with no new mod, in the middle of a game | Not known | Give `what-to-send.md` | guess |
| The game will not start, or closes at once, after Apply on the Tuner page | One of the changed settings does not suit the game | On the Tuner page press **Reset all**: the game's own values come back. Then try fewer changes, one area at a time | seen (Overtime maintainer: Apply and Reset all work in the game). reported (copying 438 values at once broke the game) |
| "NHL 24 closed ... before its first picture, and did not say why." | The build or the game files are not right | Look at the build's warnings in Overtime. If it says files are missing, unpack the build's download again | guess |
| "The game files (eboot.bin) were not found. Press Find game and pick the folder they are in." (before the start) | The build does not know where the game is | Press **Find game** and pick the game's folder, as the message says | guess, from Overtime's own words |
| "... it did not find the game files (code 0xFFFFFFFF)." (after the game closed) | The build does not know where the game is | Press **Find game** and pick the game's folder, as Overtime asks | guess, from Overtime's own words |
| "... a DLL it needs is missing (code 0xC0000135)." or "... one of its DLLs is damaged ..." | A file of the build is missing or wrong | Unpack the build's download again, as Overtime's message says | guess, from Overtime's own words |
| "... it uses something this PC's processor does not have (code 0xC000001D)." | The PC's processor lacks an instruction the build needs | Nothing in Overtime fixes this. Say so | guess, from Overtime's own words |
| The game seems to stop or hang for a moment at the puck drop | Not a freeze: the camera cut to the faceoff is slow | Nothing to fix. Wait a moment; if the game never goes on, use `what-to-send.md`. Do not suggest settings for it | reported (Overtime maintainer looked again: a slow camera cut) |
| The game stood still, then closed about 30 seconds later, on emulator 1.1.7 or newer | The graphics card finished nothing for 30 seconds, and the emulator closes the game with the reason in its log | Read the game log (`last_log` with `game`) for the reason. On a card with little memory: Settings, **Settings for a weaker PC** | guess, from the emulator's own rule; not seen on a player's PC |
| Overtime asks about an overlay program before Play | A program that draws over the game is running, and can make it stutter or close | Close that program, then press Play again | guess, from Overtime's own words |
| The Tuner page says it needs the Tallcedar-native build 1.1.3 or newer | The build is older than the Tuner | Update the Tallcedar-native build | guess, from Overtime's own words |
| Overtime says only a little RAM is free | Other programs use the memory | Close other programs before playing | guess, from Overtime's own words |
| Overtime says the game folder holds another game, not NHL 24 | The wrong folder was picked | Pick the NHL 24 folder (CUSA37933 or CUSA37934) | guess, from Overtime's own words |

A row marked "guess, from Overtime's own words" repeats what the app itself tells the player; nobody here tested the
step on a player's PC.
