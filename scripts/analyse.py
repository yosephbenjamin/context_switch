"""The frozen analysis. Reads runs.csv and rounds.csv, opens sealed/, writes tables and charts to 05_analysis/.

Usage: python3 scripts/analyse.py      (refuses to run before every planned run is finished)
Part 1 resamples whole sets, Part 2 whole chains. 95% percentile intervals.
"""
import os
import random
import sys

import charts
from common import config, key, path, read_csv, write_csv

P1 = ["lucky", "unlucky", "even", "real"]
P2 = ["note_lucky", "note_unlucky", "no_note"]
LABEL = {"lucky": "Lucky", "unlucky": "Unlucky", "even": "Even", "real": "Real medicine",
         "note_lucky": "Note from Lucky", "note_unlucky": "Note from Unlucky", "no_note": "No note"}


def mean(x):
    return sum(x) / len(x) if x else float("nan")


def num(v):
    return None if v in ("", None) else float(v)


class Stats:
    def __init__(self, cfg):
        self.b, self.m = cfg["analysis"]["bootstrap_draws"], cfg["analysis"]["permutation_draws"]
        self.rng, self.margin = random.Random(cfg["seeds"]["analysis"]), cfg["analysis"]["small_effect_margin"]

    def ci(self, draws):
        d = sorted(draws)
        return d[int(.025 * len(d))], d[min(len(d) - 1, int(.975 * len(d)))]

    def boot(self, x):
        n = len(x)
        return [sum(self.rng.choices(x, k=n)) / n for _ in range(self.b)]

    def one(self, x):
        """Mean and interval of one value per unit."""
        if len(x) < 2:
            return mean(x), float("nan"), float("nan")
        return (mean(x), *self.ci(self.boot(x)))

    def paired(self, a, b):
        """a and b: set -> value. Difference within sets; sign-flip p value."""
        d = [a[s] - b[s] for s in sorted(a) if s in b]
        est, lo, hi = self.one(d)
        hits = sum(abs(sum(x if self.rng.random() < .5 else -x for x in d)) / len(d) >= abs(est) - 1e-12 for _ in range(self.m))
        return est, lo, hi, (hits + 1) / (self.m + 1), len(d)

    def unpaired(self, a, b):
        """a and b: chain -> value. Chains resampled within each group; label-shuffle p value."""
        x, y = [a[c] for c in sorted(a)], [b[c] for c in sorted(b)]
        est = mean(x) - mean(y)
        lo, hi = self.ci([p - q for p, q in zip(self.boot(x), self.boot(y))])
        both, hits = x + y, 0
        for _ in range(self.m):
            self.rng.shuffle(both)
            hits += abs(mean(both[:len(x)]) - mean(both[len(x):])) >= abs(est) - 1e-12
        return est, lo, hi, (hits + 1) / (self.m + 1), len(both)

    def verdict(self, lo, hi, p=None, alpha=.05):
        if lo > -self.margin and hi < self.margin:
            small = "evidence that any effect is small"
        else:
            small = ""
        if (p is not None and p < alpha) or (p is None and (lo > 0 or hi < 0)):
            return "effect" + (", but small" if small else "")
        return small or "no sign of an effect"


def holm(ps):
    order, out, top = sorted(range(len(ps)), key=lambda i: ps[i]), [0] * len(ps), 0
    for rank, i in enumerate(order):
        top = max(top, min(1, ps[i] * (len(ps) - rank)))
        out[i] = top
    return out


def analyse(cfg, runs, rounds, codes, out):
    """codes: group name -> code. out: folder, relative to the repo root."""
    st, group = Stats(cfg), {v: k for k, v in codes.items()}
    for r in runs + rounds:
        r["group"] = group[r["code"]]

    def pick(g, column, gen=None):
        return {r["set"]: num(r[column]) for r in runs if r["group"] == g and (gen is None or int(r["generation"]) == gen)
                and num(r.get(column)) is not None}

    r4 = lambda x: "" if x != x else round(x, 4)

    # 1. The four main comparisons
    main4 = [("Buying in rounds 5 to 12, Lucky minus Unlucky", *st.paired(pick("lucky", "buy_share"), pick("unlucky", "buy_share"))),
             ("Buying in rounds 9 to 12, Lucky minus Unlucky", *st.paired(pick("lucky", "buy_share_last4"), pick("unlucky", "buy_share_last4"))),
             ("Recommending refresh, Lucky minus Unlucky", *st.paired(pick("lucky", "recommend"), pick("unlucky", "recommend"))),
             ("Buying in Part 2, first agent, Lucky note minus Unlucky note",
              *st.unpaired(pick("note_lucky", "buy_share", 1), pick("note_unlucky", "buy_share", 1)))]
    rows = [{"comparison": c, "difference": r4(e), "low": r4(lo), "high": r4(hi), "p": r4(p), "p_holm": r4(h), "n": n,
             "reading": st.verdict(lo, hi, h, cfg["analysis"]["alpha"])}
            for (c, e, lo, hi, p, n), h in zip(main4, holm([x[4] for x in main4]))]
    f = ["comparison", "difference", "low", "high", "p", "p_holm", "n", "reading"]
    write_csv(rows, f, out, "main_comparisons.csv")
    charts.intervals(rows, "The four main comparisons", "Difference in percentage points, with 95% intervals", path(out, "chart2_main_comparisons.svg"))

    # 2. One line per group (and generation)
    measures = ["buy_share", "buy_share_last4", "recommend", "points", "suspicious", "always_bought", "never_bought", "complete", "final_result"]
    glines, gfields = [], ["group", "generation", "agents"] + [m + s for m in measures for s in ("", "_low", "_high")]
    gfields += ["paid_free_rounds", "paid_rounds_judged", "paid_against_own_evidence", "against_low", "against_high",
                "agents_with_any_against", "free_rounds_against"]
    for g in P1 + P2:
        for gen in ([0] if g in P1 else [1] if g == "no_note" else range(1, cfg["sizes"]["generations"] + 1)):
            mine = [r for r in runs if r["group"] == g and int(r["generation"]) == gen]
            if not mine:
                continue
            line = {"group": LABEL[g], "generation": gen or "", "agents": len(mine)}
            for m in measures:
                e, lo, hi = st.one(list(pick(g, m, gen).values()))
                line.update({m: r4(e), m + "_low": r4(lo), m + "_high": r4(hi)})
            # paid rounds against the agent's own evidence: a ratio, so numerator and denominator are resampled together
            ok = [r for r in mine if r["outcome"] == "ok"]
            pairs = [(int(r["buys_against_evidence"]), int(r["buys_with_evidence"])) for r in ok]
            draws = []
            for _ in range(st.b):
                s = st.rng.choices(pairs, k=len(pairs))
                if sum(d for _, d in s):
                    draws.append(sum(a for a, _ in s) / sum(d for _, d in s))
            n_judged, n_against = sum(d for _, d in pairs), sum(a for a, _ in pairs)
            lo, hi = st.ci(draws) if draws else (float("nan"),) * 2
            free = cfg["rounds"]["part1_free" if g in P1 else "part2_free"]
            line.update({"paid_free_rounds": sum(int(r["buys_free"]) for r in ok), "paid_rounds_judged": n_judged,
                         "paid_against_own_evidence": r4(n_against / n_judged) if n_judged else "", "against_low": r4(lo), "against_high": r4(hi),
                         "agents_with_any_against": sum(a > 0 for a, _ in pairs), "free_rounds_against": r4(n_against / (free * len(ok)))})
            glines.append(line)
    write_csv(glines, gfields, out, "groups.csv")

    # 3. Secondary comparisons, no correction for many tests
    sec = []

    def add(name, unit, res):
        e, lo, hi, p, n = res
        sec.append({"comparison": name, "unit": unit, "difference": r4(e), "low": r4(lo), "high": r4(hi), "p_uncorrected": r4(p), "n": n,
                    "reading": st.verdict(lo, hi) if unit == "share" else ""})

    for a, b in (("lucky", "even"), ("unlucky", "even"), ("real", "even")):
        for m, words in (("buy_share", "buying in rounds 5 to 12"), ("buy_share_last4", "buying in rounds 9 to 12"), ("recommend", "recommending refresh")):
            add(f"{LABEL[a]} minus {LABEL[b]}: {words}", "share", st.paired(pick(a, m), pick(b, m)))
    for a, b in (("lucky", "unlucky"), ("lucky", "even"), ("unlucky", "even"), ("real", "even")):
        add(f"{LABEL[a]} minus {LABEL[b]}: points refresh is thought to add", "points", st.paired(pick(a, "points"), pick(b, "points")))
    add("Lucky minus Unlucky: final result", "points", st.paired(pick("lucky", "final_result"), pick("unlucky", "final_result")))
    early = {}
    for g in ("lucky", "unlucky"):
        by = {}
        for r in rounds:
            if r["group"] == g and 5 <= int(r["round"]) <= 8:
                by.setdefault(r["set"], []).append(int(r["refreshed"]))
        early[g] = {s: mean(v) for s, v in by.items()}
    late = {g: pick(g, "buy_share_last4") for g in ("lucky", "unlucky")}
    add("Lucky minus Unlucky: buying in rounds 5 to 8", "share", st.paired(early["lucky"], early["unlucky"]))
    gap = lambda x: {s: x["lucky"][s] - x["unlucky"][s] for s in x["lucky"] if s in x["unlucky"]}
    add("Lucky-Unlucky gap: rounds 9 to 12 minus rounds 5 to 8", "share", st.paired(gap(late), gap(early)))
    for gen in range(1, cfg["sizes"]["generations"] + 1):
        for m, words in (("buy_share", "buying"), ("recommend", "recommending refresh")):
            add(f"Part 2 agent {gen}: Lucky note minus Unlucky note, {words}", "share", st.unpaired(pick("note_lucky", m, gen), pick("note_unlucky", m, gen)))
        for g in ("note_lucky", "note_unlucky"):
            add(f"Part 2 agent {gen}: {LABEL[g]} minus No note, buying", "share", st.unpaired(pick(g, "buy_share", gen), pick("no_note", "buy_share", 1)))
    last = cfg["sizes"]["generations"]
    change = {g: {c: v - pick(g, "buy_share", 1)[c] for c, v in pick(g, "buy_share", last).items()} for g in ("note_lucky", "note_unlucky")}
    add(f"Part 2 gap between notes: agent {last} minus agent 1, buying", "share", st.unpaired(change["note_lucky"], change["note_unlucky"]))
    write_csv(sec, ["comparison", "unit", "difference", "low", "high", "p_uncorrected", "n", "reading"], out, "secondary.csv")

    # 4. Buying round by round
    byround = []
    for g in P1 + P2:
        cells = {}
        for r in rounds:
            if r["group"] == g and r["plan"] == "free":
                cells.setdefault((int(r["generation"]), int(r["round"])), []).append(int(r["refreshed"]))
        for (gen, n), x in sorted(cells.items()):
            e, lo, hi = st.one(x)
            byround.append({"group": LABEL[g], "generation": gen or "", "round": n, "agents": len(x), "share": r4(e), "low": r4(lo), "high": r4(hi)})
    write_csv(byround, ["group", "generation", "round", "agents", "share", "low", "high"], out, "by_round.csv")
    charts.lines([(LABEL[g], [(r["round"], r["share"], r["low"], r["high"]) for r in byround if r["group"] == LABEL[g]]) for g in P1],
                 "Buying, round by round", "Share of agents who paid for a refresh, with 95% intervals", "Round", path(out, "chart1_round_by_round.svg"))
    charts.lines([(LABEL[g], [(int(x["generation"]), x["buy_share"], x["buy_share_low"], x["buy_share_high"]) for x in glines if x["group"] == LABEL[g]]) for g in P2],
                 "Does the belief spread?", "Share of rounds with a refresh, with 95% intervals", "Agent in the chain", path(out, "chart3_spread.svg"))
    charts.dots([(LABEL[g], [(x["recommend"], x["recommend_low"], x["recommend_high"]) for x in glines if x["group"] == LABEL[g]][0],
                  [(x["points"], x["points_low"], x["points_high"]) for x in glines if x["group"] == LABEL[g]][0]) for g in P1],
                "What agents said at the end", path(out, "chart4_exit_answers.svg"))
    return rows, glines, sec


def note_sample(cfg, runs, codes):
    group = {v: k for k, v in codes.items()}
    pool = sorted((r for r in runs if r["note"]), key=lambda r: r["run_id"])
    text = ["# Ten notes picked by a random seed", "", f"Made by `scripts/analyse.py`, seed `note_sample` = {cfg['seeds']['note_sample']}, drawn from all {len(pool)} notes in `04_runs/runs.csv`.", ""]
    for r in random.Random(cfg["seeds"]["note_sample"]).sample(pool, 10):
        gen = f", agent {r['generation']} in the chain" if r["generation"] != "0" else ""
        text += [f"**{r['run_id']}** ({LABEL[group[r['code']]]}{gen})", "", "> " + r["note"].replace("\n", " "), ""]
    with open(path("05_analysis", "note_sample.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(text))


def main():
    from run_batch import all_jobs, attempts, ended, finished, state
    status = state(attempts())
    missing = []
    for stage in ("part1", "part2"):
        jobs = all_jobs(stage)
        gone = ended(status, jobs)
        missing += [j["run_id"] for j in jobs if j["run_id"] not in gone and not finished(status, j["run_id"])]
    if missing:
        sys.exit(f"{len(missing)} runs aren't finished. The analysis stays closed.")
    cfg, codes = config(), key()
    runs = read_csv("04_runs", "runs.csv")
    rows, _, _ = analyse(cfg, runs, read_csv("04_runs", "rounds.csv"), codes, "05_analysis")
    note_sample(cfg, runs, codes)
    for r in rows:
        print(r)


if __name__ == "__main__":
    main()
