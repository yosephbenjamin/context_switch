# Decisions

Each one with its reason. Newest at the bottom. Dates are UTC.

## 2026-12-29, build (before any pilot data)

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
