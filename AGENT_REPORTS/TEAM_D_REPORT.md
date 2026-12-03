# TEAM-D SCREENING REPORT — Domains 7 (Information-theoretic learning) + 8 (Alternative optimization mechanisms)

Work unit: `ckpt_20261202_213658_ist_wu3_full_audit_screening` · Slice: `data/slice_team_D.jsonl` (96 entries: IDEA-0301–0380 + SUR-0045–0060) · Records: `data/audit_team_D.jsonl` · Reviewer: TEAM-D.

## 1. Coverage

Every entry was individually read and audited on all five dimensions; a verbatim mechanism quote was extracted from each `core_insight` and machine-verified.

**96/96 records valid** (validation script: exact line count, exact ID set match with slice, no duplicates, quote verbatim + 10–25 words, gates boolean, scores int 1–5, decision ∈ 4 values, reviewer == TEAM-D, HOLD reasons contain an answerable question, TOP100 requires type A + all gates true).

| Decision | Count |
|---|---|
| TOP100_CANDIDATE | 1 (IDEA-0345) |
| SUPPORTING_POOL | 76 |
| REJECTED | 15 |
| HOLD | 4 (IDEA-0303, IDEA-0306, IDEA-0311, SUR-0054) |

| math_coherence | Count |
|---|---|
| COHERENT | 57 |
| NEEDS_DEVELOPMENT | 35 |
| INCOHERENT | 2 (IDEA-0348, SUR-0045) |
| CANNOT_LEARN | 2 (IDEA-0346, SUR-0053) |

| prior_art_label | Count |
|---|---|
| KNOWN | 2 (IDEA-0312, IDEA-0356) |
| KNOWN_VARIANT | 28 |
| COMBINATION | 65 |
| POTENTIALLY_DISTINCT | 1 (IDEA-0345) |
| UNCERTAIN | 0 |

| exclusion_verdict | Count |
|---|---|
| CLEAN | 93 |
| FLAG | 3 (IDEA-0306 hebbian-adjacent, IDEA-0333 lookup-based dispute, IDEA-0353 lookup-based) |
| VIOLATION | 0 |

is_learning_mechanism: YES 40 / PARTIAL 55 / NO 1 (SUR-0045).

## 2. Top 15 entries (idea_id · name · one-line why)

1. **IDEA-0345** · Regret-Meta-Learned Mirror Map · the only entry whose core update interaction (regret-trained Bregman potential via implicit differentiation) I could not match to a named method; coherent, honest costs, sharp falsification test.
2. **IDEA-0347** · Subspace-Shared Zeroth-Order Descent · persistent, learned ZO perturbation subspace is a strong fresh combination over SPSA/MeZO; self-confirmation blindness is the honest central risk.
3. **IDEA-0326** · Conditional-Independence Discovery Learning · CI-test outcomes as atomic knowledge events that re-parameterize the forward computation; clean loop, sharp recovery test.
4. **IDEA-0366** · Padé Rational Transport Updates · genuinely different parameter-transition class (rational transport, A-stable, no Hessian storage), fully specified costs (5–10×) — needs the larger-step payoff to materialize.
5. **IDEA-0343** · Optimistic FTRL Loss Forecasting · co-trained optimism coupled to the FTRL regret bound is a clean, well-posed fresh coupling.
6. **IDEA-0376** · Goal-Addressed Optimizer-State Memory · optimizer state as goal-keyed memory with 40%-warm-start falsification; fresh combination, transfer-validity risk admitted.
7. **IDEA-0360** · Co-Learned Bregman Potential Descent · convexity-constrained twin of 0345 (see duplicate note); strong but secondary formulation.
8. **IDEA-0305** · Do-Calculus Bottleneck Flow Optimization · interventional-vs-observational MI ratio as pruning signal; coherent, Colored-MNIST test is decisive.
9. **IDEA-0318** · Information-Asymmetry Bargaining Modules · priced-message economy is a fresh mechanism; cost flag partially disputed (see §4) but gameability and absent convergence story keep it out of the top tier.
10. **IDEA-0308** · Most-Compressible-First Curriculum · codelengths are free scheduling currency; the most honest, cheapest entry in domain 7, though it is a scheduler not a mechanism.
11. **IDEA-0322** · Fisher-Scaled Local Plasticity · coherent Adam+EWC recombination with drift-triggered anchoring; very implementable, thin novelty.
12. **IDEA-0320** · Realized-Gain Compute Reinvestment · Hedge over sources on realized probe-KL payoffs; clean, cheap, structurally anti-forgetting.
13. **SUR-0047** · Code-to-Weight Crystallization · event-driven distill-then-clear commits with a two-phase retention test; fresh retention mechanism.
14. **IDEA-0369** · Task-Aware Codebook Reassignment Learning · exact linear-sum assignment as the learning loop; fresh discrete mechanism, cubic cost admitted.
15. **IDEA-0313** · Learned Normalized Compression Distance · trainable compressor inside NCD is a real combination, with metric-axiom and cache-drift gaps admitted.

Near-misses: SUR-0058 (learned antiphase curvature probes), IDEA-0349 (latent-generator ES population), IDEA-0352 (verified-escape perturbation curriculum), IDEA-0341 (per-sub-value Hedge).

## 3. Duplicate pairs / clusters found inside my slice

Confirmed pairs (with REVIEW-A where applicable):
- **IDEA-0309 ↔ IDEA-0321** (TEAM07-11/25): identical law θ += η·g(x)·grad with an adaptive information gate; only the gate statistic differs (typicality band vs posterior-KL). REVIEW-A RD_CONFIRMED — **I agree, archive one.**
- **IDEA-0303 ↔ IDEA-0314** (TEAM07-03/18): same per-edge MI-vs-capacity economy; plastic object differs (negotiated capacity scalar vs headroom update gate). REVIEW-A borderline — **agree: family-tag, keep both.**
- **IDEA-0341 ↔ IDEA-0342** (TEAM08A-01/02): multiplicative-weights mass reallocation at the synapse. REVIEW-A cluster 28 — **agree; additionally 0342 reduces to per-neuron EG (REVIEW-B collision #6), so I reject 0342 and keep 0341.**
- **IDEA-0347 ↔ TEAM01A-24** (cross-slice): shared low-dim perturbation basis for ZO estimation, different basis adaptation. REVIEW-A cluster 29 — **agree, borderline.**

Pairs/clusters REVIEW-A **missed** (found by me):
- **IDEA-0345 ↔ IDEA-0360** (TEAM08A-05 / TEAM08B-02): **the same core mechanism** — a Bregman/mirror potential learned jointly with parameters (regret/implicit-differentiation online in 0345; K-step unrolled hypergradients under positive-basis convexity in 0360). Both entries flag the boundary against each other's teams but were never paired by any review. Keep 0345 as primary, 0360 as the convexity-constrained secondary, or merge.
- **IDEA-0346 ↔ SUR-0053** (TEAM08A-06 / TEAM08A-08): regret-matching parameter play duplicated; SUR-0053 inverts state (regret table as model file) but inherits the identical noise-dominated dynamics. SUR-0053 self-flags the near-duplicate; neither REVIEW-A nor the flags registry paired them.
- **Curvature-without-matrices family: {IDEA-0379, IDEA-0380, SUR-0058}** (+IDEA-0348 at the ZO end): all maintain a learned probe bank / gradient-history basis to estimate curvature or descent directions without matrices, with a learned response/selection law. Distinct estimators, one interaction pattern — family tag recommended.
- **Domain-7 MW/dual resource allocators: {IDEA-0311, IDEA-0320, IDEA-0328, IDEA-0331, IDEA-0332, IDEA-0319}**: same skeleton (measure a per-unit information statistic → multiplicative-weights or dual update on a resource allocation) differing mainly in the resource variable (bits, compute shares, task budgets, deletions, regimes, items). Worth a family annotation before any top-tier promotion.
- **Domain-8 learned-meta-control template: {IDEA-0351, IDEA-0352, SUR-0059, SUR-0060}** (learned proposals/annealing over a classical sampler) and **{0335, 0345, 0360, 0363, 0357, 0379, 0380, SUR-0058}** (learned geometry/preconditioner): two large template families; individual entries differ in learned object but the template is repetitive.

## 4. Explicit disagreements with REVIEW-A/B/C

1. **IDEA-0318 (REVIEW-C HIDDEN_COST_TOP #1)** — *partially disagree.* REVIEW-C reads the price as differential entropy of learned representations requiring sampling/KDE (10–100× forwards, "unimplementable as specified"). As written in the entry's own sketch, π = κ(H(Y_r|ctx) − H(Y_r|ctx,m)) prices the **receiver's categorical predictive entropy**, computable from two forward passes (one without, one with the message). My estimate: ~2×+ on priced edges (the 1.3× claim still undercounts the extra receiver forward), not 10–100×. The real killers are different: the pricing signal is the receiver's *self-reported* entropy (gameable, calibration-dependent, admitted) and the alternating-freeze bargaining loop has no convergence story. Verdict SUPPORTING_POOL, not unimplementable.
2. **IDEA-0346 (REVIEW-C MATH_CANNOT_LEARN)** — *agree with the verdict, disagree with the reasoning as recorded.* I re-derived it independently: (a) counterfactual utility differences for quantized ±δ actions are O(δ·|g|), orders of magnitude below minibatch loss noise for usable δ, so the signal is noise-dominated — this alone blocks learning; (b) regret-matching guarantees do not extend to d coupled players updating simultaneously in a nonconvex loss; (c) each parameter is touched every d/p batches. "Chaotic dynamics beyond toys" is a symptom; the noise floor is the mechanism of failure.
3. **IDEA-0333 (REVIEW-C exclusion dispute: lookup-based)** — *partially disagree.* The learning mechanism (rank-promotion updates driven by coding cost) is genuine and central, so exclusion (d) "lookup replacing learning" is not violated. I keep **FLAG** (inference is context-indexed list lookup and deserves the auditor's ruling) but I reject the entry on prior-art grounds instead: it is a variant of self-organizing sequential search (Rivest 1976) / move-to-front / PPM, a family the registry cites only partially.
4. **REVIEW-A cluster 4 (RD 0309/0321), cluster 5 (RD probable 0310/TEAM02A-24), cluster 6 (borderline 0303/0314), cluster 28 (0341/0342), cluster 29 (0347/TEAM01A-24), cluster 30 (SUR-0056/TEAM01B-21)** — all **confirmed**; no disagreements. For 0340 REVIEW-A's "genuinely different" call within cluster 6 also confirmed.
5. **REVIEW-B** — IDEA-0312 "prequential ≈ online SGD" (collision #9): confirmed as KNOWN, rejected. IDEA-0342 "sharpen delta vs per-neuron EG": I sharpened it and found no load-bearing delta (granularity + sign slots), hence REJECTED. IDEA-0306 prior-art honesty UNCERTAIN: the registry's own citations are fine; my concern is the exclusion-adjacency, recorded as FLAG.
6. **REVIEW-C entries I verified and confirmed:** 0311 (savings-per-bit estimator undefined → HOLD with a specific measurement question), 0338 (R× ladder cost understated, knee instability → REJECTED as Type B failing component usefulness), 0336 (entropy gaming; I add: the sketch defines the trust set as KL(p_θ‖p_θ′) while the adaptation line uses predictive-entropy shift — two different constraints), 0361 (2m evaluations; I add: the σ-update formula shrinks bandwidth where variance is large, contradicting the prose "grow where they explode"), 0372 (O(d²) local models), 0373 (on-policy collapse), 0380 (transient O(k·P) basis).
7. **TEAM10D-07 (disguised renaming, leaky RLS)** — checked per instructions: it is a domain-10 Type B entry and is **not** in my slice; I grepped my 96 entries for leaky-RLS-like restatements and found none. IDEA-0054, IDEA-0077, IDEA-0128 are also outside my slice (domains 1–3); only IDEA-0318 and IDEA-0346 from the watchlist fell in my slice, and both are engaged above.

## 5. Weak spots of the registry in domains 7–8

- **Domain 7 is one skeleton worn five ways:** measure an information statistic (MI / codelength / surprise / capacity) → gate, allocate, or grow with a multiplicative-weights or dual update. Sub-families that look like renamed variants: gated-update {0309, 0321}; edge-MI economy {0303, 0314, 0340}; MDL schedulers {0308, 0310, 0312, 0328, 0330, 0311, SUR-0047, SUR-0050}; MW allocators {0311, 0319, 0320, 0328, 0331, 0332}. The plastic *variable* changes; the interaction rarely does.
- **Domain 8 is dominated by a "learned meta-control over a classical optimizer" template:** learned proposals over SA/basin-hopping/annealing (0351, 0352, SUR-0059, SUR-0060); learned geometry/preconditioners (0335, 0345, 0360, 0363, 0357, 0379, 0380, SUR-0058); learned structure allocation (0341, 0342, 0355, 0368, 0359); learned population representation (0349, 0353, 0354, 0377, SUR-0055). A few entries are honest that the learned part is a wrapper; several are not.
- **The recurring mathematical failure is estimator definition, not symbols** (echoing REVIEW-C's cross-cutting finding): 0303 (per-edge ΔLoss_ij), 0311 (savings per bit), 0325 (line-search MI probes), 0368 (per-unit ΔL attribution), 0369-adjacent probe costs, 0379 (variance-gradient needs fresh Hv products), SUR-0059 (dP/dβ undefined), SUR-0054 (layer-local loss). In each, the update law is executable only if an unpriced or undefined measurement exists.
- **Cost honesty is bimodal.** TEAM-07 registry entries state costs unusually well (0308, 0309, 0315, 0322); TEAM-08A/08B entries often declare heavy costs honestly (0366, 0380, SUR-0055) but some CH fields still contradict their own sketches (0357: O(d) claimed, O(d·t) written; 0348: m probes claimed to recover d coordinates).
- **Zeroth-order/game-theoretic optimizers self-predict their own deaths** (0346, 0348, SUR-0055, SUR-0056): each admits or tests for information-starvation versus gradients. The registry keeps them as mandated sub-theme attempts; they should not be promoted on narrative.

## 6. Honesty statement

All 96 entries in my slice were individually opened and read in full (core_insight, knowledge_acquisition, adaptation, retention, generalization, mathematical_sketch, training_process, computational_hypothesis, memory_hypothesis, closest_prior_art, potential_distinction, failure_modes, cheapest_falsification_test, exclusion_flags), in seven chunks, with records appended after each chunk. No entry was batched, sampled, or given a placeholder verdict. Where I relied on prior reviews I re-checked the underlying mechanism myself (0318 pricing, 0346 noise floor, 0333 exclusion, 0348 identifiability, 0333/0336/0361 sketch-internal contradictions). All 12 prior_flags in my slice are engaged explicitly in the corresponding records. No registry, clone, or other team's files were modified.
