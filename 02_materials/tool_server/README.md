# tool_server

`server.py` is a small MCP server, standard library only, started once per agent by `scripts/agent.py`. It keeps the state, enforces the order of steps and logs every event. Its wording comes from `01_spec/config.json`. Scores come from a list made in advance and never depend on the headline.
