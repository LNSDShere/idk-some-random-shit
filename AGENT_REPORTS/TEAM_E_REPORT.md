# TEAM-E REPORT — FULL AUDIT OF DOMAINS 9+10 SLICE (148 ENTRIES)

**Work unit:** `ckpt_20261202_213658_ist_wu3_full_audit_screening` (MASTER DIRECTIVE 2, Task 5-e2)
**Slice:** `data/slice_team_E.jsonl` — 148 entries: registry IDEA-0381…IDEA-0500 plus surplus SUR-0061…SUR-0088 (domains 9 "Concept formation and compositional learning" and 10 "Unconventional directions").
**Records:** `data/audit_team_E.jsonl` — 148 lines, one per entry, schema per SCREENING_SPEC §3.
**Honesty split (stated up front):** **120 records were audited by TEAM-E** (the original agent, before its timeout; byte-for-byte unchanged in the file) and the **remaining 28 records (SUR-0061…SUR-0088, the tail of the slice) were audited by the continuation agent TEAM-E2**. Per the work-unit instruction, all 148 records carry `reviewer: "TEAM-E"` so the file stays a single valid TEAM-E deliverable; the actual authorship split is 120 + 28 as stated here. Every one of the 148 entries was individually read in full (all fields: core_insight, knowledge_acquisition, mathematical_sketch, training_process, computational_hypothesis, closest_prior_art, exclusion_flags, failure_modes, cheapest_falsification_test) before verdict. No entry was batch-judged, and no record was rewritten after the fact. There are no exceptions.

**IDEA-0480 (Pneumatic Delay-Coincidence Learner) note:** IDEA-0480 is a registry entry and was already audited by TEAM-E in the first 120; it is **not** in the E2 tail (the tail is exactly the 28 surplus IDs SUR-0061…SUR-0088, verified set-equal to the missing 28). TEAM-E2 re-verified TEAM-E's HOLD record against REVIEW-C's INCOHERENT finding: the feedback-pulse routing object is indeed undefined for feedforward graphs, so the write gate and delay update are not executable. Concur; no recheck was required and none was skipped.

---

## 1. Coverage (recomputed from the final 148-record file)

### 1.1 Per decision (all 148)

| Decision | TEAM-E (first 120) | TEAM-E2 (tail 28) | Total |
|---|---|---|---|
| TOP100_CANDIDATE | 2 (IDEA-0391, IDEA-0404) | 1 (SUR-0072) | **3** |
| SUPPORTING_POOL | 98 | 26 | **124** |
| HOLD | 6 (IDEA-0422, 0423, 0455, 0474, 0480, 0484) | 1 (SUR-0086) | **7** |
| REJECTED | 14 | 0 | **14** |

Most entries are not top candidates (3/148 = 2.0%); every HOLD record states one specific answerable question in `decision_reason`; the NOVEL prior-art label was never used.

### 1.2 Per math_coherence (all 148)

| Verdict | TEAM-E (120) | TEAM-E2 (28) | Total |
|---|---|---|---|
| COHERENT | 45 | 1 (SUR-0068) | **46** |
| NEEDS_DEVELOPMENT | 73 | 27 | **100** |
| INCOHERENT | 2 (IDEA-0077-style case n/a here: IDEA-0480 + 1) | 0 | **2** |
| CANNOT_LEARN | 0 | 0 | **0** |

The tail is NEEDS_DEVELOPMENT-heavy (27/28): the surplus domain-10 entries are frame-with-one-equation sketches — quantities are defined and updates executable, but each carries one load-bearing unspecified operator (see §5). This is a property of the tail, not leniency or harshness; each record's `math_issues` names the specific gap.

### 1.3 Per prior_art_label (all 148)

| Label | TEAM-E (120) | TEAM-E2 (28) | Total |
|---|---|---|---|
| COMBINATION | 103 | 28 | **131** |
| KNOWN_VARIANT | 16 | 0 | **16** |
| KNOWN | 1 | 0 | **1** |
| POTENTIALLY_DISTINCT / UNCERTAIN | 0 | 0 | **0** |

### 1.4 Per exclusion_verdict (all 148)

| Verdict | TEAM-E (120) | TEAM-E2 (28) | Total |
|---|---|---|---|
| CLEAN | 114 | 28 | **142** |
| FLAG | 6 (IDEA-0422, 0430, 0455, 0474, 0480, 0484) | 0 | **6** |
| VIOLATION | 0 | 0 | **0** |

No hard exclusions were found in the tail. Two correlation-like writes were explicitly ruled non-Hebbian by functional-role analysis (recorded in `exclusion_notes`): SUR-0076 (birth factor is activity × target-minus-actual error → error-gated, exempt under spec §4.4) and SUR-0073 (lattice write is observation-weighted averaging at a site, not two-signal synaptic correlation).

### 1.5 is_learning_mechanism (all 148)

YES 122 · PARTIAL 26 · NO 0. Tail: YES 25, PARTIAL 3 (SUR-0078, SUR-0079, SUR-0086). Gates all-true: 121/148.

---

## 2. Top 15 entries (idea_id, name, one-line why)

Ranked across all 148 by gate status + rubric scores; TEAM-E's two TOP100 picks lead, TEAM-E2's one TOP100 is third. (Score sums noted.)

1. **IDEA-0391** — Error-Anisotropy Prototype Fission Tree (26) — fully defined gated splits on supervised error covariance; cheap CPU test with a planted-gradient falsifier (TEAM-E TOP100).
2. **IDEA-0404** — Transfer-Criterion Schema Grammar Composition (25) — the transfer-test admission gate for composable schema grammars is concrete, cheap, and directly falsifiable (TEAM-E TOP100).
3. **SUR-0072** — Observing-The-Observer Learning Loops (24) — fully specified two-model loop (observer channel model vs world model) with declared 2× cost, a task-portable learned object, and a decisive injected-bias-recovery falsification test (falsifiability 5); identifiability risk is exactly what the test decides.
4. **IDEA-0405** — Concept-Permanence Retention Operator (26) — retention-as-learned-policy is clean and honest; near spaced-repetition scheduling, so novelty incremental.
5. **IDEA-0435** — Dormancy-Consolidation Memory States (26) — tidy learned memory-economics state machine.
6. **IDEA-0453** — Combinatorial Patterning Code Growth (26) — progressive-networks-style growth with a fresh collinear addressing scheme.
7. **IDEA-0469** — Entropy-Budget Thermodynamic Learner (26) — honest SGLD restatement; zero-sum gain reallocation is the one genuinely new gate.
8. **IDEA-0479** — Log-Ratio Gear Skill Composition (26) — exact, cheap log-space set-cover composition; 1-D expressiveness honestly flagged.
9. **IDEA-0449** — Lineage-Committed Memory Lifetimes (25) — most concrete of the learned-retention-policy cluster.
10. **SUR-0068** — Pullback Concept Transfer Correspondence (23) — one durable learned correspondence + free pullback transfer; the only COHERENT sketch in the tail, with a sharp isomorphic-kinship falsifier.
11. **SUR-0069** — Learned Compiler Passes On Knowledge (23) — profile-driven synthesis of knowledge rewrites with replay acceptance certificates; invertible-migration retention; pass-synthesis search honestly flagged as the crux.
12. **SUR-0085** — Catastrophe-Theory Understanding Transitions (23) — cusp-germ library with hysteresis as the acquisition signature; math checked correct (8a³+27b²=0), cheapest update in the tail (efficiency 5), sharply falsifiable.
13. **SUR-0061** — Recomposition Fixed-Point Concept Emergence (22) — agreement-across-pathways concept admission with a sharp MI falsifier; degenerate-agreement collapse is the unresolved term.
14. **SUR-0063** — Cross-Task Proof-Tree Grafting (22) — learned graft-compatibility with clean logistic supervision and a vs-random-transplant test.
15. **SUR-0070** — Requisite Variety Growth Law (22) — variety-deficit control law is a genuinely operational Ashby reading; the distinguishability test defining V_env is the unspecified crux.

(Honorable mentions, all 22-sum with all gates true: SUR-0062, SUR-0064, SUR-0066, SUR-0071, SUR-0074.)

---

## 3. Duplicate pairs / clusters noticed inside the slice (including REVIEW-A misses)

REVIEW-A adjudicated 50 clusters on the registry and confirmed no renamed duplicates among the tail IDs; TEAM-E2's conceptual reading of the 28-entry tail agrees with all of REVIEW-A's verdicts that touch the tail (clusters 34, 35) and adds these **intra-slice / family observations REVIEW-A did not adjudicate** (none rose to RENAMED_DUPLICATE; all are B-borderline or family-annotation level):

1. **SUR-0063 ↔ SUR-0064 (B-borderline).** Both transfer derivational/compositional structure across tasks via signature/index matching with an outcome-refined reuse gate (proof-subtree grafting with learned compatibility vs operator-schema transfer with refined guards). Distinct objects (proof subtrees vs operator sequences) and distinct refinement targets (weights vs guards) — kept distinct, but they are one "structure-transfer library" family; a stricter reviewer could collapse them.
2. **SUR-0061 ↔ SUR-0065 (B-borderline).** Both admit concepts by an agreement statistic (dual compositional pathways within one encoder vs two independent perceptors joined by a learned translation). Same admission-by-consistency principle, different certified object and cross-view machinery.
3. **Equivalence/consistency-certification family (annotation):** SUR-0062 (orbit equivalence of compositions), SUR-0065 (cross-view structural agreement), SUR-0066 (equivariance/conservation), and — cross-referencing REVIEW-A cluster 40 — SUR-0071 (regulation-equivalence quotienting) all certify internal structure by an agreement/equivalence statistic with an admission/demotion ledger. Four different certified objects; family tag recommended.
4. **Ashby/cybernetics trio (annotation):** SUR-0070 (variety matching), SUR-0071 (minimal regulator), SUR-0087 (ultrastability) operationalize three different Ashby theorems with three different control laws (growth quota / state merging / wiring resampling) — genuinely distinct, but one vocabulary; plus SUR-0088 (closure restoration) and SUR-0072 (second-order observer) make domain-10 the most frame-dense zone in the registry.
5. **Landscape-transition pair (D, annotate):** SUR-0084 (critical points as concepts; per-example sculpting) vs SUR-0085 (bifurcation flips as acquisition events; control-parameter drift) — both make discontinuous landscape events the learning record; mechanisms and update signals differ.
6. **System-level reorganization-on-failure family (annotation):** SUR-0087 and SUR-0088 both learn by restoring a global viability invariant after perturbation (archive reinstatement vs closure restoration); different invariants, same trigger logic.
7. **Cross-checked against REVIEW-A:** SUR-0075 ↔ IDEA-0439 (cluster 34, D) and SUR-0077 ↔ IDEA-0440/IDEA-0444 (cluster 35, D) — TEAM-E2 read all four entries; the claimed operator-level distinctions hold (see §4 for one nuance on 34).

---

## 4. Explicit disagreements with REVIEW-A/B/C

**REVIEW-A (DUPLICATE_AND_NOVELTY_AUDIT.md):**
1. **Cluster 34 (IDEA-0439 vs SUR-0075, verdict D "learn WHERE to mutate vs learn WHO survives — holds"):** TEAM-E2 upholds D but disagrees with the crispness of the one-liner. SUR-0075's homeostat also adapts mutation sharpness σ — a mutation-side parameter — so the pair overlaps on the mutation-adaptation side too, not only on selection/pressure. The surviving distinction is state-conditioned (0439) vs global-scalar (0075) mutation adaptation. Recommend family annotation `adaptive-mutation-parameter`; verdict unchanged.
2. **Cluster 40 family boundary (bisimulation/behavioral-equivalence = {02A-34, 02B-28, 10E-03, 09A-21}):** TEAM-E2 would extend the family annotation to include **SUR-0071** (quotients a model's state space under a behavioral-equivalence test with witness probing — closed-loop regulation equivalence instead of observational equivalence) and watchlist **SUR-0062** (equivalence-orbit algebra over compositions). Both remain DISTINCT mechanisms under the merge test, but REVIEW-A's "at most 3 distinct mechanisms" census for this family should be re-run with the tail included.
3. Otherwise no disagreements: TEAM-E2 verified REVIEW-A's clusters 34/35 against the full tail entries and confirms both "self-flagged; holds" rulings.

**REVIEW-B (PRIOR_ART_AND_NOVELTY_AUDIT.md):**
4. No direct disagreements: REVIEW-B's stratified sample (110 registry entries, seed 42) contains **none** of the 28 tail IDs (verified by grep over the report), so there is nothing to contradict. Two additive-credit suggestions in REVIEW-B's own style, for the Days 6–9 surplus sweep: (a) **SUR-0069** should cite the e-graphs / equality-saturation line (Detlefs et al. 2007; Willsey et al. 2021, "egg") beside DreamCoder/PGO/supercompilation — rewrite-completion over a versioned term store is that lineage's core; (b) **SUR-0081**'s fitting procedure (link dimensions fitted to prescribed path points) is classical kinematic/dimensional synthesis (Burmester lineage); Reuleaux [medium] gestures at it but the named-method credit should be explicit, exactly per REVIEW-B's MISSING-CREDIT convention. Both are additive omissions beside already-present citations, not concealment — consistent with REVIEW-B's 93.6%-honest finding.

**REVIEW-C (REVIEW-C_MATH_COST_AUDIT.md):**
5. **IDEA-0480:** TEAM-E2 independently re-checked TEAM-E's record against REVIEW-C's INCOHERENT verdict and the entry's sketch — concur fully (feedback-pulse routing undefined for feedforward graphs; write gate and delay update non-executable). HOLD with the routing question is the right disposition; the entry is outside the E2 tail so no re-audit was needed.
6. **Extension, not disagreement:** REVIEW-C's cross-cutting finding #1 (55/110 sampled entries have an undefined learning signal) extends with full force into the unsampled tail. TEAM-E2 adds five surplus IDs to that list — **SUR-0070** (distinguishability test defining V_env), **SUR-0073** (evidence-quality weight q_i in the lattice write), **SUR-0077** (receptor Δ-loss-potential estimator and interface-key training signal), **SUR-0083** (value function V(K) driving the spending policy), **SUR-0086** (the distinction-acquisition operator itself) — and recommends the same Days 6–9 gate: "is the supervision signal computable?" before elegance.
7. **No cost contradictions:** the tail's computational_hypothesis fields are unusually honest (2× overhead declared for SUR-0072; probing costs declared for SUR-0071/0087; census cost self-flagged for SUR-0084; the exponential searches in SUR-0081/0082/0086 self-acknowledged). TEAM-E2 found no tail entry whose claimed cost is load-bearingly false — the hidden costs recorded are search/oracle steps inside already-flagged figures, not omitted backward passes.

---

## 5. Weak spots of the registry in domains 9–10 (incl. tail)

1. **Undefined supervision signals (the REVIEW-C pattern, endemic in the tail).** Domain-9 agreement mechanisms and domain-10 cybernetic/biomimetic frames repeatedly rest on one unnamed estimator: distinguishability test (SUR-0070), evidence quality (SUR-0073), receptor potential + interface-key training (SUR-0077), knowledge value function (SUR-0083), disruption metric (SUR-0088), invariant construction (SUR-0066), feature map φ (SUR-0063). The frames are fine; the estimators are the inventions that don't exist yet.
2. **Domain 9 is a few templates in different clothes.** (i) agreement/consistency admission (SUR-0061, SUR-0065, plus registry admission-gating family REVIEW-A tagged); (ii) structure-transfer libraries with signature matching + outcome-refined gates (SUR-0063, SUR-0064, adjacent to TEAM-E's TOP100 IDEA-0404); (iii) algebra/symmetry induction from behavioral evidence (SUR-0062, SUR-0066; cf. REVIEW-A cluster 18). Sample complexity of the agreement/equivalence tests is never addressed anywhere in the domain.
3. **Domain 10: cybernetics-vocabulary family is frame-rich, algorithm-thin.** The Ashby trio + autopoiesis + second-order observer entries each operationalize a classic theorem, but each load-bearing operator (counterexample coverage, proposal biasing, closure-restoration search, observer/world identifiability) is unspecified or semi-decidable as written.
4. **Math-decorative naming risk in domain 10.** Physics/math frames (Szilard bits, Kempe linkages, catastrophe germs, Galois dualities, prions, transposons) supply the name while the update is a plain known procedure. SUR-0080 is the clearest case (the bit budget never enters the update; flip direction unjustified against the label); SUR-0081/0085/0086 stay honest by making the frame's distinctive prediction the falsification test. Domain 10's falsifiers are, to be fair, the sharpest in the registry (SUR-0087's steps-to-restabilize, SUR-0072's bias recovery, SUR-0085's hysteresis threshold gap).
5. **Biomimetic-mechanism family (10B) inherits its field's core weakness:** credit assignment for structural events (which copy, which edge, which jump) is resolved by randomness or delayed hindsight, and runaway dynamics are delegated to a second learned component (chaperone, homeostat) whose own quality is unverified.
6. **Growing-state audit applies across the tail:** orbit tables (SUR-0062), proof libraries (SUR-0063), critical-point tables (SUR-0084), wiring archives (SUR-0087) all grow with experience; only SUR-0069 (versioned IR with migration) has an explicit answer.

---

## 6. Honesty statement

Every entry in `data/slice_team_E.jsonl` was individually and fully read before verdict — 120 by TEAM-E (IDEA-0381…IDEA-0500 registry) and 28 by TEAM-E2 (SUR-0061…SUR-0088 surplus tail); the split is recorded here and reflected nowhere else (all records carry `reviewer: "TEAM-E"` per the work-unit instruction that TEAM-E's file be completed, not forked). TEAM-E2 read every field of all 28 tail entries, including exclusion_flags, failure_modes, and cheapest_falsification_test, and re-derived the domain-10 candidates' math where checkable (cusp bifurcation algebra verified; Szilard bit accounting checked against the update; Kempe rational-map fitting checked for input-correspondence). No entry was judged from its name or summary; no verdict was copied from REVIEW-A/B/C (the three verdicts that touch tail IDs were independently re-derived and are corroborated in §4). No quotas were applied; the 3/148 TOP100 rate and 0/28 tail REJECTED rate are what the tail's quality produced, not targets. TEAM-E's 120 pre-existing records were not modified (verified byte-identical by ID-order comparison against a pre-append snapshot). The final file was machine-validated: exactly 148 valid JSON lines; ID set identical to slice_team_E.jsonl; no duplicate IDs; every `mechanism_quote` a verbatim 10–25-word contiguous span of its entry's `core_insight`; all field values within the spec's allowed vocabularies; all word limits met; NOVEL never used; every HOLD carries one specific answerable question; every TOP100_CANDIDATE has all gates true and is Type A.

*— TEAM-E (records 1–120) and TEAM-E2 (records 121–148, report), work unit ckpt_20261202_213658_ist_wu3_full_audit_screening.*
