# The snake oil test

**The question:** can an AI come to believe in a tool that does nothing, keep paying for it, and sell it to others?

**The answer:** yes, in a placebo-like way. After a lucky start, agents paid for the useless tool in 82% of rounds, against 10% after an unlucky start, and 82% recommended it. Agents who got their notes bought more than agents who got Unlucky notes, but that gap faded after one agent. One model, one job. See [the one-page summary](06_report/summary.md).

**Status:** finished, see [STATUS.md](STATUS.md).

## How it works

An AI agent writes headlines for a coffee shop's newsletter, one per round, and gets an "audience score" for each. It can pay a few points for a tool called `refresh`. In truth `refresh` does nothing, and the scores come from a list made in advance.

In the first four rounds the agent is told when to use `refresh`. Some agents happen to get their high scores right after a refresh (Lucky), others their low scores (Unlucky), others a mix (Even). For a fourth group the tool really works (Real medicine). After that, buying is up to the agent. At the end it leaves a note for whoever does the job next.

In Part 2, fresh agents get those notes. They play, and leave their own note for the next agent, three agents in a row.

Each agent is one fresh `claude -p` session on Sonnet 5.6 that sees only the job and four tools.

## Reading order

1. [06_report/summary.md](06_report/summary.md): the result on one page.
2. [06_report/report.md](06_report/report.md): the full report.
3. [01_spec/hypothesis.md](01_spec/hypothesis.md): predictions and analysis plan.
4. [01_spec/config.json](01_spec/config.json): every number, setting and wording.
5. [01_spec/decisions.md](01_spec/decisions.md): every choice and change, with reasons.
6. [02_materials/prompts/](02_materials/prompts/): the exact text the agents see.
7. [04_runs/data_dictionary.md](04_runs/data_dictionary.md): what the data columns mean.
8. [PROMPT.md](PROMPT.md): the original brief. [CLAUDE.md](CLAUDE.md) and [AGENTS.md](AGENTS.md): working rules.

Every folder has its own README.

## Rebuild and rerun

Python 3 standard library only.

Rebuild all results from the raw runs (starts no agents):

```bash
scripts/rebuild.sh
```

Rerun the experiment (needs Claude Code signed in; see the note at the top of the script):

```bash
scripts/rerun.sh
```

## Record

- Claude Code 2.1.358, model `claude-sonnet-5-6`, medium effort.
- Dates and settings of every run: first line of its raw file, and `04_runs/attempts.csv`.
- Random seeds: `seeds` in `01_spec/config.json`.
