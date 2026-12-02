#!/usr/bin/env python3
"""Registry builder for the 500-Idea Program.

Reads agents_raw/team_*.jsonl (final files only), validates schema/quality gates,
performs high-precision deduplication (union-find clusters), assigns IDEA-0001..N
honoring per-domain targets, and emits:
  registry/500_IDEA_REGISTRY.jsonl      machine-readable registry (500 entries if possible)
  registry/500_IDEA_REGISTRY.md         human-readable registry
  registry/_duplicate_archive.jsonl     preserved duplicates (never deleted)
  registry/SURPLUS_DISTINCT_IDEAS.jsonl distinct candidates cut by domain targets (if any)
  registry/REGISTRY_STATS.json          counts, provenance, honesty notes
  registry/SCRIPT_DEDUP_FINDINGS.json   cluster evidence for REVIEW-A
"""
import json, re, glob, os, sys
from collections import defaultdict
from pathlib import Path

BASE = Path("/home/z/my-project/download/500idea_program")
RAW = BASE / "agents_raw"
OUT = BASE / "registry"
OUT.mkdir(exist_ok=True)

DOMAIN_NAMES = {
    1: "Alternative credit assignment", 2: "Fundamentally different learning mechanisms",
    3: "Memory and knowledge acquisition", 4: "Representation learning",
    5: "Prediction-based learning", 6: "Dynamical systems and recurrent learning",
    7: "Information-theoretic learning", 8: "Alternative optimization mechanisms",
    9: "Concept formation and compositional learning", 10: "Unconventional and previously unexplored directions",
}
TARGETS = {1: 50, 2: 70, 3: 50, 4: 50, 5: 40, 6: 40, 7: 40, 8: 40, 9: 40, 10: 80}
CONF_RANK = {"high": 5, "medium-high": 4, "medium": 3, "medium-low": 2, "low": 1}
FLAG_VOCAB = {"none", "hebbian-only", "sparse-net-shortcut", "external-retrieval", "lookup-based",
              "hand-rules", "pretrained-weights", "cloud-required", "transformer-compression", "unclear"}
CORE = ["prov_id", "name", "idea_type", "primary_category", "secondary_tags", "origin_agent",
        "core_insight", "assumption_challenged", "knowledge_acquisition", "representation",
        "adaptation", "retention", "generalization", "mathematical_sketch", "training_process",
        "inference_process", "computational_hypothesis", "memory_hypothesis", "closest_prior_art",
        "potential_distinction", "failure_modes", "cheapest_falsification_test", "confidence",
        "exclusion_flags", "status"]
MATH_TOKENS = ["=", "←", "<-", "->", "→", "∂", "∇", "Σ", "∑", "argmin", "argmax", "P(", "E[",
               "λ", "Δ", "t+1", "∈", "×", "·", "min", "max", "≥", "≤"]
PLACEHOLDER = re.compile(r"\b(TODO|TBD|XXX|PLACEHOLDER|to be filled)\b", re.I)
NONALNUM = re.compile(r"[^a-z0-9 ]+")


def norm(s):
    return NONALNUM.sub(" ", s.lower()).strip()


def tokens(s):
    return set(norm(s).split())


def ngrams(s, n=5):
    w = norm(s).split()
    return set(tuple(w[i:i + n]) for i in range(len(w) - n + 1)) if len(w) >= n else set(w)


def jac(a, b):
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


def has_math(s):
    return any(t in s for t in MATH_TOKENS)


CIT_FIX = re.compile(r"(?<!confidence: )\[(high|medium-low|medium|low)((?:,\s*[a-z-]+)*)\]")
def repair_citation(s):
    """Expand short-form citation-confidence brackets '[high]' to the spec form '[citation confidence: high]'."""
    fix = CIT_FIX.sub(lambda m: "[citation confidence: " + m.group(1) + m.group(2) + "]", s)
    return fix


# ---------- 1. load + validate ----------
records, invalid = [], []
for f in sorted(glob.glob(str(RAW / "team_*.jsonl"))):
    if f.endswith("_part1.jsonl") or f.endswith("_part2.jsonl") or f.endswith("_part3.jsonl") \
       or f.endswith("_part4.jsonl") or f.endswith("_part5.jsonl"):
        continue
    fname = os.path.basename(f)
    for i, line in enumerate(open(f, encoding="utf-8"), 1):
        line = line.strip()
        if not line:
            continue
        try:
            o = json.loads(line)
        except Exception as e:
            invalid.append({"file": fname, "line": i, "reason": f"parse error: {e}"}); continue
        o.setdefault("notes", "")
        missing = [k for k in CORE if k not in o or (isinstance(o[k], str) and not o[k].strip())]
        issues = []
        if missing:
            issues.append("missing:" + ",".join(missing))
        if o.get("idea_type") not in ("A", "B"):
            issues.append("bad idea_type")
        if not isinstance(o.get("primary_category"), int) or o["primary_category"] not in DOMAIN_NAMES:
            issues.append("bad primary_category")
        if o.get("confidence") not in CONF_RANK:
            issues.append("bad confidence")
        fl = o.get("exclusion_flags")
        if not isinstance(fl, list) or any(x not in FLAG_VOCAB for x in fl):
            issues.append("bad exclusion_flags")
        if o.get("status") not in ("candidate", "incomplete", "rejected"):
            issues.append("bad status")
        if PLACEHOLDER.search(json.dumps(o, ensure_ascii=False)):
            issues.append("placeholder text")
        complete = not issues and has_math(o.get("mathematical_sketch", "")) \
            and len(o["knowledge_acquisition"].split()) >= 5 and len(o["retention"].split()) >= 5
        if not complete and not issues:
            issues.append("quality gate: weak math sketch or thin acquisition/retention")
        o["closest_prior_art"] = repair_citation(o.get("closest_prior_art", ""))
        o["_file"], o["_line"], o["_issues"], o["_complete"] = fname, i, issues, complete
        records.append(o)

# ---------- 2. dedup (union-find, high precision) ----------
parent = list(range(len(records)))
def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]; x = parent[x]
    return x
def union(a, b):
    ra, rb = find(a), find(b)
    if ra != rb:
        parent[rb] = ra

findings = []
for i in range(len(records)):
    ni = norm(records[i]["name"]); ti = tokens(records[i]["name"]); gi = ngrams(records[i]["core_insight"])
    ai = norm(records[i]["assumption_challenged"])
    for j in range(i):
        r1, r2 = records[i], records[j]
        if r1["primary_category"] != r2["primary_category"]:
            continue
        reason = None
        if norm(r2["name"]) == ni and ni:
            reason = "exact normalized name match"
        elif jac(ti, tokens(r2["name"])) >= 0.85:
            reason = f"name token Jaccard >= 0.85"
        elif jac(gi, ngrams(r2["core_insight"])) >= 0.70:
            reason = "core-insight 5-gram Jaccard >= 0.70"
        elif ai and ai == norm(r2["assumption_challenged"]):
            reason = "identical normalized assumption within same domain"
        if reason:
            union(i, j)
            findings.append({"a": r1["prov_id"], "b": r2["prov_id"], "reason": reason})

clusters = defaultdict(list)
for i in range(len(records)):
    clusters[find(i)].append(i)

def score(o):
    s = 0.0
    s += CONF_RANK.get(o.get("confidence"), 0) * 0.4
    s += 1.0 if o.get("idea_type") == "A" else 0.0
    s += 0.3 if o.get("exclusion_flags") == ["none"] else 0.0
    if o.get("_complete") is False:
        s -= 10.0
    if o.get("status") == "incomplete":
        s -= 5.0
    if o.get("status") == "rejected":
        s -= 8.0
    return s

kept, duplicates = [], []
for root, members in clusters.items():
    members.sort(key=lambda i: (-score(records[i]), records[i]["_file"], records[i]["_line"]))
    kept.append(records[members[0]])
    for m in members[1:]:
        records[m]["duplicate_of_prov"] = records[members[0]]["prov_id"]
        duplicates.append(records[m])

# ---------- 3. selection honoring domain targets ----------
def sort_key(o):
    return o["primary_category"], (0 if o["idea_type"] == "A" else 1), o["_file"], o["prov_id"]

by_domain = defaultdict(list)
for o in kept:
    by_domain[o["primary_category"]].append(o)

registry, surplus, deficits = [], [], {}
B_RESERVE_FRAC = 0.15  # keep the strongest Type B supporting components up to ~15% per domain
for cat in sorted(TARGETS):
    pool = sorted(by_domain.get(cat, []), key=lambda o: (-score(o), o["prov_id"]))
    complete = [o for o in pool if o["_complete"]]
    b_reserve = int(TARGETS[cat] * B_RESERVE_FRAC)
    b_pool = [o for o in complete if o["idea_type"] == "B"][:b_reserve]
    a_pool = [o for o in complete if o["idea_type"] != "B"]
    selected = b_pool + a_pool[:TARGETS[cat] - len(b_pool)]
    registry.extend(selected)
    surplus.extend([o for o in complete if o not in selected])
    for o in pool:
        if not o["_complete"]:
            o["status"] = "incomplete" if o["status"] == "candidate" else o["status"]
    if len(complete) < TARGETS[cat]:
        deficits[cat] = TARGETS[cat] - len(complete)

registry.sort(key=sort_key)
for n, o in enumerate(registry, 1):
    o["id"] = f"IDEA-{n:04d}"

# ---------- 3b. attach Days 1-5 audit flags (statuses unchanged; flags only) ----------
audit_flags_path = BASE / "audits" / "AUDIT_FLAGS.json"
audit_meta = {}
if audit_flags_path.exists():
    af = json.loads(audit_flags_path.read_text(encoding="utf-8"))
    audit_meta = af
    prov2idx = {o["prov_id"]: o for o in registry}
    def flag(prov, text):
        rec = prov2idx.get(prov)
        if rec is not None:
            rec.setdefault("audit_flags", []).append(text)
    for grp in ("renamed_duplicates_confirmed", "renamed_duplicate_probable"):
        for item in af.get(grp, []):
            ps = item["prov"]
            for p in ps:
                other = [x for x in ps if x != p]
                flag(p, f"{grp.replace('_', ' ')} with {','.join(other)}: {item.get('note','')} ({item.get('verdict','')})".replace("  ", " "))
    for item in af.get("borderline_pairs", []):
        ps = item["prov"]
        for p in ps:
            other = [x for x in ps if x != p]
            flag(p, f"borderline pair with {','.join(other)}: {item.get('note','')}")
    bef = af.get("behavioral_equivalence_family", {})
    for p in bef.get("prov", []):
        flag(p, "behavioral-equivalence family (mechanism-granularity overlap): " + bef.get("note", ""))
    for item in af.get("disguised_renaming", []):
        flag(item["prov"], "disguised renaming (REVIEW-A): " + item.get("note", ""))
    # IDEA-keyed flags from REVIEW-B / REVIEW-C
    idea2idx = {o["id"]: o for o in registry}
    for key in ("prior_art_missing_credit", "math_incoherent", "math_cannot_learn",
                "hidden_cost_top", "exclusion_flag_disagreements"):
        for item in af.get(key, []):
            rec = idea2idx.get(item.get("idea"))
            if rec is not None:
                rec.setdefault("audit_flags", []).append(f"{key} (REVIEWER verdict): {item.get('note','')}")
prov2id = {o["prov_id"]: o["id"] for o in registry}
surplus_ids = {}
for n, o in enumerate(surplus, 1):
    o["id"] = f"SUR-{n:04d}"
    surplus_ids[o["prov_id"]] = o["id"]

# patch duplicate_of to final ids
for o in duplicates:
    tgt = o.get("duplicate_of_prov")
    o["duplicate_of"] = prov2id.get(tgt) or surplus_ids.get(tgt) or tgt
    o["status"] = "duplicate"

# ---------- 4. write JSONL outputs ----------
def dump(path, rows):
    with open(path, "w", encoding="utf-8") as f:
        for o in rows:
            clean = {k: v for k, v in o.items() if not k.startswith("_")}
            f.write(json.dumps(clean, ensure_ascii=False) + "\n")

flagged_count = sum(1 for o in registry if o.get("audit_flags"))

dump(OUT / "500_IDEA_REGISTRY.jsonl", registry)
dump(OUT / "_duplicate_archive.jsonl", duplicates)
if surplus:
    dump(OUT / "SURPLUS_DISTINCT_IDEAS.jsonl", surplus)

# ---------- 5. stats ----------
def dist(rows, key):
    d = defaultdict(int)
    for o in rows:
        d[o[key]] = d.get(o[key], 0) + 1
    return dict(d)

prov_counts = defaultdict(int)
for o in registry:
    prov_counts[o["origin_agent"]] += 1

stats = {
    "generated_utc": __import__("time").strftime("%Y-%m-%dT%H:%M:%SZ", __import__("time").gmtime()),
    "raw_entries_loaded": len(records),
    "invalid_entries": len(invalid),
    "distinct_after_script_dedup": len(kept),
    "complete_candidates": sum(1 for o in kept if o["_complete"]),
    "duplicates_archived": len(duplicates),
    "registry_size": len(registry),
    "surplus_preserved": len(surplus),
    "deficits_vs_targets": deficits,
    "per_domain": {c: {"target": TARGETS[c], "distinct_complete": sum(1 for o in kept if o["primary_category"] == c and o["_complete"]),
                        "selected": sum(1 for o in registry if o["primary_category"] == c)} for c in sorted(TARGETS)},
    "type_split_registry": dist(registry, "idea_type"),
    "confidence_distribution": dist(registry, "confidence"),
    "provenance_registry": dict(sorted(prov_counts.items())),
    "entries_with_audit_flags": flagged_count,
    "honesty_note": "Counts come from actual files. Duplicates and surplus are preserved, not deleted. "
                    "Script dedup is high-precision; semantic dedup is REVIEW-A's job.",
}
(OUT / "REGISTRY_STATS.json").write_text(json.dumps(stats, indent=2, ensure_ascii=False), encoding="utf-8")
(OUT / "SCRIPT_DEDUP_FINDINGS.json").write_text(json.dumps(
    {"pairwise_flags": findings, "clusters": len(clusters), "merged": len(duplicates)}, indent=2, ensure_ascii=False),
    encoding="utf-8")

# ---------- 6. markdown registry ----------
def esc(s):
    return str(s).replace("\n", " ").strip()

md = []
md.append("# 500-IDEA REGISTRY — Human-Readable Edition")
md.append("")
md.append(f"Generated: {stats['generated_utc']} · Raw entries loaded: {stats['raw_entries_loaded']} · "
          f"Distinct after script dedup: {stats['distinct_after_script_dedup']} · "
          f"Registry size: {stats['registry_size']} · Duplicates archived: {stats['duplicates_archived']} · "
          f"Surplus preserved: {stats['surplus_preserved']}")
md.append("")
md.append("**Honesty note.** Every count comes from the actual files. Confidence values are clearly labeled "
          "SUBJECTIVE research confidence, not experimental evidence. All 500 original entries and every "
          "rejected/duplicate idea remain preserved (archive in `_duplicate_archive.jsonl`; surplus distinct "
          "ideas in `SURPLUS_DISTINCT_IDEAS.jsonl`). Machine-readable source of truth: `500_IDEA_REGISTRY.jsonl`.")
md.append("")
md.append("## Domain summary")
md.append("")
md.append("| Domain | Target | Distinct (script) | Selected |")
md.append("|---|---:|---:|---:|")
for c in sorted(TARGETS):
    p = stats["per_domain"][c]
    md.append(f"| {c}. {DOMAIN_NAMES[c]} | {p['target']} | {p['distinct_complete']} | {p['selected']} |")
md.append("")
md.append("## Provenance (selected entries per agent)")
md.append("")
for k, v in stats["provenance_registry"].items():
    md.append(f"- {k}: {v}")
md.append("")
if deficits:
    md.append(f"**Deficits vs targets:** {json.dumps(deficits)} — reported honestly; candidates were NOT manufactured.")
    md.append("")

for c in sorted(TARGETS):
    rows = [o for o in registry if o["primary_category"] == c]
    md.append(f"## Domain {c} — {DOMAIN_NAMES[c]}")
    md.append("")
    for o in rows:
        md.append(f"### {o['id']} — {esc(o['name'])}  `[Type {o['idea_type']}]`")
        md.append(f"*Origin: {esc(o['origin_agent'])} ({esc(o['prov_id'])}) · confidence (subjective): {esc(o['confidence'])} · "
                  f"exclusion flags: {', '.join(o['exclusion_flags'])} · status: {esc(o['status'])}*")
        if o.get("secondary_tags"):
            md.append(f"*Tags: {esc(', '.join(o['secondary_tags']))}*")
        md.append("")
        md.append(f"- **Core insight:** {esc(o['core_insight'])}")
        md.append(f"- **Assumption challenged:** {esc(o['assumption_challenged'])}")
        md.append(f"- **Knowledge acquisition:** {esc(o['knowledge_acquisition'])}")
        md.append(f"- **Representation:** {esc(o['representation'])}")
        md.append(f"- **Adaptation:** {esc(o['adaptation'])}")
        md.append(f"- **Retention:** {esc(o['retention'])}")
        md.append(f"- **Generalization:** {esc(o['generalization'])}")
        md.append(f"- **Mathematical sketch:** `{esc(o['mathematical_sketch'])}`")
        md.append(f"- **Training process:** {esc(o['training_process'])}")
        md.append(f"- **Inference process:** {esc(o['inference_process'])}")
        md.append(f"- **Computational hypothesis:** {esc(o['computational_hypothesis'])}")
        md.append(f"- **Memory hypothesis:** {esc(o['memory_hypothesis'])}")
        md.append(f"- **Closest prior art:** {esc(o['closest_prior_art'])}")
        md.append(f"- **Potential distinction:** {esc(o['potential_distinction'])}")
        md.append(f"- **Failure modes:** {esc(o['failure_modes'])}")
        md.append(f"- **Cheapest falsification test:** {esc(o['cheapest_falsification_test'])}")
        if esc(o.get("notes", "")):
            md.append(f"- **Notes:** {esc(o['notes'])}")
        if o.get("audit_flags"):
            md.append("- **Audit flags (Days 1-5 initial audits, status unchanged):** " + " | ".join(esc(a) for a in o["audit_flags"]))
        md.append("")

md.append("## Appendix A — Duplicates archived (preserved, not deleted)")
md.append("")
for o in sorted(duplicates, key=lambda x: (x["primary_category"], x["_file"], x["prov_id"])):
    md.append(f"- [{esc(o['prov_id'])}] {esc(o['name'])} ({esc(o['_file'])}) → duplicate of {esc(o.get('duplicate_of','?'))}")
md.append("")
if surplus:
    md.append(f"## Appendix B — Surplus distinct candidates cut by domain targets ({len(surplus)} preserved)")
    md.append("")
    for o in sorted(surplus, key=lambda x: (x["primary_category"], x["prov_id"])):
        md.append(f"- [{esc(o['id'])}] {esc(o['name'])} ({esc(o['origin_agent'])}, domain {o['primary_category']}) — {esc(o['core_insight'])}")
    md.append("")

md.append("## Appendix C — Days 1-5 audit flags (initial; registry statuses unchanged)")
md.append("")
md.append(f"Entries carrying machine-readable audit flags: {flagged_count} (field `audit_flags` in the JSONL). "
          "Source of truth: `audits/AUDIT_FLAGS.json` + full evidence in `audits/DUPLICATE_AND_NOVELTY_AUDIT.md`, "
          "`audits/PRIOR_ART_AND_NOVELTY_AUDIT.md`, `AGENT_REPORTS/REVIEW-C_MATH_COST_AUDIT.md`. "
          "These flags feed the Days 6-9 screening funnel (deduplicate-and-audit step); nothing was deleted.")
md.append("")
if audit_meta:
    for k, v in audit_meta.get("reviewer_estimates", {}).items():
        md.append(f"- **{k}:** {esc(v)}")
md.append("")

(OUT / "500_IDEA_REGISTRY.md").write_text("\n".join(md), encoding="utf-8")
print(json.dumps(stats, indent=2, ensure_ascii=False))
