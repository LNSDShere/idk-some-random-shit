# TEAM-01A Agent Report — Alternative Credit Assignment (Category 1)

**Agent:** TEAM-01A | **Task:** TASK-4A, 500-Idea Intelligence Discovery Program
**Output:** `agents_raw/team_01a.jsonl` (30 records, TEAM01A-01 … TEAM01A-30)
**Date:** 2026-12-02

---

## 1. Methodology

I read `AGENT_SPEC.md` fully and generated 30 raw ideas in one autonomous pass against the domain definition: mechanisms by which outcome credit reaches thousands of internal decisions **without standard backpropagation and without weight-transport assumptions**. I deliberately avoided: predictive coding (TEAM-05), equilibrium/fixed-point learning as a learning principle (TEAM-06), associative memories/fast weights (TEAM-03), and target-propagation/temporal credit (TEAM-01B).

Before finalizing, I inspected TEAM-01B's registry (20 ideas) for cross-team collisions and adjusted two ideas in response:

- Original "Trace-Novelty Gated Broadcast" (too close to TEAM01B-14 *Novelty-Gated Eligibility Traces*) was **replaced** by TEAM01A-12 *Budgeted Trace Auction Credit* (third factor allocated by bids + depletable accounts, mechanism-design style — a genuinely different construction).
- Remaining family-adjacent ideas were kept but explicitly flagged in `notes` (see §4).

Every idea carries: a mechanism-level `mathematical_sketch` with explicit equations, concrete falsification tests with numeric observables, honest confidence labels, and prior-art naming where a famous method is close.

## 2. Coverage map (sub-theme → ideas)

| Sub-theme | Ideas | Count |
|---|---|---|
| (a) forward-only credit | 01 Deferred Forward Credit Token, 02 Interface-Tangent Forward Credit, 03 Streaming Sufficiency Summaries | 3 |
| (b) synthetic/decoupled gradient interfaces | 04 Corridor Decoupled Interface, 05 Drift-Corrected Twin Interface | 2 |
| (c) layer-local non-gradient objectives (vote/agreement/contrast) | 06 Adjacent-Layer Agreement Vote, 07 Probe-Win Contrast Credit | 2 |
| (d) feedback-alignment family with NEW interactions | 08 Bandit Alignment Pool, 09 Learned Low-Rank Feedback Correction | 2 |
| (e) three-factor / neuromodulatory broadcast (novel third-factor construction/routing) | 10 Uncertainty-Routed Modulator, 11 Regressor Third Factor, 12 Budgeted Trace Auction Credit | 3 |
| (f) layer critics of downstream loss | 13 Prediction-Market Critic Sensitivity, 14 Critic Disagreement Credit Scaling | 2 |
| (g) attention-routed credit (cross-layer) | 15 Learned Credit Router Gates, 16 Key-Query Credit Attention | 2 |
| (h) graph-process / relay credit | 17 Reverse Random-Walk Credit Particles, 18 Learned Relay Automaton Credit | 2 |
| (i) spike-timing / phase credit | 19 Phase-Lag Oscillatory Credit, 20 Latency-Carried Error Credit | 2 |
| (j) intervention-based credit | 21 Coalition-Sampled Shapley Credit, 22 Cached Counterfactual Re-Routing | 2 |
| (k) local implicit differentiation per block | 23 Block-Local Adjoint Chaining | 1 |
| (l) structured finite-difference / SPSA credit | 24 Shared Structured Perturbation Basis | 1 |
| (m) quantized / 1-bit transport with error feedback | 25 Learned-Threshold Bit Credit Transport | 1 |
| (n) asynchronous staleness-as-information | 26 Staleness-Priced Credit Decay | 1 |
| (o) rank/order-only credit | 27 Rank-Only Layer Matching | 1 |
| (p) internal teacher-student distillation | 28 Rotating Internal Teacher Distillation | 1 |
| (q) differentiable tag store for credit | 29 Breadcrumb Tag Credit Store | 1 |
| (r) per-unit regret / multiplicative weights | 30 Unit Regret Hedge Gating | 1 |

All 18 sub-theme bullets covered (≥1 each); quotas satisfied.

## 3. Counts

- **Raw ideas:** 30
- **Type A (mechanism hypotheses):** 25 (83.3%) — exceeds the ≥75% gate
- **Type B (supporting components):** 5 (16.7%) — 02 (tangent transport substrate), 14 (reliability scaler), 25 (bit channel), 26 (async substrate), 29 (tag store)
- **Status:** all `candidate`; **confidence distribution:** 19 medium-low, 7 medium, 4 low
- **Validation:** all 30 lines parse; all 26 schema keys present and non-empty; unique names/IDs; equations present; no placeholder tokens. Parts deleted after validation.

## 4. Self-flagged near-duplicate risks (within-team and cross-team)

Within team (same family, distinct mechanism, kept deliberately):
- 06 vs 07 — non-gradient candidate competition (cross-layer agreement vs within-layer probe election).
- 10 vs 11 vs 12 — three-factor family; novelty respectively in routing-by-uncertainty, regressor-constructed third factor, budgeted-auction allocation.
- 13 vs 14 — critic family (direction from readout vs magnitude from ensemble disagreement).
- 15 vs 16 — credit dispatch family (policy gating vs key-query retrieval).
- 19 vs 20 — timing family (phase vs latency coding).
- 21 vs 22 vs 30 — probe-based credit family (Shapley sampling vs cached counterfactual re-routing vs regret-hedge gains).
- 04 vs 05 — decoupled interface family (interval corridor vs residual drift correction).
- 17 vs 18 — graph relay family (stochastic particles vs learned relay automaton).

Cross-team (flagged in `notes`, distinctness argued in `potential_distinction`):
- 10 vs TEAM01B-06 (variance gates plasticity): mine reallocates a single broadcast scalar via learned predictors; theirs carries per-unit variance in messages. Thin but real distinction.
- 27 vs TEAM01B-17 (order-statistics oracle): mine is a full ordering objective with no magnitudes; theirs gates per-connection deltas using rank statistics.
- 22 vs TEAM01B-03 (counterfactual probes): mine intervenes on internal activations from cache with a learned counterfactual generator, credit = causal delta; theirs perturbs output space for Gauss-Newton targets.
- 29 vs TEAM01B-13 (sensitivity store): mine holds batch-scoped low-rank activation tags for within-pass credit readback; theirs checkpoints temporal sensitivities.
- 15 vs TEAM01B-17: both train gates via gated-vs-ungated comparisons; mine is cross-layer dispatch trained on global outcome differences.

## 5. Prior-art uncertainties

- Baydin et al. forward-gradients work: year 2022 cited at [medium] confidence; exact venue not verified.
- Weight mirror (Kunin et al.): year given as 2019 at [medium]; may be 2020 in final venue.
- Zenke & Ganguli spike-learning cited via SuperSpike (2018) at [medium]; I did not verify the exact title of their event-time backprop paper.
- Karimireddy et al. error-feedback/signSGD: year 2019 [medium].
- "Gradient routing" (idea 15): recent and fast-moving; cited generically at [low] confidence, details left to reviewers.
- Recht et al. 2011 cited separately from Hogwild! (Niu et al., 2011) at [medium]; the exact companion paper is uncertain.
- SPSA (Spall, 1992), FA (Lillicrap et al., 2016), DFA (Nøkland & Eidnes, 2019), DNI (Jaderberg et al., 2017), DEQ (Bai et al., 2019), equilibrium propagation (Scellier & Bengio, 2017), R-STDP (Izhikevich, 2007), e-prop (Bellec et al., 2020), NTM (Graves et al., 2014), distillation (Hinton et al., 2015), born-again (Furlanello et al., 2018), MWU (Littlestone & Warmuth, 1994; Freund & Schapire, 1995), influence functions (Koh & Liang, 2017), Hogwild! — all cited at [high] as required anchors.

## 6. Honest shortfalls and weaknesses

1. **Confidence is low overall** (no idea above "medium"): nothing here has been implemented or experimentally validated; all falsification tests are proposals, not results.
2. **Timing-based ideas (19, 20) and rank-only credit (27) are flagged low confidence** — bandwidth concerns are real; one scalar/pulse per pass may simply be too little information.
3. **Idea 18 (Learned Relay Automaton)** has the highest variance in my set: reinforcement over many relay parameters may be impractical; flagged in-field.
4. **(k) got only one idea** because the fixed-point-learning neighborhood is TEAM-06's turf; I kept strictly to local IFT credit transport.
5. **Memory honesty:** 22 (activation cache) and 29 (tag store) have dominant temporary memory costs, stated in-field rather than hidden.
6. **Falsification thresholds are chosen by me** and may be too lenient or too strict; reviewers should treat them as starting points.
7. No WebSearch was used; prior-art verification is bounded by my internal knowledge — exhaustive review is deferred to reviewer agents as instructed.

## 7. Coordination compliance

- No predictive-coding variants produced (idea 03 explicitly predicts the final outcome, not other layers' activities).
- No equilibrium-propagation-style learning principle (idea 23 is transport-only, DEQ named as prior art, boundary noted in-field).
- No fast-weight/associative-memory mechanism (idea 29 is training-time-only, no inference role; noted against the lookup-based exclusion).
- No target-propagation or cross-timestep temporal credit (traces in 10–12 are within-pass; noted in-field).
- Exclusion flags: all 30 records carry `exclusion_flags: ["none"]`; idea 30 explicitly annotated as not sparse-net-shortcut.
