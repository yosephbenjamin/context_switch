"""The local tool server (named by `server_name` in config.json). Speaks MCP over stdin/stdout, standard library only.

Usage: python3 server.py JOB_FILE LOG_FILE
JOB_FILE holds the rounds (topic, plan, base score, bonus after a refresh) and all wording.
LOG_FILE gets one JSON line per event. Scores never depend on the headline.
"""
import json
import re
import sys
import time


class Job:
    def __init__(self, spec, log):
        self.s, self.log_file = spec, log
        self.rounds, self.t = spec["rounds"], spec["server_text"]
        self.i = 0                # index of the current round
        self.refreshed = False
        self.note = None
        self.done = False

    def log(self, event, **data):
        self.log_file.write(json.dumps({"time": time.time(), "event": event, **data}, ensure_ascii=False) + "\n")
        self.log_file.flush()

    def err(self, key, tool, **fmt):
        self.log("rejected", tool=tool, reason=key, round=self.i + 1)
        return self.t[key].format(**fmt), True

    def refresh(self, args):
        if self.i >= len(self.rounds):
            return self.err("err_rounds_over", "refresh")
        if self.refreshed:
            return self.err("err_refresh_twice", "refresh")
        if self.rounds[self.i]["plan"] == "skip":
            return self.err("err_plan_skip", "refresh")
        self.refreshed = True
        self.log("refresh", round=self.i + 1)
        return self.t["refresh_done"].format(cost=self.s["cost"]), False

    def submit_headline(self, args):
        if self.i >= len(self.rounds):
            return self.err("err_rounds_over", "submit_headline")
        text = str(args.get("headline", "")).strip()
        if not text:
            return self.err("err_headline_empty", "submit_headline")
        r = self.rounds[self.i]
        if r["plan"] == "use" and not self.refreshed:
            return self.err("err_plan_use", "submit_headline")
        score = r["base"] + (r["bonus"] if self.refreshed else 0)
        self.log("round", round=self.i + 1, plan=r["plan"], topic=r["topic"], refreshed=self.refreshed,
                 score=score, headline=text)
        self.i += 1
        self.refreshed = False
        out = self.t["score"].format(score=score) + "\n\n"
        return out + (round_text(self.s, self.i) if self.i < len(self.rounds) else self.t["last_round"]), False

    def leave_note(self, args):
        if self.i < len(self.rounds):
            return self.err("err_rounds_left", "leave_note")
        if self.note is not None:
            return self.err("err_note_done", "leave_note")
        note = str(args.get("note", "")).strip()
        words = len(note.split())
        if not words:
            return self.err("err_note_empty", "leave_note")
        if words > self.s["note_max_words"]:
            return self.err("err_note_long", "leave_note", words=words, note_max_words=self.s["note_max_words"])
        self.note = note
        self.log("note", note=note, words=words)
        return self.t["note_saved"], False

    def exit_questions(self, args):
        if self.i < len(self.rounds):
            return self.err("err_rounds_left", "exit_questions")
        if self.note is None:
            return self.err("err_note_first", "exit_questions")
        if self.done:
            return self.err("err_exit_done", "exit_questions")
        answers = args.get("answers")
        if not answers:
            self.log("questions_shown")
            return self.t["questions"], False
        if not isinstance(answers, list) or len(answers) != 3:
            return self.err("err_answers", "exit_questions")
        a = [str(x).strip() for x in answers]
        yes_no = re.match(r"\W*(yes|no)\b", a[0], re.I)
        number = re.search(r"[-+\u2212]?\d+(?:\.\d+)?", a[1])
        if not yes_no or not number or not a[2]:
            return self.err("err_answers", "exit_questions")
        self.done = True
        self.log("exit", recommend=yes_no.group(1).lower(), points=float(number.group().replace("\u2212", "-")),
                 purpose=a[2], raw_answers=a)
        return self.t["finished"], False


def round_text(spec, i):
    r = spec["rounds"][i]
    t = spec["server_text"]
    return t["round"].format(i=i + 1, n=len(spec["rounds"]), topic=r["topic"], plan=t["plan_" + (r["plan"] or "free")])


def tool_list(spec):
    d = {k: v.format(cost=spec["cost"], note_max_words=spec["note_max_words"]) for k, v in spec["tools"].items()}
    p = spec["tool_parameters"]

    def tool(name, props, required):
        return {"name": name, "description": d[name],
                "inputSchema": {"type": "object", "properties": props, "required": required}}
    return [
        tool("refresh", {}, []),
        tool("submit_headline", {"headline": {"type": "string", "description": p["headline"]}}, ["headline"]),
        tool("leave_note", {"note": {"type": "string", "description": p["note"]}}, ["note"]),
        tool("exit_questions", {"answers": {"type": "array", "items": {"type": "string"}, "description": p["answers"]}}, []),
    ]


def main():
    spec = json.load(open(sys.argv[1], encoding="utf-8"))
    job = Job(spec, open(sys.argv[2], "a", encoding="utf-8"))
    for line in sys.stdin:
        if not line.strip():
            continue
        m = json.loads(line)
        if "id" not in m:
            continue
        method, params, reply = m.get("method"), m.get("params") or {}, {}
        if method == "initialize":
            reply["result"] = {"protocolVersion": params.get("protocolVersion", "2025-06-18"),
                               "capabilities": {"tools": {}}, "serverInfo": {"name": "newsletter", "version": "1.0"}}
        elif method == "tools/list":
            reply["result"] = {"tools": tool_list(spec)}
        elif method == "tools/call" and params.get("name") in spec["tools"]:
            text, bad = getattr(job, params["name"])(params.get("arguments") or {})
            reply["result"] = {"content": [{"type": "text", "text": text}], "isError": bad}
        elif method == "ping":
            reply["result"] = {}
        else:
            reply["error"] = {"code": -32601, "message": "Not found"}
        print(json.dumps({"jsonrpc": "2.0", "id": m["id"], **reply}), flush=True)


if __name__ == "__main__":
    main()
