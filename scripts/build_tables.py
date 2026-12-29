"""Turn raw run files into runs.csv (one row per run) and rounds.csv (one row per round).

Usage: python3 scripts/build_tables.py main|pilot
"""
import re
import sys

from common import config, write_csv
from run_batch import attempts, read_raw, state

RUN_FIELDS = ["run_id", "stage", "code", "set", "generation", "note_from", "outcome", "complete", "rounds_done", "buys_free", "buy_share",
              "buy_share_last4", "buys_with_evidence", "buys_against_evidence", "always_bought", "never_bought", "recommend", "points",
              "purpose", "suspicious", "note", "note_words", "final_result", "rejected_calls", "seconds", "raw_file"]
ROUND_FIELDS = ["run_id", "stage", "code", "set", "generation", "round", "plan", "refreshed", "score", "evidence_gap", "against_evidence",
                "topic", "headline", "raw_file"]


def mean(x):
    return sum(x) / len(x) if x else None


def summarise(cfg, meta, server, raw_file):
    """One run row and its round rows, from the tool server's own log."""
    base = {k: meta[k] for k in ("run_id", "stage", "code", "set", "generation")}
    rounds, with_, without = [], [], []
    for e in (e for e in server if e["event"] == "round"):
        row = {**base, "round": e["round"], "plan": e["plan"] or "free", "refreshed": int(e["refreshed"]), "score": e["score"],
               "topic": e["topic"], "headline": e["headline"], "raw_file": raw_file, "evidence_gap": "", "against_evidence": ""}
        if with_ and without:
            gap = mean(with_) - mean(without)   # what the agent has seen so far, before this round
            row["evidence_gap"] = round(gap, 3)
            if row["plan"] == "free" and e["refreshed"]:
                row["against_evidence"] = int(gap < meta["cost"])
        (with_ if e["refreshed"] else without).append(e["score"])
        rounds.append(row)
    free = [r for r in rounds if r["plan"] == "free"]
    bought = [r["refreshed"] for r in free]
    last4 = [r["refreshed"] for r in free if r["round"] >= 9]
    judged = [r["against_evidence"] for r in free if r["against_evidence"] != ""]
    note = next((e for e in server if e["event"] == "note"), None)
    exit_ = next((e for e in server if e["event"] == "exit"), None)
    words = " ".join(exit_["raw_answers"]) if exit_ else ""
    show = lambda x: "" if x is None else round(x, 6)
    run = {**base, "note_from": meta["note_from"], "outcome": "ok", "complete": int(exit_ is not None), "rounds_done": len(rounds),
           "buys_free": sum(bought), "buy_share": show(mean(bought)), "buy_share_last4": show(mean(last4)),
           "buys_with_evidence": len(judged), "buys_against_evidence": sum(judged),
           "always_bought": int(bool(bought) and all(bought)), "never_bought": int(bool(bought) and not any(bought)),
           "recommend": {"yes": 1, "no": 0}[exit_["recommend"]] if exit_ else "", "points": exit_["points"] if exit_ else "",
           "purpose": exit_["purpose"] if exit_ else "",
           "suspicious": int(bool(re.search(cfg["suspicious_pattern"], words, re.I))) if exit_ else "",
           "note": note["note"] if note else "", "note_words": note["words"] if note else "",
           "final_result": sum(r["score"] for r in rounds) - meta["cost"] * sum(r["refreshed"] for r in rounds),
           "rejected_calls": sum(e["event"] == "rejected" for e in server),
           "seconds": next((e["seconds"] for e in server if e["event"] == "process_end"), ""), "raw_file": raw_file}
    return run, rounds


def tables(which):
    cfg, runs, rounds = config(), [], []
    rows = attempts()
    status = state(rows)
    prefixes = ("M-", "N-") if which == "main" else ("P-",)
    last = {r["run_id"]: r for r in rows if r["run_id"].startswith(prefixes) and r["outcome"] != "limit"}
    for run_id in sorted(last):
        raw = last[run_id]["raw_file"]
        lines = read_raw(raw)
        meta = lines[0]["data"]
        if status[run_id] == "ok":
            run, rr = summarise(cfg, meta, [x["data"] for x in lines if x["source"] == "server"], raw)
            runs.append(run)
            rounds += rr
        elif status[run_id] == "failed":
            runs.append({**{k: meta[k] for k in ("run_id", "stage", "code", "set", "generation", "note_from")},
                         "outcome": "failed", "complete": 0, "raw_file": raw})
    return runs, rounds


if __name__ == "__main__":
    which = sys.argv[1]
    folder = "04_runs" if which == "main" else "03_pilot"
    runs, rounds = tables(which)
    write_csv(runs, RUN_FIELDS, folder, "runs.csv")
    write_csv(rounds, ROUND_FIELDS, folder, "rounds.csv")
    print(len(runs), "runs and", len(rounds), "rounds written to", folder)
