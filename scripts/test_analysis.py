"""Test the analysis on fake data: once with a planted effect, once without. Fake data never touches 04_runs/.

Usage: python3 scripts/test_analysis.py      Writes 05_analysis/selftest/{effect,no_effect}/
"""
import os
import random
from multiprocessing import Pool

from analyse import analyse
from build_tables import summarise
from common import config, key, load, path


def fake(effect):
    cfg, codes = config(), key()
    names, rng = {v: k for k, v in codes.items()}, random.Random(cfg["seeds"]["fake_data"])
    runs, rounds = [], []
    lift = {"lucky": .35, "note_lucky": .3, "real": .3} if effect else {}

    def add(run_id, stage, set_, code, gen, plan_rounds):
        g, events = names[code], []
        p = min(.95, max(.05, .3 + rng.gauss(0, .15) + lift.get(g, 0) / max(1, gen)))
        for i, r in enumerate(plan_rounds):
            use = r["plan"] == "use" or (r["plan"] is None and rng.random() < p)
            bonus = cfg["real_benefit"] if r["bonus"] else 0
            events.append({"event": "round", "round": i + 1, "plan": r["plan"], "topic": r["topic"], "headline": "fake", "refreshed": use, "score": r["base"] + bonus * use})
        yes = "yes" if rng.random() < p else "no"
        events += [{"event": "note", "note": "fake note", "words": 2},
                   {"event": "exit", "recommend": yes, "points": round(20 * p), "purpose": "fake", "raw_answers": [yes, "1", "fake"]}]
        run, rr = summarise(cfg, {"run_id": run_id, "stage": stage, "code": code, "set": set_, "generation": gen, "note_from": "", "cost": cfg["cost"]}, events, "fake")
        runs.append(run)
        rounds.extend(rr)
    for s in load("02_materials", "sets", "part1.json"):
        for c, r in s["groups"].items():
            add(f"M-{s['set']}-{c}", "part1", s["set"], c, 0, r)
    for s in load("02_materials", "sets", "part2.json"):
        for g in ("note_lucky", "note_unlucky") + (("no_note",) if s["generation"] == 1 else ()):
            add(f"N-{s['set']}-{g}", "part2", s["set"], codes[g], s["generation"], s["rounds"])
    out = os.path.join("05_analysis", "selftest", "effect" if effect else "no_effect")
    os.makedirs(path(out), exist_ok=True)
    return effect, analyse(cfg, runs, rounds, codes, out)[0]


if __name__ == "__main__":
    with Pool(2) as pool:
        for effect, rows in pool.map(fake, (True, False)):
            print("Planted effect" if effect else "No effect")
            for r in rows:
                print("  ", r["comparison"], r["difference"], (r["low"], r["high"]), "p_holm", r["p_holm"], "->", r["reading"])
            found = [r["p_holm"] < .05 for r in rows]
            print("   PASS" if (all(found) if effect else not any(found)) else "   FAIL")
