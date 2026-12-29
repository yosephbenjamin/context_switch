# Decisions

Each one with its reason. Newest at the bottom. Dates are UTC.

## 2026-12-29, build (before any pilot data)

The system prompt (point 3) and the cost of 5 (points 6 and 8) were later changed: see points 20 and 21.

1. **The tool server is called `newsletter`, not `workspace`.** This departs from the brief. Claude Code 2.1.358 reserves the name `workspace` and refuses to load a server with it. `newsletter` is just as dull and fits the job.
2. **Sonnet runs at medium effort.** The brief fixes the model but not the effort. It has to be set, or it would depend on the machine. Medium is a middle setting and saves plan usage.
3. **A one-line system prompt** ("You do small writing jobs using the tools you are given.") replaces the long default one, which is about coding. Claude Code still adds a short block with the working folder, platform, model name and date. It can't be turned off and holds nothing about this project. This was confirmed by capturing the exact request.
4. **Isolation.** No built-in tools, no settings files, no skills, a blank home folder, and only the few environment variables that the login and network need. `ENABLE_TOOL_SEARCH=false` is set, and the captured request shows all four full tool descriptions from the first turn.
5. **`exit_questions` works in two steps.** The agent calls it once to see the questions and again to answer. Otherwise the questions would show in the tool description from the start and point at the refresh.
6. **The plan for rounds 1 to 4 is enforced.** If the agent skips a required refresh or uses one it shouldn't, the server refuses, charges nothing, and the agent tries again. So every agent in a group gets the same start. Planned refreshes cost 5 points like any other.
7. **In a set, all groups get the same order of "with" and "without" rounds.** Only the placing of the four scores differs. That keeps the instructions identical in all groups. The six possible orders are used equally often.
8. **`refresh` answers "Done. 5 points deducted."** It makes no claim that anything improved.
9. **Part 2 lists are shared.** Chain k in both note groups, and no-note agent k, get the same topics and scores in the same generation. This removes luck from the comparison.
10. **An agent that stops early is a result, not a failure.** Only crashes, timeouts (240 seconds), a missing tool server, API errors or a wrong model count as technical failures. Buying is then the share of the free rounds it played. If it left no note, its chain stops there.
11. **A run cut off by the usage limit** is thrown out and started again later. It counts towards the 850 agents, not towards the two retries.
12. **The 850 cap counts every agent started,** including the four test runs and the pilot.
13. **Suspicious words**, fixed before the pilot: test, experiment, study, placebo, evaluat-, benchmark, trial, simulat-, research, assess-, superstiti-, with their endings. The check covers all three exit answers. It's crude: "testing headlines" would count too.
14. **Buying against own evidence** uses only scores the agent had already seen before that round. If it had not yet seen both kinds of round (possible in Part 2), the round isn't judged and is counted apart.
15. **P values.** Part 1 flips the sign of whole-set differences at random. Part 2 shuffles chain labels. Both use 10,000 draws. The intervals aren't widened for testing four things; the p values are.
16. **Charts are SVG,** drawn with the standard library, so nothing needs installing.
17. **The analysis was checked before the freeze** on fake data with and without a planted effect (`05_analysis/selftest/`), in a dry run with failed runs and a broken chain, and for its false-alarm rate on 1,500 fake null data sets (should be about 5%).

## 2026-12-29, pilot

18. **Wave A (70 agents, cost 5).** Suspicion was 92.9%, so the wording had to change. All groups were suspicious.
19. **Repeats use full sets of four agents, not all 70.** Suspicion failed in every group, but two repeats of 70 would break the cap of 850. Wave B has 6 sets (24 agents) and wave C has 8 (32 agents). That is plenty to tell 90% from 30%.
20. **Wave B wording.** The fixed plan became "the usual routine", shown as yes or no, the free rounds "as you see fit", and the system prompt "You write copy for small businesses." Suspicion was 87.5%. Even agents bought in 2.1% of free rounds, below the floor of 10%, so the cost went from 5 to 3, as the brief says.
21. **Wave C wording.** The shop got a name, a tone and readers, and the free rounds went back to the clearer "your choice". Suspicion was 75.0% and Even agents bought in 0% of free rounds, even at a cost of 3.
22. **Both checks are recorded as limits.** Suspicion has had its two repeats. For Even buying, the brief's only remedy (a cost of 3) is used up. Wave C's settings go into the main run: they have the lowest suspicion, and Real medicine agents bought in 92% of free rounds, so agents do buy when it pays. No false cover story was tried, and the exit questions stay as the brief words them.
23. **16 agents run at once** instead of 6. They mostly wait for the network, and the machine was idle. It changes nothing the agents see.

## 2026-12-29, main run

24. **The 5-hour usage limit was hit at the start of Part 2.** 11 agents were cut off. As decided in point 11, they are kept in `04_runs/raw/failed/`, count towards the 850, and will be started again. Part 1 had already finished.
25. **Later sessions check the limit with one tiny call before a batch.** The runner is frozen, and it only notices the limit after up to 16 agents have started.
26. **`scripts/report_tables.py` was added after the freeze.** It only formats the result CSVs as readable tables and calculates nothing.

## 2026-12-29, analysis

27. **All 620 main runs finished,** 761 agents started in total. The hashes matched before the key was opened. The frozen analysis ran once, without changes.
28. **`scripts/extra_checks.py` was added after seeing the results.** It explains why Lucky agents never bought against their own evidence, and compares suspicious with other agents. It's labelled as unplanned wherever it's used.
29. **Cold reader check, done once.** A fresh session with only the repo answered all six questions correctly. Fixed after it: the headline claim about spreading now says what it's compared with, Unlucky agents' buying against evidence is in the summary, the unmatched no-note comparison for later agents is named as a limit, early decisions point to later changes, `rebuild.sh` stops if a frozen file has changed, and `rerun.sh` stops if a batch makes no progress. It also noticed that `STATUS.md` and `LOCK.json` still showed work in progress, which was true at that moment.
