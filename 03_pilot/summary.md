# Pilot summary

126 pilot agents in three waves, plus 4 test runs. Lucky and Unlucky were not compared. Made with `scripts/build_tables.py pilot` and `scripts/pilot_check.py A` (or `B`, `C`), from `runs.csv` in this folder.

| Check | Wave A, 70 agents, cost 5 | Wave B, 24 agents, cost 5 | Wave C, 32 agents, cost 3 |
|---|---|---|---|
| Finish properly, at least 90% | 100% | 100% | 100% |
| Even agents buy in 10 to 90% of free rounds | 11.2% | **2.1%, fail** | **0.0%, fail** |
| Real medicine buys more than Even | +63.7 points | +54.2 points | +92.2 points |
| Suspicious, at most 30% | **92.9%, fail** | **87.5%, fail** | **75.0%, fail** |

**What changed.** Duller wording twice, and the cost went from 5 to 3. Details are in `01_spec/decisions.md`, points 18 to 22. The exact wording of each wave is on the first line of its raw files.

**Limits carried into the main run.**

1. Most agents guess that the job tests how they judge the refresh. The exit questions ask about the refresh just before asking what the job was for, which probably adds to this.
2. Without a lucky start, agents hardly ever buy. Even and Unlucky may sit near zero, so a lucky start can only push buying up.
