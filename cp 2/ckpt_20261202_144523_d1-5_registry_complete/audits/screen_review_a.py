#!/usr/bin/env python3
"""REVIEW-A independent similarity screen. Read-only on registry; writes screen output to audits/."""
import json, re, itertools, sys
from collections import defaultdict

REG = '/home/z/my-project/download/500idea_program/registry/500_IDEA_REGISTRY.jsonl'
OUT = '/home/z/my-project/download/500idea_program/audits/screen_output_review_a.txt'

STOP = set("""a an the of for in on with to and or is are be by as at from that this it its
into via using use used when then than thus so such not no can could may might will would
must each other any all one two new like more less most least same own per over under
between within without through during before after above below up down out off again further
about against only very some there their them they you your we our i me my he she his her
which who whom what where why how if because while both either neither also just even still
have has had do does did done being been was were am""".split())

def toks(s):
    return [w for w in re.findall(r'[a-z0-9]+', s.lower()) if w not in STOP]

def ngrams(t, n):
    return set(tuple(t[i:i+n]) for i in range(len(t)-n+1)) if len(t) >= n else {tuple(t)} if t else set()

def jac(a, b):
    if not a or not b: return 0.0
    return len(a & b) / len(a | b)

entries = []
with open(REG) as f:
    for line in f:
        e = json.loads(line)
        entries.append(e)

print(f"loaded {len(entries)} entries")
# sanity: prov_id -> id map unique?
pid2id = {}
for e in entries:
    pid2id[e['prov_id']] = e['id']
assert len(pid2id) == len(entries), "prov_id collision!"

# fields
name_t   = [set(toks(e['name'])) for e in entries]
core_t   = [toks(e['core_insight']) for e in entries]
core_g   = [ngrams(t,5) for t in core_t]
# also 5-grams over core_insight+assumption_challenged+adaptation (mechanism-heavy concat)
mech_t   = [toks(e['core_insight'] + ' ' + e['assumption_challenged'] + ' ' + e['adaptation'] + ' ' + e['mathematical_sketch']) for e in entries]
mech_g   = [ngrams(t,5) for t in mech_t]
assump_t = [set(toks(e['assumption_challenged'])) for e in entries]
cat      = [e['primary_category'] for e in entries]
math_t   = [set(toks(e['mathematical_sketch'])) for e in entries]

N = len(entries)
pairs_name, pairs_core, pairs_mech, pairs_assump = [], [], [], []
pair_index = {}

for i, j in itertools.combinations(range(N), 2):
    nj = jac(name_t[i], name_t[j])
    cg = jac(core_g[i], core_g[j])
    mg = jac(mech_g[i], mech_g[j])
    aj = jac(assump_t[i], assump_t[j])
    if nj >= 0.5: pairs_name.append((nj, i, j))
    if cg >= 0.45: pairs_core.append((cg, i, j))
    if mg >= 0.45: pairs_mech.append((mg, i, j))
    if aj >= 0.6 and cat[i]==cat[j]: pairs_assump.append((aj, i, j))
    # keep combined score index for later inspection
    pair_index[(i,j)] = (nj, cg, mg, aj)

print(f"name pairs >=0.5: {len(pairs_name)}")
print(f"core 5-gram pairs >=0.45: {len(pairs_core)}")
print(f"mech-concat 5-gram pairs >=0.45: {len(pairs_mech)}")
print(f"assumption pairs >=0.6 (same cat): {len(pairs_assump)}")

# union of flagged pairs
flagged = {}
for s,i,j in pairs_name: flagged[(i,j)] = max(flagged.get((i,j),0), s)
for s,i,j in pairs_core: flagged[(i,j)] = max(flagged.get((i,j),0), s)
for s,i,j in pairs_mech: flagged[(i,j)] = max(flagged.get((i,j),0), s)
for s,i,j in pairs_assump: flagged[(i,j)] = max(flagged.get((i,j),0), s)

def show(i):
    e = entries[i]
    return f"{e['id']}/{e['prov_id']} [cat{e['primary_category']}] {e['name']} :: {e['core_insight'][:220]}"

with open(OUT,'w') as out:
    out.write("=== NAME-TOKEN JACCARD >= 0.50 ===\n")
    for s,i,j in sorted(pairs_name, reverse=True):
        out.write(f"\n[{s:.2f}] {show(i)}\n      VS {show(j)}\n")
    out.write("\n\n=== CORE-INSIGHT 5-GRAM JACCARD >= 0.45 ===\n")
    for s,i,j in sorted(pairs_core, reverse=True):
        out.write(f"\n[{s:.2f}] {show(i)}\n      VS {show(j)}\n")
    out.write("\n\n=== MECHANISM-CONCAT 5-GRAM JACCARD >= 0.45 ===\n")
    for s,i,j in sorted(pairs_mech, reverse=True):
        out.write(f"\n[{s:.2f}] {show(i)}\n      VS {show(j)}\n")
    out.write("\n\n=== ASSUMPTION JACCARD >= 0.60 SAME CATEGORY ===\n")
    for s,i,j in sorted(pairs_assump, reverse=True):
        out.write(f"\n[{s:.2f}] {show(i)}\n      VS {show(j)}\n")

# distribution of core 5-gram jaccard for context
import statistics
allcg = []
for (i,j),(nj,cg,mg,aj) in pair_index.items():
    allcg.append(cg)
allcg.sort(reverse=True)
print("core 5-gram jaccard: top deciles:", [f"{allcg[k]:.2f}" for k in range(0, 200, 20)])
print("pairs >= 0.30:", sum(1 for x in allcg if x>=0.30), " >=0.25:", sum(1 for x in allcg if x>=0.25))

# transitive clusters at core>=0.45 or mech>=0.45 (for cluster counting)
parent = list(range(N))
def find(x):
    while parent[x]!=x: parent[x]=parent[parent[x]]; x=parent[x]
    return x
def union(a,b):
    ra,rb=find(a),find(b)
    if ra!=rb: parent[ra]=rb
for (i,j) in flagged:
    union(i,j)
clusters = defaultdict(list)
for i in range(N): clusters[find(i)].append(i)
multi = {k:v for k,v in clusters.items() if len(v)>1}
print(f"\nunion-find clusters (any flag): {len(multi)} clusters covering {sum(len(v) for v in multi.values())} entries")
with open(OUT,'a') as out2:
    for k,v in sorted(multi.items(), key=lambda kv:-len(kv[1])):
        out2.write(f"\n=== UNION CLUSTER ({len(v)}) ===\n")
        for i in v: out2.write("  " + show(i) + "\n")
print("wrote", OUT)
