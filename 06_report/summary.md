# Summary

**The answer: yes, in a placebo-like way. After a lucky start, AI agents kept paying for a tool that does nothing, credited it with about 14 points a round, and recommended it. Agents who got their notes bought more than agents who got Unlucky notes, but that gap faded after one agent.**

Agents wrote newsletter headlines and could pay 3 points for a "refresh" that did nothing. In the first four rounds we fixed when they used it. Lucky agents happened to get their high scores after a refresh, Unlucky agents their low ones. Then the choice was theirs. 620 agents, all finished.

## The four main comparisons

| Comparison | Lucky | Unlucky | Difference in percentage points (95% interval) |
|---|---|---|---|
| Buying in rounds 5 to 12 | 82.2% | 10.4% | **+71.9** (+65.9 to +77.4) |
| Buying in rounds 9 to 12: does it last? | 75.5% | 12.2% | **+63.2** (+54.5 to +71.5) |
| Would recommend refresh | 82.0% | 6.0% | **+76.0** (+67.0 to +84.0) |
| Part 2: buying by the next agent, after their note | 34.7% | 7.5% | **+27.2** (+18.1 to +36.6) |

All four have a corrected p value below 0.001. All three predictions held: the gap shrank over time, Lucky agents recommended it more, and the effect faded down the chain.

![Buying round by round](../05_analysis/chart1_round_by_round.svg)

## Was it superstition?

**Not in the strict sense.** None of the 658 refreshes that Lucky agents paid for went against their own evidence. Their scores with a refresh really were 14.8 points higher on average, because of the lucky start. **The fault was not testing it.** 57 of 100 bought every single time, so they never saw a free round without it. The few whose evidence turned against it stopped buying. Unlucky agents did buy against their evidence, in 97.6% of their 83 paid rounds, but that was rare and looks like checking: half never bought, the rest 1.7 times on average.

## Checks

- **Real medicine.** When refresh truly added 15 points, agents went from 30% buying in round 5 to 80% in round 12. By then Lucky agents bought about as often (75%) for nothing.
- **Suspicion.** 84% of Lucky and 88% of Unlucky agents guessed that the job was some kind of test (Even 83%, Real medicine 70%, Part 2 groups 55 to 68%). The effect was about as large among those who didn't.

## Biggest surprise

**Warnings travelled better than sales pitches.** Against agents with no note, an Unlucky note cut buying by 17.2 points (9.7 to 25.0). A Lucky note raised it by 10.0, and that could be chance (0.0 to 20.3). Many Lucky notes praised the refresh and then said it was unproven.

## Limits

- One model (Sonnet 5.6, medium effort) and one small job. An AI may not believe anything the way a person does.
- Most agents suspected a test, and the pilot's target of 30% was missed. That may have changed how they behaved.
- Even agents almost never bought (5.2%), so an unlucky start had little room to push buying down.
- The first four rounds were a strong push: scores near 80 against scores near 46.
- By the second agent the gap between notes was +7.2 (-3.8 to +18.4). That's no sign of an effect, not proof of none.

Sources: `05_analysis/tables.md` (from `main_comparisons.csv`, `groups.csv`, `secondary.csv`, by `scripts/analyse.py`). The 14.8 points and the split by suspicion come from `05_analysis/extra_checks.csv` (`scripts/extra_checks.py`), chosen after seeing the results. Full detail: [report.md](report.md).
