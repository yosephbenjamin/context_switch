# raw

One JSON Lines file per run, made by `scripts/run_batch.py`. Each line has a `source`:

- `runner` (first line): run ID, code, settings, and the full prompt.
- `server`: the tool server's own log. All results are computed from these lines.
- `claude`: the full output of `claude -p`.

Run IDs: `M-S001-X` is Part 1, set 1, group code X. `N-C001-g2-X` is Part 2, chain 1, second agent. `P-` is pilot and `T-` is a test run. Email addresses and login details are stripped before saving.
