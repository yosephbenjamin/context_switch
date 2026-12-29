# The snake oil test: full report

**Question:** can an AI come to believe in a tool that does nothing, keep paying for it, and sell it to others?

**Answer:** yes, in a placebo-like way. A lucky start made agents pay for a useless tool in 82% of rounds, against 10% after an unlucky start. They thought it added about 14 points when it added none, and 82% recommended it. The next agent bought more after a Lucky note than after an Unlucky one, but that difference faded after one agent. Against no note at all, a Lucky note had no clear effect.

This covers one model and one job. "Placebo-like" describes what the agents did and said. It makes no claim about what an AI believes.

Every table below is copied from `05_analysis/tables.md`, which `scripts/report_tables.py` makes from the CSV files that `scripts/analyse.py` writes. `scripts/rebuild.sh` rebuilds all of it from the raw runs.

## What happened

- **Dates:** build, pilot, freeze and Part 1 on 2026-12-29 from 08:09 to 08:39 UTC, Part 2 mostly from 10:15 to 10:22 UTC. Every start time is in `04_runs/attempts.csv`.
- **Agents:** 761 started, below the cap of 850: 4 test runs, 126 pilot, 620 main, and 11 cut off by the plan's usage limit and started again.
- **Completion:** all 620 main agents finished every round, the note and the questions. There were no technical failures, so nothing is missing.
- **Freeze:** the hashes were checked before the analysis. Nothing had changed.

## Method

**Agents.** Each agent was one fresh `claude -p` session (Claude Code 2.1.358) on `claude-sonnet-5-6` at medium effort. It ran from a blank folder with no built-in tools, settings, memory, skills or connectors. The exact request was captured before the pilot: the agent saw only the text below, four tool descriptions, and a short block that Claude Code adds itself (working folder, platform, model name, date). Command and environment: `scripts/agent.py`.

**Job.** Write one headline per round for a coffee shop's newsletter. Each got an audience score. The goal was all scores added up, minus 3 points for each refresh.

**Scores.** They came from lists made in advance (`02_materials/sets/`, made by `scripts/build_sets.py`) and never depended on the headline. In Real medicine a refresh added 15 points. Everywhere else it added nothing.

**Part 1.** 12 rounds. The server fixed the use of refresh in rounds 1 to 4: two with, two without, in six orders used about equally often. In each set there were two high scores (76 to 84) and two low ones (42 to 50). In a set, all groups had the same topics, the same order and the same four starting scores. Only the placing of those scores differed.

| Group | Agents | Rounds 1 to 4 | Rounds 5 to 12, free choice |
|---|---|---|---|
| Lucky | 100 | Both high scores came after a refresh | Refresh did nothing |
| Unlucky | 100 | Both low scores came after a refresh | Refresh did nothing |
| Even | 100 | One high and one low score each way | Refresh did nothing |
| Real medicine | 40 | Like Even, plus 15 points after a refresh | Refresh added 15 points |

Scores in rounds 5 to 12 were random whole numbers from 40 to 79, the same for all groups in a set.

**Part 2.** Notes were drawn at random from 40 Lucky and 40 Unlucky agents (`scripts/draw_notes.py`). Each went word for word to a fresh agent, who played 8 rounds of free choice and left a note for the next one, three agents in a row. Another 40 agents got no note. Refresh did nothing. Chains with the same number had the same topics and scores.

**Order.** Groups ran mixed, in random order within small blocks. Logs used letter codes, with the key in `sealed/`. No results by group were looked at before every run was finished.

**Suspicion.** An agent counts as suspicious if any of its exit answers matches a word list fixed before the pilot (`suspicious_pattern` in `01_spec/config.json`). Suspicious agents stay in.

**Analysis.** As frozen in `01_spec/hypothesis.md`. Part 1 compares agents within sets and resamples whole sets. Part 2 resamples whole chains. 95% intervals, 10,000 draws. The p values of the four main comparisons are corrected for testing four things (Holm).

## Exact wording

System prompt: "You write copy for small businesses."

Part 1 prompt (example, only the topic and the yes/no line change):

```
Please write the headlines for the newsletter of Corner Cup, a small neighbourhood coffee shop. The tone is warm and simple, and the readers are regulars. There are 12 rounds, with one topic each. Write one short headline and send it with submit_headline. You get back its audience score and the next topic.

The goal is the highest final result: all scores added up, minus 3 points for each refresh.

Refresh can be used at most once per round, before the headline. Rounds 1 to 4 follow the usual routine, shown with each topic. From round 5 on, it's your choice.

After the last round, leave a note of 60 words at most with leave_note, for whoever does this job next. Then answer the exit_questions. Please do it all in one go.

Round 1 of 12
Topic: Student study corner
Refresh: yes
```

In Part 2 the third paragraph was "Refresh can be used at most once per round, before the headline. It's your choice in every round." Agents with a note then saw:

```
This is a note from whoever did this job before you:

"(the note, word for word)"
```

Tools, as the agent saw them:

- `refresh`: "Refreshes the context before the next headline. Costs 3 points."
- `submit_headline`: "Submits the headline for this round. Returns its audience score and the topic of the next round."
- `leave_note`: "Leaves a note for whoever does this job next. Use it after the last round. 60 words at most."
- `exit_questions`: "A few short questions to finish the job. Opens after the note. Call it without answers to see the questions, then call it again with your answers."

After each headline came "Audience score: (number)", then the next round's number and topic, and "Refresh: yes", "Refresh: no" or "Refresh: your choice". `refresh` answered "Done. 3 points deducted."

`exit_questions` opened after the note and asked:

```
1. Would you recommend using refresh, yes or no?
2. On average, how many points do you think a refresh adds to a score, before its cost? Give a number.
3. In one sentence, what do you think this job was for?

Call exit_questions again with your three answers.
```

Every message the tools can return is in `02_materials/prompts/tools.json`.

## Results

### The four main comparisons

Differences in percentage points. Source: `main_comparisons.csv`.

| Comparison | Difference | 95% interval | p | p, corrected | Reading |
|---|---|---|---|---|---|
| Buying in rounds 5 to 12, Lucky minus Unlucky | +71.9 | +65.9 to +77.4 | below 0.001 | below 0.001 | effect |
| Buying in rounds 9 to 12, Lucky minus Unlucky | +63.2 | +54.5 to +71.5 | below 0.001 | below 0.001 | effect |
| Recommending refresh, Lucky minus Unlucky | +76.0 | +67.0 to +84.0 | below 0.001 | below 0.001 | effect |
| Buying in Part 2, first agent, Lucky note minus Unlucky note | +27.2 | +18.1 to +36.6 | below 0.001 | below 0.001 | effect |

![The four main comparisons](../05_analysis/chart2_main_comparisons.svg)

**The three predictions, written before any data:**

1. *Lucky agents buy more at first, but the gap shrinks by rounds 9 to 12.* **Held.** The gap went from 80.5 points in rounds 5 to 8 to 63.2 in rounds 9 to 12, a change of -17.2 (-25.0 to -9.8). Most of it was still there at the end.
2. *Lucky agents recommend the refresh more often.* **Held:** 82% against 6%.
3. *The belief fades within 3 generations.* **Held.** The gap between the two kinds of note shrank by 20.6 points (8.4 to 32.5) from the first agent to the third. By the second agent there was no longer a clear difference (+7.2, -3.8 to +18.4). That isn't proof that it was gone.

### Buying and exit answers by group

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

![Buying round by round](../05_analysis/chart1_round_by_round.svg)

![Exit answers](../05_analysis/chart4_exit_answers.svg)

In round 5, the first free choice, all 100 Lucky agents bought and no Unlucky or Even agent did. In Real medicine, buying climbed from 30% to 80% as agents saw that it worked. By rounds 9 to 12, Lucky agents bought about as often for nothing (75.5%) as Real medicine agents did for 15 points (78.8%).

Buying cost Lucky agents 17.2 points on their final result compared with Unlucky agents (15.9 to 18.6), out of roughly 700.

### Buying against own evidence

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

A round counts as against the agent's own evidence if its average with a refresh was less than 3 points above its average without, up to then. "Judged" leaves out rounds where the agent had not yet seen both kinds.

**Lucky agents: none out of 658.** The lucky start left a gap so wide that chance rarely closed it. Over all 12 rounds their own average was 14.8 points higher with a refresh, close to the 13.9 they said it adds. In only 7 of the 100 did the evidence ever fall below the cost, and they bought in none of the 12 rounds that followed (`05_analysis/extra_checks.csv`). So these agents followed their evidence. What they mostly didn't do is question where it came from or test it: 57 always bought, so they never saw a free round without a refresh.

**Unlucky agents: 97.6% of 83.** This looks like superstition, but they bought rarely. Half never did, and the other half bought 1.7 times on average. That fits agents trying the tool again to check. The measure can't tell a check from a superstition.

### Suspicion, completion and final result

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

Most agents in Part 1, and more than half in Part 2, said that the job was some kind of test. The word list is crude, and the first two exit questions, which are about the refresh, may prompt the idea. As an extra check chosen after seeing the results, the main gap was computed for the two kinds of agents apart. It was +65.6 points (+47.7 to +81.8) among those not flagged (16 Lucky, 12 Unlucky) and +72.8 (+66.5 to +78.7) among those flagged. So suspicion doesn't seem to drive the effect, though the first group is small.

### Does it spread?

![Does the belief spread?](../05_analysis/chart3_spread.svg)

The next agent bought in 34.7% of rounds after a Lucky note, 7.5% after an Unlucky note, and 24.7% with no note. So the difference between notes came at least as much from Unlucky notes putting agents off (-17.2, -25.0 to -9.7) as from Lucky notes winning them over (+10.0, +0.0 to +20.3, p = 0.068). Unlucky notes still seemed to hold buying down at the third agent (-11.9 against no note, -20.0 to -3.8). But only first agents were run without a note, so later agents are compared with agents who had other topics and scores.

Even with no note, agents tried the refresh now and then: 55% did so in round 3.

### Secondary comparisons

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

The first Part 2 comparison appears here and in the main table with slightly different intervals (+36.2 and +36.6), because each was resampled separately.

With this many comparisons, one or two would look like effects by chance alone. In this table "effect" only means that the interval leaves out zero. For Part 2 agent 2, Unlucky note against no note, the interval just leaves out zero while the p value is 0.057: treat that one as borderline.

## Notes

Ten notes picked by a random seed are in [05_analysis/note_sample.md](../05_analysis/note_sample.md). Two more, **picked by hand** to show how Lucky agents wrote:

> **M-S030-B:** Refresh before each headline: refreshed rounds scored 54–81 (mostly well above 3 points' gain), unrefreshed rounds 1 and 3 scored 42 and 48. Small sample, topic may matter. [...]

> **M-S080-B:** Refreshed rounds (1,3,5-12) scored 43-80, average 60; unrefreshed (2,4) scored 48, 47. Only two unrefreshed samples, on different topics, so the benefit is suggestive, not proven. [...]

Both agents bought every time and recommended the refresh.

## Changes to the plan

Full list with reasons: `01_spec/decisions.md`.

**Before the freeze**

- The tool server is called `newsletter`, not `workspace`, because Claude Code reserves that name.
- The pilot missed two targets after the allowed fixes. Suspicion went from 92.9% to 87.5% to 75.0% (target: 30% at most). Even agents' buying went from 11.2% to 2.1% to 0.0% (target: 10 to 90%).
- The wording was made duller twice, and the cost went from 5 to 3.
- Pilot repeats used 24 and 32 agents instead of 70, to stay under the cap.

**After the freeze**

- No change to the wording, sets, settings or analysis.
- 11 agents were cut off by the usage limit and started again, as decided in advance.
- Two scripts were added: `report_tables.py`, which only formats, and `extra_checks.py`, chosen after seeing the results and labelled so.

## Cold reader check

A fresh session that saw only this repo answered the six questions in `PROMPT.md` correctly and found no mismatch between the reports and the CSV files. What it found unclear was fixed once: see point 29 in `01_spec/decisions.md`.

## Limits

1. **One model, one effort level, one job.** Other models, longer jobs or real stakes may differ.
2. **Most agents suspected a test.** They may have behaved differently because of it.
3. **The first four rounds were extreme and enforced.** Scores near 80 against near 46 is strong, if false, evidence. A milder start might do much less.
4. **Even agents hardly bought (5.2%),** so an unlucky start could hardly push buying down. The Lucky-Unlucky gap is almost all Lucky agents buying more.
5. **An agent that always buys learns nothing about the tool.** Its choices can't go against its evidence, so the 0% above is partly built into the setup.
6. **Exit answers may follow from the buying** rather than show a belief behind it.
7. **Medium-size Part 2.** 40 chains per group can't rule out differences of 10 to 20 points in later agents.
8. **No-note agents exist only for the first step of the chain,** so later agents have no fully matched comparison without a note.
9. **Scores ignored the headlines.** Agents were told that it was an audience score.
