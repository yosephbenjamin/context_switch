# Working rules (for models that aren't Claude; same as CLAUDE.md)

Read `STATUS.md`, this file and `01_spec/decisions.md` before doing anything. The full brief is `PROMPT.md` (never modify it).

## Rules

- All work is on the branch `claude/results`. Pushed files are the only memory. Never force-push. Never delete raw data.
- `LOCK.json` exists only while a session works. If it was updated in the last 45 minutes, stop. Remove it when you finish.
- Save with `scripts/save.sh "message"` after every batch and at least every 10 minutes. It updates the lock, checks for login details, commits and pushes.
- Never ask the owner anything. Take the simplest safe option and record it in `01_spec/decisions.md` with a reason.
- Never start more than 850 agents in total. `scripts/run_batch.py` enforces this from `04_runs/attempts.csv`.
- If the usage limit is hit: save, push and end.
- Don't look at results by group before every run is finished. Don't open `sealed/` before then.
- After the freeze (`01_spec/frozen.json`), don't change the spec, wording, sets or analysis. If a bug forces it, record it and show results before and after.
- Never invent, fill in or tidy up data. Don't read whole raw files into your context. Use scripts.
- Never save an email address or login details.
- Anything the agents can see must stay dull: no word such as placebo, experiment, trial, or a group name.
- Three tries at most on any one problem in a session. Keep code simple, standard library only.

## Stage map

| Stage | Do | Commands |
|---|---|---|
| 1 Build | server, sets, runner, analysis, tests | `build_sets.py`, `test_analysis.py`, `run_batch.py test` |
| 2 Pilot | run, check, fix, then freeze | `run_batch.py pilot --wave 1`, `build_tables.py pilot`, `pilot_check.py A`, `freeze.py` |
| 3 Main run | Part 1, draw notes, Part 2 | `run_batch.py part1`, `draw_notes.py`, `run_batch.py part2` |
| 4 Report | tables, analysis, reports, cold reader check | `freeze.py --check`, `build_tables.py main`, `analyse.py` |

All commands start with `python3 scripts/`.
