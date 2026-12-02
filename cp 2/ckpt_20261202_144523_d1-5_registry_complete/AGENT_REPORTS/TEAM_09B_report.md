# TEAM-09B Report — Category 9 (Concept formation and compositional learning)

**Task:** TASK-5E2 | Agent: TEAM-09B | 500-Idea Intelligence Discovery Program
**Domain assigned:** composition, hierarchy, and transfer — how learned concepts combine into genuinely new knowledge.
**Output:** `agents_raw/team_09b.jsonl` (24 ideas, prov_ids TEAM09B-01..TEAM09B-24, origin_agent TEAM-09B, primary_category 9).

---

## 1. Methodology

1. Read AGENT_SPEC.md in full; followed its schema, honesty rules, exclusions, and quality gates.
2. Decomposed the assigned domain into the 24 sub-themes (a)–(x) from my brief.
3. Drafted candidate mechanisms per sub-theme (~2 per bullet internally, per the menu), then applied three filters before submission: (i) is the learning interaction fundamentally specified (not a rename/combination)? (ii) does the central mechanism avoid TEAM-09A's territory (library learning, program induction, FCA, schema, analogy, CBR, blending, BPL, prototypes/exemplars, conceptual spaces, boolean rules, version spaces, epsilon machines, causal)? (iii) does each idea have a concrete falsification test and honest prior art?
4. **Quota-vs-menu decision (documented):** the brief lists 24 sub-themes at "~2 ideas per bullet" (≈48 candidates) but the quota is exactly 24. I chose **full breadth: exactly 1 idea per sub-theme, 24/24 covered**, over 12 sub-themes at depth 2. Rationale: full coverage of the domain map is more useful to the merger/reviewers than doubling density on half the map; strong second candidates were drafted and are listed in §6 as spares.
5. Zero web searches used (spec allows ≤6; I used 0). All prior-art citations come from internal knowledge; where details are uncertain I lowered the citation confidence tag or generalized to the method family. Reviewers should treat low/medium-confidence citations as needing verification.
6. Wrote 2 part files (12 + 12), concatenated to `team_09b.jsonl`, validated with a Python script (JSON parse; all 26 schema keys present and non-empty; ASCII-only; no banned placeholder tokens; explicit equation in every `mathematical_sketch`; unique names; sequential prov_ids; confidence/status/flag vocabularies). Part files deleted only after validation passed.

## 2. Coverage map (sub-theme → ideas)

| Sub-theme | prov_id | Idea | Type |
|---|---|---|---|
| (a) type hierarchy induction | TEAM09B-01 | Composition-Failure Type Lattice Induction | A |
| (b) role-filler structure learning | TEAM09B-02 | Slot-Context Role Recruitment | A |
| (c) operator algebra of learned concepts | TEAM09B-03 | Learned Commutation License Algebra | A |
| (d) closure / Galois outside classic FCA | TEAM09B-04 | Trajectory Closure Competence Atoms | A |
| (e) emergent concept bottlenecks | TEAM09B-05 | Recomposition Fixed-Point Concept Emergence | A |
| (f) compositional kernels | TEAM09B-06 | Product-Structured Concept Kernel Algebra | B |
| (g) concept composition via tensor ops (semantic layer) | TEAM09B-07 | Behavioral-Equivalence Group Action Composition | A |
| (h) schema induction in RL | TEAM09B-08 | Transfer-Criterion Schema Grammar Composition | A |
| (i) developmental acquisition stages | TEAM09B-09 | Concept-Permanence Retention Operator | A |
| (j) compositional chunk hierarchy (proof structure) | TEAM09B-10 | Cross-Task Proof-Tree Grafting | A |
| (k) learned compositionality metrics | TEAM09B-11 | Compositional Affordance Score | A |
| (l) minimal-description concept merging | TEAM09B-12 | Usage-Weighted Reversible MDL Merging | A |
| (m) analogical transfer (operator-level) | TEAM09B-13 | Composition-Operator Analogical Transfer | A |
| (n) constraint-based concept completion | TEAM09B-14 | Constraint-Network Concept Completion | A |
| (o) concept distillation from behavior | TEAM09B-15 | Counterfactual-Validated Behavior Distillation | A |
| (p) multi-view concept agreement | TEAM09B-16 | Cross-View Compositional Agreement Admission | A |
| (q) latent-protocol discovery | TEAM09B-17 | Recomposability-Constrained Protocol Emergence | A |
| (r) nested skill composition | TEAM09B-18 | Conjugation-Based Nested Skill Transfer | A |
| (s) learned predicates from continuous experience | TEAM09B-19 | Sensorimotor Contingency Predicate Induction | A |
| (t) multi-timescale abstraction laddering | TEAM09B-20 | Timescale-Stability Abstraction Laddering | A |
| (u) concept refinement through counterexamples | TEAM09B-21 | Self-Generated Near-Miss Boundary Carving | A |
| (v) compositionality tests as internal curriculum | TEAM09B-22 | Self-Probed Composition Curriculum | A |
| (w) concept conservation laws | TEAM09B-23 | Learned-Symmetry Conservation Laws | A |
| (x) hierarchy by compression asymmetry | TEAM09B-24 | Asymmetric Compression Hierarchy Induction | A |

Coordination notes honored: (g) semantic composition claimed, representation left to TEAM-04A (stated in notes of 07); (j) proof/derivational structure claimed, memory chunking left to TEAM-03 (stated in notes of 10); (d) FCA marked adjacent; (e) concept-bottleneck marked; (f) compositional-kernel marked; (h) options/skills marked; (m) analogy marked with novelty restricted to the transfer interaction; (o) distillation marked with required novelty (interventional promotion criterion).

## 3. Counts

- **Raw ideas:** 24 (TEAM09B-01..24, all `status: candidate`, no incompletes).
- **Type split:** Type A = 23 (95.8%), Type B = 1 (TEAM09B-06, kernel component). Meets ≥75% A, ≤25% B.
- **Confidence (subjective research confidence, no experimental claims):** medium = 16, medium-low = 8, high/low = 0.
- **Exclusion flags:** all `["none"]`; no idea centers Hebbian learning, sparse-net shortcuts, external retrieval, lookup, hand-written rules, pretrained weights, cloud, or transformer compression.
- All 24 have explicit symbolic equations in `mathematical_sketch`, concrete failure modes, and cheap falsification tests. No implementation or experimental results are claimed anywhere.

## 4. Self-flagged near-duplicate risks (within my set)

Neighbor pairs sharing a *flavor* but with distinct mechanisms — flagged for merger reviewers:
1. **03 ↔ 07** (both induce composition algebra from behavior): 03 learns only order-commutation licenses (rewrite rules on term order); 07 fits a full group action from equivalence orbits.
2. **05 ↔ 17** (both use "recomposition" criteria): 05 admits bottleneck slots inside one model by dual-pathway agreement; 17 selects message types in an inter-module protocol by bandwidth-gated recomposability.
3. **12 ↔ 24** (both MDL/compression): 12 is reversible merge transactions on concept nodes; 24 is directed parent-child edges from compression asymmetry.
4. **21 ↔ 22** (both self-generate tests): 21 carves concept boundaries from minimal-edit counterfactuals of failures; 22 allocates a probe budget to maximize information about algebra correctness (curriculum).
5. **04 ↔ 23** (both global structure on composition space): 04 closes over skills/traces (Galois lattice of competence); 23 fits symmetry groups and derives conserved quantities.

Cross-team adjacency (deliberately marked, not intruded): 04 vs TEAM-09A FCA; 11 vs DreamCoder/TEAM-09A library learning; 13 vs TEAM-09A analogy/structure mapping; 08 vs TEAM-09A schema; 10 vs TEAM-03 chunking and TEAM-09A program induction; 07 vs TEAM-04A tensor representation.

## 5. Prior-art uncertainties

Cited with lowered confidence and needing reviewer verification (no web verification performed): macro-operator learning citation "Macro-FF family ~2005" (TEAM09B-10); HDTP dating (13); Bessiere constraint acquisition year (14); Lang & Lapata year (02); "SymmetryGAN family ~2021" (07); contrastive-explanation family (21); affordance-learning family (19); Lazaridou & Baroni survey year and Kirby year (17); Lagrangian Neural Networks year (23); Soar chunking reference details (10). Mandatory-list items named where adjacent: VSA/HD computing (07, also 02/03), information bottleneck (05), Koopman/DMD (23 notes), generative replay (09, 15), Cascade-Correlation (02), DreamCoder (11). No citations were fabricated; uncertain years are marked "about YYYY" or replaced with method families.

## 6. Honest shortfalls

1. **Depth, not breadth:** 1 idea per sub-theme instead of the menu's ~2; I could not submit 48 at honest quality within a 24 quota. Strong drafted-but-dropped spares, available if quota expands: annealed-budget bottleneck (e); initiation-set algebra for options (h); merge-split Metropolis over compositional partitions (l); clopen invariant regions under a learned successor operator (d); usage-frequency vs affordance ablation variants (k); skill monoid with learned reduction rules (r); task-transformation grammar (m); grammar-based kernel structure search (f — dropped as too close to Duvenaud-style kernel structure discovery); role monoid factorization via binding residuals (b — dropped as too close to TPR).
2. **No idea above "medium" confidence:** all 24 are unimplemented mechanism hypotheses; several (07, 23) are abstract enough that even the cheap falsifications need careful synthetic setups.
3. **Citations unverified** (see §5); a reviewer pass over low/medium-confidence tags is advised.
4. **Program-framing disagreement (recorded, not blocking):** the spec text says "all 24 keys" but the schema block lists 26 keys; I included all 26 schema keys so both readings pass. The Type A/B boundary is genuinely blurry for component-like mechanisms (06 typed B on purpose); one agent's "component" is another's "mechanism."
