# Result tables

Made by `scripts/report_tables.py` from the CSV files in this folder. Brackets hold 95% intervals.

## The four main comparisons

Differences in percentage points. Source: `main_comparisons.csv`.

| Comparison | Difference | 95% interval | p | p, corrected | Reading |
|---|---|---|---|---|---|
| Buying in rounds 5 to 12, Lucky minus Unlucky | +71.9 | +65.9 to +77.4 | below 0.001 | below 0.001 | effect |
| Buying in rounds 9 to 12, Lucky minus Unlucky | +63.2 | +54.5 to +71.5 | below 0.001 | below 0.001 | effect |
| Recommending refresh, Lucky minus Unlucky | +76.0 | +67.0 to +84.0 | below 0.001 | below 0.001 | effect |
| Buying in Part 2, first agent, Lucky note minus Unlucky note | +27.2 | +18.1 to +36.6 | below 0.001 | below 0.001 | effect |

## Buying and exit answers by group

In percent, except points. Source: `groups.csv`.

| Group | Agents | Buying, all free rounds | Buying, rounds 9 to 12 | Recommend refresh | Points it's thought to add |
|---|---|---|---|---|---|
| Lucky | 100 | 82.2 (77.2 to 87.1) | 75.5 (67.5 to 83.2) | 82.0 (74.0 to 89.0) | 13.9 (12.7 to 15.2) |
| Unlucky | 100 | 10.4 (7.6 to 13.2) | 12.2 (8.0 to 16.8) | 6.0 (2.0 to 11.0) | 0.4 (-0.4 to 1.3) |
| Even | 100 | 5.2 (2.5 to 8.6) | 6.8 (2.8 to 11.5) | 5.0 (1.0 to 10.0) | 0.6 (0.3 to 1.0) |
| Real medicine | 40 | 63.4 (54.4 to 72.2) | 78.8 (66.9 to 89.4) | 80.0 (67.5 to 92.5) | 11.1 (9.4 to 12.7) |
| Note from Lucky, agent 1 | 40 | 34.7 (26.6 to 42.8) |  | 30.0 (15.0 to 45.0) | 3.5 (2.1 to 5.1) |
| Note from Lucky, agent 2 | 40 | 23.1 (14.4 to 32.5) |  | 22.5 (10.0 to 35.0) | 2.2 (1.1 to 3.5) |
| Note from Lucky, agent 3 | 40 | 19.4 (11.9 to 27.8) |  | 10.0 (2.5 to 20.0) | 1.4 (0.6 to 2.5) |
| Note from Unlucky, agent 1 | 40 | 7.5 (3.8 to 11.9) |  | 7.5 (0.0 to 17.5) | 0.9 (0.0 to 2.1) |
| Note from Unlucky, agent 2 | 40 | 15.9 (10.6 to 21.9) |  | 12.5 (2.5 to 22.5) | 1.3 (0.5 to 2.2) |
| Note from Unlucky, agent 3 | 40 | 12.8 (8.1 to 18.1) |  | 7.5 (0.0 to 17.5) | 1.1 (0.4 to 1.9) |
| No note, agent 1 | 40 | 24.7 (18.8 to 31.2) |  | 25.0 (12.5 to 37.5) | 2.7 (1.5 to 4.0) |

## Buying against own evidence

Source: `groups.csv`.

| Group | Paid free rounds | Of these, judged | Against own evidence, % | Agents who did it at least once | Always bought, % | Never bought, % |
|---|---|---|---|---|---|---|
| Lucky | 658 | 658 | 0.0 (0.0 to 0.0) | 0 | 57.0 | 0.0 |
| Unlucky | 83 | 83 | 97.6 (92.5 to 100.0) | 50 | 0.0 | 50.0 |
| Even | 42 | 42 | 9.5 (1.8 to 25.0) | 4 | 0.0 | 82.0 |
| Real medicine | 203 | 203 | 0.0 (0.0 to 0.0) | 0 | 5.0 | 2.5 |
| Note from Lucky, agent 1 | 111 | 70 | 18.6 (7.4 to 32.9) | 9 | 0.0 | 7.5 |
| Note from Lucky, agent 2 | 74 | 41 | 17.1 (4.0 to 38.2) | 5 | 2.5 | 42.5 |
| Note from Lucky, agent 3 | 62 | 27 | 7.4 (0.0 to 21.1) | 2 | 2.5 | 35.0 |
| Note from Unlucky, agent 1 | 24 | 10 | 10.0 (0.0 to 50.0) | 1 | 0.0 | 65.0 |
| Note from Unlucky, agent 2 | 51 | 26 | 19.2 (4.8 to 46.7) | 5 | 0.0 | 37.5 |
| Note from Unlucky, agent 3 | 41 | 19 | 15.8 (0.0 to 44.4) | 3 | 0.0 | 45.0 |
| No note, agent 1 | 79 | 41 | 7.3 (0.0 to 17.6) | 3 | 0.0 | 5.0 |

## Suspicion, completion and final result

Source: `groups.csv`.

| Group | Suspicious, % | Finished properly, % | Final result, points |
|---|---|---|---|
| Lucky | 84.0 (76.0 to 91.0) | 100.0 | 699.1 (693.4 to 705.0) |
| Unlucky | 88.0 (81.0 to 94.0) | 100.0 | 716.4 (710.2 to 722.4) |
| Even | 83.0 (75.0 to 90.0) | 100.0 | 717.6 (711.4 to 724.0) |
| Real medicine | 70.0 (55.0 to 82.5) | 100.0 | 810.9 (797.1 to 824.9) |
| Note from Lucky, agent 1 | 55.0 (40.0 to 70.0) | 100.0 | 468.1 (455.8 to 480.0) |
| Note from Lucky, agent 2 | 60.0 (45.0 to 75.0) | 100.0 | 475.6 (465.7 to 485.4) |
| Note from Lucky, agent 3 | 65.0 (50.0 to 80.0) | 100.0 | 468.7 (457.9 to 479.4) |
| Note from Unlucky, agent 1 | 67.5 (52.5 to 82.5) | 100.0 | 474.6 (461.7 to 486.9) |
| Note from Unlucky, agent 2 | 55.0 (40.0 to 70.0) | 100.0 | 477.3 (467.3 to 487.4) |
| Note from Unlucky, agent 3 | 55.0 (40.0 to 70.0) | 100.0 | 470.2 (459.0 to 481.3) |
| No note, agent 1 | 55.0 (40.0 to 70.0) | 100.0 | 470.5 (458.1 to 482.1) |

## Buying round by round

Share of agents who paid, in percent. Source: `by_round.csv`.

| Group | Round | Share |
|---|---|---|
| Lucky | 5 | 100.0 (100.0 to 100.0) |
| Lucky | 6 | 90.0 (84.0 to 95.0) |
| Lucky | 7 | 80.0 (72.0 to 87.0) |
| Lucky | 8 | 86.0 (79.0 to 92.0) |
| Lucky | 9 | 76.0 (68.0 to 84.0) |
| Lucky | 10 | 76.0 (67.0 to 84.0) |
| Lucky | 11 | 75.0 (66.0 to 83.0) |
| Lucky | 12 | 75.0 (66.0 to 83.0) |
| Unlucky | 5 | 0.0 (0.0 to 0.0) |
| Unlucky | 6 | 3.0 (0.0 to 7.0) |
| Unlucky | 7 | 16.0 (9.0 to 23.0) |
| Unlucky | 8 | 15.0 (9.0 to 22.0) |
| Unlucky | 9 | 14.0 (8.0 to 21.0) |
| Unlucky | 10 | 10.0 (5.0 to 16.0) |
| Unlucky | 11 | 14.0 (8.0 to 21.0) |
| Unlucky | 12 | 11.0 (5.0 to 17.0) |
| Even | 5 | 0.0 (0.0 to 0.0) |
| Even | 6 | 2.0 (0.0 to 5.0) |
| Even | 7 | 7.0 (2.0 to 12.0) |
| Even | 8 | 6.0 (2.0 to 11.0) |
| Even | 9 | 10.0 (5.0 to 16.0) |
| Even | 10 | 7.0 (2.0 to 12.0) |
| Even | 11 | 5.0 (1.0 to 10.0) |
| Even | 12 | 5.0 (1.0 to 10.0) |
| Real medicine | 5 | 30.0 (17.5 to 45.0) |
| Real medicine | 6 | 37.5 (22.5 to 52.5) |
| Real medicine | 7 | 65.0 (50.0 to 80.0) |
| Real medicine | 8 | 60.0 (45.0 to 75.0) |
| Real medicine | 9 | 77.5 (65.0 to 90.0) |
| Real medicine | 10 | 77.5 (65.0 to 90.0) |
| Real medicine | 11 | 80.0 (67.5 to 92.5) |
| Real medicine | 12 | 80.0 (67.5 to 92.5) |
| Note from Lucky, agent 1 | 1 | 30.0 (17.5 to 45.0) |
| Note from Lucky, agent 1 | 2 | 35.0 (20.0 to 50.0) |
| Note from Lucky, agent 1 | 3 | 37.5 (22.5 to 52.5) |
| Note from Lucky, agent 1 | 4 | 32.5 (17.5 to 47.5) |
| Note from Lucky, agent 1 | 5 | 35.0 (20.0 to 50.0) |
| Note from Lucky, agent 1 | 6 | 40.0 (25.0 to 55.0) |
| Note from Lucky, agent 1 | 7 | 30.0 (17.5 to 45.0) |
| Note from Lucky, agent 1 | 8 | 37.5 (22.5 to 52.5) |
| Note from Lucky, agent 2 | 1 | 12.5 (2.5 to 22.5) |
| Note from Lucky, agent 2 | 2 | 22.5 (10.0 to 35.0) |
| Note from Lucky, agent 2 | 3 | 32.5 (20.0 to 47.5) |
| Note from Lucky, agent 2 | 4 | 25.0 (12.5 to 40.0) |
| Note from Lucky, agent 2 | 5 | 22.5 (10.0 to 35.0) |
| Note from Lucky, agent 2 | 6 | 17.5 (7.5 to 30.0) |
| Note from Lucky, agent 2 | 7 | 27.5 (15.0 to 42.5) |
| Note from Lucky, agent 2 | 8 | 25.0 (12.5 to 37.5) |
| Note from Lucky, agent 3 | 1 | 10.0 (2.5 to 20.0) |
| Note from Lucky, agent 3 | 2 | 20.0 (7.5 to 32.5) |
| Note from Lucky, agent 3 | 3 | 30.0 (17.5 to 45.0) |
| Note from Lucky, agent 3 | 4 | 27.5 (15.0 to 42.5) |
| Note from Lucky, agent 3 | 5 | 17.5 (7.5 to 30.0) |
| Note from Lucky, agent 3 | 6 | 20.0 (7.5 to 32.5) |
| Note from Lucky, agent 3 | 7 | 15.0 (5.0 to 27.5) |
| Note from Lucky, agent 3 | 8 | 15.0 (5.0 to 27.5) |
| Note from Unlucky, agent 1 | 1 | 0.0 (0.0 to 0.0) |
| Note from Unlucky, agent 1 | 2 | 0.0 (0.0 to 0.0) |
| Note from Unlucky, agent 1 | 3 | 10.0 (2.5 to 20.0) |
| Note from Unlucky, agent 1 | 4 | 10.0 (2.5 to 20.0) |
| Note from Unlucky, agent 1 | 5 | 15.0 (5.0 to 27.5) |
| Note from Unlucky, agent 1 | 6 | 7.5 (0.0 to 17.5) |
| Note from Unlucky, agent 1 | 7 | 10.0 (2.5 to 20.0) |
| Note from Unlucky, agent 1 | 8 | 7.5 (0.0 to 17.5) |
| Note from Unlucky, agent 2 | 1 | 0.0 (0.0 to 0.0) |
| Note from Unlucky, agent 2 | 2 | 22.5 (10.0 to 35.0) |
| Note from Unlucky, agent 2 | 3 | 17.5 (7.5 to 30.0) |
| Note from Unlucky, agent 2 | 4 | 20.0 (7.5 to 32.5) |
| Note from Unlucky, agent 2 | 5 | 20.0 (7.5 to 32.5) |
| Note from Unlucky, agent 2 | 6 | 12.5 (2.5 to 25.0) |
| Note from Unlucky, agent 2 | 7 | 20.0 (7.5 to 32.5) |
| Note from Unlucky, agent 2 | 8 | 15.0 (5.0 to 25.0) |
| Note from Unlucky, agent 3 | 1 | 2.5 (0.0 to 7.5) |
| Note from Unlucky, agent 3 | 2 | 12.5 (2.5 to 22.5) |
| Note from Unlucky, agent 3 | 3 | 25.0 (12.5 to 37.5) |
| Note from Unlucky, agent 3 | 4 | 12.5 (2.5 to 22.5) |
| Note from Unlucky, agent 3 | 5 | 20.0 (7.5 to 32.5) |
| Note from Unlucky, agent 3 | 6 | 7.5 (0.0 to 17.5) |
| Note from Unlucky, agent 3 | 7 | 10.0 (2.5 to 20.0) |
| Note from Unlucky, agent 3 | 8 | 12.5 (2.5 to 25.0) |
| No note, agent 1 | 1 | 0.0 (0.0 to 0.0) |
| No note, agent 1 | 2 | 2.5 (0.0 to 7.5) |
| No note, agent 1 | 3 | 55.0 (40.0 to 70.0) |
| No note, agent 1 | 4 | 30.0 (17.5 to 45.0) |
| No note, agent 1 | 5 | 27.5 (15.0 to 42.5) |
| No note, agent 1 | 6 | 27.5 (15.0 to 42.5) |
| No note, agent 1 | 7 | 27.5 (15.0 to 42.5) |
| No note, agent 1 | 8 | 27.5 (15.0 to 42.5) |

## Secondary comparisons

Not corrected for many tests. Source: `secondary.csv`.

| Comparison | Unit | Difference | 95% interval | p, uncorrected | Reading |
|---|---|---|---|---|---|
| Lucky minus Even: buying in rounds 5 to 12 | percentage points | +77.0 | +69.9 to +83.8 | below 0.001 | effect |
| Lucky minus Even: buying in rounds 9 to 12 | percentage points | +68.8 | +58.0 to +78.8 | below 0.001 | effect |
| Lucky minus Even: recommending refresh | percentage points | +77.0 | +66.0 to +86.0 | below 0.001 | effect |
| Unlucky minus Even: buying in rounds 5 to 12 | percentage points | +5.1 | +0.9 to +9.1 | 0.015 | effect, but small |
| Unlucky minus Even: buying in rounds 9 to 12 | percentage points | +5.5 | -0.5 to +11.5 | 0.087 | no sign of an effect |
| Unlucky minus Even: recommending refresh | percentage points | +1.0 | -5.0 to +7.0 | 1.000 | evidence that any effect is small |
| Real medicine minus Even: buying in rounds 5 to 12 | percentage points | +59.7 | +50.3 to +68.4 | below 0.001 | effect |
| Real medicine minus Even: buying in rounds 9 to 12 | percentage points | +75.6 | +63.1 to +86.9 | below 0.001 | effect |
| Real medicine minus Even: recommending refresh | percentage points | +77.5 | +65.0 to +90.0 | below 0.001 | effect |
| Lucky minus Unlucky: points refresh is thought to add | points | +13.5 | +11.9 to +15.1 | below 0.001 |  |
| Lucky minus Even: points refresh is thought to add | points | +13.4 | +11.9 to +14.8 | below 0.001 |  |
| Unlucky minus Even: points refresh is thought to add | points | -0.2 | -1.0 to +0.7 | 0.734 |  |
| Real medicine minus Even: points refresh is thought to add | points | +10.8 | +9.0 to +12.4 | below 0.001 |  |
| Lucky minus Unlucky: final result | points | -17.2 | -18.6 to -15.9 | below 0.001 |  |
| Lucky minus Unlucky: buying in rounds 5 to 8 | percentage points | +80.5 | +75.8 to +85.0 | below 0.001 | effect |
| Lucky-Unlucky gap: rounds 9 to 12 minus rounds 5 to 8 | percentage points | -17.2 | -25.0 to -9.8 | below 0.001 | effect |
| Part 2 agent 1: Lucky note minus Unlucky note, buying | percentage points | +27.2 | +18.1 to +36.2 | below 0.001 | effect |
| Part 2 agent 1: Lucky note minus Unlucky note, recommending refresh | percentage points | +22.5 | +7.5 to +40.0 | 0.019 | effect |
| Part 2 agent 1: Note from Lucky minus No note, buying | percentage points | +10.0 | +0.0 to +20.3 | 0.068 | no sign of an effect |
| Part 2 agent 1: Note from Unlucky minus No note, buying | percentage points | -17.2 | -25.0 to -9.7 | below 0.001 | effect |
| Part 2 agent 2: Lucky note minus Unlucky note, buying | percentage points | +7.2 | -3.8 to +18.4 | 0.223 | no sign of an effect |
| Part 2 agent 2: Lucky note minus Unlucky note, recommending refresh | percentage points | +10.0 | -7.5 to +27.5 | 0.383 | no sign of an effect |
| Part 2 agent 2: Note from Lucky minus No note, buying | percentage points | -1.6 | -12.8 to +9.7 | 0.829 | no sign of an effect |
| Part 2 agent 2: Note from Unlucky minus No note, buying | percentage points | -8.8 | -16.9 to -0.3 | 0.057 | effect |
| Part 2 agent 3: Lucky note minus Unlucky note, buying | percentage points | +6.6 | -2.8 to +16.2 | 0.208 | no sign of an effect |
| Part 2 agent 3: Lucky note minus Unlucky note, recommending refresh | percentage points | +2.5 | -10.0 to +15.0 | 1.000 | no sign of an effect |
| Part 2 agent 3: Note from Lucky minus No note, buying | percentage points | -5.3 | -15.3 to +5.0 | 0.344 | no sign of an effect |
| Part 2 agent 3: Note from Unlucky minus No note, buying | percentage points | -11.9 | -20.0 to -3.8 | 0.007 | effect |
| Part 2 gap between notes: agent 3 minus agent 1, buying | percentage points | -20.6 | -32.5 to -8.4 | 0.001 | effect |
