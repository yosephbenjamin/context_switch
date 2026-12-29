# Status

**Stage 3: main run in progress. Waiting for the plan's 5-hour usage limit, which resets at 10:10 UTC on 2026-12-29.**

| | |
|---|---|
| Done | Stage 1 (build and tests). Stage 2 (pilot, spec frozen 2026-12-29). Part 1: 340 of 340, no failures. Notes for Part 2 drawn |
| Runs finished | 345 of 620 main runs: Part 1 340 of 340, Part 2 5 of 280 |
| Agents started | 486 of 850 allowed (4 tests, 126 pilot, 345 main, 11 cut off by the usage limit) |
| Next | Part 2, then Stage 4 |
| Problems | Two pilot checks failed after the allowed fixes and are recorded as limits, see `03_pilot/summary.md` |
| Failed sessions at this stage | 0. The usage limit doesn't count as a failure |

## What the next session does

1. Take the lock. **Check the usage limit first with one tiny call**, because a full batch would waste up to 16 of the capped agents:
   `cd /tmp && claude -p "Reply ok" --model claude-sonnet-5-6 --tools ""`.
   If it reports a limit, remove the lock, push and end. This call isn't an agent run.
2. Run `python3 -B scripts/run_batch.py part2 --minutes 6` until it says 280 are done. Run `scripts/save.sh "Part 2: batch of runs"` after each batch. It takes about 10 minutes in all.
3. Stage 4: run `scripts/rebuild.sh`. It checks the hashes, builds the tables, opens the key, runs the frozen analysis and writes `05_analysis/tables.md`.
4. `06_report/report.md` already holds the method and exact wording. Add the results, the changes to the plan (from `01_spec/decisions.md`) and the limits. Write `06_report/summary.md`, update the answer in `README.md`, then do the cold reader check.

No results by group from the main run have been looked at.
