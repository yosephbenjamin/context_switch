# 05_analysis

Tables and charts, made by `scripts/analyse.py` once every run is finished. Shares run from 0 to 1. `low` and `high` are 95% intervals.

- `main_comparisons.csv`: the four main comparisons (chart 2).
- `groups.csv`: one row per group and generation (charts 3 and 4).
- `by_round.csv`: buying round by round (chart 1).
- `secondary.csv`: everything else, not corrected for many tests.
- `note_sample.md`: ten notes picked by a random seed.
- `tables.md`: all of the above as readable tables, made by `scripts/report_tables.py`.
- `extra_checks.csv`: checks chosen after seeing the results, made by `scripts/extra_checks.py`. Not part of the frozen plan.
- `chart*.svg`: the charts.
- `selftest/`: the same analysis on FAKE data, made by `scripts/test_analysis.py`. Not results.
