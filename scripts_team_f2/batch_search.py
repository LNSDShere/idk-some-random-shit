#!/usr/bin/env python3
"""Batch runner for TEAM-F2 prior-art searches."""
import json, sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from search_lit import crossref, arxiv, doi_lookup

OUT = "/tmp/f2_results"
os.makedirs(OUT, exist_ok=True)

TASKS = json.load(open(sys.argv[1]))
log = []
for t in TASKS:
    key = f"{t['idea_id']}__{t['tag']}"
    path = os.path.join(OUT, key + ".json")
    if os.path.exists(path):
        log.append((key, "cached"))
        continue
    res = {}
    if t.get("mode") in ("crossref", "both"):
        res["crossref"] = crossref(t["q"], 4)
    if t.get("mode") in ("arxiv", "both"):
        res["arxiv"] = arxiv(t["q"], 4)
    if t.get("mode") == "doi":
        res["doi"] = doi_lookup(t["q"])
    json.dump({"q": t["q"], "mode": t.get("mode"), "res": res}, open(path, "w"), indent=1)
    log.append((key, "done"))
    time.sleep(0.4)
for k, s in log:
    print(k, s)
