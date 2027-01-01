# TallCedar Terminal and skills

An optional AI helper for [Overtime NHL 24](https://github.com/tallcedar-iptv/Overtime-NHL24). Ask it to design a jersey, change how the game plays, or find out what went wrong.

**It only makes drafts. Nothing goes into your game until you apply it in Overtime.**

## First-time setup

You don't need to download anything from this page. You need Overtime 0.2.1 or newer, [Node.js](https://nodejs.org), and an account with an AI service, which may cost money.

1. In Overtime, open **Tools**, **Assistant**, and choose **TallCedar terminal**.
2. If pi (the program it runs on) is missing, press **Get pi**.
3. Press **Download**, then open the terminal.
4. Type `/login` to connect your AI account, then `/test` to check that it works.

## What you can ask for

| Type | To get help with |
|---|---|
| `/texture` | A jersey, logo, ice, boards, gear or menu picture |
| `/photo` | Copying a real jersey from a photo |
| `/tune` | How the game feels: speed, shots, penalties |
| `/fix` | A crash, freeze or error |
| `/drafts` | What it has made so far |
| `/help` | Everything else |

## Using your own AI agent

Claude Code, pi and other agents can use the same guides. Open this folder in your agent and have it start with [AGENTS.md](AGENTS.md). To let it save drafts, copy the line from **Tools**, **Assistant** in Overtime.

## What is here

- [`skills/`](skills/CATALOG.md): the guides, by task
- [`knowledge/`](knowledge/CONTEXT.md): facts about the game and the app
- [`terminal/`](terminal): the terminal that Overtime downloads
- [`models.md`](models.md): which AI models suit which job
- [`exam/`](exam/README.md) and [`_tools/`](_tools/README.md): checks for contributors

## Credits and licence

Tuning notes are by **Sonku** (Hockey Modding Suite) and **The Ice House**, used with permission. The folder layout follows [ICM Architect](https://github.com/RinDig/icm-architect). [MIT licence](LICENSE). No game files or team art are kept here.
