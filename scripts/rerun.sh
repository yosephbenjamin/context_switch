#!/bin/bash
# Run the main experiment with the frozen spec. Finished runs are skipped, so for a fresh rerun
# work in a copy of the repo and first delete these there: the files in 04_runs/raw, 04_runs/attempts.csv and 02_materials/sets/note_draw.json.
# Needs Claude Code signed in. Repeat after a usage limit: it carries on where it stopped.
set -e
cd "$(dirname "$0")/.."
batch() { last=; while :; do out=$(python3 -B scripts/run_batch.py "$1"); echo "$out"
  [ "$out" = "$last" ] && { echo "No progress. Stopped."; exit 3; }; last=$out
  python3 -B -c "
import re,sys
s=sys.argv[1]; a,b,e,c=map(int,re.search(r'(\d+) finished, (\d+) failed, (\d+) not possible, out of (\d+)',s).groups())
sys.exit(0 if a+b+e>=c else 2 if 'LIMIT' in s else 1)" "$out" && return 0 || [ $? = 1 ] || exit 2; done; }
batch part1
[ -f 02_materials/sets/note_draw.json ] || python3 -B scripts/draw_notes.py
batch part2
scripts/rebuild.sh
