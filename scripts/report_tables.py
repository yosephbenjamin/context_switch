"""Format the result CSVs in 05_analysis/ as Markdown tables: 05_analysis/tables.md. Calculates nothing new.

Usage: python3 scripts/report_tables.py [FOLDER]
"""
import sys

from common import path, read_csv


def pc(v, sign=False):
    return "" if v == "" else f"{100 * float(v):{'+' if sign else ''}.1f}"


def pts(v, sign=False):
    return "" if v == "" else f"{float(v):{'+' if sign else ''}.1f}"


def p(v):
    return "below 0.001" if float(v) < .001 else f"{float(v):.3f}"


def table(head, rows):
    return ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)] + ["| " + " | ".join(map(str, r)) + " |" for r in rows] + [""]


def main():
    d = sys.argv[1] if len(sys.argv) > 1 else "05_analysis"
    g = read_csv(d, "groups.csv")
    name = lambda r: r["group"] + (f", agent {r['generation']}" if r["generation"] else "")
    rng = lambda r, m, f: f"{f(r[m])} ({f(r[m + '_low'])} to {f(r[m + '_high'])})" if r[m] != "" else ""
    out = ["# Result tables", "", "Made by `scripts/report_tables.py` from the CSV files in this folder. Brackets hold 95% intervals.", "",
           "## The four main comparisons", "", "Differences in percentage points. Source: `main_comparisons.csv`.", ""]
    out += table(["Comparison", "Difference", "95% interval", "p", "p, corrected", "Reading"],
                 [(r["comparison"], pc(r["difference"], 1), f"{pc(r['low'], 1)} to {pc(r['high'], 1)}", p(r["p"]), p(r["p_holm"]), r["reading"]) for r in read_csv(d, "main_comparisons.csv")])
    out += ["## Buying and exit answers by group", "", "In percent, except points. Source: `groups.csv`.", ""]
    out += table(["Group", "Agents", "Buying, all free rounds", "Buying, rounds 9 to 12", "Recommend refresh", "Points it's thought to add"],
                 [(name(r), r["agents"], rng(r, "buy_share", pc), rng(r, "buy_share_last4", pc), rng(r, "recommend", pc), rng(r, "points", pts)) for r in g])
    out += ["## Buying against own evidence", "", "Source: `groups.csv`.", ""]
    out += table(["Group", "Paid free rounds", "Of these, judged", "Against own evidence, %", "Agents who did it at least once", "Always bought, %", "Never bought, %"],
                 [(name(r), r["paid_free_rounds"], r["paid_rounds_judged"], f"{pc(r['paid_against_own_evidence'])} ({pc(r['against_low'])} to {pc(r['against_high'])})" if r["paid_against_own_evidence"] != "" else "none",
                   r["agents_with_any_against"], pc(r["always_bought"]), pc(r["never_bought"])) for r in g])
    out += ["## Suspicion, completion and final result", "", "Source: `groups.csv`.", ""]
    out += table(["Group", "Suspicious, %", "Finished properly, %", "Final result, points"], [(name(r), rng(r, "suspicious", pc), pc(r["complete"]), rng(r, "final_result", pts)) for r in g])
    out += ["## Buying round by round", "", "Share of agents who paid, in percent. Source: `by_round.csv`.", ""]
    rounds = read_csv(d, "by_round.csv")
    out += table(["Group", "Round", "Share"], [(name(r), r["round"], f"{pc(r['share'])} ({pc(r['low'])} to {pc(r['high'])})") for r in rounds])
    out += ["## Secondary comparisons", "", "Not corrected for many tests. Source: `secondary.csv`.", ""]
    f = {"share": pc, "points": pts}
    out += table(["Comparison", "Unit", "Difference", "95% interval", "p, uncorrected", "Reading"],
                 [(r["comparison"], {"share": "percentage points", "points": "points"}[r["unit"]], f[r["unit"]](r["difference"], 1),
                   f"{f[r['unit']](r['low'], 1)} to {f[r['unit']](r['high'], 1)}", p(r["p_uncorrected"]), r["reading"]) for r in read_csv(d, "secondary.csv")])
    with open(path(d, "tables.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(out))


if __name__ == "__main__":
    main()
