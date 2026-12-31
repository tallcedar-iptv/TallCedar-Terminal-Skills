# What a model needs

Model names and prices change often, so this page names kinds of model, not products. Check your provider's own page for
what your model can do.

## What each job needs

| Job | Uses tools | Sees pictures | Follows a long guide |
|---|---|---|---|
| Answer a question about the app | helpful | no | short guide is enough |
| Troubleshoot from a log | yes, to read the log | no | medium |
| Suggest gameplay settings | yes, to look up settings and write a draft | no | long: notes plus rules |
| Judge or make a texture | yes | **yes** | long |

"Uses tools" means the model can call actions that Overtime offers (look up a setting, read the last log lines, write a
draft). Without tools it can only talk, and you must copy things in and out yourself.

## Kinds of model and what they lack

| Kind | Usually lacks |
|---|---|
| Large hosted model with tools and vision | Nothing above; costs money for each use |
| Large hosted model, text only | Cannot see pictures |
| Small local model (runs on your own PC) | Follows long guides badly, often skips rules, often calls tools wrong |
| Chat app without tools | Cannot look anything up or write a draft |

## Warnings for players

- **Small local models follow long guides badly.** They may skip the rule about saying how sure they are, or suggest a
  setting that does not exist. Check every setting in the draft before you accept it in Overtime.
- **A model that cannot see must not judge a texture.** If yours reads text only, it can describe colours and stripes from
  your words, but it cannot tell you if a picture looks right.
- **Every model can be wrong.** It drafts; you decide. Nothing is changed until you press Apply in Overtime.
- **What you send goes to the provider you picked:** your questions, log lines and any pictures you give it.

## Measured
Nothing yet. A number about a way or a model goes on this page only from a judged run kept in `exam/results/`, with the
date, the versions, how many runs there were and what it cost. `exam/README.md` says how a run is made.
