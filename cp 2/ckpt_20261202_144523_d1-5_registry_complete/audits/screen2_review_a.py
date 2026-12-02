#!/usr/bin/env python3
"""REVIEW-A screen round 2: TF-IDF cosine + rare-token co-occurrence + math-sketch similarity."""
import json, re, math, itertools
from collections import Counter, defaultdict

REG = '/home/z/my-project/download/500idea_program/registry/500_IDEA_REGISTRY.jsonl'
OUT = '/home/z/my-project/download/500idea_program/audits/screen2_output_review_a.txt'

STOP = set("""a an the of for in on with to and or is are be by as at from that this it its
into via using use used when then than thus so such not no can could may might will would
must each other any all one two new like more less most least same own per over under
between within without through during before after above below up down out off again further
about against only very some there their them they you your we our i me my he she his her
which who whom what where why how if because while both either neither also just even still
have has had do does did done being been was were am what's its' across instead rather gets
given give based case e g""".split())

def toks(s):
    return [w for w in re.findall(r'[a-z0-9]+', s.lower()) if w not in STOP]

entries = [json.loads(l) for l in open(REG)]
N = len(entries)

mech = [toks(e['core_insight'] + ' ' + e['assumption_challenged'] + ' ' + e['adaptation']) for e in entries]
mset = [set(t) for t in mech]
sketch = [set(toks(e['mathematical_sketch'])) for e in entries]
name  = [set(toks(e['name'])) for e in entries]
cat   = [e['primary_category'] for e in entries]

# document frequencies
df = Counter()
for t in mech: df.update(set(t))

# TF-IDF vectors (log tf, idf)
def tfidf(toks_):
    c = Counter(toks_)
    return {w: (1+math.log(c[w])) * math.log(N/df[w]) for w in c}

vecs = [tfidf(t) for t in mech]

def cos(a, b):
    num = sum(v * b.get(w, 0.0) for w, v in a.items())
    na = math.sqrt(sum(v*v for v in a.values())); nb = math.sqrt(sum(v*v for v in b.values()))
    return num/(na*nb) if na and nb else 0.0

cos_pairs = []
rare_pairs = []
sketch_pairs = []
for i, j in itertools.combinations(range(N), 2):
    c = cos(vecs[i], vecs[j])
    if c >= 0.45: cos_pairs.append((c, i, j))
    # rare-token sharing: tokens with df<=8 shared
    shared_rare = [w for w in (mset[i] & mset[j]) if df[w] <= 8]
    if len(shared_rare) >= 4:
        rare_pairs.append((len(shared_rare), i, j, shared_rare))
    sj = len(sketch[i] & sketch[j]) / max(1, len(sketch[i] | sketch[j]))
    if sj >= 0.35: sketch_pairs.append((sj, i, j))

print(f"tfidf-cosine pairs >=0.45: {len(cos_pairs)}")
print(f"rare-token (df<=8) sharing >=4: {len(rare_pairs)}")
print(f"math-sketch token-jaccard >=0.35: {len(sketch_pairs)}")

def show(i):
    e = entries[i]
    return f"{e['id']}/{e['prov_id']} [cat{e['primary_category']}] \"{e['name']}\" :: {e['core_insight'][:200]}"

with open(OUT, 'w') as out:
    out.write("=== TF-IDF COSINE >= 0.45 on core+assumption+adaptation ===\n")
    for s, i, j in sorted(cos_pairs, reverse=True):
        nj = len(name[i] & name[j]) / max(1, len(name[i] | name[j]))
        out.write(f"\n[{s:.3f} | nameJ={nj:.2f}] {show(i)}\n      VS {show(j)}\n")
    out.write("\n\n=== RARE-TOKEN SHARING >= 4 (df<=8) ===\n")
    for s, i, j, toks_ in sorted(rare_pairs, reverse=True):
        out.write(f"\n[{s} shared: {', '.join(sorted(toks_)[:14])}] {show(i)}\n      VS {show(j)}\n")
    out.write("\n\n=== MATH SKETCH JACCARD >= 0.35 ===\n")
    for s, i, j in sorted(sketch_pairs, reverse=True):
        out.write(f"\n[{s:.2f}] {show(i)}\n      VS {show(j)}\n        sk_i: {entries[i]['mathematical_sketch'][:180]}\n        sk_j: {entries[j]['mathematical_sketch'][:180]}")
    out.write("\n")

# cosine distribution
allc = sorted((cos(vecs[i], vecs[j]) for i, j in itertools.combinations(range(N), 2)), reverse=True)
print("cosine top:", [f"{allc[k]:.2f}" for k in range(0, 60, 5)])
print("cosine >=0.40:", sum(1 for x in allc if x >= 0.40), " >=0.35:", sum(1 for x in allc if x >= 0.35), " >=0.30:", sum(1 for x in allc if x >= 0.30))
print("wrote", OUT)
