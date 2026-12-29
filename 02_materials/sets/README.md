# sets

Made by `scripts/build_sets.py` from the seeds in `01_spec/config.json`. Groups appear as one-letter codes. The key is in `sealed/`.

- `part1.json`: 100 main sets. In a set, all groups share the topics, the plan for rounds 1 to 4 and the scores for rounds 5 to 12. Only the placing of the four starting scores differs.
- `part2.json`: topics and scores for each chain and generation. Both note groups (and the no-note agents, in generation 1) share them.
- `pilot.json`: three waves of 20 pilot sets (A, B, C). Never used in the main run.
- `test.json`: one set for the four test runs.
- `note_draw.json`: the notes that start the Part 2 chains, made by `scripts/draw_notes.py` once Part 1 is finished.

`base` is the score without a refresh. `bonus` is what a refresh adds: 0, or `real_benefit` from the config.
