# AI-assisted development
## Tool
Claude (Anthropic chat app with code execution).

## What the AI did
From the course brief, Claude chose option C02 and generated the first version of
the code, tests, benchmark and documents, and ran the tests and benchmark.
Claude also wrote the naked pair rule, its test and the related document updates.

## Representative prompts
- "teach me what i have to do first than tell me tools which will be used and than
  start making project with me ..." (with the project brief attached)
- "give me updated code" (with logic.py pasted)

## Team verification
| Member | What I checked or changed | Problem found | Correction |
|---|---|---|---|
| Faizan | Added Claude's naked pair rule and test, ran tests | Only 13 tests ran instead of 14 | Saved the test file; 14 passed |
| Ali Shehroz | Ran the solver, tests and benchmark | None so far | None |
| Kamil Amjad | Added Claude's very hard puzzles and test, ran tests and benchmark | None; 15 passed | None needed |