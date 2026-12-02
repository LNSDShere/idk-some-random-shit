# TEAM-04A Report — Representation Learning (Category 4)

**Agent:** TEAM-04A | **Task:** TASK-4G | **Quota:** 28 raw ideas
**Output:** `agents_raw/team_04a.jsonl` (28 entries, validated)
**Spec:** AGENT_SPEC.md v1.0, followed end to end (26-key schema per the spec's JSON block, JSONL, cat + python validation, part files deleted after validation passed).

## 1. Methodology

- Read AGENT_SPEC.md fully; skimmed all existing program outputs (`team_01b_part1/2`, `team_03a`, `team_04b_part1`) and extracted every entry's core mechanism to map occupied territory before generating. Overlap-prone entries (TEAM03A-06/10/12/17/18/28, TEAM04B-05/06) were inspected in detail.
- Generated against the 24-bullet sub-theme menu (a–x): at least one idea per bullet, plus deliberate extras on the strongest angles (binding algebra a, tensor-product roles c, phase codes g, quaternion/Clifford h). Each idea states a concrete acquisition rule, retention story, an explicit symbolic equation, a cheap falsification test, and honest prior art with confidence tags.
- No web queries used; prior art comes from memory, which is why many citations carry `medium`/`low` confidence tags rather than invented precision. No experiments were run or implied; all `confidence` values are subjective research confidence.

## 2. Coverage map (sub-theme → prov_ids)

| Sub-theme | Ideas |
|---|---|
| (a) HDC/VSA learned binding/cleanup | 01 (algebra selection), 02 (cleanup tree, Type B) |
| (b) Holographic reduced representations | 03 (learned rotation-generator roles) |
| (c) Tensor-product role-filler | 04 (residual-recruited role axes), 05 (learned commutation algebra) |
| (d) PQ / VQ-VAE codebooks | 06 (append-only residual codebook) |
| (e) ECOC concepts | 07 (learned question-bank codes) |
| (f) Sparse bipolar codes, learned assignment | 08 (marginal-gain signed assembly) |
| (g) Phase-coded / synchrony binding | 09 (error-steered phase conjugacy), 10 (rational-lock relation signatures) |
| (h) Quaternion / Clifford | 11 (closure-enforced quaternion algebra), 12 (grade-as-type Clifford codes) |
| (i) Prime-factorized + CRT binding | 13 (prime-factorized concept multiplication) |
| (j) Modular shard embeddings | 14 (learned-period residue embeddings) |
| (k) Hyperbolic growth rules | 15 (reuse-migrated hyperbolic trees) |
| (l) Spherical/simplex geodesics | 16 (tilted-geodesic relation arcs) |
| (m) Prototype + residual | 17 (prototype-plus-error-archetypes) |
| (n) Exemplar clouds + learned metrics | 18 (exemplar-cloud metric growth) |
| (o) Evolved random features | 19 (layer-local feature survival banks) |
| (p) Kernel mean embeddings as state | 20 (herded mean-embedding belief state) |
| (q) Exponential-family states | 21 (growth-tested sufficient statistics) |
| (r) Minimal sufficient statistics | 22 (order-only rank profiles; minimal = monotone-invariant ordinal info) |
| (s) Slot-based objects | 23 (error-clustered slot birth) |
| (t) Relational typed-edge codes | 24 (permutation-type relation codes) |
| (u) Learned-group equivariance | 25 (group-table fitted equivariance) |
| (v) Cheap swap disentanglement | 26 (prediction-swap factor tests) |
| (w) Timescale-hierarchy codes | 27 (rate-budgeted stratification) |
| (x) Code-splitting growth | 28 (bimodal-residual code splitting) |

All 24 bullets covered; extras at (a), (c), (g), (h).

## 3. Counts

- Raw ideas: **28**
- Type A (mechanism hypothesis): **27** (96.4%); Type B (supporting component): **1** (TEAM04A-02, HDC cleanup tree — a substrate, honestly labeled B)
- Confidence spread: 16 medium-low, 4 medium, 8 low. No `high` — deliberate, since nothing here is experimentally supported.
- All `exclusion_flags`: `["none"]`; borderline cases (08, 13 count-table prediction vs "lookup-based") discussed in their `notes`.

## 4. Self-flagged near-duplicates / adjacency risks

Within the program registry (cross-team):
- TEAM04A-17 ↔ **TEAM03A-10** (gist-exception): both residual-exception themes; kept mine because exceptions become reusable per-class second-level prototypes, not stored per-item memory. Flagged in notes.
- TEAM04A-28 ↔ **TEAM04B-05** and **TEAM03A-10**: all are error-driven split mechanisms; mine splits a CODE (not an input partition, not a memory matrix) with association inheritance. Flagged in notes.
- TEAM04A-25 ↔ **TEAM04B-06**: both learn symmetries; mine fits the group LAW (multiplication table, associativity audits) for weight tying; theirs promotes/demotes invariance transforms with orbit states. Flagged in notes.
- TEAM04A-09 ↔ **TEAM03A-17**: phase learning appears in both; theirs optimizes quaternion phases to decorrelate memory keys, mine learns pairwise phase offsets as binding parameters. Flagged in notes.
- TEAM04A-08 ↔ **TEAM03A-12** (semantic hashing): mine assembles code content by priced marginal utility, theirs trains hash functions. Flagged in notes.
- TEAM04A-13 ↔ **TEAM03A-18** (residue shards): both number-theoretic; theirs is storage consistency, mine is concept semantics via primes/gcd. Flagged in notes.
- TEAM04A-07 ↔ **TEAM03A-28** (write codes): different purpose (concept answer patterns vs memory basins). Flagged in notes.

Within my own set (kept as siblings, distinct learned objects): 09/10 (phase offsets vs locking ratios), 04/28 (axis recruitment vs code splitting), 06/17 (global residual codebook vs per-class error archetypes), 01/03/11 (algebra selection vs learned so(n) generators vs closure projection), 13/14 (primes+multiplication vs discovered periods+residues), 24/25 (permutations-as-relations vs group-law fitting).

## 5. Prior-art uncertainties (honest)

- **TEAM04A-13** (prime-factorized concepts): I know of no direct prior art for primes-as-concept-atoms with gcd similarity; cited only RNS/CRT number theory (medium/low confidence) and TEAM03A-18. Reviewers should search this one hard.
- **TEAM04A-12** (grade-as-type allocation): niche GA-ML work may already do learned grade assignment; confidence lowered to low.
- **TEAM04A-16** (tilted geodesic arcs as relations): could not verify absence in the KGE literature; low confidence, generic KGE cited.
- **TEAM04A-19** (feature-level survival selection): adjacent adaptive-RF literature exists but is diffuse; ES/CMA-ES flagged as mandatory prior art.
- **TEAM04A-03**: RoPE (fixed-angle rotations) and outer-product fast weights flagged; the distinction is learned per-role banded skew generators trained by decode error.
- **TEAM04A-21**: IBP feature birth and natural-gradient EF updates flagged; novelty rests on score-test-driven recruitment with closed-form updates.
- TEAM04A-05 (learned commutation semantics): FermiNet cited as antisymmetry prior art; the learned-commutation angle appears unexplored but confidence is low.

## 6. Disagreements with program framing

- The Type A/B binary is awkward for a representation-learning category: almost everything here is a representation-formation mechanism, so 27/28 A is defensible but reviewers may disagree on a few (e.g., 16, 18, 24 could be read as components).
- The 75%-Type-A pressure invites over-claiming mechanisms as "A". I resisted reclassifying the one true substrate idea (02) and kept confidence values low rather than inflating originality.

## 7. Honest shortfalls

- **One drafted idea was dropped before writing**: "Utility-Allocated Product Quantizers" (learned dimension→sub-quantizer assignment, Type B) — too close to Optimized Product Quantization (Ge et al., 2013); the distinction was thin. This left bullet (d) with a single idea.
- Low-data robustness of most update rules is asserted, not tested; several falsification tests are the first thing reviewers should run.
- Computational hypotheses are per-operation, not end-to-end wall-clock; big-integer cost in 13 and audit costs (25: O(m^3)) could undercut the cheapness story.
- No web verification performed (0 of 6 allowed queries); all prior-art confidence tags reflect memory-based uncertainty.
- A few ideas (05, 10, 12) are speculative enough that their falsification tests are more likely to kill them than validate them — stated deliberately in their entries.
