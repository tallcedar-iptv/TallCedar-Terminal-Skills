---
name: model-check
description: Use when the player asks whether their AI model can help with Overtime, or which kind of model to use for a job (questions, troubleshooting, tuning, textures). Gives a plain yes, no or "with care", and why.
---

# Can my model do this?

Checked with Overtime 0.2.0.

## Inputs
Paths are from the repository's top.
- `models.md`: what each job needs and what each kind of model lacks
- `skills/model-check/references/questions.md`: the questions to ask

## Steps
1. Find out which job the player wants (questions, troubleshooting, tuning, textures). If unclear, ask.
2. Find out what you are: whether you can call tools and see pictures. Answer from what you know of yourself; if you
   do not know, say so and ask the player which model and provider they use.
3. Look the job up in the table in `models.md`. Say yes, no, or "with care", with the one reason that decides it.
4. If you are a small local model, say so plainly and give the warning from `models.md`.
5. Never judge a picture if you cannot see pictures.

## Done when
- The player knows in two or three sentences whether this model fits the job, and what to watch for.

## Never
- Name a price or claim a model has a feature you are not sure of.
