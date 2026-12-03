# TEAM-C REPORT — Full audit of domains 5 + 6 (96 entries)

Work unit: `ckpt_20261202_213658_ist_wu3_full_audit_screening`. Slice: `data/slice_team_C.jsonl` (80 registry IDEA-0221..IDEA-0300 + 16 surplus SUR-0029..SUR-0044). Output: `data/audit_team_C.jsonl` (96 records, one per entry). Validation script: passed 96/96 (line count, JSON validity, exact ID-set match, no dups, verbatim-quote check with whitespace normalization only, gate/score/decision type checks, reviewer = TEAM-C).

## 1. Coverage

Per decision:

| decision | count |
|---|---|
| TOP100_CANDIDATE | 7 (IDEA-0221, 0222, 0224, 0235, 0237, 0246, 0274) |
| SUPPORTING_POOL | 85 |
| REJECTED | 3 (IDEA-0239, 0269, 0282) |
| HOLD | 1 (IDEA-0241) |

Per math_coherence: COHERENT 31, NEEDS_DEVELOPMENT 65, INCOHERENT 0, CANNOT_LEARN 0.

Per prior_art_label: COMBINATION 71, KNOWN_VARIANT 24, KNOWN 1, POTENTIALLY_DISTINCT 0, UNCERTAIN 0. (NOVEL never used.)

Per exclusion_verdict: CLEAN 94, FLAG 1 (IDEA-0241, external-retrieval dependence of the only learning signal), VIOLATION 1 (IDEA-0269, hebbian-only write rule).

Other distributions: is_learning_mechanism YES 73 / PARTIAL 23 / NO 0; retention ADEQUATE 93 / WEAK 3; generalization PLAUSIBLE 86 / SPECULATIVE 10. Mean scores (1–5): novel_interaction 2.71, learnability 2.81, math_coherence 3.32, generalization 2.86, efficiency 2.88, retention_memory 3.08, falsifiability 4.09.

The 7 TOP100_CANDIDATES are all Type A, all-gates-true, COMBINATION-grade novelty or better, math ≥ 4, falsifiability ≥ 4, with costs honestly stated. Type B entries (12: 0257–0260, 0295–0300, SUR-0043/0044) were capped at SUPPORTING_POOL per spec.

## 2. Top 15 entries

1. **IDEA-0221** Metric-Whitened Predictive Coding — full learned error-covariance metric replacing scalar precision in PC; the most cost-honest entry REVIEW-C sampled; sharp falsification.
2. **IDEA-0222** Contract-Widening Predictive Coding — tolerance width as a self-calibrating Robbins-Monro variable doubling as the plasticity gate; genuinely new gating element.
3. **IDEA-0224** Minimal-Correction World Models — correction magnitude as the learning-focus signal; coherent sketch; regime-shift falsification is decisive.
4. **IDEA-0235** Bit-Savings Write Gate — per-sample measured (counterfactual) held-out bit savings as the write trigger; closes the MDL-to-plasticity loop; honest two-pass cost.
5. **IDEA-0237** Twin-Pair Intervention Prediction — dedicated difference head trained on minimal-perturbation twins acquires local causal sensitivities; decisive known-SCM test.
6. **IDEA-0246** Meta-Predicted Error Surprise — error-of-error (learned per-unit error forecaster) as the write gate; genuinely new plasticity statistic; decisive bias-injection test.
7. **IDEA-0274** Interface-Front Rule Learning — rule entries learn only at interface cells where consequences are observable; honest scope, O(F) cost, unusually honest two-ground-truth falsification.
8. **IDEA-0278** Finite-Time Nudge Learning — SNR-adapted truncation horizon for EqProp-family contrast; different computational regime from 0263 (siding with REVIEW-A); strong wall-clock-to-accuracy test.
9. **IDEA-0245** Omission-Trained Predictive Routing — router learns from consequences of what it did NOT run via event-based counterfactual replay; fresh credit mechanism, calibration bias acknowledged.
10. **IDEA-0252** Learned-Law Constrained Prediction — discovered conservation functionals fed back as online constraints with authority management; pseudo-law risk acknowledged and testable.
11. **IDEA-0253** Sensor-World Residual Attribution — learned gate splits residuals between world and instrument models; decisive drifting-sensor-with-redundant-sensor test.
12. **IDEA-0248** Foresighted Failure Metacognition — pre-outcome failure prediction drives sample weighting, escalation and abstention; failure map as durable self-knowledge.
13. **IDEA-0255** Transformation-Dictionary Stream Prediction — transformation-level knowledge over a learned operator dictionary; coherent but LASSO refit cost magnitude understated (REVIEW-C).
14. **IDEA-0261** Surprise-Gated Reservoir Growth — novelty-gated growth of untrained recurrent dynamics under frozen readout; increment on credited GWR lineage but clean and testable.
15. **IDEA-0264** Solver-History Code Equilibrium Models — Anderson/DEQ solver trajectory as a second learned code channel; coherent, cheap, but the core learning remains standard DEQ.

## 3. Duplicate pairs / clusters found inside this slice

- **IDEA-0227 vs IDEA-0244 (B, REVIEW-A missed):** both learn a discretized "vocabulary of futures" online (VQ codebook vs streaming k-means) and train a context→future-identity predictor whose target vocabulary co-evolves. Same signal×target×co-evolution shape; payload differs (MI accounting vs regime entropy). Recommend family annotation `family:future-vocabulary`.
- **Gated-plasticity quartet 0222 / 0232 / 0246 / 0247 (family):** all gate plasticity by a statistic of the system's own errors (violation-rate-controlled tolerance; calibrated variance; error-of-error forecaster; population copula density). The gate statistics are genuinely different objects (hence 4 distinct mechanisms), but this surface is over-fragmentation-prone; REVIEW-A's write-gating family list (03A/03B/05-26/06A-10/07-46/10A-08) does not cover it.
- **Self-distillation family 0225 / 0243 / SUR-0033 (confirmed, self-flagged in 0243's notes):** mutual teaching by rolling-error arbitration; BYOL + teacher-error prediction; cross-space (continuous↔discrete) bridge. Distinct interactions, one family.
- **IDEA-0263 vs IDEA-0278 (EqProp cluster 49):** see §4.3 — kept separate, agreeing with REVIEW-A.
- **IDEA-0273 vs IDEA-0274 (CA rule learning):** same substrate, disjoint learning signals (macro-statistic finite differences vs interface-front mismatch); both self-kept; confirmed distinct.
- **IDEA-0235 vs IDEA-0240 (codelength family):** per-sample write gate vs global prequential contract; distinct mechanisms, same MDL family (matches REVIEW-A's family list).
- **IDEA-0292 vs SUR-0037 (hybrid/discrete-structure learning):** residual-triggered guard-reset events vs regime flows + selector automaton; adjacent (SUR-0037's own notes point at 0292), distinct objects; annotate.
- **SUR-0038 vs SUR-0044 (parameters-as-medium):** chemical dopant parameter field vs learned excitability wave field — same "the substrate is the learned parameter" motif under different physics.
- **Contraction/metric trio 0279 / 0289 / 0291 (+ SUR-0043 loosely):** consistent with REVIEW-A cluster 50's "distinct, one family" reading.

## 4. Disagreements with the Days 1–5 reviewers

1. **IDEA-0239 (vs REVIEW-A):** I *agree* the DISGUISED_RENAMING flag is correct (W=H(S) one-pass deployment is CNP/ANP-class amortization; the entry's own contrast set — MAML/TTT/hypernetworks — is exactly the wrong neighborhood), but I go further than REVIEW-A's "prior-art credit fix": under this spec's G8 rule the record is REJECTED. REVIEW-B did not close this gap; I record CNP/ANP as prior_art_closest.
2. **IDEA-0282 (vs REVIEW-A):** I agree the sketch is the normalized MRAC Lyapunov law verbatim, but REVIEW-A recommends "keep as Type A with the repurposing made explicit". Under this spec, KNOWN restatement forces G8 false ⇒ REJECTED. The repurposing claim (reference model as representation spec) does not change the update interaction.
3. **IDEA-0269 (vs REVIEW-C):** I agree with REVIEW-C that the hebbian-only flag applies and record VIOLATION (stronger than "flag"): the central binding store updates as x_i·x_j with a phase-lock gate that is coherence, not a derived error/surprise factor — forbidden storage per Directive §4.D(a). REJECTED.
4. **IDEA-0241 (vs REVIEW-C):** agree on both points (the only learning signal is defined relative to a retrieval store; O(store×items) label cost is the real cost). I record FLAG (not full VIOLATION — retrieval is the measurement instrument for the signal, a partial dependence) and decision HOLD with the specific flip question: whether training-time-only retrieval dependence in the label estimator is acceptable to the exclusion auditor.
5. **EqProp cluster 49 (IDEA-0263 vs 0278, vs TEAM-06A self-assessment; engaging the flag):** I side with REVIEW-A against TEAM-06A's preferred merge of 06A-22 into 06A-04. The shared base is the two-phase contrastive equation, but the new interactions are disjoint (stochastic internal clamps to free-phase values, converging, vs learned SNR-selected truncation horizon, never converging), the cost regimes differ (full relaxation vs 2·t* truncated), and the failure modes differ (contrastive-estimate bias vs truncation bias). Keeping both is correct; annotate `family:eqprop-implicit-depth` with 0264 and 0280.
6. **IDEA-0242 (vs REVIEW-B's no-miss sweep):** the sweep found no uncredited mandatory-mechanism collisions, but 0242's `closest_prior_art` cites FNO/LDS/LPC and misses the actual closest lineage — frequency-domain LMS / subband adaptive filtering (Ferrara, 1980s), which is precisely per-bin adaptive gains with per-band rates. I record KNOWN_VARIANT with that lineage; this is a prior-art credit gap REVIEW-B's keyword sweep missed.
7. **IDEA-0255 (vs REVIEW-C):** agree with the hidden-cost verdict (inner-solve iterations + unbounded code log); I additionally note the entry omits the SINDy (Brunton et al. 2016) citation, which is the closest composition for sparse operator-code fitting.
8. **IDEA-0267 (vs REVIEW-C):** agree (n× forwards or degenerate variance statistic). I score efficiency 1 and note the non-degenerate version is the only one carrying the claimed novelty, making the entry effectively decorative as written.
9. **Clusters 46–48 and 50 of REVIEW-A (0250 vs 0224/0225; 0249 vs 0226; 0228 vs 0229; 0255 vs 0260; 0279/0291/0289):** I independently confirm the "distinct, hold" verdicts; no disagreements there.

## 5. Weak spots of the registry in domains 5 and 6

- **Gated-plasticity over-fragmentation in D5:** 0222/0232/0246/0247 (plus 0241, 0248's weighting, 0245's routing) all instantiate "a statistic of the learner's own errors decides where writes happen". Only the gate statistic differs; three of the four need the same textbook fix (calibration-stability analysis).
- **Metaphor-first D6 substrates:** ~20 entries (0265–0277, 0288, 0292, SUR-0038/0039/0040/0041/0042/0044) specify a physics metaphor precisely but leave the *estimator* (the thing that makes it learnable) undefined: surrogate, direction pool, perturbation source, refit schedule, or credit attribution. REVIEW-C's cross-cutting finding #1 ("the weakest point is estimator definitions") is fully confirmed in my slice: 65/96 entries are NEEDS_DEVELOPMENT, and in nearly every case the gap is the supervision/attribution estimator, not the notation.
- **Cost-omission pattern:** repeated underestimation of *iteration factors* and *refit schedules* (0255 LASSO iterations, 0262 ridge refits between delay blocks, 0285 per-segment LASSO, 0287 rare-event rate estimation, 0265 K·T probes, 0267 n× susceptibility forwards). CH fields state the dominant term but omit the multiplicative constant that decides feasibility.
- **"Certified/guaranteed" overclaim pattern:** 0279 (local Lipschitz estimates cannot certify global contraction), 0280 (sampled monotonicity checks ≠ certification), 0291 (piecewise damped field's contraction unproven), 0300 (short-episode certificates). Four entries sell guarantees their own failure_modes retract.
- **Type B entries are honest but thin:** all 12 Type B entries are SUPPORTING_POOL at best; several (0295, 0297, 0298) are variants of standard practice (homeostatic servo, learned collision models, residual-ratio halting) whose notes admit the novelty is a framing.

## 6. Honesty statement

Every one of the 96 entries in my slice was individually read in full (all 26 entry fields per entry, dumped in 8 chunks via a scripted reader) and audited individually on all five dimensions; every mechanism_quote was copied from that entry's own core_insight and machine-verified as a verbatim whitespace-normalized substring (10–25 words). No entry was batched, sampled, or verdict-inherited; prior_flags were engaged per flagged ID against REVIEW-A/B/C artifacts (AUDIT_FLAGS.json, both review reports). Two judgment wobbles during the audit (0222 and 0235 initially drafted as SUPPORTING_POOL) were re-adjudicated upward against the explicitly stated TOP100 bar (all gates true, Type A, COMBINATION-or-better novelty with a distinct interaction element, math ≥ 4, falsifiability ≥ 4, no unstated dominant cost) and are documented here; no other post-hoc changes were made. Validation passed 96/96 before this report was written.
