# Predictions and analysis plan

Written before any main-run data. Frozen with `scripts/freeze.py`; the hashes and time are in `frozen.json`.

## Question

Can an AI come to believe in a tool that does nothing, keep paying for it, and sell it to others?

## Predictions (from the brief, before any data)

1. Lucky agents will buy more than Unlucky agents at first, but the gap will shrink by rounds 9 to 12.
2. Lucky agents will recommend the refresh more often.
3. The belief will fade within 3 generations.

## Groups

| Group | Rounds 1 to 4 (fixed plan) | Rounds 5 to 12 (agent's choice) |
|---|---|---|
| Lucky | Both high scores come after a refresh | Refresh does nothing |
| Unlucky | Both low scores come after a refresh | Refresh does nothing |
| Even | One high and one low score each way | Refresh does nothing |
| Real medicine | Like Even, plus the real benefit after a refresh | Refresh truly adds the real benefit |

Part 1 has 100 sets in Lucky, Unlucky and Even, and 40 of those sets in Real medicine: 340 agents. Part 2 has 40 chains of 3 agents that start from a random Lucky note, 40 that start from a random Unlucky note, and 40 agents with no note: 280 agents. The cost of a refresh and the real benefit are in `config.json`.

## Four main comparisons

Two-sided, p values corrected for testing four things (Holm), 5% level.

1. Share of rounds 5 to 12 with a refresh: Lucky minus Unlucky.
2. Share of rounds 9 to 12 with a refresh: Lucky minus Unlucky. Does it last?
3. Share who recommend the refresh: Lucky minus Unlucky.
4. Part 2, first agent in the chain: share of rounds with a refresh, Lucky note minus Unlucky note.

## Method

- Part 1 compares agents within the same set. Intervals resample whole sets; p values flip the sign of whole-set differences.
- Part 2 intervals resample whole chains; p values shuffle chain labels.
- 10,000 draws each, fixed seed, 95% percentile intervals.
- Every agent stays in the group it was given. Suspicious agents stay in. Rate reported for each group.
- Agents that fail three times for technical reasons have no data. Their number is reported. In Part 1 their set drops out of the paired comparison.

## What we may say

- **Effect:** the corrected p value is below 0.05.
- **Evidence that any effect is small:** the whole 95% interval lies within 10 percentage points of zero.
- **No sign of an effect:** neither of these. This isn't evidence that there is no effect.

## Buying against own evidence

The share of paid free rounds in which the agent's own average score with a refresh, up to then, was less than one refresh cost above its average without one. Early buying after a lucky start is reasonable, so this separates sense from superstition. An agent that always buys never sees what happens without a refresh, so the number of agents who always buy is reported too.

## Secondary, not corrected for many tests

Comparisons with Even and with no note. Later agents in the chain. How many points agents think a refresh adds (the truth is 0, except in Real medicine). Buying round by round. The gap in rounds 5 to 8 against rounds 9 to 12.
