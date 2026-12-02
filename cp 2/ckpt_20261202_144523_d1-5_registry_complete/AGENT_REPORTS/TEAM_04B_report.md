# TEAM-04B Report — 28 Ideas, Category 4 (Representation Learning)

**Prov IDs:** TEAM04B-01 .. TEAM04B-28 · **Output:** `agents_raw/team_04b.jsonl` (28 lines, validated)

**Salvage disclosure (important):** Ideas 01–10 were written by an earlier TEAM-04B session that crashed after completing part 1 only. That file was validated and is untouched; this salvage pass did NOT modify it. **This pass authored only ideas 11–28** (18 new ideas, written as part2/part3, merged, validated, part files deleted per spec).

---

## 1. Methodology

- Read AGENT_SPEC v1.0; treated `idea_type`, honesty rules, and the mandatory prior-art list as hard constraints.
- Salvaged context by summarizing part 1 (names, tags, core insights, representations) to learn covered sub-themes and taken names before generating anything.
- Coverage strategy: the menu bullets (a)–(g) were already covered in part 1, so ideas 11–28 target the 17 uncovered menu bullets (h)–(x) plus one genuinely different second mechanism for (e) TDA (28, cross-snapshot zigzag tracking vs 08's static barcode). No p-adic, sheaf, quotient, bundle, spectral-rewiring, or integer-flow ideas were added, since part 1 owns those mechanisms and re-entry would risk self-duplication.
- Every idea was required to have: a non-gradient or discrete-event learning story, an explicit equation in `mathematical_sketch`, a cheap concrete falsification test, honest `closest_prior_art` with citation-confidence tags, and a self-dedup note where sibling mechanisms coexist.
- Coordination with TEAM-03A (associative memory): idea 11 is positioned as "the landscape AS the representation" while TEAM03A-28 optimizes basin geometry for memory writes — noted inside the idea's `notes` field.
- No WebSearch was available in this session's tool environment. All prior art is from memory, and citation confidence tags were set conservatively (mostly high only for canonical results whose authors/years I am certain of; family-level `[low]` tags where uncertain). Reviewers should treat all medium/low tags as needing verification.

## 2. Coverage map (menu bullet → ideas)

| Sub-theme | Ideas |
|---|---|
| (a) p-adic hierarchical encodings | 01, 02 (part 1) |
| (b) sheaf-valued representations | 03, 04 (part 1) |
| (c) quotient-space learning | 05, 06 (part 1) |
| (d) fiber-bundle state spaces | 07 (part 1) |
| (e) topological descriptors as state (TDA) | 08 (part 1, static barcode), 28 (this pass, zigzag drift tracking) |
| (f) spectral + graph rewiring | 09 (part 1) |
| (g) discrete/integer flow maps | 10 (part 1) |
| (h) energy-landscape representations | 11 |
| (i) vector-field representations | 12 |
| (j) tensor-sketched representations | 13 |
| (k) learned hash families | 14 |
| (l) double-sparsity codes | 15 |
| (m) non-negative codes, online non-gradient | 16 |
| (n) epitome patch dictionaries | 17 |
| (o) part-based compositional codes | 18 |
| (p) localist/distributed mixtures | 19 |
| (q) rough-set information tables | 20 |
| (r) formal power series | 21 |
| (s) matroid feature selection | 22 |
| (t) lattice-valued (closure/FCA) states | 23 |
| (u) interval/uncertainty-first states | 24 |
| (v) set-valued states + learned refinement | 25 |
| (w) adaptive multiresolution wavelets | 26 |
| (x) ordinal/rank-only representations | 27 |

## 3. Idea inventory (all 28)

Part 1 (salvaged, unchanged): 01 p-Adic Digit Ladder Codes (A) · 02 p-Adic Carry Abstraction Events (A) · 03 Sheaf Section Gluing States (A) · 04 Obstruction-Triggered Cover Refinement (A) · 05 Error-Driven Quotient Partition States (A) · 06 Learned Group-Action Orbit Codes (A) · 07 Holonomy-Minimizing Bundle Transport States (A) · 08 Persistence-Barcode Working State (B) · 09 Rewire-Then-Reproject Spectral Memory (A) · 10 Integer Shear Flow Codec (A).

This pass: 11 Residual-Carved Energy Basin Codes (A) · 12 Transition-Composed Flow Field States (A) · 13 Collision-Harvested Tensor Sketch States (A) · 14 Error-Rekeyed Adaptive Hash Codes (A) · 15 Residual-Folded Double Pursuit Codes (A) · 16 Residual-Bisected Non-Negative Codes (A) · 17 Patch-Routed Epitome Dictionary State (B) · 18 Recurrence-Grown Substitution Part Codes (A) · 19 Policy-Mixed Localist-Distributed Codes (A) · 20 Indiscernibility-Driven Reduct Tables (A) · 21 Incremental Hankel Power-Series States (A) · 22 Matroid-Gated Feature Independence Sets (A) · 23 Closure-Lattice Granularity States (A) · 24 Constraint-Contracted Interval States (A) · 25 Learned Focal-Set Refinement States (A) · 26 Error-Steered Wavelet Packet States (A) · 27 Rank-Only Isotonic Reconstruction States (A) · 28 Zigzag Persistence Drift Tracking (A).

## 4. Counts

- **Raw total: 28 ideas** (quota met; no padding entries written).
- **Type A: 26 · Type B: 2** → 93% Type A (target ≥75% met). The two B entries are honest component submissions: 08 (persistence barcode as a state summary) and 17 (epitome substrate with counting-based updates; learning rule is counting/averaging, not a new acquisition mechanism).
- All 28 lines: 26 keys present and non-empty (notes filled), names unique, `primary_category = 4`, explicit symbolic equations in every `mathematical_sketch`, `exclusion_flags = ["none"]` throughout, all `status = candidate`.
- Confidence distribution (self-assessed, subjective; verified by script): **medium ×10 · medium-low ×16 · low ×2** (the two lows are 08 and 10, both part-1 salvaged entries; this pass contributed no lows and no highs). The cluster at medium/medium-low is deliberate: none of these mechanisms has been implemented, and several rest on approximations flagged below.

## 5. Self-flagged near-duplicates (kept as siblings, documented in `notes`)

Within my own 28:
1. **01 vs 02** (p-adic): code assignment vs carry-event abstraction — different learning events.
2. **11 vs 12** (energy basins vs flow attractors): static potential carved from residuals vs directed field superposed from transitions; different updates and inference (descent vs integration). Closest conceptual pair in the set; a reviewer could merge them.
3. **13 vs 14** (sketch collisions vs learned hash families): what is adapted differs (code contents via promotion vs the hash mapping via re-keying), but both are collision-driven hashing ideas.
4. **15 vs 16** (double pursuit folds vs NMF bisection): both are non-gradient dictionary-style learners; signed folds vs non-negative rank growth.
5. **20 vs 22** (rough-set reducts vs matroid independence): both decide "which features coexist"; rough sets use indiscernibility impurity, matroids use exchange-axiom admission.
6. **24 vs 25** (intervals vs focal sets): contractive numeric boxes vs symbolic-frame restructuring with belief mass.
7. **08 vs 28** (barcode vs zigzag): static TDA summary vs cross-snapshot interval tracking.
8. **23 vs 05** (closure lattice vs partitions): Galois-closure concepts vs plain equivalence classes — related quotient-family neighborhood, distinct objects.

Cross-team: 11 coordinates with TEAM03A-28 (basin-optimized write codes) — division of labor stated in the idea notes; no other cross-team collision known from available reports.

## 6. Prior-art uncertainties (honest list)

- 14: "adaptive Bloom filters" and the learning-to-hash survey citation are family-level [low/medium]; a specific 2018-ish learned-Bloom-filter line exists but I am unsure of exact authorship.
- 20: "dynamic reducts" tag is [low]; I believe a dynamic-reduct literature exists but cannot name it confidently.
- 28: streaming/time-varying topological clustering kept at family level [low]; specific papers unverifiable this session.
- 15: "double-sparsity dictionaries" cited [low]; I recall such a line of work but not the exact reference.
- 25: Dempster-Shafer refinement theory cited at [high] for Shafer 1976's coarsening/refinement discussion, but the *learned-order* twist has no known published analog I can name — reviewers should check whether "learned frames of discernment" exist.
- 21: Balle & Mohri Hankel-learning family cited without exact year [medium].
- 23: incremental FCA lattice algorithms (Godin) cited [medium] — algorithm name remembered, venue/year not.
- Mandatory-list adjacencies named where relevant: Hopfield/SDM (11, 12), Koopman/DMD (12), nothing Hebbian is load-bearing anywhere; anti-Hebbian sparse-coding ancestry acknowledged via Olshausen & Field in 15.

## 7. Honest shortfalls and doubts

- **No web verification in this session** (no search tool available). All citations are memory-based with explicit confidence tags; medium/low tags are requests for reviewer checking, not claims.
- **19** is the weakest distinction in the set: the MoE-gating analogy is acknowledged inside the idea; a reviewer might class it as "gating renamed." Kept because the adapted object (per-concept code mode) differs, but flagged.
- **22** only approximately satisfies matroid axioms (rank estimated from counts; submodularity checked, not guaranteed). The idea is axiom-constrained rather than provably matroidal — stated in its notes.
- **24** noise handling compromises its own purity claim (intersection-only learning needs exception records once noise empties solution sets).
- **26** filter quality is capped by pooling-algebraic updates (no gradients anywhere); a hybrid with a small learned filter set may be needed in practice.
- **Disagreement with program framing (minor):** the Type A/B binary is sometimes awkward — e.g., 17 and 08 are genuine representations with nontrivial learning stories but are honestly components; forcing them into A would have inflated the mechanism count dishonestly.
- Lookup-based exclusion vocabulary: 19 (localist tables) and 20 (class-table prediction) skirt the "lookup" vocabulary peripherally; in both, the central mechanism is the learned structure (mixing policy / reduct maintenance), flagged in notes rather than via exclusion_flags since neither is *centered* on lookup.

## 8. File provenance

- `agents_raw/team_04b.jsonl` = cat(part1, part2, part3), python-validated (28/28 lines parse; all keys; no placeholders), then part2/part3 **and part1** deleted only after validation passed, per spec §6. Part 1 content is byte-identical inside the merged file to the validated original.
