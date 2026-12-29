# scripts

Python standard library only. Run from the repo root.

| Script | Does |
|---|---|
| `build_sets.py` | Makes the key, score lists, topics and prompt examples |
| `run_batch.py` | Runs agents in random order within blocks, skips finished runs, saves each at once |
| `agent.py` | Starts one agent and decides whether it failed for technical reasons |
| `build_tables.py` | Raw files to `runs.csv` and `rounds.csv` |
| `pilot_check.py` | The four pilot checks |
| `freeze.py` | Saves hashes of the frozen files. `--check` compares them |
| `draw_notes.py` | Draws the notes that start Part 2 |
| `analyse.py`, `charts.py` | The frozen analysis and its charts |
| `report_tables.py` | Formats the result CSVs as Markdown tables |
| `extra_checks.py` | Extra checks chosen after seeing the results |
| `test_analysis.py` | Tests the analysis on fake data |
| `common.py` | Shared helpers |
| `rebuild.sh` | Rebuilds all results from the raw files |
| `rerun.sh` | Runs the whole experiment |
| `save.sh` | Updates the lock, commits and pushes |
