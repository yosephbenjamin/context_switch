#!/bin/bash
# Rebuild all tables and charts from the raw runs. Starts no agents.
set -e
cd "$(dirname "$0")/.."
python3 -B scripts/freeze.py --check
python3 -B scripts/build_tables.py main
python3 -B scripts/analyse.py
python3 -B scripts/report_tables.py
python3 -B scripts/extra_checks.py
