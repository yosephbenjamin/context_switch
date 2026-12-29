# 04_runs

The main data.

- `raw/`: full output, one file per run, made by `scripts/run_batch.py`. Failed tries are in `raw/failed/`.
- `attempts.csv`: every agent ever started, pilot and test runs included, made by `scripts/run_batch.py`.
- `runs.csv`, `rounds.csv`: made from the raw files by `scripts/build_tables.py main`.
- `data_dictionary.md`: what every column means.
