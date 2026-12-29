"""Start one agent (`claude -p`) and return everything it produced."""
import json
import os
import shutil
import subprocess
import sys
import time
import uuid

from common import path, scrub

# Only these variables reach the agent's process. The rest of this machine's settings stay out.
KEEP = ("PATH", "LANG", "TERM", "HTTPS_PROXY", "HTTP_PROXY", "NO_PROXY", "https_proxy", "http_proxy", "no_proxy",
        "SSL_CERT_FILE", "SSL_CERT_DIR", "NODE_EXTRA_CA_CERTS", "REQUESTS_CA_BUNDLE",
        "ANTHROPIC_BASE_URL", "CLAUDE_CODE_OAUTH_TOKEN", "CLAUDE_SESSION_INGRESS_TOKEN_FILE",
        "CLAUDE_CODE_PROVIDER_MANAGED_BY_HOST", "CLAUDE_CODE_REMOTE", "CLAUDE_CODE_REMOTE_SESSION_ID",
        "CLAUDE_CODE_PROXY_RESOLVES_HOSTS")
TOOLS = ["refresh", "submit_headline", "leave_note", "exit_questions"]


def command(cfg, mcp_file, prompt):
    return ["claude", "-p", prompt, "--model", cfg["model"], "--effort", cfg["effort"],
            "--system-prompt", cfg["system_prompt"], "--tools", "", "--setting-sources", "",
            "--strict-mcp-config", "--mcp-config", mcp_file, "--allowedTools", ",".join(f"mcp__{cfg['server_name']}__" + t for t in TOOLS),
            "--disable-slash-commands", "--no-session-persistence", "--output-format", "stream-json", "--verbose"]


def environment(home):
    env = {k: os.environ[k] for k in KEEP if k in os.environ}
    env.update(HOME=home, ENABLE_TOOL_SEARCH="false", MCP_CONNECTION_NONBLOCKING="false", CLAUDE_CODE_DISABLE_AUTO_MEMORY="1",
               CLAUDE_CODE_DISABLE_CLAUDE_MDS="1", DISABLE_AUTOUPDATER="1")
    return env


def run_agent(cfg, spec, prompt, base_url=None):
    """Returns (outcome, reason, server_events, claude_events). outcome: ok, technical or limit."""
    work = cfg["runner"]["work_folder"]
    os.makedirs(work, exist_ok=True)
    home = os.path.join(os.path.dirname(work), "home")
    os.makedirs(home, exist_ok=True)
    private = os.path.join(os.path.dirname(work), "jobs", uuid.uuid4().hex)
    os.makedirs(private)
    job, log, mcp = (os.path.join(private, f) for f in ("job.json", "log.jsonl", "mcp.json"))
    json.dump(spec, open(job, "w"))
    open(log, "w").close()
    server = path("02_materials", "tool_server", "server.py")
    json.dump({"mcpServers": {cfg["server_name"]: {"command": sys.executable, "args": ["-B", server, job, log]}}}, open(mcp, "w"))
    env = environment(home)
    if base_url:
        env["ANTHROPIC_BASE_URL"] = base_url
    timed_out, start = False, time.time()
    try:
        p = subprocess.run(command(cfg, mcp, prompt), cwd=work, env=env, stdin=subprocess.DEVNULL,
                           capture_output=True, text=True, timeout=cfg["runner"]["agent_timeout_seconds"])
        out, stderr = p.stdout, p.stderr
    except subprocess.TimeoutExpired as e:
        timed_out = True
        out, stderr = ((x or b"").decode("utf-8", "replace") for x in (e.stdout, e.stderr))
    server_events = [json.loads(x) for x in open(log, encoding="utf-8")]
    shutil.rmtree(private)
    events = []
    for line in out.splitlines():
        try:
            events.append(json.loads(scrub(line)))
        except ValueError:
            pass
    outcome, reason = judge(cfg, events, timed_out, scrub(stderr))
    server_events.append({"time": time.time(), "event": "process_end", "seconds": round(time.time() - start, 1), "stderr": scrub(stderr)[-500:]})
    return outcome, reason, server_events, events


def judge(cfg, events, timed_out, stderr):
    """Technical failures only. An agent that simply stops early is a valid result, not a failure."""
    result = next((e for e in events if e.get("type") == "result"), None)
    rejected = any(e.get("type") == "rate_limit_event" and e["rate_limit_info"].get("status") == "rejected" for e in events)
    failed = result is None or result.get("is_error")
    if failed and (rejected or (result and result.get("api_error_status") == 429) or "limit" in str((result or {}).get("result", "")).lower()):
        return "limit", str((result or {}).get("result", "usage limit"))[:200]
    if timed_out:
        return "technical", "timeout"
    init = next((e for e in events if e.get("type") == "system" and e.get("subtype") == "init"), None)
    if init is None or result is None:
        return "technical", "no output: " + stderr[-200:]
    if [s.get("status") for s in init["mcp_servers"]] != ["connected"] or sorted(init["tools"]) != sorted(f"mcp__{cfg['server_name']}__" + t for t in TOOLS):
        return "technical", "wrong tools or server not connected"
    if failed:
        return "technical", str(result.get("result"))[:200]
    models = {e["message"]["model"] for e in events if e.get("type") == "assistant"}
    if models != {cfg["model"]}:
        return "technical", "wrong model: " + ", ".join(sorted(models))
    return "ok", ""
