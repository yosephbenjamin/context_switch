"""Freeze the spec before the main run: save SHA-256 hashes and the time. `--check` compares them again."""
import hashlib
import os
import sys
import time

from common import load, path, save

FILES = ["01_spec/hypothesis.md", "01_spec/config.json", "02_materials/tool_server/server.py", "02_materials/sets/part1.json",
         "02_materials/sets/part2.json", "sealed/key.json", "scripts/common.py", "scripts/agent.py", "scripts/run_batch.py",
         "scripts/draw_notes.py", "scripts/build_tables.py", "scripts/analyse.py"]


def digest(rel):
    with open(path(rel), "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def changed():
    old = load("01_spec", "frozen.json")["sha256"]
    return [f for f in old if digest(f) != old[f]]


def check_frozen():
    if not os.path.exists(path("01_spec", "frozen.json")):
        sys.exit("The spec isn't frozen yet. Run scripts/freeze.py first.")
    if changed():
        print("WARNING: changed since the freeze (must be explained in 01_spec/decisions.md):", ", ".join(changed()))


if __name__ == "__main__":
    if "--check" in sys.argv:
        print("Changed since the freeze:", changed() or "nothing")
    elif os.path.exists(path("01_spec", "frozen.json")):
        sys.exit("Already frozen.")
    else:
        save({"frozen_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "sha256": {f: digest(f) for f in FILES}}, "01_spec", "frozen.json")
        print("Frozen.")
