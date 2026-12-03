# TEAM-L — FINAL ADVERSARIAL REVIEW (Task 10-l)

Work unit `ckpt_20261202_213658_ist_wu3_full_audit_screening` — MASTER DIRECTIVE 2, Task 10-l.
Reviewer: TEAM-L. Role: final adversarial challenge of the Top 30, adjudication of TEAM-F2a/F2b prior-art escalations, review of demotions, final per-candidate dispositions.

**Inputs read (read-only):** `data/top30_consolidated.json` (30 records), `data/top30_dev_1a/1b/2a/2b/3a/3b.jsonl` (12-section developments, incl. s2 equations, s7 stability, s8 cost, s10 falsification, s11 prior art), `data/math_adversary.json`, `data/cost_analysis.json`, `data/prior_art_deep_a.json`, `data/prior_art_deep_b.json`, `data/team_k_ranking.json`, `data/top30_final.json`, and the DEV/G/H/F2/K agent reports for the demotion and weak-admit trails.

**Outputs written:** `data/team_l_dispositions.json` (machine-readable dispositions) and this report. I only wrote my own outputs; no other file was modified.

---

## 1. The adjudication rule (stated once, applied uniformly to all six escalations)

> **NEW-INTERACTION RULE.** A claimed difference survives prior-art escalation only if it changes **what signal meets what learned state under what gate** — i.e., at least one of (i) the **signal source** driving the update, (ii) the **plastic/learned state**, or (iii) the **gate predicate** deciding when the update fires — is functionally different from the published mechanism's triple in a way that **no parameter, schedule, cost, scope, or bookkeeping setting of the published mechanism can produce**.
>
> - Differences confined to **equation functional form** (L1 vs KL), **annealing/schedules**, **thresholds set by an internal controller**, **hypothesis-class or query-budget choices**, or **storage/bookkeeping semantics** are variations/parameterizations → **CONFIRM_COLLISION** (candidate verdict downgraded to PRIOR_ART_COLLISION).
> - A **new signal/state/gate combination built on top of published components** → **DISTINCT_ENOUGH** (verdict kept; **mandatory credit** to the named prior art; novelty claims scoped to the unclaimed remainder).
> - If the retrieved F2 record cannot establish the published triple with at least medium confidence → **INSUFFICIENT_EVIDENCE**. *(Not triggered: all six F2 records carry high-confidence mechanism descriptions with sources; no prior art was invented beyond what F2 retrieved.)*

Corollary applied throughout (per the ground rules): **a candidate cannot stay READY_FOR_PROTOTYPE solely because its equations look elegant**; every READY verdict below was re-checked against its s10 falsification design, not its s2 aesthetics.

---

## 2. Collision adjudications (6 rulings)

### 2.1 IDEA-0224 Minimal-Correction World Models — **CONFIRM_COLLISION** (READY_FOR_PROTOTYPE → PRIOR_ART_COLLISION)

- **Published triple (Kalman 1960; Dreamer/PlaNet 2019):** signal = next observation entering the latent through a correction channel; state = transition model + latent; gate = penalty on the correction channel, annealed so the prior is forced to absorb observations.
- **Claimed difference:** L1-penalized correction budget with annealing. That is a change of **penalty functional form** (explicit L1 code vs distributional KL) and **schedule** (lambda annealed upward; the developed stall/collapse EMA controller) — parameterization under the rule, not a new interaction. The "correction-norm profile as acquisition trace" is a diagnostic readout of the same quantity, not a learning loop.
- **F2a verbatim (preserved):** *"the posterior-corrects-forecast-with-penalty interaction is exactly published (Dreamer 2019: KL(prior || posterior) minimized by both, in practice forcing the prior to absorb observations; Kalman 1960 for the update form)."* And: *"Variation of predict-correct world modeling… the candidate adds a regularization schedule on the correction channel."*
- **TEAM-H verbatim (corroborating):** *"EXACTLY 1.0 vs plain backprop on its own architecture — an architecture swap, not an algorithmic advantage."*
- **Note:** TEAM-G's SURVIVES verdict stands *as a statement about mathematical validity* — every equation type-checks and credit flows correctly. That is exactly why the rule forbids elegance/residual survival: the math surviving does not make the interaction new. The s10 test (spike ≥ 3σ, half-life < 500 steps, λ=0 arm) is well-formed but only 5 seeds/arm and tests the candidate against its own ablation family, not against the unclaimed-remainder question.

### 2.2 IDEA-0130 Gist-Exception Online Splitter — **DISTINCT_ENOUGH** (verdict kept: MATHEMATICAL_REVISION_REQUIRED)

- **Published triple (online RPCA, Vaswani et al. 2016):** the same signal (projection residual r = x − Lq) routed by residual size between the same states (rank-1 low-rank update vs sparse entry). **F2a verbatim:** *"the update interaction (residual-size routing between low-rank update and sparse entry) is exactly online RPCA (Vaswani 2016)."*
- **Why DISTINCT_ENOUGH:** the candidate adds a learning loop absent from the retrieved art: a **supervised signal** (downstream readout utility: err_L − err_S on probes) meets a **new learned state** (the router threshold τ, clamped, probe-tuned) and changes **when the split fires** — RPCA's τ is a fixed constraint, never trained from task utility. The sparse side also changes **state semantics**: corruption-to-remove becomes retrievable keyed knowledge (raw anchors, match readback, consolidation S→L, eviction) that participates in prediction.
- **Mandatory credit:** L+S decomposition, rank-1 RLS updates, QR re-orthonormalization to online RPCA (Candès 2010; Vaswani 2016) and Brand 2002; novelty claims must be scoped to **the utility-trained router + consolidation/eviction economy** (exactly F2a's remainder: *"Task-utility-supervised routing thresholds for gist/exception memory in online agents (RPCA optimizes reconstruction, not downstream readout)"*).
- **Consistency note:** this is the same treatment as IDEA-0222 (§2.5): both add a genuinely new supervised/controlled closure on top of published algebra. It is deliberately different from IDEA-0129 (§2.3), whose "new" loop is an internal telemetry controller on a gate the prior art already implements.

### 2.3 IDEA-0129 Known-Item Suppressed Delta Writes — **CONFIRM_COLLISION** (confirms DEV-1a's PRIOR_ART_COLLISION)

- **Published triple (Platt RAN 1991 novelty criterion; Gated DeltaNet 2024):** readout error meets matrix M under an error-threshold gate that scales the delta write.
- **Claimed difference:** two-speed writes + capacity-load-adaptive threshold. Under the rule: the adaptive θ is an **internal-telemetry controller on the same gate of the same published triple**; "load" is self-generated bookkeeping (EMA of the gate indicator), not a new information source; the else-branch is still a full rank-1 write.
- **TEAM-H verbatim:** *"both branches write, so the claimed write-sparing does not exist."*
- **Diagnostic signature of a parameterization:** the s10 falsifier must show adaptive-θ beating a **fixed-θ sweep** to justify existence — the novelty is its own knob. That is the canonical shape the rule demotes.

### 2.4 IDEA-0394 Constructed-Counterexample DNF Growth — **CONFIRM_COLLISION** (MATHEMATICAL_REVISION_REQUIRED → PRIOR_ART_COLLISION)

- **Published triple (QBC, Seung/Opper/Sompolinsky 1992; Angluin 1988; CEGIS):** signal = committee/version-space disagreement; state = consistent-hypothesis family; gate = select/construct the maximally-splitting query, label, refine. **F2a verbatim:** *"Constructed maximally-splitting queries: yes in exact learning/QBC/CEGIS."*
- **Claimed difference:** DNF class + lazy constraints + Hamming weight budget. Under the rule these fix the **hypothesis class** (minimal DNFs), the **bookkeeping** (lazy constraints), and the **query-synthesis constraint** (‖x‖₁ ≤ b) — parameterizations of the same disagreement-refinement interaction; CEGIS already synthesizes constructed queries; QBC already maximizes family split. No new signal, state, or gate.
- **Aggravating factors (not part of the ruling, but they close the exit):** TEAM-H verdict **COST_NOT_DERIVABLE** even after the patches (worst-case solver cost bounded only by budget, no polynomial guarantee — DEV-2a's own re-review flag), and the candidate's own null expectation is *"under noise and epsilon-tolerance, expect parity with uncertainty sampling, not superiority."*
- **Disagreement recorded:** this **downgrades DEV-2a's MATHEMATICAL_REVISION_REQUIRED**. DEV-2a repaired the #P-hard and zero-noise-halt flaws within identity and kept the candidate on the strength of the (unproven) ensemble-fidelity remainder; the collision rule removes the candidate from the working queue regardless of those repairs.

### 2.5 IDEA-0222 Contract-Widening Predictive Coding — **DISTINCT_ENOUGH** (verdict kept: READY_FOR_PROTOTYPE)

- **Equation-level prior art (credit MANDATORY):** the τ recursion is ACI's form. **F2b verbatim:** *"Adaptive Conformal Inference (Gibbs & Candès 2021, retrieved): the interval/quantile level is updated by a Robbins-Monro recursion to hold the VIOLATION (miscoverage) RATE at a target theta — equation-level twin of the candidate's band rule τ(t+1) = τ + κ*(1[|e|>τ] − θ)."* Credit: Gibbs & Candès 2021 + Robbins & Monro 1951; any paper/report must cite ACI as the twin of the band update.
- **Why DISTINCT_ENOUGH:** in ACI the violation indicator meets **only the quantile** — τ gates no weights; in gated plasticity (Titans line) a fixed hand-set magnitude gate meets the weights with **no rate control**. The candidate closes one loop through **one shared learned variable per unit**: violation indicator → weight-row writes, gated by a band that is itself rate-controlled to hold the **write rate** at θ_t. The band becomes a self-calibrating **plasticity budget** that structurally protects consolidated units (in-tolerance → no writes) — a (signal, state, gate) triple neither retrieved parent implements. **F2b verbatim (supporting):** *"No retrieved paper makes the tolerance band the learned plasticity variable via a violation-rate loop."*
- **Conditions attached:** (a) ACI equation credit mandatory; (b) the s10 "no speedup vs fixed-tau" clause must be given a pre-registered numeric margin (see §3 flag F3); (c) the accepted residual risks (in-band ambiguity) stay registered.

### 2.6 IDEA-0450 Regulatory T-Cell Interference Suppression — **DISTINCT_ENOUGH** (verdict kept: MATHEMATICAL_REVISION_REQUIRED)

- **Equation-level prior art (credit MANDATORY):** the multiplicative gate is SGP's form. **F2b verbatim:** *"Scaled Gradient Projection (Saha & Roy 2023, retrieved): modulates the gradient by learned per-direction scalars/masks that protect old-task subspaces — functionally g' = g * scale, the same equation form as the candidate's g' = g*(1 − suppressor)."*
- **Why DISTINCT_ENOUGH:** the learning loop that **creates** the gates is absent from retrieved art: a **measured counterfactual damage signal** (probe-forward ΔL_old on the old task, evaluated without committing the update) meets a **new state structure** — a suppressor **population** with birth-from-damage, clonal expansion, precision decay on false blocks, merge consolidation — under a new **event gate** (ΔL_old > Δ_min spawn rule). Retrieved art learns protectors from task-boundary statistics or activation covariance with **no population lifecycle** (F2b: *"Creation of gates from interference events with population growth/shrink/merge dynamics: not found in retrieved papers"*).
- **Conditions attached:** (a) SGP 2023 credit mandatory for the gating form; (b) rank-1 shields' coverage of multi-directional damage regions must be validated; (c) the registered ≥ 20%-relative-to-EWC bar is aggressive and must be defended against a tuned-EWC control at matched probe budget (the s10 design already requires this).

**Summary of rulings:** 3 × CONFIRM_COLLISION (IDEA-0224, IDEA-0129, IDEA-0394), 3 × DISTINCT_ENOUGH (IDEA-0130, IDEA-0222, IDEA-0450), 0 × INSUFFICIENT_EVIDENCE. The rule was applied to the full (signal, state, gate) triple in every case; no ruling relies on "how obvious" a composition would have been, only on whether the published mechanism already implements the triple.

---

## 3. Challenge to every READY_FOR_PROTOTYPE verdict (18 checked against s10)

Criterion per directive: named observable, decisive threshold, null expectation, compute measurement. **Result: 14 of 18 pass all four cleanly; 4 carry flags (all repairable by pre-registration amendments, none by new math). None rests on elegance alone.**

| Flag | Candidate | Missing/weak element | Required amendment |
|---|---|---|---|
| F1 | IDEA-0405 | Decisive threshold is qualitative ("no advantage over LRU/LFU at equal budget") — no numeric effect margin; a tiny advantage with 20 seeds could pass. | Pre-register a numeric margin (e.g., ≥ 10% re-acquisition cost avoided under heavy-tailed heterogeneous gaps) and a minimum-separation test vs the LRU/LFU null. |
| F2 | IDEA-0395 | Second clause "no advantage between re-induction points" unquantified; first clause (lag > CN2's next re-induction point) is decisive. | Quantify the between-re-induction margin (e.g., ≥ 0.05 log-loss gap sustained between CN2 re-inductions). |
| F3 | IDEA-0222 | "No speedup vs fixed-tau" is a sign test — any 1% speedup passes. Compute measurement (fwd-units to target) makes it measurable but the margin is missing. | Pre-register a minimum speedup (e.g., ≥ 20% fewer fwd-units to error target on shifted regimes), alongside the existing null (stationary parity). |
| F4 | IDEA-0454 | Compute measurement incomplete: TEAM-H's "repair-episode length is the un-derivable term"; episode cap exists but episode-length distribution is open-ended. | Pre-register the episode-length cap in the compute comparison and report its distribution; treat cap overruns as failures. |

**Clean and decisive (for the record):** IDEA-0183 (2% lift / 3× count, cost priced into null), IDEA-0435 (≥ 10% hit-rate/byte vs LRU+static compression at equal P95), IDEA-0224 (well-formed but mooted by §2.1), IDEA-0197 (ARI < 0.5 / merge-undo observable vs no-merge ablation), IDEA-0125 (≥ 20% forgetting cut vs matched-compute fixed replay, 4/5 seeds — with a frozen-random-gain bandit ablation), IDEA-0404 (+0.1 paired held-out delta vs return-gated admission, post-hoc precision), IDEA-0457 (5% few-shot / ≤ 2% trailing, cheaper conventional baseline named), SUR-0021 (drift-budget test with identifiability structure), IDEA-0181 (modulus precision/recall vs {7,24}, NLL vs sinusoidal), IDEA-0194 (+5 points, shuffled-encoding control), **IDEA-0274 (dual-task honest-fail design — must win on front-defined AND fail on bulk-defined; the strongest falsifier in the set)**, IDEA-0402 (precision ≤ base rate + 0.05, recall < 0.3, no-spending ablation), IDEA-0399 (0.9×-steps and 5×-LSTM-wall-clock thresholds), IDEA-0447 (15% reduction vs best single class).

---

## 4. Demotion reviews (one line each)

1. **IDEA-0446 (Anticipatory Apoptosis Viability Auction) — CONFIRM demotion review.** DEV-2a verbatim: *"TEAM-H rates it DISADVANTAGE (1.2–2.0× training compute) and the anticipatory value proposition rests entirely on beating iterative magnitude pruning at equal sparsity… Keep in Top-30 only if the working group values the learned-forecaster line of research."* The propensity/doubly-robust censoring correction is still unresolved, and the candidate's registered null is "parity with iterative magnitude pruning, at strictly higher training compute." Final verdict MATHEMATICAL_REVISION_REQUIRED; **no first-wave resources**; last in queue.
2. **IDEA-0479 (Log-Ratio Gear Skill Composition) — CONFIRM REJECTED.** DEV-1a verbatim: *"on generic real ratios the certified-coverage-failure insertion rule fires on nearly every novel target… the catalog grows one-for-one with distinct targets, composition share goes to zero, and the mechanism degenerates to keyed memorization — failing its own registered hypothesis."* The only composition-preserving repair is published power-of-two quantization.
3. **IDEA-0129 (Known-Item Suppressed Delta Writes) — CONFIRM PRIOR_ART_COLLISION.** Independently re-derived under the rule (§2.3); DEV-1a's ruling stands.
4. **IDEA-0143 (Surprise-Bounded Reconsolidation) — CONFIRM MATHEMATICAL_REVISION_REQUIRED (post-G-FAIL patch).** TEAM-G verbatim: *"the registered reconsolidation write M ← M + η_t·PE·v·kᵀ is Hebbian in an undefined v, not error-correcting… ending in budget-cap self-lock."* The G-patch (ΔM ∝ (v − read(k))kᵀ, leaky-bucket budget) preserves the plastic object and signal source, but **inverts the flagship claim** (unbounded-ratchet → bounded-bucket): downstream scoring must credit the patched economy, not the registered ratchet behavior.
5. **IDEA-0246 (Meta-Predicted Error Surprise) — CONFIRM MATHEMATICAL_REVISION_REQUIRED (post-G-FAIL patch).** TEAM-G verbatim: *"the joint (W, m) dynamics have a manifold of fixed points {m predicts e exactly, W arbitrary}… predictable structure is structurally unlearnable, and the proposed falsification test (write rate near zero) would pass while the model stays wrong."* The OR-floor + amplitude-booster repair removes the manifold and DEV-1B's amplitude-vanishing catch is incorporated; the headline claim is **inverted by design** ("bias keeps teaching until corrected") and the redesigned s10 makes passing-while-wrong impossible (hard condition: biased-unit error reaches the noise floor).

---

## 5. Weak-admit check (TEAM-K's six)

TEAM-K ranked all 180 of its subset and flagged six as wrongly admitted, at the very bottom of its list (verbatim concerns preserved in `AGENT_REPORTS/TEAM_K_INDEPENDENT_RANKING.md`): **IDEA-0357** (#180: *"Hypergradient + per-coordinate gains = known variant; the 'a' update sums over all past steps untruncated — incoherent as an online rule. Weakest admit in the subset."*), **IDEA-0364** (#179), **SUR-0039** (#178), **IDEA-0464** (#177), **IDEA-0196** (#176), **IDEA-0471** (#170).

**Confirmed:** none of the six appears in any of my inputs — `top30_consolidated.json`, the six dev files, `math_adversary.json`, `cost_analysis.json`, `prior_art_deep_a/b.json` all contain the identical 30-ID set, which excludes all six; `top30_final.json` carries `"weak_in_top30": []`. The weak-admit concern therefore does not touch the Top 30 dispositions below.

---

## 6. Final disposition table (all 30)

| # | idea_id | Name | Final verdict | One line |
|---|---|---|---|---|
| 1 | IDEA-0129 | Known-Item Suppressed Delta Writes | **PRIOR_ART_COLLISION** | Error-gated delta writes published (RAN 1991/Gated DeltaNet 2024); adaptive-θ remainder is a knob-controller on the same gate; write-sparing refuted; falsifier sweeps its own knob. |
| 2 | IDEA-0183 | Prototype-Plus-Error-Archetype Codes | **READY_FOR_PROTOTYPE** | All G blockers closed identity-preservingly; decisive 2%-lift / 3×-count thresholds price the 1.5–3.0× cost; promotion lifecycle unclaimed (COMBINATION credit due to residual-VQ lineage). |
| 3 | IDEA-0435 | Dormancy-Consolidation Memory States | **READY_FOR_PROTOTYPE** | Dormancy-state interaction unclaimed; decisive ≥ 10% hit-rate/byte vs LRU+static compression at equal P95 latency; gradient-free at parity; inverted cost model and cold-start loop fixed. |
| 4 | IDEA-0453 | Combinatorial Patterning Code Growth | **MATHEMATICAL_REVISION_REQUIRED** | Registered zone algebra caps at K+1 zones — the growth claim does not exist in registered math; hierarchical path-conjunction repair must be registered first; ~0.35× contingent on freeze discipline; if the single global collinear axis is deemed essential to identity → REQUIRES_NEW_ID. |
| 5 | IDEA-0479 | Log-Ratio Gear Skill Composition | **REJECTED** | Measure-one insertion degenerates to keyed memorization (catalog ~ #targets, composition share → 0); only composition-preserving repair is published power-of-two quantization. |
| 6 | IDEA-0224 | Minimal-Correction World Models | **PRIOR_ART_COLLISION** (DOWNGRADED from READY_FOR_PROTOTYPE) | Predict-correct-with-annealed-penalty exactly published (Kalman 1960; Dreamer 2019); L1-on-code + λ schedule is penalty-form parameterization; exactly 1.0× vs own backprop. |
| 7 | IDEA-0391 | Error-Anisotropy Prototype Fission Tree | **MATHEMATICAL_REVISION_REQUIRED** | Split gate provably misfires on rank-deficient E_u and child formula contradicted prose; both repaired; keep, but do not lead with ~0.4× cost (diagonal tree beats it ~d-fold). |
| 8 | IDEA-0130 | Gist-Exception Online Splitter | **MATHEMATICAL_REVISION_REQUIRED** | DISTINCT_ENOUGH: split algebra credited to online RPCA (Vaswani 2016); unclaimed = utility-trained router + consolidation economy; three repaired defects (raw anchors, QR schedule, shrink path) must be registered. |
| 9 | IDEA-0143 | Surprise-Bounded Reconsolidation | **MATHEMATICAL_REVISION_REQUIRED** | G-FAIL patched to a bounded error-correcting write (delta form + leaky-bucket budget); flagship claim inverted (ratchet → bucket); credit the patched economy only. |
| 10 | IDEA-0246 | Meta-Predicted Error Surprise | **MATHEMATICAL_REVISION_REQUIRED** | G-FAIL fixed-point manifold patched (OR magnitude floor + amplitude booster); headline inverted (bias keeps teaching until corrected); falsification redesigned so passing-while-wrong is impossible. |
| 11 | IDEA-0394 | Constructed-Counterexample DNF Growth | **PRIOR_ART_COLLISION** (DOWNGRADED from MATHEMATICAL_REVISION_REQUIRED) | Constructed max-disagreement queries published (QBC 1992/Angluin 1988/CEGIS); DNF class + lazy constraints + weight budget are parameterizations; solver cost still COST_NOT_DERIVABLE. |
| 12 | IDEA-0395 | Calibration-Triggered Rule Specialization | **READY_FOR_PROTOTYPE** | PARITY cost, exact conjugate updates, four standard repairs; decisive lag test vs CN2 re-induction; quantify the between-re-induction margin before running (flag F2). |
| 13 | IDEA-0405 | Concept-Permanence Retention Operator | **READY_FOR_PROTOTYPE** | Retention as learned operator on (absence-gap, utility-at-return); O(1) per event at PARITY; decisive vs LRU/LFU; pre-register a numeric advantage margin (flag F1). |
| 14 | IDEA-0446 | Anticipatory Apoptosis Viability Auction | **MATHEMATICAL_REVISION_REQUIRED** | Demotion review confirmed: censoring self-confirmation needs propensity/DR correction; 1.2–2.0× training cost against a parity-with-magnitude-pruning null; last in queue, no first-wave resources. |
| 15 | IDEA-0447 | Effector Class Switching Memory | **READY_FOR_PROTOTYPE** | Standard RL repairs applied (baseline, episodic credit, exploration floor, exchange rate); 15% cost-reduction test decisive; retained on DEV-2A's condition of early promise vs best single class. |
| 16 | IDEA-0469 | Entropy-Budget Thermodynamic Learner | **MATHEMATICAL_REVISION_REQUIRED** | Registered update was a zero-drift random walk; repaired to budgeted SGLD; selling point must reframe to uncertainty-aware sampling (1.5–2.0×/step, 2–5× steps-to-target vs SGD). |
| 17 | IDEA-0197 | Error-Driven Quotient Partition States | **READY_FOR_PROTOTYPE** | Gradient-free, matrix-free at VFDT-parity; decisive ARI + merge-undo observables vs no-merge ablation; three-way tables, symmetric JS, dwell hysteresis registered. |
| 18 | IDEA-0222 | Contract-Widening Predictive Coding | **READY_FOR_PROTOTYPE** | DISTINCT_ENOUGH: τ recursion is equation-level ACI (Gibbs & Candès 2021) — credit mandatory; band-as-write-gate coupling (rate-controlled plasticity budget) unclaimed; pre-register numeric speedup margin (flag F3). |
| 19 | IDEA-0449 | Lineage-Committed Memory Lifetimes | **MATHEMATICAL_REVISION_REQUIRED** | Gradient rule, ε-exploration, dwell registered; ≥ 10% lifecycle-savings claim unresolved at 1.3–2.0× overhead until toggle-off attribution windows are budgeted. |
| 20 | IDEA-0450 | Regulatory T-Cell Interference Suppression | **MATHEMATICAL_REVISION_REQUIRED** | DISTINCT_ENOUGH: multiplicative gating credited to SGP 2023 (equation twin); unclaimed = damage-event-created suppressor lifecycle; validate rank-1 coverage and the aggressive 20%-vs-EWC bar. |
| 21 | IDEA-0125 | Conflict-Controlled Replay Dosage | **READY_FOR_PROTOTYPE** | G: SURVIVES — bounded stable control law, signals accessible; decisive ≥ 20% forgetting cut vs fixed-replay-at-matched-compute on 4/5 seeds; curvature blind spot registered as limitation. |
| 22 | IDEA-0404 | Transfer-Criterion Schema Grammar Composition | **READY_FOR_PROTOTYPE** | Multiplicity-corrected LCB + under-guard validation close the winner's curse; decisive +0.1 held-out delta vs return-gated admission; admission rate under conservative bounds is make-or-break. |
| 23 | IDEA-0457 | Cell-Lineage Differentiation Tree | **READY_FOR_PROTOTYPE** | Whole-neuron commitment + frozen upstream closure fix functional coherence; decisive 5% few-shot vs independent heads without trailing flat MLP > 2%; early-commitment irreversibility is the registered bet. |
| 24 | SUR-0021 | Interference Pre-Compensation Writes | **READY_FOR_PROTOTYPE** | Joint Gram solve satisfies the bundle's own tolerance objective; identifiability exact under the closed-form fitter (residual = C_j·x_new); decisive drift-budget test; 0.2–0.5× vs rehearsal survives. |
| 25 | IDEA-0181 | Learned-Period Residue Embeddings | **READY_FOR_PROTOTYPE** | Product-of-experts over joint residue tuples fixes the marginal-mixture defect; 0.1–0.3× cheapest of the 30; decisive modulus precision/recall vs {7,24} and extrapolation NLL vs sinusoidal baseline. |
| 26 | IDEA-0194 | p-Adic Carry Abstraction Events | **READY_FOR_PROTOTYPE** | Match-score and carry-gate sign bugs repaired; encoding declared fixed with shuffled-encoding control; decisive +5-point parent accuracy; CPU-only, no hidden backward. |
| 27 | IDEA-0274 | Interface-Front Rule Learning | **READY_FOR_PROTOTYPE** | Dual-task honest-fail design (must win on front-defined AND fail on bulk-defined) is the strongest falsifier in the set; < 100 params, CPU-only; dimensional incoherence repaired as prescribed. |
| 28 | IDEA-0454 | Wound Closure Self-Repair | **READY_FOR_PROTOTYPE** | Source-redundancy gate + damping close whack-a-mole; decisive 2×-fresh-retraining and 10% healthy-region bounds; repair-episode length remains un-derivable (flag F4). |
| 29 | IDEA-0402 | Learned Commutation License Algebra | **READY_FOR_PROTOTYPE** | Confluence closed by scope-disjoint licenses + canonical orientation; α-spending bounds false licenses; decisive planted-truth precision/recall; 4n-forward probe cost budgeted at 1 test/100 compositions. |
| 30 | IDEA-0399 | Probe-Then-Merge Behavior Grammar | **READY_FOR_PROTOTYPE** | Risk-weighted probes + minimum-separation commitment gate registered; steps-to-90% as primary currency measures exactly the claimed benefit; decisive 0.9×-step and 5×-wall-clock thresholds. |

**Final verdict distribution:** READY_FOR_PROTOTYPE **17**, MATHEMATICAL_REVISION_REQUIRED **9**, PRIOR_ART_COLLISION **3** (IDEA-0129, IDEA-0224, IDEA-0394), REJECTED **1** (IDEA-0479), EXCLUSION_CONFLICT **0** (no exclusion conflicts surfaced in this set).
**Verdict changes vs the dev layer:** 2 downgrades to PRIOR_ART_COLLISION (IDEA-0224 from READY_FOR_PROTOTYPE; IDEA-0394 from MATHEMATICAL_REVISION_REQUIRED); everything else confirmed.

---

## 7. First experimental resources (strongest 8) + abandonment evidence (Directive §14.13)

Ordered by (test cheapness × decisiveness × unclaimed-interaction strength). All eight are CONFIRMED verdicts with decisive numeric thresholds and honest cost stories.

1. **IDEA-0274 Interface-Front Rule Learning.** Abandon if: front accuracy < 90% on the front-defined CA, **or** the bulk-defined task reaches ≥ 90% (locality claim falsified), or all-cells delta strictly dominates both — the gate is decorative and there is no unclaimed operational scope.
2. **IDEA-0194 p-Adic Carry Abstraction Events.** Abandon if: the shuffled-digit-encoding control performs equal to the real encoding (carries fire under arbitrary relabeling — encoding-blind decoration), or carries fire without ≥ +5 points parent-level held-out accuracy over the no-carry ablation.
3. **IDEA-0181 Learned-Period Residue Embeddings.** Abandon if: adopted modulus sets differ from {7,24} on ≥ 4/10 seeds, or extrapolation NLL fails to beat the learned-phase sinusoidal baseline despite the 0.1–0.3× cost — residue discovery adds nothing over Time2Vec-style learned periodic embeddings.
4. **SUR-0021 Interference Pre-Compensation Writes.** Abandon if: compensated max readout drift exceeds plain-write drift at pairwise coherence c̄ = 0.5, or untracked cascade drift exceeds the Δ_max·κ_max budget — pre-compensation cannot satisfy its own joint tolerance objective under dense coupling.
5. **IDEA-0405 Concept-Permanence Retention Operator.** Abandon if: the learned permanence policy shows no advantage over LRU/LFU at equal slots under heavy-tailed heterogeneous gaps (its only claimed win regime; under exponential gaps LRU is near-optimal and parity is the expected null) — the operator is a re-parameterized recency/frequency heuristic.
6. **IDEA-0395 Calibration-Triggered Rule Specialization.** Abandon if: adaptation lag after the planted shift exceeds CN2's next re-induction point, or the shifted region does not recover within 2·n_w — calibration-triggered specialization is slower than the periodic batch re-induction it prices itself against.
7. **IDEA-0197 Error-Driven Quotient Partition States.** Abandon if: ARI plateaus below 0.5 against the known latent partition, or merge events never undo a bad split (no-merge ablation parity) — the quotient-refinement dynamics add nothing over a Hoeffding tree.
8. **IDEA-0125 Conflict-Controlled Replay Dosage.** Abandon if: the controller fails to cut mean forgetting ≥ 20% relative vs fixed-replay-at-matched-compute on ≥ 4/5 seeds at equal new-task accuracy, or the gain bandit shows no preference structure — feedback dosage control is disconfirmed.

**Queue next two (behind the first eight):** IDEA-0130 (utility-trained router is genuinely unclaimed; run only after the three repaired defects are registered and the RPCA credit scoping is in the record) and IDEA-0222 (run only after flag F3's numeric speedup margin is pre-registered). **Explicitly excluded from first-wave resources:** IDEA-0446 (demotion review confirmed), all three PRIOR_ART_COLLISION candidates, IDEA-0479 (REJECTED).

---

## 8. Disagreements with other teams (preserved verbatim where load-bearing)

1. **vs DEV-1b (overturn):** DEV-1b rated IDEA-0224 READY_FOR_PROTOTYPE and TEAM-G rated it SURVIVES (*"Every equation type-checks, the learning signal is fully accessible at update time, fixed points exist, and credit flows through the correct causal path"*). I accept the math survives but rule the **interaction published** (F2a: *"the posterior-corrects-forecast-with-penalty interaction is exactly published"*) — survival of the equations cannot carry a READY verdict under the ground rules.
2. **vs DEV-2a (overturn):** DEV-2a kept IDEA-0394 as MATHEMATICAL_REVISION_REQUIRED (*"keep, but flag for cost re-review: even after patches, worst-case solver cost is bounded only by budget, not by polynomial guarantee"*). I downgrade to PRIOR_ART_COLLISION: the constructed-max-splitting-query interaction is in QBC/Angluin/CEGIS (F2a verbatim: *"Constructed maximally-splitting queries: yes in exact learning/QBC/CEGIS"*).
3. **vs TEAM-F2a (partial, stricter):** F2a labeled IDEA-0224 KNOWN_VARIANT (a label that permits retention with credit). Under the uniform rule I go one step further to CONFIRM_COLLISION because the claimed difference is penalty-form/schedule only. No prior art beyond F2's retrieval was used.
4. **vs TEAM-F2b (partial, softer on two):** F2b flagged IDEA-0222 (COMBINATION, NEAR) and IDEA-0450 (KNOWN_VARIANT, NEAR). I rule both DISTINCT_ENOUGH because each adds a loop absent from the retrieved parents (F2b's own records concede: *"No retrieved paper makes the tolerance band the learned plasticity variable via a violation-rate loop"*; *"Creation of gates from interference events with population growth/shrink/merge dynamics: not found in retrieved papers"*) — with mandatory equation-level credit to ACI and SGP respectively. This is the same standard applied to IDEA-0130.
5. **vs TEAM-K (caveat, no overturn):** K's independent ranking placed IDEA-0246 at #5 (*"Surprise redefined as unpredictability of the error itself by a learned meta-model, so habituated biases stop teachi[ng]…"*) and IDEA-0130 at #4. K ranked registry records without the dev/G-patch outcomes: IDEA-0246's patched mechanism **inverts** the headline K quotes ("habituated biases stop teaching" → the patched model keeps teaching predictable persistent errors until corrected), so K's #5 rationale no longer describes the mechanism of record. IDEA-0130's #4 rationale survives my review intact.
6. **vs TEAM-H (no overturns; one corroboration):** all TEAM-H multipliers were incorporated rather than argued away; TEAM-H's IDEA-0224 line (*"EXACTLY 1.0 vs plain backprop on its own architecture — an architecture swap, not an algorithmic advantage"*) independently corroborates the collision ruling.
7. **vs TEAM-G (confirmations):** G's FAILS on IDEA-0143 and IDEA-0246 are confirmed as MRR-after-patch with the DEV-1B claim-inversion flags attached; G's NEEDS_REVISION(severe) on IDEA-0453 and IDEA-0469 are confirmed with their required reframings.

---

## 9. Honesty statement

Every ruling above is derived from the audit record: the six collision rulings apply one stated rule to F2a/F2b's retrieved mechanisms (no prior art was invented or re-litigated beyond the retrieved sources, and the INSUFFICIENT_EVIDENCE branch was not needed because all six F2 records establish the published triples at high confidence); all 18 READY verdicts were re-checked against their s10 sections for named observable, decisive threshold, null expectation, and compute measurement (4 flags raised, none rising to demotion); all demotion recommendations were adjudicated from the DEV/G/H records quoted verbatim; the weak-admit check is a file-level confirmation (the six flagged IDs appear in no Top-30 input). I wrote only `data/team_l_dispositions.json` and this report. Verdict changes: exactly two (IDEA-0224, IDEA-0394 → PRIOR_ART_COLLISION). No candidate was kept READY on elegance: each retained READY verdict carries a numeric falsification threshold, a null arm, and a compute measurement, with the four §3 flags as pre-registration conditions.
