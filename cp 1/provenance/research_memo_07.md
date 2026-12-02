# Research Memo 07 — Stage 2.5: first neural learning prototype

**Status: implemented, run, measured. A 115,907-parameter EGC that actually learns exists (`scripts/egc_nn.py`), together with two comparison systems, five synthetic tasks, Tiny Shakespeare, and 62 recorded runs (0 failures). The headline scientific result is double-edged and is reported as measured: the event-gated learner learns next-token structure at ~0.35× the measured MACs of BPTT but loses on quality; delayed copying is not learned by ANY arm — including the full-BPTT control with a window spanning the delay — so the failure is architectural, not mechanism-specific. Labels: [P] derived, [P-emp] measured, [H] hypothesis, [D] design-only. No estimated operation saving is claimed as demonstrated; every efficiency number below is a counter value.**
Prior: memos 01–06; Stage-2.4.1 review approved the direction and demanded execution.

---

## 0. Response register

| review item | where addressed |
|---|---|
| §1A version-pinned readout memory (immutable versions + refcounting) | `VersionStore` in `egc_nn.py` (copy-on-write under references); measured, not estimated: **226 KB peak live, 0 copies at prototype event rates** (§4) |
| §1B memory by prediction horizon, not queue residence | rings sized by horizon (depth 8 for lag-4 heads + chain context); queue depth applies only to tags; ring peaks measured per run (§4) |
| §1C direct long-horizon prediction ≠ BPTT credit | two separate systems measured on the same tasks (§5, §6) |
| §1D BPTT backward MACs for one-hot inputs | column-scatter backward implemented in both systems; measured BPTT MACs 313.7–329.7k/token vs the dense-formula 345.6k (§4) |
| §1E arithmetic / nonlinear / control / memory traffic | `Ops` counter, four categories, recorded per run, eval excluded (§4) |
| §1F Kish ESS = (1+β)/(1−β) | `KishHist` docstring + constant in every JSON; β=0.98 → ESS 99, distinct from time constant 50 (§2) |
| §2 three systems | EGC-A, EGC-VP, BPTT-EGC (+declared diagnostic T_w=1024 arm) |
| §3 tasks | ntp (2nd-order Markov), copy-64/256/1024, variable-delay with distractors, Tiny Shakespeare |
| §4 hardware | CPU-only, numpy, peak RSS 38–68 MB measured per process; streaming episode generator; corpus cache 1.11 MB |
| §5 measurements | tokens, 4-category op counters, wall-clock, peak RAM, val BPB, copy accuracy, update stability, 2–3 seeds per cell |
| §6 novelty discipline | §7: positioned against e-prop, predictive coding, RTRL family, synthetic gradients, Forward-Forward |
| §7 scaling requirement | §9: the only measured advantage (ops) must persist 100k→1M→10M; no positive long-range result exists yet to scale |

**Not done (declared):** no lr/timing sweep beyond the declared EGC calibration (§3); Tiny Shakespeare run at 150k tokens only (~14% of one epoch) — a first signal, not a language-modeling result.

---

## 1. What was built

`scripts/egc_nn.py` (numpy-only, ~800 lines) implements the memo-06 layer-wise causal schedule A–H as real code: phase-A errors against frozen predictions, phase-B/F quantile gates (lazy per-bin EMA histograms, β=0.98, 95th-percentile thresholds, refresh every 16 tokens), deadline queues per shared matrix (Kc=32, U∈[0,32], calm batching, emergency drains, caps 20/20/13), and phase-C/G drains applying normalized event updates. BPTT-EGC shares `init_params` (same shapes, same seed ⇒ identical initialization), identical heads, identical masked losses; TBPTT-64 with Adam(3e-3). The diagnostic arm is TBPTT-1024 (same per-token backward cost, 16× fewer Adam updates — a real trade-off, reported as measured).

**Fairness protocol [D, declared]:** equal parameters (115,907 — verified in code), equal init seed, equal streams (seeded per task+seed), equal budgets, equal eval (capped curve evals, full final eval), equal loss definitions and masks (CE on answer positions only; h1/h4/L2 auxiliary losses at every position). Hyperparameters: BPTT lr=3e-3 fixed; EGC rates calibrated on ntp only (5k–10k tokens, 12-point sweep), selected **η_r=0.15 (readouts), η_w=0.002 (recurrent chains)** — declared, not tuned per task.

**Two implementation bugs were caught by controlled micro-tests during bring-up and are part of the record [P-emp]:** (i) a global sign flip in the EGC event updates (descent is `V += η·e⊗ẑ` given `e = target − pred`; BPTT was unaffected because its gradients feed Adam, which subtracts — the asymmetry is what exposed it); (ii) per-event normalization of `e` is unstable on softmax readouts (normalized updates diverge on a *static* 2,000-sample memorization problem, BPB 6.7→39.5), so readout updates use raw bounded residuals and only the recurrent chain direction is normalized (matching the memo-05/06 declared unit-δ convention).

---

## 2. Spec fixes, measured (review §1)

- **A (version pinning).** Readout matrices live in a `VersionStore`: versions are immutable; every emitted prediction pins the current version (rc+1) and releases it at target arrival (fired chains read the pinned matrix at fire time, then release); a write under references copies first (COW). Measured over the full matrix: **peak live pinned bytes 226 KB** (vs the 405 KB static estimate — the COW mechanism copies only when drains cluster within a lag-4 window, which did not happen at prototype rates: **0.0 copies per run**), zero unbounded growth, and every chain provably reads an emission-time matrix [P-emp]. This replaces memo 06's estimate with a measured number and a mechanism.
- **B (horizon-sized memory).** Snapshot rings are depth-8 (lag-4 horizon + chain context), separate from the deadline queues; measured ring peaks 8/8 (always full by design — the depth is the accounting, not the occupancy). Queue residence (Kc+U=64) now applies only to tags, which carry their own factors. The cost-model formula for snapshot memory becomes Σ_channels rate×(horizon+context)×size — for any future ladder rung h≥64 this dominates the old queue-residence formula by ~horizon/64× [P-arith].
- **C (direct vs temporal credit).** Implemented as two systems on identical tasks; the h4 head in EGC is a direct supervised prediction whose update touches only emission-time factors; BPTT-EGC propagates output errors through recurrent chains. The measured difference is in §6.
- **D (one-hot backward).** Both systems read the active input column in the forward pass (d MACs, not d·v) and scatter a d-length column in the backward; the measured BPTT MAC count (329.7k/token at T_w=64 incl. Adam's ~14.5k) sits below the dense-formula 345.6k exactly by the predicted one-hot savings (~16.3k) [P-emp].
- **E (op categories).** Per-token measured: EGC-A 118.2k arithmetic MACs, 394 nonlinear, 166 control, 481 KB estimated traffic; BPTT-64 329.7k / 4,010 / 66 / 1,547 KB (Adam's elementwise passes dominate its nonlinear count). Traffic is an estimate (params touched × 4 B), declared.
- **F (Kish ESS).** Constant recorded in every result JSON: ESS = (1+β)/(1−β) = **99** at β=0.98 (time constant 50). This tightens memo 06's quantile-noise account: the gate estimates its threshold from ~99 effective samples, not ~50.

---

## 3. Tasks and budgets [D]

ntp: 2nd-order Markov chain over 20 symbols (100k tokens). copy-L: episodes [content L][delim][answer L], 8 content symbols, masks on answers (120k/200k/300k tokens for L=64/256/1024). vardelay: L~U[16,40], K~U[8,22] distractor symbols before the delimiter (120k). Shakespeare: the canonical 65-character corpus (1,115,394 bytes — the same file the cost model's corpus cache line always referred to), 150k train tokens, val = last 4,000 chars. Seeds: 3 (synthetic), 2 (Shakespeare), 1 (diagnostics). EGC calibration sweep (12 points) summarized in §1.

---

## 4. Measured compute and memory (review §5: no estimated savings)

| | EGC-A | EGC-VP | BPTT-EGC (64) | BPTT-EGC (1024) |
|---|---|---|---|---|
| MACs/token | 118.2k | 117.9k | 329.7k | 313.7k |
| **measured MAC ratio** | **0.358** | **0.357** | 1 | 0.952 |
| nonlinear/token | 394 | 394 | 4,010 | 614 |
| control/token | 166 | 191 | 66 | 65 |
| traffic KB/token | 481 | 480 | 1,547 | 1,272 |
| peak RSS (max over tasks) | 48 MB | 49 MB | 41 MB | 49 MB |

The measured ratio 0.36 confirms the cost-model MAC-eq prediction (0.364) at implementation level — but as **measured counters**, not estimates [P-emp]. Wall-clock is Python-interpreter-dominated at this scale (12–49 s/run) and is recorded, not used for claims. Memory: peak RSS 38–68 MB across all 62 runs — three orders of magnitude under the 4 GB target; itemized model memory (params 0.44 MB, Adam 0.88 MB for BPTT, activations 0.18/1.9 MB, pinned ≤0.23 MB, corpus 1.11 MB) is in every JSON. **RAM monitoring is per-process `ru_maxrss`** (each run in its own subprocess so peaks are not inherited).

---

## 5. Results (equal budgets; full tables in `download/stage25_results.md`)

- **ntp:** BPTT-EGC 4.228±0.018 BPB; EGC-A 5.134±0.142; EGC-VP identical to EGC-A (pinning never differed: at prototype rates the pinned version was always the current one at fire time). Both EGC curves oscillate (gate-driven sparse updates; curve 4.46→4.81→5.13 across final thirds) — the mechanism learns, unstably.
- **Shakespeare:** BPTT-EGC **3.410±0.008** BPB; EGC 5.092±0.036 (worse than the ~4.5 unigram baseline — the CE channel's 5%-event budget is too slow a path for even unigram statistics in 150k tokens).
- **Delayed copying (chance 0.125):** **no arm learns.** copy-64: EGC 0.035±0.049 (and 0.063 at 600k tokens, below chance — it learns a *local* strategy that anti-correlates with recall); BPTT-64 0.128; BPTT-1024 0.131. copy-256/1024: everything ≈ chance.

---

## 6. The decisive control and the honest diagnosis [P-emp]

The review's purpose was evidence about long-range learning. The critical experiment is the **bptt-1024 diagnostic on copy-64: 600k tokens (4,650 episodes), lr=0.01, window spanning the full 65-step credit path — accuracy 0.124 = chance.** Conclusions:

1. **The failure is not EGC's mechanism.** With full temporal credit available, the architecture still fails. The binding constraint is the **ungated 2-layer tanh recurrence at d=128** (plus per-window Adam scheduling at T_w=1024): it neither stores 64 random symbols reliably nor optimizes through 4,650 episodes at these rates. This matches the known sensitivity of vanilla RNNs on synthetic copying, where gated units are standard.
2. **EGC's specific signature:** on copy tasks its L2 auxiliary heads diverge — measured chain norms reach float32 overflow (‖δ‖² sums to inf), and the normalized update then becomes exactly **zero**: events are silently dropped. No NaN propagation occurs (verified: parameters finite through 200k tokens; argmax distribution skewed but not collapsed). This is a real defect of the current chain design, not of gating per se.
3. **Direct long-horizon prediction (spec-fix C) did not substitute for credit:** the h4 heads alone gave EGC no copy ability, as predicted in memo 06 — the ladder-head hypothesis (h64/h1024) remains the designed answer and is now the top-ranked next-stage experiment, *conditional* on first fixing state capacity (gated units), because a mechanism cannot retrieve what the state never stored.
4. **Quality-per-op picture:** at 0.358× MACs, EGC is *worse* on every quality metric measured. The efficiency claim remains a cost claim, not a learning-quality claim [P-emp].

Stability of historical updates (measured, §4 of results file): applied-chain norms by age bucket are statistically indistinguishable across ages where data exists (V1: 1.23 at age 32–40, n=215k; 1.46 at 41–48, n=308) — no age-dependent degradation is measurable at prototype rates; the drain-age distribution is dominated by calm batching at age ≈ Kc by design. BPTT window gradient norms: mean 74, max 58k (ungated architecture, no clipping — declared).

**Invariants held [P-emp]:** deadline violations = 0, premature (target-unavailable) applications = 0, exactly-once application = true, max latency ≤ 50 ≤ Kc+Kmax across all EGC runs — the memo-06 causal schedule survives contact with real training.

---

## 7. Novelty discipline (review §6)

EGC as implemented combines known mechanisms and must be presented as such: event/eligibility-style local tags that carry (δ, u) to a later update are the **e-prop** family (Bellec et al., 2020 — eligibility traces for RNN/SNN training) and the RTRL-approximation lineage (Williams & Zipser 1989; Mujika et al. 2018); frozen-error local readout updates are the two-phase/decoupled-interface idea (Akrout et al. 2019) and predictive-coding-adjacent local learning (Millidge, Tschantz & Buckley 2021); auxiliary predictive heads are standard auxiliary losses; quantile-gated sparse updates are a form of magnitude/significance-based sparse training; Forward-Forward (Hinton 2022) and feedback alignment (Lillicrap et al. 2016) are alternative local-learning baselines we have *not yet* run and must notimplicitly compare against. **Claim discipline going forward:** the project's novelty candidates are (a) the *statistical gating* rule (fire on the tail quantile of a normalized surprise, budget g per channel) rather than magnitude thresholds, (b) the *version-pinned exactness* mechanism for lag-k local updates with measured COW cost, and (c) the end-to-end accounting discipline (spec fixes D/E/F). None of these is a new learning paradigm; each is a variation with measured cost/benefit. The 2.5 results *weaken* any strong local-learning claim: gated local updates lost to BPTT on every task where BPTT could apply credit, and neither solved the long-range task.

---

## 8. Remaining hypotheses (ranked, falsifiable)

1. **Gated state units (GRU-style L1/L2)** — the measured binding constraint for copy at d=128 [H; test: rerun the bptt-1024 copy-64 control with gated units; if it learns, rerun EGC on the same backbone].
2. **Chain-magnitude repair** — log-space or float64 norm computation for δ, or per-channel chain clipping, so overflow cannot silently zero events [H; test: L2-head ‖δ‖ distribution under repaired norms].
3. **Ladder heads h64/h1024 as direct long-horizon predictions** (memo 03 mechanism), now on top of (1) [H; the mechanism cannot help until state capacity exists].
4. **CE-channel learning speed** — EGC's Shakespeare failure is a budget problem: 5%-event CE updates move C too slowly; a declared CE-bias-only fast path (always-apply on the bias vector) is costed at +~19 ops/token [D, untested].
5. **EGC variance** — the ntp oscillation suggests per-event η decay (η ∝ 1/√events) or batch-of-events normalization [H].
6. **Version pinning at higher rates** — 0 copies at prototype rates means pinning is untested where it matters (dense-event regimes or larger η_w); test with forced drain clustering [H].

---

## 9. Ultimate scaling requirement (review §7)

The question after every positive result: **does the advantage survive 100k → 1M → 10M parameters?** Stage 2.5 produces exactly one candidate advantage — measured op ratio 0.358 with all five losses active — and zero positive long-range learning results, so there is currently **no learning-quality advantage to scale**. The scaling plan for the next stage: M1 (1M params) reruns ntp/Shakespeare with the same counters (does the MAC ratio hold as d grows and one-hot savings shrink relative to d² terms?), while the copy control with gated units establishes whether the long-range question can even be asked at M1. The 4 GB objective is untouched by these failures: peak RSS at 100k params was ≤68 MB, and the structural memory argument (event snapshots vs TBPTT caches, ~384×) is unchanged [P-arith]. What changed is honesty about the learning side: the mechanism must first demonstrate *any* delayed-recall learning before efficiency comparisons mean anything.

---

## Claims register

[P] spec-fix arithmetic (one-hot MAC savings, Kish ESS, horizon-sized memory); VersionStore correctness (immutable versions, refcount COW, release-at-arrival); 115,907-parameter parity; hard causal invariants.
[P-emp] all §4–§6 numbers; the two bring-up bugs; the copy-64 control (bptt-1024, 600k, lr=0.01 → chance); float32 chain-norm overflow with silent event zeroing; pinned peak 226 KB / 0 copies.
[H] gated-units hypothesis; ladder-head hypothesis; chain-repair; η decay; pinning value at clustered drains.
[D] calibration protocol; eval capping; diagnostic lr/budget; traffic estimate (cache effects ignored).
**No BPB/accuracy advantage is claimed for EGC. No estimated saving is claimed as demonstrated. No novelty beyond the three variations listed in §7 is claimed.**

*Artifacts: `scripts/egc_nn.py`, `scripts/run_stage25.py`, `scripts/aggregate_stage25.py`; per-run JSONs + aggregated tables `download/stage25_results.md`; corpus `scripts/data/tiny_shakespeare.txt` (1,115,394 B, 65 chars). All 62 runs exit 0.*
