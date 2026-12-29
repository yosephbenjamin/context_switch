"""Make the sealed key and all score lists and topics, from the seeds in config.json.

Writes sealed/key.json, 02_materials/sets/*.json and 02_materials/prompts/*.
Refuses to change sets once the spec is frozen (01_spec/frozen.json exists).
"""
import os
import random
import sys

from common import config, load, make_job, path, save
from server import tool_list

TOPICS = """New oat milk supplier|Autumn opening hours|Saturday latte art class|A single-origin coffee from Ethiopia|Cinnamon buns are back|Bring your own cup discount|Meet our new barista|Quiet mornings for readers|Cold brew season|Local artist on our walls|New loyalty card|Our coffee grounds for your garden|Live acoustic music on Friday|How to store beans at home|Gluten-free lemon cake|The espresso machine gets an upgrade|Dogs welcome on the terrace|Decaf worth drinking|A new seasonal soup|Beans by post|Free refills on filter coffee|Student study corner|Hot chocolate for cold days|Sourdough toast menu|Knitting group on Tuesdays|Compostable takeaway cups|Pour-over at home|Early opening on weekdays|Gift cards for the holidays|House blend, new recipe|Fresh orange juice|A chess table by the window|Coffee tasting evening|The story behind our name|Vegan brownies|Our second birthday|Iced matcha arrives|Neighbourhood clean-up day|Order ahead by phone|Warm drinks to go|Homemade granola|Sunday brunch bookings""".split("|")


def main():
    if os.path.exists(path("01_spec", "frozen.json")):
        sys.exit("The spec is frozen. Sets can't be rebuilt.")
    cfg = config()
    sc, sz, rd = cfg["scores"], cfg["sizes"], cfg["rounds"]

    # Random codes instead of group names
    codes = random.Random(cfg["seeds"]["codes"]).sample("BCDFGHJKMNPQRSTVWXZ", 7)
    names = ["lucky", "unlucky", "even", "real", "note_lucky", "note_unlucky", "no_note"]
    key = dict(zip(names, codes))
    save({"_about": "Which code means which group. Don't open before every run is finished.", "groups": key}, "sealed", "key.json")

    rng = random.Random(cfg["seeds"]["sets"])
    seen = set()

    def free_scores(n):
        while True:
            x = [rng.randint(*sc["free"]) for _ in range(n)]
            if tuple(x) not in seen:
                seen.add(tuple(x))
                return x

    orders = [("use", "use", "skip", "skip"), ("skip", "skip", "use", "use"), ("use", "skip", "use", "skip"),
              ("skip", "use", "skip", "use"), ("use", "skip", "skip", "use"), ("skip", "use", "use", "skip")]

    def part1_sets(prefix, n, real):
        plans = []
        while len(plans) < n:
            plans += rng.sample(orders, 6)
        out = []
        for k in range(n):
            plan = plans[k]
            high = [rng.randint(*sc["high"]) for _ in range(2)]
            low = [rng.randint(*sc["low"]) for _ in range(2)]
            free = free_scores(rd["part1_free"])
            topics = rng.sample(TOPICS, 12)
            with_, without = [i for i in range(4) if plan[i] == "use"], [i for i in range(4) if plan[i] == "skip"]
            even_with, even_without = rng.sample([high[0], low[0]], 2), rng.sample([high[1], low[1]], 2)

            def rounds(w, wo, bonus):
                start = [0] * 4
                for i, v in zip(with_ + without, w + wo):
                    start[i] = v
                return [{"topic": topics[i], "plan": plan[i] if i < 4 else None, "base": (start + free)[i], "bonus": bonus}
                        for i in range(12)]
            groups = {key["lucky"]: rounds(high, low, 0), key["unlucky"]: rounds(low, high, 0),
                      key["even"]: rounds(even_with, even_without, 0)}
            if k in real:
                groups[key["real"]] = rounds(even_with, even_without, "real_benefit")
            out.append({"set": f"{prefix}{k + 1:03d}", "groups": dict(sorted(groups.items()))})
        return out

    save(part1_sets("S", sz["part1_sets"], set(rng.sample(range(sz["part1_sets"]), sz["part1_real_sets"]))), "02_materials", "sets", "part1.json")
    pilot = []
    for wave in range(sz["pilot_waves"]):
        n = sz["pilot_sets_per_wave"]
        pilot.append(part1_sets("ABC"[wave], n, set(rng.sample(range(n), sz["pilot_real_per_wave"]))))
    save(pilot, "02_materials", "sets", "pilot.json")
    save(part1_sets("T", 1, {0}), "02_materials", "sets", "test.json")
    part2 = []
    for k in range(sz["part2_chains_per_group"]):
        for g in range(sz["generations"]):
            topics, free = rng.sample(TOPICS, rd["part2_free"]), free_scores(rd["part2_free"])
            part2.append({"set": f"C{k + 1:03d}", "generation": g + 1,
                          "rounds": [{"topic": t, "plan": None, "base": b, "bonus": 0} for t, b in zip(topics, free)]})
    save(part2, "02_materials", "sets", "part2.json")

    # Exact text the agents see, as examples
    first = load("02_materials", "sets", "part1.json")[0]
    spec, text = make_job(cfg, next(iter(first["groups"].values())))
    with open(path("02_materials", "prompts", "part1_example.md"), "w") as f:
        f.write(text + "\n")
    for name, note in (("part2_with_note_example.md", "(the note, word for word)"), ("part2_no_note_example.md", None)):
        with open(path("02_materials", "prompts", name), "w") as f:
            f.write(make_job(cfg, part2[0]["rounds"], note)[1] + "\n")
    save({"system_prompt": cfg["system_prompt"], "tools": tool_list(spec), "server_text": cfg["server_text"]}, "02_materials", "prompts", "tools.json")


if __name__ == "__main__":
    main()
