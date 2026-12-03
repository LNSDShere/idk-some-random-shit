# TEAM-A REPORT — FULL AUDIT OF SLICE_TEAM_A (136 ENTRIES)

**Work unit:** `ckpt_20261202_213658_ist_wu3_full_audit_screening` (MASTER DIRECTIVE 2, Task 5-a2)
**Domains:** 1 Alternative credit assignment (60 entries) + 2 Fundamentally different learning mechanisms (76 entries) = **136 entries** (120 registry IDEA-0001…IDEA-0120 + 16 surplus SUR-0001…SUR-0016).
**Records:** `data/audit_team_A.jsonl` — exactly 136 lines, reviewer `TEAM-A` on every line.
**Work split (disclosed):** TEAM-A audited the first 120 records (IDEA-0001…IDEA-0120) before timing out. The remaining 16 surplus tail entries (SUR-0001…SUR-0016) were audited by the continuation agent **TEAM-A2**, which appended them to TEAM-A's record file under `reviewer:"TEAM-A"` per the work-unit instruction and wrote this report. TEAM-A's 120 existing records were **not** rewritten or modified. Every one of the 136 entries was individually read and audited; there were no exceptions (details in §6).

---

## 1. Coverage — counts over ALL 136 records (recomputed from `audit_team_A.jsonl` by script)

### 1.1 Decision
| Decision | All 136 | Registry 120 | Surplus tail 16 |
|---|---|---|---|
| TOP100_CANDIDATE | **1** | 1 (IDEA-0051) | 0 |
| SUPPORTING_POOL | **93** | 86 | 7 |
| HOLD | **4** | 0 | 4 (SUR-0002, SUR-0004, SUR-0006, SUR-0015) |
| REJECTED | **38** | 33 | 5 |

Gate integrity (machine-checked): every HOLD has ≥1 false gate **and** one specific answerable question in `decision_reason`; the single TOP100_CANDIDATE is Type A with all 8 gates true; no Type B entry is above SUPPORTING_POOL (14 Type-B entries: 12 SUPPORTING_POOL, 2 REJECTED for failing even component usefulness — IDEA-0049, IDEA-0119).

### 1.2 math_coherence
| Verdict | All 136 | Registry 120 | Surplus tail 16 |
|---|---|---|---|
| COHERENT | **54** | 53 | 1 (SUR-0010) |
| NEEDS_DEVELOPMENT | **78** | 63 | 15 |
| INCOHERENT | **3** | 3 | 0 |
| CANNOT_LEARN | **1** | 1 | 0 |

Named worst cases: INCOHERENT = IDEA-0005 (agreement-vote credit degenerate optimum), IDEA-0017 (phase-lag credit quantities undefined), IDEA-0077 (Joule-heat: interior error undefined — independently matches REVIEW-C). CANNOT_LEARN = IDEA-0016 (relay automaton: O(E)-parameter RL from one scalar — matches REVIEW-C).

### 1.3 prior_art_label (NOVEL forbidden and never used)
| Label | All 136 | Registry 120 | Surplus tail 16 |
|---|---|---|---|
| COMBINATION | **100** | 87 | 13 |
| KNOWN_VARIANT | **33** | 30 | 3 (SUR-0001, SUR-0007, SUR-0009) |
| POTENTIALLY_DISTINCT | **2** | 2 (IDEA-0018, IDEA-0051) | 0 |
| KNOWN | **1** | 1 (IDEA-0054) | 0 |

### 1.4 exclusion_verdict
| Verdict | All 136 | Registry 120 | Surplus tail 16 |
|---|---|---|---|
| CLEAN | **132** | 117 | 15 |
| FLAG | **4** | 3 (IDEA-0009, IDEA-0011, IDEA-0119) | 1 (SUR-0005) |
| VIOLATION | **0** | 0 | 0 |

The FLAGs are Hebbian-borderline cases (activity-product-like update with an error-derived factor mixed in), exactly the case §4.4 of the spec reserves FLAG for. One FLAG (SUR-0005) carries G7=false ⇒ REJECTED.

### 1.5 is_learning_mechanism
YES 108 / PARTIAL 28 / NO 0. The 28 PARTIALs concentrate in message-passing, search, and certificate structures that specify machinery but defer the actual fit — see §5.

### 1.6 The 16 audited this session (per-entry decisions)
| ID | Name | Decision | Math | Prior art | Exclusion |
|---|---|---|---|---|---|
| SUR-0001 | Latency-Carried Error Credit | REJECTED | NEEDS_DEVELOPMENT | KNOWN_VARIANT | CLEAN |
| SUR-0002 | Rank-Only Layer Matching | HOLD | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |
| SUR-0003 | Structured-Noise Local Denoising Blocks | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |
| SUR-0004 | Subspace Messages on Layer Graph | HOLD | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |
| SUR-0005 | Variance-Carrying Error Messages | REJECTED | NEEDS_DEVELOPMENT | COMBINATION | FLAG |
| SUR-0006 | Staggered Segment Consistency Training | HOLD | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |
| SUR-0007 | Drift-Subspace Streamed Sensitivities | REJECTED | NEEDS_DEVELOPMENT | KNOWN_VARIANT | CLEAN |
| SUR-0008 | Surprise-Checkpointed Sensitivity Store | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |
| SUR-0009 | Rank-Budgeted Subspace Traces | REJECTED | NEEDS_DEVELOPMENT | KNOWN_VARIANT | CLEAN |
| SUR-0010 | Learned-Proposal Layer Swap Descent | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |
| SUR-0011 | Lens-Composition Residual Learning | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |
| SUR-0012 | Label-Entropy Space Warping | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |
| SUR-0013 | Functorial Domain Mapping Knowledge | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |
| SUR-0014 | Gauge-Field Knowledge Transport | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |
| SUR-0015 | Self-Absorbing Improvement Operator | HOLD | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |
| SUR-0016 | Bootstrapped Operator Fixed-Point Hierarchy | REJECTED | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |

---

## 2. Top 15 entries (idea_id, name, one-line why)

Ranked by decision class, then total rubric score (the 11-way tie at score 23 fills the remaining slots exactly; order within ties is by idea id then surplus id):

1. **IDEA-0051 — Fluctuation-Dissipation Gradient-Free Updates** (TOP100_CANDIDATE). The only entry whose update interaction (FDT covariance reading of gradients from un-nudged equilibrium fluctuations) matches no named method we could identify, with a decisive falsification test; open risk is estimator variance vs backprop at scale.
2. **IDEA-0084 — Residual-Grown Koopman Eigenbasis** (25). Frozen-admission spectral dictionary growth with monotone retention and a crisp growth-criterion falsifier; spurious-mode risk contained but real.
3. **SUR-0011 — Lens-Composition Residual Learning** (25). Acquisition-as-composition with structural (frozen-library) retention — the strongest retention story in the slice — and a sharp 50×-parameter composition test; transport math is elegant but unused while fine-tune hooks are off.
4. **IDEA-0071 — Worst-Case Memory Corruption Game** (24). Retargets adversarial pressure onto memory itself — a genuinely distinct co-adaptation target with concrete stability caveats.
5. **IDEA-0004 — Drift-Corrected Twin Interface** (23). Learned residual drift model continuously compensating a decoupled-interface's decay; incremental over DNI but clean and testable.
6. **IDEA-0007 — Bandit Alignment Pool** (23). Learned selection among feedback-alignment projections, rewarded by measured alignment to rarely-computed true gradient directions.
7. **IDEA-0010 — Regressor Third Factor** (23). The third factor itself becomes a learned regressor supervised by cheap causal probes — a genuine twist on three-factor rules with unproven payoff.
8. **IDEA-0020 — Block-Local Adjoint Chaining** (23). Mathematically literate local implicit-function-theorem credit; the scalar residual chaining discards vector information credit needs.
9. **IDEA-0030 — Novelty-Gated Eligibility Traces** (23). Novelty as trace currency is a real twist on e-prop; the systematic-starvation-of-recurrence risk has a stated test.
10. **IDEA-0040 — Cycle Blame Splitting Between Maps** (23). Blame routing inside cycle-consistency is a genuinely new allocation rule; off-distribution repair risk is testable as stated.
11. **IDEA-0043 — Trace-Vault Offline Local Solves** (23). Coherent online/offline split that spends idle cycles on staleness-weighted local ridge solves over archived traces.
12. **IDEA-0072 — MDL Event-Gated Structure Growth** (23). Code-length accounting as the online arbiter of structural events, with an unusually sharp degree-growth falsifier (family: REVIEW-A's MDL cluster).
13. **SUR-0008 — Surprise-Checkpointed Sensitivity Store** (23). Event-triggered trace freezing is a genuinely new gate structure on temporal credit; snapshot provenance is the unsolved gap.
14. **SUR-0013 — Functorial Domain Mapping Knowledge** (23). Commutativity-violation acquisition is concrete and zero-transfer is decisive falsification; but the "internally learned" graphs it presupposes are the hard part.
15. **SUR-0014 — Gauge-Field Knowledge Transport** (23). Atlas-plus-learned-transport with a tiny canonical rule, verifiable on a known rotation-field task; chain error compounding binds.

---

## 3. Duplicate pairs / clusters noticed inside the slice

**Inside the 16 surplus entries (found this session):**

1. **SUR-0007 (TEAM01B-12) + SUR-0009 (TEAM01B-15)** — one family: RTRL/e-prop eligibility traces with a different compaction basis (tracked PCA of parameter drift vs fixed-rank PCA of activations). Same signal×state×gate interaction; the delta is a compression choice. I labeled **both KNOWN_VARIANT** and rejected both on G8. The entries self-acknowledge the family (notes reference TEAM01B-13/14/15 as "flagged as family").
2. **SUR-0015 (TEAM02B-37) + SUR-0016 (TEAM02B-38)** — self-flagged near-duplicate; confirmed: same operator-certification/absorption mechanism, stack idempotence (0016) vs single contraction (0015). Both share the same fatal gap (no equation ever fits the operators) — one family, two scopes.
3. **SUR-0004 (TEAM01B-05) + SUR-0005 (TEAM01B-06)** — layer-graph message-passing family: subspace-valued vs mean/variance-valued messages. Different message algebras, same structural role, and **the same deferred definition** (what produces the per-unit target/mean the update consumes). Family tag `family:layer-graph-messages` warranted.

**Cross-referencing REVIEW-A's adjudicated clusters that touch this slice (4 of the 16 are flagged there):**

- **Cluster 12 (BORDERLINE):** TEAM01A-10 (IDEA-0009) ↔ **SUR-0005** (TEAM01B-06) — "learned per-unit credit-variance gates plasticity." TEAM-A independently **rejected** IDEA-0009 on G7 (raw-reward trace product borderline Hebbian); this session I **FLAG+rejected** SUR-0005 on the same ground (μ·h is target×activity, neither factor a target-vs-actual difference). Convergent, and stricter than REVIEW-A's "annotate."
- **Cluster 15 (DISTINCT):** TEAM01A-27 (**SUR-0002**) ↔ TEAM01B-17 (IDEA-0032) — ordering-as-objective vs ordering-as-gate-input. I agree with DISTINCT, but note both share the same undeveloped core: rank objectives have vanishing weight-gradients, and REVIEW-C found IDEA-0032's sketch internally contradicts its own no-backward-pass claim. Distinct ≠ sound.
- **Cluster 16 (DISTINCT):** TEAM01A-29 (IDEA-0049) ↔ **SUR-0008** (TEAM01B-13) — same write-then-read family, different scope/trigger/contents. I agree (batch tag readout vs surprise-event snapshots); IDEA-0049 is a Type-B compressed-backprop restatement (KNOWN_VARIANT in TEAM-A's record) while SUR-0008's event-triggered schedule is a genuine new gate.
- **Cluster 33 (BORDERLINE, merge candidate):** TEAM01B-22 (IDEA-0036) ↔ **SUR-0010** (TEAM01B-20) — per-layer stochastic search over weight deltas. See disagreement §4.1.

Also noted from the registry 120: IDEA-0013 is cluster 13's other half (outcome-supervised credit gates) — TEAM-A's verdict (SUPPORTING_POOL, "expected gains modest") is consistent with REVIEW-A's BORDERLINE.

---

## 4. Explicit disagreements with REVIEW-A/B/C

### 4.1 vs REVIEW-A (duplicates/novelty)
- **Cluster 33 — I disagree with "merge candidate."** IDEA-0036 (island-model per-layer ES with champion migration) and SUR-0010 (per-layer **learned proposal distributions** updated by CEM elite sets, acceptance-only monotone swaps) share the surface loop (per-layer stochastic delta search) but the plastic object differs: a fixed population protocol vs a learned mean/covariance proposal. TEAM-A rejected IDEA-0036 as a known ES composition (G8) and kept SUR-0010 in the supporting pool (COMBINATION) — the pair is BORDERLINE, not a merge. If anything must be archived, archive IDEA-0036 (KNOWN_VARIANT), not SUR-0010.
- **Cluster 12 — I go further than "thin but real; annotate."** The shared core (learned per-unit variance gating plasticity) sits on a target-mean×activity product in SUR-0005 whose mean factor is not an error signal; under spec §4.4 that is an exclusion FLAG needing the exclusion auditor's ruling, not a family annotation. TEAM-A's parallel G7 rejection of IDEA-0009 stands.
- **Cluster 15 — agree on DISTINCT, disagree with the implicit soundness.** SUR-0002 and IDEA-0032 are distinct mechanisms, but both rest on rank objectives whose weight-gradients vanish almost everywhere (SUR-0002's "order-swap rule" is undefined; REVIEW-C caught 0032's gradient-through-oracle contradiction). Neither should advance without a soft-rank fix; I HOLD SUR-0002.

### 4.2 vs REVIEW-B (prior art)
No conflict: **none of the 16 tail entries was in REVIEW-B's 110-entry sample** (its domain 1–2 samples are registry-only). Its registry-level verdicts (honest tagging, additive omissions) are consistent with what I found. Additive prior-art gaps I identified that REVIEW-B's sweep has not yet reached (surplus entries are outside its sample):
- **SUR-0011** (Lens-Composition Residual Learning) misses the **modular meta-learning / adapter** literature (Alet et al. 2018 fully-automated compositional meta-learning; Houlsby et al. 2019 adapters) — operationally the nearest art for "frozen modules + small per-task residual," stronger than the named categorical citations.
- **SUR-0013** (Functorial Domain Mapping) misses the **Structure Mapping Engine** (Falkenhainer, Forbus & Gentner 1989) and the analogical-transfer line — structural-consistency-scored mapping with candidate rejection is SME's core loop.
- **SUR-0014** (Gauge-Field Knowledge Transport) misses the **atlas-based registration + mixture-of-local-experts** lineage (local frames + learned inter-region transport + one global model is atlas/registration with learned transport).
- SUR-0006/0007/0008/0009 correctly credit RTRL/UORO/e-prop (good discipline), but three of the four deltas are compaction-schedule tweaks — consistent with my KNOWN_VARIANT labels on two of them.
None of these are concealment; all are additive, matching REVIEW-B's overall honesty finding.

### 4.3 vs REVIEW-C (math/cost)
No direct overlap (none of the 16 sampled). Two comments:
- **Corroboration:** REVIEW-C's cross-cutting finding #1 — "the registry's weakest point is not math symbols but estimator definitions; gate on 'is the learning signal computable?'" — predicted exactly what the surplus tail shows: SUR-0002 (order-swap rule undefined), SUR-0004 (per-layer targets T_k carried by no message), SUR-0005 (μ_i target-mean undefined), SUR-0006 (self-referential handoff target), SUR-0015/0016 (no fitting equation at all). I applied its recommendation as the primary gate for the tail.
- **Mild pushback on cost optimism:** for the trace-compaction family, "no backward pass" claims should not be read as cheap. SUR-0007's O(d·r) claim counts **storage** while the per-step sensitivity computation is unspecified; SUR-0008's O(1) calm-timestep claim has no defined source for the next snapshot (continuous RTRL contradicts it; interval replay would be undeclared repeated forwards). This mirrors REVIEW-C's own hidden-cost pattern (storage-vs-computation conflation) extended to unsampled entries.

---

## 5. Weak spots of the registry in domains 1–2

1. **Domain 1 — eligibility-trace / streaming-credit over-fragmentation.** The surplus tail contains four entries of one RTRL/e-prop compaction family (TEAM01B-11/12/13/15: schedule, drift basis, event gating, activation-subspace budget). REVIEW-A's family-annotation recommendation applies; at mechanism granularity these are ~2 distinct ideas, not 4.
2. **Domain 1 — layer-graph message passing defers the same definition.** SUR-0004 and SUR-0005 (and their cluster-12/16 registry partners) all exchange derived summaries (subspaces, variances) while the quantity the update actually consumes (per-unit targets / mean targets) is never defined. The family's real bottleneck is target provenance, not message algebra.
3. **Domain 1 — order/rank-only credit is mathematically broken at the core.** Both carriers in REVIEW-A cluster 15 share the zero-gradient problem; the "no magnitude channel" claim is currently maintained only by leaving the update rule undefined.
4. **Domain 2 — formalism-dressed acquisition.** Three entries (SUR-0011 lenses, SUR-0013 functors, SUR-0014 gauge fields) share a pattern: elegant algebra that **transports** knowledge whose **acquisition** is assumed away (library coverage, internally learned graphs, frame-capacity). The categorical machinery is correct but never enters the learning loop; one of the three (SUR-0011) partly escapes via its residual-fit update.
5. **Domain 2 — certification without fitting.** SUR-0015/0016 specify commit/absorb/certificate math and **no** parameter-update equation; the acquisition gap is structural, not cosmetic.
6. **Cross-cutting:** 28/136 PARTIAL `is_learning_mechanism`, and 15/16 tail entries NEEDS_DEVELOPMENT — the surplus tail (all self-tagged `low` confidence) is materially weaker than the registry's sampled core, consistent with REVIEW-C's observation that agent confidence is well-correlated with audit outcomes. The honest funnel consequence: the domains' real candidate mass sits in the registry slice (IDEA-0051, IDEA-0084, IDEA-0071, IDEA-0040, IDEA-0072, …), not in the tail.

---

## 6. Honesty statement

- **Every one of the 136 slice entries was individually read and audited — full fields per entry** (`core_insight`, `assumption_challenged`, `knowledge_acquisition`, `representation`, `adaptation`, `retention`, `generalization`, `mathematical_sketch`, `training_process`, `inference_process`, `computational_hypothesis`, `memory_hypothesis`, `closest_prior_art`, `potential_distinction`, `exclusion_flags`, `failure_modes`, `cheapest_falsification_test`, `notes`, `confidence`), with per-entry gates, scores, and decision. No sampling, no batching shortcuts, no placeholder verdicts.
- **Work split:** 120 records (IDEA-0001…IDEA-0120) were produced by TEAM-A before its timeout; the final 16 records (SUR-0001…SUR-0016) were produced in this session by the continuation agent TEAM-A2, appended to `data/audit_team_A.jsonl` in append mode with `reviewer:"TEAM-A"` as instructed. TEAM-A's 120 original records were left byte-identical. This split is the only deviation from a single-pass process and is recorded here explicitly.
- **Machine validation run on the final file:** exactly 136 valid JSON lines; ID set identical to `slice_team_A.jsonl` (no extras, no missing); every `mechanism_quote` is a verbatim contiguous span of 10–25 words from its own entry's `core_insight` (string-containment check on all 136); schema keys exact on all 136; no `NOVEL` label; all scores integer 1–5; decision-rule consistency (TOP100 ⇒ Type A + all gates true; HOLD ⇒ a false gate + one answerable question; FLAG/VIOLATION ⇒ G7 false) checked programmatically — all passed.
- The clone under `/home/z/my-project/work/repo_main` and all prior checkpoints were treated as strictly read-only context (AUDIT_FLAGS.json, REVIEW-A, REVIEW-B, REVIEW-C consulted; nothing modified).

*— TEAM-A (records 1–120) + TEAM-A2 continuation (records 121–136), Days 6–9 full-audit screening.*
