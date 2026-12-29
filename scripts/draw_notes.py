"""After Part 1: draw the notes that start the Part 2 chains, at random, and save them word for word."""
import os
import random
import sys

from common import config, key, path, save
from run_batch import all_jobs, attempts, finished, note_of, state


def main():
    if os.path.exists(path("02_materials", "sets", "note_draw.json")):
        sys.exit("The notes are already drawn.")
    status, jobs = state(attempts()), all_jobs("part1")
    if not all(finished(status, j["run_id"]) for j in jobs):
        sys.exit("Part 1 isn't finished.")
    cfg, k = config(), key()
    rng, chains = random.Random(cfg["seeds"]["note_draw"]), []
    for source, code in ((k["lucky"], k["note_lucky"]), (k["unlucky"], k["note_unlucky"])):
        pool = sorted(j["run_id"] for j in jobs if j["code"] == source and note_of(j["run_id"]) is not None)
        for i, run in enumerate(rng.sample(pool, cfg["sizes"]["part2_chains_per_group"])):
            chains.append({"chain": f"C{i + 1:03d}", "code": code, "source_run": run, "note": note_of(run)})
    save({"no_note_code": k["no_note"], "chains": sorted(chains, key=lambda c: (c["chain"], c["code"]))}, "02_materials", "sets", "note_draw.json")
    print("Drew", len(chains), "notes.")


if __name__ == "__main__":
    main()
