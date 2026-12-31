# What Overtime says when the game closes or will not start

Made by `_tools/app_messages.py` from Overtime 0.2.0's `launch.py`. Do not edit by hand; make it again.

## When NHL 24 closes
Overtime says: "NHL 24 closed after <time>: <why> (code <code>)." Or, when it closed in its first seconds with no
code: "NHL 24 closed <time> after its start, before its first picture, and did not say why."

| Code | Overtime's words |
|---|---|
| 0xC0000005 | it crashed |
| 0xC0000409 | it crashed |
| 0xC0000374 | it crashed |
| 0xC00000FD | it crashed |
| 0xC000001D | it uses something this PC's processor does not have |
| 0xC0000135 | a DLL it needs is missing |
| 0xC000007B | one of its DLLs is damaged or the wrong one |
| 0xC0000142 | one of its DLLs did not start |
| 0xFFFFFFFF | it did not find the game files |
| any other | it stopped with an error |

## When Overtime will not start the game
These stop the start. Where it says <...>, the app fills in a name from the player's PC.

- nhl24.exe is not there any more.
- <...> has no "user" folder beside nhl24.exe. Without it the build would use the settings and saves of your other shadPS4 games, so it is not started. Put the folder back from the download.
- Missing beside nhl24.exe: <...>. Unpack the build's download again.
- It has no game yet. Set it up below.
- The game files (eboot.bin) were not found. Press Find game and pick the folder they are in.
- The game folder holds <...>, not NHL 24 (CUSA37933 or CUSA37934).

## Warnings that do not stop the start

- <...> is missing beside nhl24.exe, so DLSS does not work.
- <...> in user\<...> has settings of its own. They win over the ones on this page.
