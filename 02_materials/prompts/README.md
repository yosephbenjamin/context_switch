# prompts

The exact text agents see, made by `scripts/build_sets.py` from `01_spec/config.json`. These are examples: only the topic, the plan line and the note change between agents. The full prompt of every agent is also on the first line of its raw file.

- `part1_example.md`, `part2_with_note_example.md`, `part2_no_note_example.md`: the prompts.
- `tools.json`: system prompt, tool descriptions and every message the tools can return.

Claude Code adds a short block of its own that can't be turned off: working folder, platform, model name and date. It holds nothing about this project.
