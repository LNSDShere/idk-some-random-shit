# TOP 30 — ADVERSARIAL REVIEW (WU3)

Three independent adversarial layers: TEAM-G (mathematical attack, 7 axes × 30 candidates), TEAM-H (cost re-derivation, 12 registry claims overturned), TEAM-L (final adjudication: collisions, demotions, falsification-test audit). This file is the synthesis; full narratives in AGENT_REPORTS/TEAM_G_MATH_ADVERSARY.md, TEAM_H_COST_ANALYSIS.md, TEAM_L_FINAL_ADVERSARIAL_REVIEW.md.

## 1. TEAM-G attack summary

- SURVIVES 2 (IDEA-0224, IDEA-0125) · NEEDS_REVISION 26 · FAILS 2.
- FAILS (fatal, as registered): **IDEA-0143** (write is Hebbian-in-undefined-v, not error-correcting; no (v − read(k)) term; budget-cap self-lock) and **IDEA-0246** (joint (W,m) fixed-point manifold lets the meta predictor absorb errors forever; registered falsification test passes while the model stays wrong). Both received identity-preserving [G-PATCH APPLIED] repairs in development and carry MATHEMATICAL_REVISION_REQUIRED with their registered flagship claims voided.
- 16 of the 26 NEEDS_REVISION findings were ≤3-line repairs (clamps, floors, sign fixes, guards); the rest changed mechanisms and were marked accordingly.

## 2. TEAM-H cost summary

- ADVANTAGE 9 · PARITY 9 · DISADVANTAGE 11 · COST_NOT_DERIVABLE 1 (IDEA-0394). These are TEAM-H's classifications against candidate-specific baselines, not a single universal benchmark.
- The headline estimates require these caveats:
  - IDEA-0181: 0.1–0.3× versus iterative SGD feature fitting; narrow integer-period task.
  - IDEA-0453: 0.2–0.5× only after a proposed hierarchical path/conjunction redesign; as registered, it remains MATHEMATICAL_REVISION_REQUIRED.
  - SUR-0021: 0.2–0.5× versus rehearsal, but 1.1–1.3× versus an unprotected plain write; not a general compute win.
  - IDEA-0391: 0.3–0.5× versus dense backprop, but a conventional diagonal-statistics tree can run O(d) per step and may be cheaper.
  - IDEA-0457: 0.3–0.6×, conditional on masked-only training converging.
- IDEA-0224 is exactly 1.0× versus backprop on its own architecture; it is also a confirmed prior-art collision. IDEA-0129 is parity because both branches still write. IDEA-0394 is not derivable from its registered specification.
- Most memory-management/interference-control mechanisms are additions to an unchanged trainer and cost 1.1–2.5× baseline.
- Overturned claims include: IDEA-0129 "write only when gate opens" (else-branch is a full O(d²) outer product every step); IDEA-0394 "one SAT call" (model counting is #P-hard); IDEA-0469 "no backward pass" (update is zero-drift noise and cannot learn as written); IDEA-0274 "overhead only at fronts" (front detection is O(N) per step).
- Every ratio is theoretical and baseline-specific; none is a measured speedup or evidence of general learning efficiency.

## 3. TEAM-L collision adjudications (rule stated in TOP_30_MATHEMATICAL_DEVELOPMENT.md header)

| ID | Ruling | Core reason |
|---|---|---|
| IDEA-0224 | CONFIRM_COLLISION (READY→PRIOR_ART_COLLISION) | L1-on-code + λ-annealing is a penalty-form parameterization of Kalman 1960 / Dreamer 2019 predict-correct; interaction "exactly published" (TEAM-F2a); H: exactly 1.0× vs own backprop |
| IDEA-0129 | CONFIRM_COLLISION (DEV-1a ruling confirmed) | adaptive-θ is a telemetry controller on the published RAN/Gated-DeltaNet error-gated write; write-sparing refuted by TEAM-H |
| IDEA-0394 | CONFIRM_COLLISION (MRR→PRIOR_ART_COLLISION) | constructed max-disagreement queries published (QBC 1992 / Angluin 1988 / CEGIS); DNF class + lazy constraints + weight budget are parameterizations |
| IDEA-0130 | DISTINCT_ENOUGH (keep MRR) | split algebra credited to online RPCA; utility-trained router + retrievable-exception semantics unclaimed |
| IDEA-0222 | DISTINCT_ENOUGH (keep READY) | τ recursion is equation-level ACI (credit mandatory); violation→weight-write gated by a rate-controlled band not retrieved in any parent |
| IDEA-0450 | DISTINCT_ENOUGH (keep MRR) | multiplicative gating credited to SGP 2023; damage-event→suppressor-population lifecycle is a new loop |

## 4. Demotions and verdict flow

- IDEA-0479: REJECTED by DEV-1a (measure-zero degeneracy: generic ratios fail every finite catalog; composition share → 0; only reuse-restoring redesign is published power-of-two quantization). Confirmed by TEAM-L.
- IDEA-0446: MATHEMATICAL_REVISION_REQUIRED kept, demoted from first-wave resources (deletion-biased forecaster even after shadow-mode patch; DISADVANTAGE cost 1.2–2.0×).
- IDEA-0143, IDEA-0246: G-PATCH applied; flagship behavioral claims inverted by the patches — patched economies are what a prototype would test.
- TEAM-K weak-admit list (IDEA-0357, 0364, SUR-0039, 0464, 0196, 0471): confirmed absent from the Top 30.

## 5. Final disposition (all 30)

| Rank | ID | Name | TEAM-L final |
|---|---|---|---|

| 1 | IDEA-0129 | Known-Item Suppressed Delta Writes | PRIOR_ART_COLLISION |
| 2 | IDEA-0183 | Prototype-Plus-Error-Archetype Codes | READY_FOR_PROTOTYPE |
| 3 | IDEA-0435 | Dormancy-Consolidation Memory States | READY_FOR_PROTOTYPE |
| 4 | IDEA-0453 | Combinatorial Patterning Code Growth | MATHEMATICAL_REVISION_REQUIRED |
| 5 | IDEA-0479 | Log-Ratio Gear Skill Composition | REJECTED |
| 6 | IDEA-0224 | Minimal-Correction World Models | PRIOR_ART_COLLISION |
| 7 | IDEA-0391 | Error-Anisotropy Prototype Fission Tree | MATHEMATICAL_REVISION_REQUIRED |
| 8 | IDEA-0130 | Gist-Exception Online Splitter | MATHEMATICAL_REVISION_REQUIRED |
| 9 | IDEA-0143 | Surprise-Bounded Reconsolidation | MATHEMATICAL_REVISION_REQUIRED |
| 10 | IDEA-0246 | Meta-Predicted Error Surprise | MATHEMATICAL_REVISION_REQUIRED |
| 11 | IDEA-0394 | Constructed-Counterexample DNF Growth | PRIOR_ART_COLLISION |
| 12 | IDEA-0395 | Calibration-Triggered Rule Specialization | READY_FOR_PROTOTYPE |
| 13 | IDEA-0405 | Concept-Permanence Retention Operator | READY_FOR_PROTOTYPE |
| 14 | IDEA-0446 | Anticipatory Apoptosis Viability Auction | MATHEMATICAL_REVISION_REQUIRED |
| 15 | IDEA-0447 | Effector Class Switching Memory | READY_FOR_PROTOTYPE |
| 16 | IDEA-0469 | Entropy-Budget Thermodynamic Learner | MATHEMATICAL_REVISION_REQUIRED |
| 17 | IDEA-0197 | Error-Driven Quotient Partition States | READY_FOR_PROTOTYPE |
| 18 | IDEA-0222 | Contract-Widening Predictive Coding | READY_FOR_PROTOTYPE |
| 19 | IDEA-0449 | Lineage-Committed Memory Lifetimes | MATHEMATICAL_REVISION_REQUIRED |
| 20 | IDEA-0450 | Regulatory T-Cell Interference Suppression | MATHEMATICAL_REVISION_REQUIRED |
| 21 | IDEA-0125 | Conflict-Controlled Replay Dosage | READY_FOR_PROTOTYPE |
| 22 | IDEA-0404 | Transfer-Criterion Schema Grammar Composition | READY_FOR_PROTOTYPE |
| 23 | IDEA-0457 | Cell-Lineage Differentiation Tree | READY_FOR_PROTOTYPE |
| 24 | SUR-0021 | Interference Pre-Compensation Writes | READY_FOR_PROTOTYPE |
| 25 | IDEA-0181 | Learned-Period Residue Embeddings | READY_FOR_PROTOTYPE |
| 26 | IDEA-0194 | p-Adic Carry Abstraction Events | READY_FOR_PROTOTYPE |
| 27 | IDEA-0274 | Interface-Front Rule Learning | READY_FOR_PROTOTYPE |
| 28 | IDEA-0454 | Wound Closure Self-Repair | READY_FOR_PROTOTYPE |
| 29 | IDEA-0402 | Learned Commutation License Algebra | READY_FOR_PROTOTYPE |
| 30 | IDEA-0399 | Probe-Then-Merge Behavior Grammar | READY_FOR_PROTOTYPE |

## 6. First experimental resources (TEAM-L, with abandonment evidence)


1. **IDEA-0274 — Interface-Front Rule Learning**: abandon if If front-local learning fails its own honest-fail design: front accuracy < 90% on the front-defined CA, OR the bulk-defined task reaches >= 90% (locality claim falsified), OR all-cells delta strictly dominates both - the interface gate is decorative and the mechanism has no unclaimed operational scope. Abandon.

2. **IDEA-0194 — p-Adic Carry Abstraction Events**: abandon if If the shuffled-digit-encoding control performs equal to the real encoding (carries fire under arbitrary relabeling), the carry abstraction is encoding-blind decoration over hierarchical counting - abandon. Also abandon if carries fire without >= +5 points parent-level held-out accuracy over the no-carry ablation.

3. **IDEA-0181 — Learned-Period Residue Embeddings**: abandon if If adopted modulus sets differ from {7,24} on >= 4/10 seeds, or extrapolation NLL fails to beat the learned-phase sinusoidal baseline despite the 0.1-0.3x cost - residue discovery adds nothing over Time2Vec-style learned periodic embeddings. Abandon.

4. **SUR-0021 — Interference Pre-Compensation Writes**: abandon if If compensated max readout drift exceeds plain-write drift at pairwise coherence c_bar = 0.5, or untracked cascade drift exceeds the delta_max*kappa_max budget - pre-compensation cannot satisfy its own joint tolerance objective under dense coupling and rehearsal remains the only protection that works. Abandon.

5. **IDEA-0405 — Concept-Permanence Retention Operator**: abandon if If the learned permanence policy shows no advantage over LRU/LFU at equal slots under heavy-tailed heterogeneous gaps (its only claimed win regime; under exponential gaps LRU is near-optimal and parity is the expected null) - the operator is a re-parameterized recency/frequency heuristic. Abandon.

6. **IDEA-0395 — Calibration-Triggered Rule Specialization**: abandon if If adaptation lag after the planted subpopulation shift exceeds CN2's next re-induction point, or the shifted region does not recover within 2*n_w examples - calibration-triggered specialization is slower than periodic batch re-induction it prices itself against. Abandon.

7. **IDEA-0197 — Error-Driven Quotient Partition States**: abandon if If ARI plateaus below 0.5 against the known latent partition, or merge events never undo a bad split (no-merge ablation parity), or merge recovery rate is below chance - the quotient-refinement dynamics add nothing over a Hoeffding tree. Abandon.

8. **IDEA-0125 — Conflict-Controlled Replay Dosage**: abandon if If the controller fails to cut mean forgetting >= 20% relative vs fixed-replay-at-matched-compute on >= 4/5 seeds at equal new-task accuracy, or the gain bandit shows no preference structure - feedback dosage control is disconfirmed and fixed replay ratios suffice. Abandon.


Queue next: IDEA-0130, IDEA-0222 (after credit scoping / numeric-margin pre-registration).
