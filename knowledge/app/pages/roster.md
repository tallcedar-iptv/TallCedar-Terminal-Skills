Made by `_tools/app_pages.py` from Overtime 0.2.1. Do not edit by hand; make it again.

# Page: Roster

| Control | What it says or does | Where |
|---|---|---|
| Mode switch | Segmented "Roster" / "Franchise" (titles "The open roster" / "Look at a Franchise save"); when Franchise is picked the Franchise view is shown instead of the roster below | Page bar subpages (Roster / Franchise) |
| Button "Go to Setup" (only in the empty state, when not loaded and not busy) | "Go to Setup" opens the Setup tab | Roster empty state, Go to Settings |
| Search box | input placeholder "Find a player", aria-label "Find a player"; focus warms the search; typing searches; Enter / ArrowDown flush and focus the list; Escape clears | Roster white search box (Triangle focuses it) |
| Scope switch | Segmented "Team" / "League" / "All" (titles "The team's players" / "Every player of this league" / "Every player of the roster"); searches again in the new scope | Three buttons above the list (This team / This league / Everyone) |
| Button "New player..." | title "Make a new player for any club or the free agents"; opens the New player window; disabled while busy | Roster search row New player... raised button |
| Button "Check roster..." | title "What is wrong in this roster, and what the game accepts but looks odd"; opens the Check roster window; disabled while busy | Roster > Tools > Check roster... |
| Button "Utah colours" | title "Writes the Utah Mammoth team colours into this roster. It is one edit: Undo takes it back. Press Save to keep it."; disabled while busy | Roster > Tools > Utah colours |
| Button "Export to spreadsheet" | title "Write every player's ratings to an .xlsx file in a folder you pick"; disabled while busy; in browser mode Python asks for a typed path and the Export to ... | Roster > Tools > Export to spreadsheet |
| Button "Import spreadsheet" | title "Read a spreadsheet you changed. You see what would change first"; disabled while busy; in browser mode Python asks for a typed path and the Import spreadsheet ... | Roster > Tools > Import spreadsheet |
| Players table | virtual player list; columns Pos, #, Name, Team (only when rows of other teams are shown), Age (width 340px or more), Type (width 420px or more), OVR; sortable headers ... | Roster page purple-head players table |
| Summary rating bars | one bar per rating group: label (Hands, Shooting, Skating, Senses, Physical, Defence; goalie card: High, Low, Quickness, Positioning, Rebounds, Handling), track and ... |  |
| Button "Move / trade..." | title "To another club, or in a trade for other players"; opens the Move / trade window; disabled while busy | Roster card actions Move / trade... |
| Button "Release..." | title "To the free agents", or "Already a free agent." and disabled when the player is a free agent; opens the Release window | Roster card actions Release... |
| Field "First name" | text input; typed changes are sent shortly after each key | Roster card Player block |
| Field "Last name" | text input | Roster card Player block |
| Field "Number" | numeric input, maxLength 3 | Roster card Player block |
| Field "Position" | Select of positions; title "A goalie stays a goalie." or "A forward stays a forward and a defenceman a defenceman."; disabled when fewer than two options (goalie) | Roster card Player block |
| Field "Shoots" / "Catches" (goalie card) | Segmented "Left" / "Right" | Roster card Player block |
| Field "Letter" | Segmented "None" / "C" / "A"; disabled with title "A goalie wears no letter." for a goalie, or "A free agent wears no letter. Move the player to a club first." for a ... | Roster card Player block |
| Field "Born" | date input labelled "Born", placeholder "1997-01-13", maxLength 10 | Roster card Player block |
| Field "Height (in)" | numeric input maxLength 3; aside shows feet and inches (e.g. 6'1") | Roster card Player block |
| Field "Weight (lb)" | numeric input maxLength 3; aside shows kilograms (e.g. 85 kg) | Roster card Player block |
| Field "Type" | Select of player types for the position group | Roster card Player block |
| Field "Role" | Select of roles for the position group | Roster card Player block |
| Field "Potential" | Select High / Med / Low (from the Python card fields) | Roster card Player block |
| Field "Gold" | Select "None" plus X-Factor ability names (title = ability description); a current unknown code stays as "Ability <code>" | Roster card Ratings block |
| Fields "Silver 1" ... "Silver N" | Selects "None" plus ability names; shown up to min(slots, silver count + 1); title = ability description; the last row carries the problem "The same X-Factor is picked ... | Roster card Ratings block |
| Field "Overall" | numeric input maxLength 2; label "Overall <low>-<high>"; title "Changing ratings moves the overall with them. Type only an overall and the ratings move to give it. If ... | Roster card Ratings block |
| Puck Skills rating inputs | numeric inputs Deking, Hand-Eye, Passing, Puck Control (maxLength 3, title label or problem) | Roster card Ratings block |
| Shooting rating inputs | numeric inputs Slap Shot Accuracy, Slap Shot Power, Wrist Shot Accuracy, Wrist Shot Power | Roster card Ratings block |
| Skating rating inputs | numeric inputs Acceleration, Agility, Balance, Endurance, Speed | Roster card Ratings block |
| Senses rating inputs | numeric inputs Discipline, Offensive Awareness, Poise | Roster card Ratings block |
| Physical rating inputs | numeric inputs Aggressiveness, Body Checking, Durability, Fighting Skill, Strength | Roster card Ratings block |
| Defence rating inputs | numeric inputs Defensive Awareness, Faceoffs, Shot Blocking, Stick Checking | Roster card Ratings block |
| High rating inputs | numeric inputs Glove Side High, Stick Side High | Roster card Ratings block |
| Low rating inputs | numeric inputs Glove Side Low, Stick Side Low, Five Hole | Roster card Ratings block |
| Quickness rating inputs | numeric inputs Speed, Agility, Shot Recovery, Endurance | Roster card Ratings block |
| Positioning rating inputs | numeric inputs Aggressiveness, Angles, Breakaway, Vision, Poise | Roster card Ratings block |
| Rebound Control rating inputs | numeric inputs Rebound Control, Durability | Roster card Ratings block |
| Puck Handling rating inputs | numeric inputs Passing, Poke Check, Puck Playing Frequency | Roster card Ratings block |
| Button "Apply" | primary; disabled while busy, working, or nothing is typed; title "Something typed is wrong: it is marked red" when wrong; Enter in an input also applies | Roster card raised Apply button |
| Button "Undo my edit" | disabled while busy, working, or nothing to undo; title "Forget what you typed" when dirty, else c.undo_label ("Take back: <message>") or "Nothing on this card was ... | Roster card quiet Undo my edit |
| Help bar Enter action (only while the card has typed changes and is not busy) | key hint "✕ / Enter Apply"; runs the card's apply | Bottom bar Enter action (Save stays Square) |
| Button "Edit" / "Close edit" | The card opens read only; Edit opens the boxes, Close edit returns. A field with a problem opens it by itself; typed and not applied values are named on the closed card | player card foot (0.2.1) |

# Window: Move / trade

| Control | What it says or does | Where |
|---|---|---|
| Leaves side player list | players going out: name + faint "POS · OVR OVR"; loaded from the player's club | Same window |
| Remove button "×" (per picked player, except the player being moved) | title "Take out", aria-label "Take <name> out"; disabled while working | Same window |
| Select "Add another player..." (when the club has players left) | options "<position> · <overall> · <name>"; adds a player; disabled while working | Same window |
| League select (ro-to) | Select of leagues (Free agents hidden when a free agent is moved); changing it clears the club pick and reloads clubs | Same window |
| Club select (ro-to, hidden when league is Free agents) | placeholder "Pick a club" (disabled option) + clubs of the league except the home club; disabled while working or clubs loading | Same window |
| Comes-back side player list | picked club's players: name + faint "POS · OVR OVR" | Same window |
| Remove button "×" (comes-back side) | title "Take out", aria-label "Take <name> out"; disabled while working | Same window |
| Select "Pick a player..." (comes-back side, when players remain) | options "<position> · <overall> · <name>"; disabled while working | Same window |
| Changes list | ul of change lines from the trial |  |
| Club line changes list | per club: line change lines, or "The lines stay as they are." when none |  |
| Main action button | pick button; label "Make the trade" (players come back), "Release" (to Free agents), "Move N players" (more than one goes) or "Move"; disabled while working or the trial ... | Same window |
| Button "Cancel" | closes the window | Same window |

# Window: Release player

| Control | What it says or does | Where |
|---|---|---|
| Changes list | ul of change lines from the trial |  |
| Club line changes list | line change lines at the old club, or "The lines stay as they are." |  |
| Button "Release" | kind danger; disabled while working or the trial cannot run | Same window |
| Button "Cancel" | closes the window | Same window |

# Window: New player

| Control | What it says or does | Where |
|---|---|---|
| Field "First name" | text input, focused first | Same window |
| Field "Last name" | text input | Same window |
| Field "Position" | Select C, LW, RW, LD, RD, G (options from newplayer_options); changing it clears Type and Role when the position group changes | Same window |
| Field "Shoots" / "Catches" (goalie) | Segmented "Left" / "Right"; label is "Catches" for a goalie | Same window |
| Field "Born" | text input placeholder "2004-05-17", maxLength 10; hint "Year-month-day" | Same window |
| Field "Overall" | numeric input maxLength 2; hint "<low> to <high>" | Same window |
| Field "Club" | league select + club select (id ro-np-club); start league comes from the open team's league when it exists; hint "<size> of at most <limit> players" when a real club is ... | Same window |
| Field "Number" | numeric input maxLength 2, placeholder "Automatic"; disabled until a club is picked; hint "The club that signs a free agent gives the number." for free agents, else ... | Same window |
| Field "Type" | Select "Automatic" plus types for the position group | Same window |
| Field "Role" | Select "Automatic" plus roles for the position group | Same window |
| Field "Potential" | Select "Automatic" plus High / Med / Low | Same window |
| Field "Height (in)" | numeric input maxLength 2, placeholder "Automatic"; hint shows feet and inches when typed, else "<low> to <high>" | Same window |
| Field "Weight (lb)" | numeric input maxLength 3, placeholder "Automatic"; hint "<low> to <high>" | Same window |
| Button "Make player" | kind pick; disabled while working; Enter in an input also makes the player | Same window |
| Button "Cancel" | closes the window | Same window |

# Window: Export to CSV

| Control | What it says or does | Where |
|---|---|---|
| Field "Full path of a folder" | input, focused first, spellcheck off; Enter runs the export | Same window |
| Button "Export" | kind pick; disabled when the field is empty | Same window |
| Button "Cancel" | closes the window | Same window |

# Window: Check roster

| Control | What it says or does | Where |
|---|---|---|
| Group rows list | ul of the check's problem lines | Same window |
| Button "Go there" | kind link on a row when it has r.team or r.player; shows that team / player on the roster and closes the window | Same window |
| Button "Make Franchise-ready" | kind pick, shown only for the franchise_overall warning group (label "Working..." while busy); runs the fix, then reloads the check | Same window |
| Button "Show the other N" | kind link, when a group has more than 40 rows and not all are shown; shows the rest | Same window |
| Button "Close" | kind pick; closes the window | Same window |

# Window: Export/Import spreadsheet path

| Control | What it says or does | Where |
|---|---|---|
| Field path input | Export variant label "Full path of a folder"; Import variant label "Full path of the spreadsheet (.xlsx or .csv)"; input, focused first, spellcheck off; Enter runs it | Same window |
| Button "Export" / "Read it" | kind pick; disabled when the field is empty; Export variant label "Export", Import variant label "Read it" | Same window |
| Button "Cancel" | closes the window | Same window |

# Window: Import spreadsheet

| Control | What it says or does | Where |
|---|---|---|
| Refused table | scroll table with columns Where, Player, Why; rows from the refused list (first SHOWN rows) |  |
| Changes list | ul of "<player>: <what changes>" per change; last item "and <N> more players" when changes_count is above the rows shown |  |
| Apply button | kind pick; label "Change <N> player(s)" or "Nothing to change"; disabled while busy or with no changes | Same window |
| Button "Cancel" | calls close (also on Escape or clicking beside); drops the preview | Same window |
| Sort by | Franchise rows ordered by Name, Position, Team, Overall, Draft, Age, Contract or Years (also a press on a column heading) | Roster > Tools > Sort by (0.2.1) |
