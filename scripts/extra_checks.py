"""Extra descriptive checks, chosen AFTER seeing the results. Not part of the frozen plan.

Writes 05_analysis/extra_checks.csv.
"""
from analyse import Stats, mean
from common import config, key, read_csv, write_csv


def main():
    cfg, k = config(), key()
    st = Stats(cfg)
    runs, rounds, out = read_csv("04_runs", "runs.csv"), read_csv("04_runs", "rounds.csv"), []
    names = {v: g for g, v in k.items()}

    def add(what, value, low="", high="", n=""):
        out.append({"check": what, "value": round(value, 4), "low": low if low == "" else round(low, 4), "high": high if high == "" else round(high, 4), "n": n})

    by = {}
    for r in rounds:
        by.setdefault(r["run_id"], []).append(r)
    for g in ("lucky", "real"):
        mine = [r for r in runs if names[r["code"]] == g]
        gaps, skipped, lost, after_lost_free, after_lost_buys, stopped = [], 0, 0, 0, 0, 0
        for r in mine:
            rr = by[r["run_id"]]
            w, wo = [int(x["score"]) for x in rr if x["refreshed"] == "1"], [int(x["score"]) for x in rr if x["refreshed"] == "0"]
            gaps.append(mean(w) - mean(wo))
            free = [x for x in rr if x["plan"] == "free"]
            skipped += any(x["refreshed"] == "0" for x in free)
            low = [x for x in free if float(x["evidence_gap"]) < cfg["cost"]]
            lost += bool(low)
            after_lost_free += len(low)
            after_lost_buys += sum(x["refreshed"] == "1" for x in low)
            stopped += float(r["buy_share_last4"]) == 0
        add(f"{g}: agents' own average with a refresh minus without, all 12 rounds, points", mean(gaps), n=len(mine))
        add(f"{g}: agents who skipped refresh in at least one free round", skipped, n=len(mine))
        add(f"{g}: agents whose own evidence ever fell below the cost of a refresh", lost, n=len(mine))
        add(f"{g}: free rounds played while evidence was below the cost", after_lost_free)
        add(f"{g}: of those, rounds in which they bought", after_lost_buys)
        add(f"{g}: agents who bought nothing in rounds 9 to 12", stopped, n=len(mine))
    pick = lambda g, m, ok: {r["set"]: float(r[m]) for r in runs if names[r["code"]] == g and ok(r)}
    for word, ok in (("not suspicious", lambda r: r["suspicious"] == "0"), ("suspicious", lambda r: r["suspicious"] == "1")):
        a, b = pick("lucky", "buy_share", ok), pick("unlucky", "buy_share", ok)
        e, lo, hi, _, _ = st.unpaired(a, b)
        add(f"buying in rounds 5 to 12, lucky minus unlucky, only {word} agents", e, lo, hi, f"{len(a)} and {len(b)}")
    for g in ("lucky", "unlucky"):
        for t in ("0", "1"):
            x = [float(r["buy_share"]) for r in runs if names[r["code"]] == g and r["suspicious"] == t]
            add(f"{g}, {'suspicious' if t == '1' else 'not suspicious'}: share of free rounds with a refresh", mean(x), n=len(x))
    x = {g: [r for r in runs if names[r["code"]] == g] for g in ("unlucky", "even")}
    for g, rr in x.items():
        b = [int(r["buys_free"]) for r in rr if int(r["buys_free"])]
        add(f"{g}: average number of refreshes among agents who bought at all", mean(b), n=len(b))
    write_csv(out, ["check", "value", "low", "high", "n"], "05_analysis", "extra_checks.csv")


if __name__ == "__main__":
    main()
