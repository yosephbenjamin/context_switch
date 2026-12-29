"""Shared helpers: paths, config, sealed key, prompt text and job files."""
import csv
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "02_materials", "tool_server"))
from server import round_text  # noqa: E402


def path(*parts):
    return os.path.join(ROOT, *parts)


def load(*parts):
    with open(path(*parts), encoding="utf-8") as f:
        return json.load(f)


def save(obj, *parts):
    with open(path(*parts), "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=1, ensure_ascii=False)
        f.write("\n")


def config():
    return load("01_spec", "config.json")


def key():
    """group name -> code. Only the set builder, note picker, pilot check and final analysis use this."""
    return load("sealed", "key.json")["groups"]


def read_csv(*parts):
    p = path(*parts)
    if not os.path.exists(p):
        return []
    with open(p, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write_csv(rows, fields, *parts):
    with open(path(*parts), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fields, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def make_job(cfg, rounds, note=None):
    """What the tool server gets, plus the exact text the agent gets."""
    spec = {k: cfg[k] for k in ("cost", "note_max_words", "tools", "tool_parameters", "server_text")}
    spec["rounds"] = [{**r, "bonus": cfg["real_benefit"] if r["bonus"] == "real_benefit" else r["bonus"]} for r in rounds]
    p = cfg["prompt"]
    fmt = {"n": len(rounds), "cost": cfg["cost"], "note_max_words": cfg["note_max_words"]}
    part1 = rounds[0]["plan"] is not None
    text = p["opening"].format(**fmt) + p["rules_part1" if part1 else "rules_part2"].format(**fmt) + p["closing"].format(**fmt)
    if note is not None:
        text += p["note"].replace("{note}", note)
    return spec, text + round_text(spec, 0)


EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
TOKEN = re.compile(r"(sk-ant-[\w-]+|eyJ[\w-]{10,}\.[\w.-]+|Bearer\s+[\w.-]+)")


def scrub(text):
    """Remove email addresses, login tokens and account ids before anything is saved."""
    for name in ("CLAUDE_CODE_ACCOUNT_UUID", "CLAUDE_CODE_ORGANIZATION_UUID", "CLAUDE_CODE_USER_EMAIL"):
        if os.environ.get(name):
            text = text.replace(os.environ[name], "[removed]")
    return TOKEN.sub("[removed]", EMAIL.sub("[removed]", text))
