# TEAM-K — Independent Ranking (MASTER DIRECTIVE 2, Task 8-k)

**Work unit:** `ckpt_20261202_213658_ist_wu3_full_audit_screening` — **Reviewer:** TEAM-K (independent ranker; no access to any lead-researcher preliminary rankings or scores).

**Inputs used:** `data/K_compact_index.jsonl` (408 candidates, read end-to-end for the space map and the promotion pass) and `data/K_ranking_subset.jsonl` (180 Type-A CLEAN records, full fields).

## 1. Rubric statement

Each of the 180 records was scored independently on 7 criteria with integer 1–5, applied consistently across the whole subset (processed in 12 chunks of 15 after reading the full index):

| Criterion | Weight | What TEAM-K's 5 / 3 / 1 mean |
|---|---|---|
| novel_interaction | 0.20 | 5 = interaction type absent from the cited prior-art family; 3 = known interactions recombined with one real twist; 1 = renamed known mechanism. |
| learnability | 0.20 | 5 = complete acquisition loop with an explicit error/surprise signal and convergence story; 3 = plausible loop with identified gaps; 1 = no operable rule (bare activity product). |
| math_coherence | 0.15 | 5 = well-posed, checkable quantities; 3 = coherent but with underspecified operators; 1 = decorative symbols restating the prose. |
| generalization | 0.15 | 5 = principle applicable across domains; 3 = a class of problems; 1 = trick tied to one representation type. |
| efficiency | 0.15 | 5 = clearly cheaper than the alternative it displaces; 3 = comparable; 1 = heavy probes/audits/eigendecompositions per step. |
| retention_memory | 0.10 | 5 = explicit consolidation/retention mechanism; 3 = partial or implicit; 1 = none or destructive. |
| falsifiability | 0.05 | 5 = cheap decisive test with named observables/numbers; 3 = slow or ambiguous test; 1 = unfalsifiable as written. |

**Weighted score:** `0.20*novel + 0.20*learn + 0.15*math + 0.15*gen + 0.15*eff + 0.10*ret + 0.05*fals`.

**Exclusion test applied while scoring:** a mechanism that is the product of two bare activities with no error/surprise factor was to be scored as a disqualifying signal (driven to low learnability/novelty). No subset record was fully bare — all 180 carry some error-driven quantity — but several lean on assumed machinery (see §5).

**Tie-breaking** (for total ordering in `team_k_ranking.json`): weighted desc, then sum of the seven integers, then novel, learn, math, gen, eff, ret, fals, then idea_id.

## 2. Top 30 (with justifications)

| # | idea_id | Name | Weighted | Justification |
|---|---|---|---|---|
| 1 | IDEA-0405 | Concept-Permanence Retention Operator | 4.00 | Retention becomes a learned operator trained on (absence-gap, utility-at-return) events - a complete, cheap promote/revoke loop that IS a memory policy, with the cleanest falsification design in the subset. |
| 2 | IDEA-0449 | Lineage-Committed Memory Lifetimes | 3.85 | Solved problems are committed to cost-profiled stores (effector/memory/plasma) by an outcome-trained commitment network - memory allocation becomes a learnable lifecycle with an explicit total-cost test. |
| 3 | IDEA-0186 | Growth-Tested Sufficient Statistics | 3.80 | Exponential-family state diagnoses itself: closed-form updates, score-test statistic recruitment, retirement of dead parameters - statistically grounded, cheap, and the detection/false-recruit test is decisive. |
| 4 | IDEA-0130 | Gist-Exception Online Splitter | 3.70 | Online L+S split with a router threshold learned from downstream utility keeps the bulk predictable and exceptions sharp at RLS-level cost; crisp 95/5 low-rank-plus-anomaly test. |
| 5 | IDEA-0246 | Meta-Predicted Error Surprise | 3.70 | Surprise redefined as unpredictability of the error itself by a learned meta-model, so habituated biases stop teaching - a genuinely new gate with a decisive bias-injection/removal test. |
| 6 | IDEA-0451 | Validated Tolerance Non-Response Learning | 3.60 | Learned NOT-learning: persistent, generatively validated non-response signatures remove irrelevant inputs from future learning, trading bounded risk for large compute savings. |
| 7 | IDEA-0435 | Dormancy-Consolidation Memory States | 3.60 | Learned dormancy with cue-armed reactivation gives near-zero-cost retention without replay or retraining; policy trained on future-utility statistics, judged against LRU at fixed memory. |
| 8 | IDEA-0395 | Calibration-Triggered Rule Specialization | 3.60 | Rules carry conjugate posteriors and specialize only on calibration drift - structure change gets a principled statistical trigger with an adaptation-lag falsification. |
| 9 | IDEA-0243 | Fallibility-Aware Self-Distillation | 3.60 | Student predicts the teacher's future error and later uses it as a trust weight - distills calibrated reliability rather than only representations, at the cost of one small head. |
| 10 | IDEA-0400 | Composition-Failure Type Lattice Induction | 3.60 | The is-a lattice is induced from the learner's own composition failures under a success-preservation constraint - structural error signal, cheap growth, clean pre-emption test. |
| 11 | IDEA-0402 | Learned Commutation License Algebra | 3.60 | Order-invariance licenses with context guards are the learnable unit of algebra; evidence accumulates, counterexamples demote - an induced rewrite system tested by planted commuting pairs. |
| 12 | IDEA-0043 | Trace-Vault Offline Local Solves | 3.55 | Standing staleness-weighted local ridge solves on idle cycles, installed only when a live probe confirms improvement - well-specified reuse of idle compute with a drift benchmark. |
| 13 | IDEA-0197 | Error-Driven Quotient Partition States | 3.55 | Partition refinement/merge driven by outcome purity and KL-agreement tests - a complete online state-abstraction loop grown from raw streams, verified by ARI against planted classes. |
| 14 | IDEA-0084 | Residual-Grown Koopman Eigenbasis | 3.50 | Spectral completion is the only learning event: frozen-on-admission eigenfunctions with residual-gated growth; the admission-count test on a two-timescale oscillator is unusually decisive. |
| 15 | IDEA-0409 | Counterfactual-Validated Behavior Distillation | 3.50 | Explicit rules are promoted only on interventional agreement, not fit - distillation becomes causal validation with a spurious-pass-rate falsification. |
| 16 | IDEA-0274 | Interface-Front Rule Learning | 3.50 | Learning fires only at interface fronts where a rule's consequences are observable, and the falsification honestly demands failure on bulk transforms - mechanistic specificity you can check. |
| 17 | IDEA-0322 | Fisher-Scaled Local Plasticity | 3.50 | A continuously updated Fisher proxy scales per-parameter plasticity with drift-triggered anchoring - one line of math integrating optimization and consolidation, cheap and testable. |
| 18 | IDEA-0227 | Codebook-Bounded Positive Prediction | 3.50 | Predictive-information learning without negatives via a co-evolving codebook whose cross-entropy MI is directly computable - cheap, simple, sharp information-recovery test. |
| 19 | IDEA-0224 | Minimal-Correction World Models | 3.45 | Observations enter only as explicitly penalized corrections, forcing the transition model to internalize dynamics; the correction stream is a legible learning-focus signal (wind-spike test). |
| 20 | IDEA-0399 | Probe-Then-Merge Behavior Grammar | 3.45 | Grammar growth is driven by designed probe actions whose outcomes select among candidate merges - the environment becomes the oracle, tested by steps-to-convergence. |
| 21 | IDEA-0285 | Controlled Sparse-Observable Operator Library | 3.40 | Residual-gated observable dictionary growth with regime changes as sparse operator-support edits - a self-extending Koopman/SINDy library with a mid-episode regime test. |
| 22 | IDEA-0326 | Conditional-Independence Discovery Learning | 3.40 | Conditional-independence tests are atomic knowledge events that re-parameterize the forward computation; principled GCM trigger, timestamped graph events, graph-F1 falsification. |
| 23 | SUR-0008 | Surprise-Checkpointed Sensitivity Store | 3.40 | Event-driven piecewise-constant eligibility with error-integral stitching is a real memory-compaction scheme over e-prop, tested at equal memory on sparse-event tasks. |
| 24 | IDEA-0183 | Prototype-Plus-Error-Archetype Codes | 3.40 | Recurring residuals become reusable corrective concepts (archetypes) rather than stored items - cheap per-class taxonomy with known-confusion-mode recovery. |
| 25 | IDEA-0207 | Recurrence-Grown Substitution Part Codes | 3.40 | Grammar induction whose rules are admitted by outcome predictiveness, not frequency - compression becomes a live predictive representation (planted-motif vs decoy test). |
| 26 | IDEA-0466 | Novelty-Trophic Pruning Schedule | 3.40 | Connections survive on recent novelty credit, not magnitude - preserves adaptive capacity over habit strength, tested by adaptation speed after pruning. |
| 27 | IDEA-0280 | Proximal-Term Monotone Knowledge Addition | 3.35 | Knowledge acquisition = adding frozen monotone operator terms with certified-unique composite fixed points - forgetting is structurally impossible; tested on permuted-MNIST. |
| 28 | IDEA-0454 | Wound Closure Self-Repair | 3.35 | Damage triggers rim-organized migration and duplication restoring coverage without any data replay - repair as retention, with a 30%-deletion error-bound test. |
| 29 | IDEA-0109 | Audited Offline Restructuring Passes | 3.35 | Offline passes restructure the store via audited structural edits rather than replaying samples - a distinct consolidation channel with a size-cut/degradation test. |
| 30 | IDEA-0175 | Append-Only Residual Concept Codebook | 3.35 | Codewords frozen at birth make interference impossible by construction; monotone concept growth traded against revision correctness, tested by NMI parity with online k-means. |

## 3. Top 10 one-liners (for the record)

1. **IDEA-0405 — Concept-Permanence Retention Operator** (4.00): Retention becomes a learned operator trained on (absence-gap, utility-at-return) events - a complete, cheap promote/revoke loop that IS a memory policy, with the cleanest falsification design in the subset.
2. **IDEA-0449 — Lineage-Committed Memory Lifetimes** (3.85): Solved problems are committed to cost-profiled stores (effector/memory/plasma) by an outcome-trained commitment network - memory allocation becomes a learnable lifecycle with an explicit total-cost test.
3. **IDEA-0186 — Growth-Tested Sufficient Statistics** (3.80): Exponential-family state diagnoses itself: closed-form updates, score-test statistic recruitment, retirement of dead parameters - statistically grounded, cheap, and the detection/false-recruit test is decisive.
4. **IDEA-0130 — Gist-Exception Online Splitter** (3.70): Online L+S split with a router threshold learned from downstream utility keeps the bulk predictable and exceptions sharp at RLS-level cost; crisp 95/5 low-rank-plus-anomaly test.
5. **IDEA-0246 — Meta-Predicted Error Surprise** (3.70): Surprise redefined as unpredictability of the error itself by a learned meta-model, so habituated biases stop teaching - a genuinely new gate with a decisive bias-injection/removal test.
6. **IDEA-0451 — Validated Tolerance Non-Response Learning** (3.60): Learned NOT-learning: persistent, generatively validated non-response signatures remove irrelevant inputs from future learning, trading bounded risk for large compute savings.
7. **IDEA-0435 — Dormancy-Consolidation Memory States** (3.60): Learned dormancy with cue-armed reactivation gives near-zero-cost retention without replay or retraining; policy trained on future-utility statistics, judged against LRU at fixed memory.
8. **IDEA-0395 — Calibration-Triggered Rule Specialization** (3.60): Rules carry conjugate posteriors and specialize only on calibration drift - structure change gets a principled statistical trigger with an adaptation-lag falsification.
9. **IDEA-0243 — Fallibility-Aware Self-Distillation** (3.60): Student predicts the teacher's future error and later uses it as a trust weight - distills calibrated reliability rather than only representations, at the cost of one small head.
10. **IDEA-0400 — Composition-Failure Type Lattice Induction** (3.60): The is-a lattice is induced from the learner's own composition failures under a success-preservation constraint - structural error signal, cheap growth, clean pre-emption test.

## 4. Aggregate observations

Score distribution: weighted mean 3.05, median 3.05, min 2.10, max 4.00 over 180 records. The mass sits in 2.8–3.4; only three mechanisms broke 3.8, all of them complete acquisition loops on memory/statistics objects.

**Mechanism families dominating my top 30** (my own grouping of the 30):
- **Learned memory/retention policies (7):** IDEA-0405, IDEA-0449, IDEA-0435, IDEA-0130, IDEA-0280, IDEA-0454, IDEA-0175 — promote/revoke/dormancy/split/append rules trained on realized utility or error events. This family scores highest because the learning signal (realized downstream utility) is cheap, complete, and honestly falsifiable.
- **Error/surprise-gated plasticity and credit (5):** IDEA-0246, IDEA-0243, IDEA-0322, IDEA-0043, SUR-0008 — gates, traces, and offline solves driven by measured error statistics.
- **Failure-driven structure growth (7):** IDEA-0400, IDEA-0402, IDEA-0395, IDEA-0207, IDEA-0183, IDEA-0197, IDEA-0326 — discrete structures (lattices, grammars, partitions, CI graphs) that grow at statistically certified failure/ambiguity events.
- **Validation/audit gates (4):** IDEA-0409, IDEA-0109, IDEA-0451, IDEA-0274 — promotion, restructuring, non-response, or learning permission granted only after an explicit audit.
- **Model-side prediction interactions (5):** IDEA-0227, IDEA-0224, IDEA-0399, IDEA-0084, IDEA-0285 — codebooks, corrections-as-input, probe actions, spectral completion.
- **Self-diagnosing statistics / novelty-pruning (2):** IDEA-0186, IDEA-0466 — goodness-of-fit recruitment of state variables; novelty-credit survival of connections.

**Domain representation vs the 180-record subset (share in my top 30 vs share in subset):**
- **Over-represented in my top 30:** Concept formation & compositional learning (6/30 = 20% vs 12% in subset); Unconventional directions (5/30 = 17% vs 21% — but these 5 are the memory-lifecycle ones, not the metaphor-heavy ones); Dynamical systems (3/30 = 10% vs 4%).
- **Under-represented:** Alternative optimization mechanisms — 10 records in subset, **1** in my top 100, **0** in my top 30. In my rubric most 'alternative optimizer' entries are schedules/rebrandings of known geometry (hypergradients, mirror maps, saddle games) with weak learning-loop novelty. Alternative credit assignment is also weak: 18 in subset → 5 in top 100 → 2 in top 30; several read as learned-optimizer variants with expensive probe loops.
- Prediction-based learning, Representation learning, and Fundamentally different learning mechanisms are close to proportional (24/24/13 → 12/15/6 in top 100).

**Cross-cutting pattern:** the top of my list is dominated by mechanisms whose learning signal is *realized outcome* or *measured error* consumed by a *discrete decision* (promote, revoke, split, install, sleep). Mechanisms whose signal is a *proxy heuristic* (usage counts alone, novelty alone, activity alone) or whose math is a metaphor transport (thermodynamic bounds, catastrophes, gauge fields) cluster in the lower half. Falsification-test quality tracked rank surprisingly tightly: 22 of my top 30 have a named-observable, named-threshold test.

## 5. Honesty notes — records I believe the gates admitted too generously

All are CLEAN Type A and were ranked (mandate: rank all 180), but several sit at the bottom of my list because their acquisition loop assumes the hard part or applies a physical theorem outside its domain of validity:

| idea_id | Weighted (rank) | Concern |
|---|---|---|
| IDEA-0357 | 2.10 (#180) | Hypergradient + per-coordinate gains = known variant; the 'a' update sums over all past steps untruncated — incoherent as an online rule. Weakest admit in the subset. |
| IDEA-0364 | 2.20 (#179) | Saddle game over 'gradient-signal quality' has no stability story; PARTIAL learn mechanism; likely reduces to noise injection (its own falsification says so). |
| SUR-0039 | 2.25 (#178) | Stable-manifold shooting assumes the flow field F with concept fixed points is already fit — that IS the learning problem; boundary-value reframing is decorative without it. |
| IDEA-0464 | 2.40 (#177) | Lamarckian bottleneck requires per-component counterfactual removal evaluations at reproduction — cost and definition glossed. |
| IDEA-0196 | 2.45 (#176) | Sheaf-cocycle obstruction trigger references a cross-team rule ('TEAM04B-03') as its update law; growth trigger is crisp but the learning rule is a citation, not a mechanism. |
| IDEA-0471 | 2.55 (#170) | Thermodynamic uncertainty relation applies to steady-state Markov processes, not SGD steps; the dissipation proxy ||dθ||²/τ is ad hoc; team flagged PARTIAL — agree. |
| IDEA-0481 | 2.50 (#172) | Eigenmode filters need an eigendecomposition per structural edit and the spring-to-mode coupling map r(l) is undefined — efficiency claim inverted. |
| IDEA-0345 | 2.50 (#173) | Learning the Bregman generator needs differentiating through the argmin (implicit diff) — unaddressed; record honestly flags POTENTIALLY_DISTINCT, but the loop is not operable as written. |
| IDEA-0190 | 2.50 (#174) | Swap tests operate on stored state pairs but nothing explains how the representations to swap form — PARTIAL is right; without that, learnability fails. |
| IDEA-0436 | 2.50 (#175) | Allelopathic field: actual parameter learning is one vague clause ('parameter drift toward local residual reduction'); the diffusive medium is decoration around NCL. |

None of these violated the exclusion test outright (each has *some* error-driven quantity), so none was disqualified — but if the gates ever re-run, these ten are my candidates for re-examination.

## 6. Promotion flags (coverage check against the 408-candidate index)

Ten candidates OUTSIDE the 180-record subset whose name + 30-word insight suggests they should compete with my top 30. All ten belong to families where my top 30 is strong; their absence looks like selection coverage gaps, not quality:

| idea_id | Reason |
|---|---|
| IDEA-0155 | Ablation-Measured Utility Retention: measures each memory item's importance by realized ablation effects rather than predicting it - the direct rival to my #1 (IDEA-0405's predicted permanence) and to the whole learned-retention cluster; outside the subset it should have competed for top-30. |
| IDEA-0136 | Reuse-Fit Class Decay Curves: forgetting as compression along learned per-class decay curves collapsing into centroids - same memory-economics family as my #2/#7 (lineage lifetimes, dormancy); a full lifecycle policy in 30 words. |
| IDEA-0141 | Hindsight-Tuned Gist Budget: a fixed bit budget split between durable gist and perishable details, tuned from hindsight utility - peer competitor to IDEA-0130 (#4) on learned memory-budget allocation. |
| IDEA-0158 | Age-Stratified Resolution Cascade: items re-encoded into coarser summaries as they age by learned residual usefulness - same retention-vs-compute trade as my #7, likely a top-30 peer. |
| IDEA-0072 | MDL Event-Gated Structure Growth: every structural event (split/merge/add/delete) scored by exact two-part codelength - the natural rival to the structure-growth entries in my top 30 (IDEA-0400, IDEA-0407 family). |
| IDEA-0063 | Parse-Failure Grammar Growth: parse failures force rule creation at the failure site; ambiguity drives merges - a structural-failure learning signal parallel to IDEA-0207 (#25) and IDEA-0400 (#10). |
| IDEA-0085 | Learned Operator Composition Algebra: a learned composition law synthesizes composite operators on demand - competes directly with IDEA-0402 (#11) on learned algebraic composition knowledge. |
| IDEA-0088 | Counterexample-Grown Constraint Set: knowledge is a constraint set grown exclusively from solver counterexamples - the constraint-growth counterpart of IDEA-0400's failure-driven lattice; deserves comparison. |
| IDEA-0238 | Granger-Gated Structure Growth: Granger-style causal statistics add/prune unit connections - a statistically principled structural trigger rivaling IDEA-0326 (#22) and IDEA-0384. |
| IDEA-0344 | Lazy Dual-Averaging Consolidation: sparse per-example evidence accumulates in a dual accumulator with occasional closed-form master solves - lazy-consolidation mechanism adjacent to my #12 (Trace-Vault offline solves). |

**Pattern in the flags:** 4/10 are memory/retention policies (IDEA-0155, IDEA-0136, IDEA-0141, IDEA-0158), 4/10 are failure- or statistics-gated structure growth (IDEA-0072, IDEA-0063, IDEA-0088, IDEA-0238), 2/10 are composition/consolidation mechanisms (IDEA-0085, IDEA-0344). My top-30's dominant families are exactly where the subset looks thinnest relative to the index — the strongest signal that the 8 gates under-sampled the memory-lifecycle and failure-driven-structure families.

## 7. Files

- `data/team_k_ranking.json` — 180 scored records (sorted by weighted desc), `k_top100` (ids in order), `k_top30` (with justifications), 10 promotion flags, reviewer TEAM-K.
- `AGENT_REPORTS/TEAM_K_INDEPENDENT_RANKING.md` — this report.

*TEAM-K scored every record on what is written, not on how impressive the vocabulary sounded; decorative math was scored math_coherence ≤ 2 wherever the equations restated the prose without defining a checkable quantity.*
