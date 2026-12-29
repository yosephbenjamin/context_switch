"""Run agents in one batch. Safe to repeat: finished runs are skipped.

Usage: python3 scripts/run_batch.py test|pilot|part1|part2 [--wave N] [--full-sets N] [--minutes M]
Prints only how many runs are finished or failed, never results.
"""
import argparse
import json
import os
import random
import threading
import time
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait

from agent import run_agent
from common import config, load, make_job, path, read_csv, write_csv
from freeze import check_frozen

FIELDS = ["time_utc", "run_id", "try", "outcome", "reason", "raw_file"]
RAW = {"test": ("03_pilot", "test_runs"), "pilot": ("03_pilot", "raw"), "part1": ("04_runs", "raw"), "part2": ("04_runs", "raw")}


def attempts():
    return read_csv("04_runs", "attempts.csv")


def state(rows):
    """run_id -> 'ok', 'failed' (three technical tries) or number of technical tries so far."""
    out, limit = {}, config()["runner"]["max_retries"] + 1
    for r in rows:
        if r["outcome"] == "ok":
            out[r["run_id"]] = "ok"
        elif r["outcome"] == "technical":
            n = out.get(r["run_id"], 0) + 1
            out[r["run_id"]] = "failed" if n >= limit else n
    return out


def finished(status, run_id):
    return status.get(run_id) in ("ok", "failed")


def all_jobs(stage, wave=1, full_sets=None):
    """Every planned run in this stage, in random order within small blocks."""
    cfg = config()
    rng = random.Random(f"{cfg['seeds']['run_order']}-{stage}-{wave}")
    jobs = []
    if stage != "part2":
        sets = load("02_materials", "sets", stage + ".json")
        if stage == "pilot":
            sets = sets[wave - 1]
        if full_sets:  # short pilot repeat: the first sets that hold all four groups
            sets = [s for s in sets if len(s["groups"]) == 4][:full_sets]
        prefix = {"test": "T", "pilot": "P", "part1": "M"}[stage]
        for s in sets:
            block = [{"run_id": f"{prefix}-{s['set']}-{c}", "stage": stage, "set": s["set"], "code": c, "generation": 0,
                      "rounds": r, "note_from": ""} for c, r in s["groups"].items()]
            rng.shuffle(block)
            jobs += block
        return jobs
    sets = {(s["set"], s["generation"]): s["rounds"] for s in load("02_materials", "sets", "part2.json")}
    draw = load("02_materials", "sets", "note_draw.json")
    for g in range(1, cfg["sizes"]["generations"] + 1):
        for k in range(1, cfg["sizes"]["part2_chains_per_group"] + 1):
            name = f"C{k:03d}"
            block = []
            for d in draw["chains"]:
                if d["chain"] == name:
                    source = d["source_run"] if g == 1 else f"N-{name}-g{g - 1}-{d['code']}"
                    block.append({"run_id": f"N-{name}-g{g}-{d['code']}", "code": d["code"], "note_from": source})
            if g == 1:
                block.append({"run_id": f"N-{name}-g1-{draw['no_note_code']}", "code": draw["no_note_code"], "note_from": ""})
            rng.shuffle(block)
            jobs += [{**b, "stage": stage, "set": name, "generation": g, "rounds": sets[name, g]} for b in block]
    return jobs


def ended(status, jobs):
    """Runs that can't happen because the agent before them left no note. The chain stops there."""
    out = set()
    for j in jobs:
        if j["generation"] > 1 and (j["note_from"] in out or (finished(status, j["note_from"]) and note_of(j["note_from"]) is None)):
            out.add(j["run_id"])
    return out


def read_raw(rel):
    with open(path(rel), encoding="utf-8") as f:
        return [json.loads(x) for x in f]


def note_of(run_id):
    p = f"04_runs/raw/{run_id}.jsonl"
    if not os.path.exists(path(p)):
        return None
    return next((x["data"]["note"] for x in read_raw(p) if x["source"] == "server" and x["data"]["event"] == "note"), None)


def main():
    a = argparse.ArgumentParser()
    a.add_argument("stage", choices=list(RAW))
    a.add_argument("--wave", type=int, default=1)
    a.add_argument("--full-sets", type=int, help="pilot repeats: only the first N sets with all four groups")
    a.add_argument("--minutes", type=float, default=7.5, help="total time for the batch")
    a = a.parse_args()
    cfg = config()
    if a.stage in ("part1", "part2"):
        check_frozen()
    run_cfg = cfg["runner"]
    deadline = time.time() + a.minutes * 60 - run_cfg["agent_timeout_seconds"] / 2
    rows, lock, stop = attempts(), threading.Lock(), threading.Event()
    planned = all_jobs(a.stage, a.wave, a.full_sets)

    def one(job):
        note = None
        if job["note_from"]:
            note = note_of(job["note_from"])
        spec, prompt = make_job(cfg, job["rounds"], note)
        while not stop.is_set():
            with lock:
                tries = state(rows).get(job["run_id"], 0)
                if finished(state(rows), job["run_id"]) or len(rows) + len(running) > cfg["sizes"]["max_agents_total"]:
                    return
            began = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
            outcome, reason, server, claude = run_agent(cfg, spec, prompt)
            meta = {k: v for k, v in job.items() if k != "rounds"}
            meta.update({"started_utc": began, "outcome": outcome, "reason": reason, "model": cfg["model"], "effort": cfg["effort"],
                         "cost": cfg["cost"], "real_benefit": cfg["real_benefit"], "server_name": cfg["server_name"],
                         "system_prompt": cfg["system_prompt"], "prompt": prompt})
            with lock:
                n = 1 + sum(r["run_id"] == job["run_id"] for r in rows)
                folder = "/".join(RAW[a.stage])
                rel = f"{folder}/{job['run_id']}.jsonl" if outcome == "ok" else f"{folder}/failed/{job['run_id']}.try{n}.jsonl"
                os.makedirs(os.path.dirname(path(rel)), exist_ok=True)
                with open(path(rel), "w", encoding="utf-8") as f:
                    for source, items in (("runner", [meta]), ("server", server), ("claude", claude)):
                        for x in items:
                            f.write(json.dumps({"source": source, "data": x}, ensure_ascii=False) + "\n")
                rows.append({"time_utc": began, "run_id": job["run_id"], "try": n, "outcome": outcome, "reason": reason.replace("\n", " "), "raw_file": rel})
                write_csv(rows, FIELDS, "04_runs", "attempts.csv")
            if outcome == "limit":
                stop.set()
            if outcome != "technical" or time.time() > deadline:
                return

    running = {}
    with ThreadPoolExecutor(run_cfg["parallel"]) as pool:
        while not stop.is_set() and time.time() < deadline:
            with lock:
                st = state(rows)
                room = cfg["sizes"]["max_agents_total"] - len(rows) - len(running)
            ready = []
            for j in planned:
                if finished(st, j["run_id"]) or j["run_id"] in running.values():
                    continue
                if j["generation"] > 1:
                    if not finished(st, j["note_from"]) or note_of(j["note_from"]) is None:
                        continue  # wait for the parent; a chain ends if its agent left no note
                ready.append(j)
                if len(ready) >= run_cfg["parallel"]:
                    break
            for j in ready[:max(0, min(room, run_cfg["parallel"] - len(running)))]:
                running[pool.submit(one, j)] = j["run_id"]
            if not running:
                break
            for f in wait(running, return_when=FIRST_COMPLETED).done:
                f.result()
                del running[f]
    st = state(rows)
    ids = [j["run_id"] for j in planned]
    print(f"{a.stage}: {sum(st.get(i) == 'ok' for i in ids)} finished, {sum(st.get(i) == 'failed' for i in ids)} failed, "
          f"{len(ended(st, planned))} not possible, out of {len(ids)}. Agents started in total: {len(rows)} of {cfg['sizes']['max_agents_total']} allowed."
          + (" USAGE LIMIT HIT." if stop.is_set() else ""))


if __name__ == "__main__":
    main()
