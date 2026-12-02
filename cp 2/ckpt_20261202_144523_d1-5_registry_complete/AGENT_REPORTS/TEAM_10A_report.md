# TEAM-10A Report — Ecological & Collective Intelligence as Learning Mechanisms

**Task:** TASK-5F1 | Agent: TEAM-10A | Primary category 10 | Quota: 20 raw ideas
**Output:** `agents_raw/team_10a.jsonl` (20 lines, validated) + this report
**Spec compliance:** 26-key schema superset used (the spec's schema block lists 26 fields while prose says "24"; I satisfied the stricter reading — every field in the schema block present and non-empty, `notes` filled).

---

## 1. Methodology

One idea per menu bullet, exactly 20 bullets → 20 ideas, no padding. For each sub-theme I asked: what *assumption* does the biological mechanism violate when transplanted into machine learning? I then forced every idea through the spec's acquisition → representation → adaptation → retention → generalization chain and rejected any draft whose answer collapsed into "it is just X existing method renamed." Drafts that failed this bar were either reworked (e.g., a first Physarum draft that was pure shortest-path solving was rewritten around error-gated flux) or merged into another idea.

Mechanism-vs-component discipline: I self-classified Type A only when the idea's core is a hypothesis about *how knowledge is acquired or adapted*; two ideas whose core is resource/substrate organization were honestly marked Type B (TEAM10A-11, TEAM10A-18). Marked prior art per task brief: Physarum (TEAM10A-02), ACO (TEAM10A-04), quorum sensing (TEAM10A-08 family-level and TEAM10A-19 explicitly), artificial immune systems (TEAM10A-10).

I used **no WebSearch** (zero queries). Citation confidence tags were set conservatively: `high` only for canonical, well-known references; family-level citations get `low`/`medium`. This is disclosed as a shortfall (Section 7).

## 2. Coverage map (1 idea per sub-theme bullet)

| # | Sub-theme | prov_id | Idea name | Type |
|---|---|---|---|---|
| 1 | plant-root foraging | TEAM10A-01 | Root-Forage Capacity Proliferation | A |
| 2 | Physarum → representation learning (marked) | TEAM10A-02 | Flux-Equilibrium Conductance Memory | A |
| 3 | mycelial transport | TEAM10A-03 | Mycelial Retranslocation Memory | A |
| 4 | stigmergy beyond ACO (ACO marked) | TEAM10A-04 | Stigmergic Artifact Editing Mill | A |
| 5 | niche construction as learning | TEAM10A-05 | Niche-Constructed Intergenerational Memory | A |
| 6 | ecological succession | TEAM10A-06 | Successional Facilitation Stage Learning | A |
| 7 | biofilm resilience | TEAM10A-07 | Biofilm Persister Regrowth Community | A |
| 8 | quorum sensing → learning thresholds | TEAM10A-08 | Quorum-Gated Consolidation Thresholds | A |
| 9 | microbiome helpers | TEAM10A-09 | Microbiome Helper Feature Metabolism | A |
| 10 | swarm immune analogies | TEAM10A-10 | Clonal Detector Population Memory | A |
| 11 | angiogenesis | TEAM10A-11 | Angiogenic Starvation Sprouting Scheduler | B |
| 12 | symbiogenesis (fusion) | TEAM10A-12 | Symbiogenetic Module Fusion Organelles | A |
| 13 | endosymbiosis (compute-for-data) | TEAM10A-13 | Endosymbiotic Compute-Data Exchange | A |
| 14 | caste ratios / division of labor | TEAM10A-14 | Threshold Caste Ratio Specialization | A |
| 15 | seed dispersal as hypothesis testing | TEAM10A-15 | Dispersal-Kernel Hypothesis Seeding | A |
| 16 | dormancy/hibernation for memory | TEAM10A-16 | Dormancy-Consolidation Memory States | A |
| 17 | allelopathy between hypotheses | TEAM10A-17 | Allelopathic Suppressor Field Competition | A |
| 18 | mycorrhizal exchange networks | TEAM10A-18 | Mycorrhizal Bilateral Exchange Market | B |
| 19 | swarm consensus as inference (quorum marked) | TEAM10A-19 | Quorum Cross-Inhibition Inference | A |
| 20 | collective navigation / flocking maps | TEAM10A-20 | Flock Consensus Potential Navigation | A |

## 3. Counts

- **Raw ideas:** 20 (TEAM10A-01 … TEAM10A-20), all `status: candidate`, none rejected, none incomplete.
- **Type A:** 18 (90%) — meets the ≥75% target.
- **Type B:** 2 (10%, TEAM10A-11 and TEAM10A-18) — meets the ≤25% target.
- All 20 names unique; all prov_ids unique and sequential; every line JSON-valid; every `mathematical_sketch` contains at least one explicit symbolic equation/transition.

## 4. Self-flagged near-duplicates

**Within TEAM-10A** (cross-referenced in `notes` of each entry; mechanisms kept deliberately distinct):
- 01 vs 02 vs 03 vs 11 (resource/flux family): 01 = capacity *proliferation* over input-space territories by reward contrast; 02 = conductance *adaptation* on a fixed graph, representations as flow equilibria; 03 = *recycling* of stored memory resource; 11 = growth of *new* internal structure from starvation telemetry (Type B). Four different state variables, four different signals.
- 08 vs 19 (both quorum-flavored): 08 gates memory **writes** (learning-side consolidation); 19 gates answer **commitment** (inference-side first-passage). Different pipeline stages.
- 16 vs 07 (both dormancy-flavored): 16 = learned per-item dormancy policy (memory economics); 07 = population-level persister regrowth under shift.
- 12 vs 13: fusion (irreversible merger) vs priced trade (separate memories).
- 06 vs 17 (both competition/suppression): region-wise stage shading vs medium-mediated chemical suppression.
- 09 vs 14: evolving helper identities vs threshold-tuned castes in a fixed population.
- 04 vs 05 (both "environment stores knowledge"): shared internal artifact edited by agents vs data-generating environment edited and inherited.
- 03 vs 10 vs 15 (all population-memory-adjacent): recycling vs patch-clonal demographics vs kernel-governed seeding.

**Cross-team flag (important for merge-time dedup):** TEAM10B-01 "Error-Triggered Clonal Hypothesis Expansion" overlaps with my TEAM10A-10. Both use clonal population dynamics. Distinction I maintain: 10B-01 recruits capacity to error regions (learning-rate-like growth); my 10A-10 is a *memory* mechanism storing corrective patches with lineage mortality and no central storage. Still, reviewers should treat these as sibling ideas and dedup/merge as they see fit — I flagged this inside TEAM10A-10's `notes` as well.

## 5. Prior-art uncertainties

- `medium`/`low` citation confidences where I could not verify details without search: Jones 2010 Physarum model details (kept as family claim with Tero et al. 2010); Bonabeau et al. 1996 response-threshold model; Liu and Yao 1999 negative correlation learning; Seeley et al. 2012 stop-signaling paper; Grasse 1959 stigmergy; Erman et al. 1980 Hearsay-II; Cohen 1966 bet-hedging; Rice 1974 allelopathy; Connell & Slatyer 1977; Balaban et al. 2004 persisters; Wang et al. 2019 POET; Matena & Raffel model merging (family-level, `low`).
- **Ecology honesty caveat (in TEAM10A-18 notes):** the "wood wide web" common-mycorrhizal-network nutrient-transfer story is contested in recent ecology; I borrowed the pattern as design metaphor, not proven biology.
- **Hebbian adjacency (TEAM10A-02):** the flux-growth rule is use-strengthens-use; the non-Hebbian content is error gating + conservation constraints. Flagged in notes rather than via `hebbian-only` exclusion flag because error gating is load-bearing.
- **Lookup adjacency (TEAM10A-20):** a Nadaraya-Watson kernel-regression reading is possible; the claimed non-lookup content is integration-based planning and rule-built (never batch-fitted) fields. Flagged in notes; `exclusion_flags` kept `["none"]` because the central mechanism is consensus field construction, not retrieval.

## 6. Disagreements with program framing

Minor: the spec says "24 keys" but its schema block lists 26; I validated against all 26. Also, the 4 GB DDR3 laptop target sits awkwardly with several ideas (05, 11, 15) whose honest evaluation needs many small parallel trainings or population bookkeeping; I did not shrink them to toy scale to fake feasibility, per spec.

## 7. Honest shortfalls

1. No web verification (0 of 6 allowed queries used); several citations carry `medium`/`low` confidence and exact venues/years were deliberately omitted where unsure.
2. All 20 ideas are conceptual; none implemented; every falsification test is designed but unrun. Confidences top out at `medium` (12 of 20), with 7 `medium-low` and 1 `low` (TEAM10A-20).
3. Mathematical sketches are state-transition sketches, not derivations; no stability or convergence analysis was done (e.g., oscillation risk in 14/17/18 is asserted as failure mode, not proven).
4. Two ideas are Type B by honest self-classification; if the program counts mechanisms strictly, these two may be worth less at merge time.
5. Sub-theme 2 (Physarum) and sub-theme 10 (immune) are crowded prior-art spaces; my claimed distinctions are plausible but reviewer audit may find closer prior art than I could verify offline.
