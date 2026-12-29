"""The four automatic pilot checks. Never compares Lucky with Unlucky.

Usage: python3 scripts/pilot_check.py [WAVE ...]   (default: all waves; waves are A, B, C)
"""
import sys

from common import config, key, read_csv


def mean(x):
    return sum(x) / len(x) if x else float("nan")


def main():
    waves = [w.upper() for w in sys.argv[1:]] or ["A", "B", "C"]
    runs, k = [r for r in read_csv("03_pilot", "runs.csv") if r["set"][0] in waves], key()
    done = [r for r in runs if r["complete"] == "1"]
    share = lambda g: [float(r["buy_share"]) for r in runs if r["code"] == k[g] and r["buy_share"]]
    even, real = share("even"), share("real")
    paired = {r["set"] for r in runs if r["code"] == k["real"]}
    even_paired = [float(r["buy_share"]) for r in runs if r["code"] == k["even"] and r["set"] in paired and r["buy_share"]]
    susp = mean([int(r["suspicious"]) for r in done])
    checks = [("1. finish properly, at least 90%", mean([int(r["complete"]) for r in runs]), lambda x: x >= .9, len(runs)),
              ("2. Even agents buy in 10 to 90% of free rounds", mean(even), lambda x: .1 <= x <= .9, len(even)),
              ("3. Real medicine buys minus Even buys, above 0", mean(real) - mean(even), lambda x: x > 0, len(real)),
              ("4. suspicious, at most 30%", susp, lambda x: x <= .3, len(done))]
    print("waves", ",".join(waves), "| cost", config()["cost"], "| benefit", config()["real_benefit"])
    for name, value, ok, n in checks:
        print(f"{name}: {100 * value:.1f}  n={n}  {'pass' if ok(value) else 'FAIL'}")
    print(f"   (Even in the same sets as Real medicine: {100 * mean(even_paired):.1f})")


if __name__ == "__main__":
    main()
