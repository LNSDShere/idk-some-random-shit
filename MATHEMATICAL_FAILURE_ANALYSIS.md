# MATHEMATICAL FAILURE ANALYSIS — WU3 (ckpt_20261202_213658_ist_wu3_full_audit_screening)

Directive §5.C. Every known mathematical-failure flag was independently rechecked during the full audit; the five directive-named cases below were re-verified entry-by-entry. Policy applied throughout: **no silent repair** — original entries keep their names and records; repaired or redesigned mechanisms are marked `[G-PATCH APPLIED]` / `[DEVELOPED]` / `REQUIRES_NEW_ID` inside the Top-30 development documents with lineage explicit.

## 1. The five directive-named cases

### IDEA-0016 — Learned Relay Automaton Credit — CANNOT_LEARN (stands)
- TEAM-A recheck (concurring with REVIEW-C): the relay distribution f_θ is never defined — how credit splits between pass/transform/retain is the entire mechanism and is unspecified; reinforcing O(E) relay parameters from a single scalar outcome is a bandit problem with no per-edge signal.
- Prior-art credit corrected: per-edge learned credit = DNI/synthetic gradients (Jaderberg et al., ICML 2017, PMLR v70; arXiv:1608.05343) — verified by TEAM-F1. See PRIOR_ART_VERIFICATION_EXPANSION.md.
- Disposition: REJECTED in the audit; no descendant proposed (the repair would be DNI itself).

### IDEA-0054 — Maxwell Demon Information Ratchet — REJECTED (label refined, disagreement preserved)
- TEAM-A recheck: the update is exactly sign-gated random search, δ = α·1{E(θ+u) < E(θ)}·u — the (1+1) evolution strategy; the kT·ln2 ledger constraint is decorative bookkeeping that never enters the update.
- **Preserved disagreement with REVIEW-C:** REVIEW-C recorded CANNOT_LEARN; the WU3 recheck records that the mechanism *does* adapt (it is a (1+1)-ES) and is therefore rejected on prior-art/disguise grounds (KNOWN as an evolution strategy) rather than on learnability. Both positions preserved; decision identical (REJECTED).

### IDEA-0077 — Joule-Heat Conductance Learning — INCOHERENT (stands)
- TEAM-A recheck (concurring with REVIEW-C): e_local is "the terminal error at clamped outputs", but interior edges have no clamped terminals — the interior-edge error is undefined, so the drift law is not defined on most of the network. Credit problem assumed away; cost understated ~100× (REVIEW-C).

### IDEA-0346 — Counterfactual Regret Parameter Play — CANNOT_LEARN (stands, sharpened)
- TEAM-D independent recheck (different reasoning than REVIEW-C, same verdict): counterfactual utility differences of size O(δ·|g|) sit far below minibatch loss noise for usable δ, so the learning signal is noise-dominated; with d coupled players updating simultaneously, no regret-matching guarantee extends to the coupled system. Also duplicated: SUR-0053 is the same mechanism with storage inversion (TEAM-D, new family entry in the duplicate ledger).

### IDEA-0480 — Pneumatic Delay-Coincidence Learner — INCOHERENT (stands)
- TEAM-E recheck (concurring with REVIEW-C): the feedback-pulse routing object is undefined for feedforward graphs — t_b,j at junction j is not defined, so neither the write gate nor the delay delta is defined. TEAM-I-b additionally escalated its exclusion flag (STDP-family pairing; outcome valence never enters the write — no error magnitude).

## 2. Full inventory of mathematical failures found in the full audit (10)

| ID | Name | Verdict | Core defect (from the audit records) |
|---|---|---|---|
| IDEA-0005 | Adjacent-Layer Agreement Vote | INCOHERENT | candidate credit directions scored by an agreement statistic that never receives a target |
| IDEA-0016 | Learned Relay Automaton Credit | CANNOT_LEARN | relay distribution undefined; O(E)-parameter RL from one scalar (see §1) |
| IDEA-0017 | Phase-Lag Oscillatory Credit | INCOHERENT | phase-shift → update map undefined (REVIEW-B uncertain-case: lineage Hoppensteadt & Izhikevich 2000; Ahmadi 2026 "The Phase Is the Gradient" is the closest analog) |
| IDEA-0077 | Joule-Heat Conductance Learning | INCOHERENT | interior-edge error undefined (see §1) |
| IDEA-0346 | Counterfactual Regret Parameter Play | CANNOT_LEARN | noise-dominated signal (see §1) |
| IDEA-0348 | Coded Perturbation Deconvolution | INCOHERENT | deconvolution of unmeasured perturbation responses; estimator unspecified |
| IDEA-0422 | Flux-Equilibrium Conductance Memory | INCOHERENT | §4.4 exemption hinges on undefined e_j; reduces to use-strengthening; also exclusion FLAG confirmed |
| IDEA-0480 | Pneumatic Delay-Coincidence Learner | INCOHERENT | feedback routing undefined (see §1) |
| SUR-0045 | Transfer-Entropy Credit Routing | INCOHERENT | TE estimation procedure unspecified; routing target undefined |
| SUR-0053 | Regret-State Lazy Parameterization | CANNOT_LEARN | duplicate of IDEA-0346 mechanism |

## 3. New mathematical findings from the Top-30 adversarial phase

TEAM-G's 7-axis attack (210 per-axis findings) found 2 FAILS and 26 NEEDS_REVISION among the Top 30 — details in TOP_30_ADVERSARIAL_REVIEW.md §1. Headlines:
- IDEA-0143 as registered was Hebbian-in-undefined-v (write rule lacked the (v − read(k)) correction term) — fatal; identity-preserving [G-PATCH APPLIED] converts it to a proper error-correcting write; registered flagship claim voided.
- IDEA-0246 as registered had a frozen-wrong fixed-point manifold (meta predictor absorbs errors; weights never correct) and its registered falsification test passed while the model stayed wrong — the sharpest finding of the phase; [G-PATCH APPLIED] OR-gate + developed amplitude floor; test redesigned.
- IDEA-0453's registered zone function realizes ≤K+1 zones, not 2^K (each Heaviside factor flips once per axis) — the combinatorial claim was impossible as registered; hierarchical path-conjunction repair restores exponential-in-depth growth but replaces the equation family → MATHEMATICAL_REVISION_REQUIRED with REQUIRES_NEW_ID contingency.
- IDEA-0469's registered update θ += √(2Tγ)ξ is a zero-drift random walk (the learning force exists only in prose); every repair costs ≥ baseline (TEAM-H).

## 4. Policy confirmations

1. No failed mechanism was silently repaired under its original name: 0479 was REJECTED (not patched into a renamed mechanism); 0143/0246/0453/0469 carry explicit patch markers and revised tests; original registry entries remain byte-identical in `inputs/registry_snapshot/` (SHA-256 recorded in CHECKPOINT_VERIFICATION evidence).
2. A materially redesigned mechanism would take a new candidate ID with documented lineage — the contingency is recorded for IDEA-0453 (single-global-collinear-axis question) and IDEA-0479 (power-of-two-quantization redesign = published prior art, so not pursued).
3. Small symbolic checks only: TEAM-G/H worked analytically from the registered equations; no learning-performance experiments were run (Directive §11 respected — this phase contains no scored experiments).
