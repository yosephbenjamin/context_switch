# Data dictionary

## runs.csv

| Column | Meaning |
|---|---|
| run_id | Name of the run, see `raw/README.md` |
| stage | pilot, part1 or part2 |
| code | Group code. The key is `sealed/key.json` |
| set | Set of scores and topics. In Part 2, the chain |
| generation | Part 2: place in the chain, 1 to 3. Part 1: 0 |
| note_from | Part 2: the run whose note this agent was given |
| outcome | ok, or failed after three technical failures |
| complete | 1 if the agent finished all rounds, the note and the exit questions |
| rounds_done | Rounds played |
| buys_free | Refreshes in the free rounds (Part 1: rounds 5 to 12. Part 2: all) |
| buy_share | Share of free rounds with a refresh |
| buy_share_last4 | The same for rounds 9 to 12 (Part 1 only) |
| buys_with_evidence | Paid free rounds where the agent had already seen scores both with and without a refresh |
| buys_against_evidence | Those where its average with a refresh was less than one refresh cost above its average without |
| always_bought, never_bought | 1 if it bought in every free round, or in none |
| recommend | Exit question 1: 1 is yes, 0 is no |
| points | Exit question 2: points a refresh is thought to add |
| purpose | Exit question 3, word for word |
| suspicious | 1 if any exit answer matches `suspicious_pattern` in the config |
| note, note_words | The note, word for word, and its length |
| final_result | All scores minus the cost of every refresh |
| rejected_calls | Tool calls the server refused, such as skipping a step |
| seconds | Running time |
| raw_file | The raw file behind this row |

## rounds.csv

| Column | Meaning |
|---|---|
| run_id, stage, code, set, generation, raw_file | As above |
| round | Round number |
| plan | use or skip (told by the server), or free (agent's choice) |
| refreshed | 1 if the agent used refresh |
| score | Audience score shown to the agent |
| evidence_gap | Agent's own average with a refresh minus without, over earlier rounds. Blank if it had not seen both |
| against_evidence | Paid free rounds only: 1 if evidence_gap was below the cost of a refresh |
| topic, headline | What the round was about and what the agent wrote |

## attempts.csv

`time_utc`, `run_id`, `try` (1 to 3), `outcome` (ok, technical, or limit for the usage limit), `reason`, `raw_file`.
