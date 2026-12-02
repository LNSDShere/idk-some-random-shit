# CANDIDATE_MECHANISMS_COMPARISON

**Document class:** Candidate analysis and selection record (Task D of the Master Research Directive, Part 5).
**Created:** 2026-12-01, work unit `research_charter_20261201`.
**Inputs:** `COMPUTATIONAL_FOUNDATIONS_REVIEW.md` (verified prior art), Stage 2.5/2.5.1 measured results (negative results preserved), Research Memos 01–07.1, Stage 2.6 spec v1.3.5.
**Status:** ANALYSIS ONLY. Nothing here implements anything. EGC implementation remains blocked (O-1/O-2/O-3/O-6/O-9/O-11 pending; O-6 on HOLD).

---

## 1. Decision criteria (fixed before any scoring)

Candidates are ranked on six criteria with pre-declared weights. Scores 1–5 are justified per criterion; no candidate advances on enthusiasm, only on the weighted record.

| # | Criterion | Weight | Rationale |
|---|---|---|---|
| D1 | Likelihood of *learning capability* on the Stage-1 task ladder (prediction, memory/recall, composition, language) | 3.0 | The decisive gate; efficiency without learning is worthless (Stage 2.5 lesson) |
| D2 | Compute-economics potential at equal quality (full accounting) | 2.5 | The mission's core question |
| D3 | Memory profile fit for 4 GB DDR3 CPU-only (RAM, traffic, not just FLOPs) | 2.0 | Memory is where order-of-magnitude claims are defensible (Memo 01 §1.1) |
| D4 | Strength of external evidence (published, independently verified) | 2.0 | Prior evidence reduces falsification risk |
| D5 | Implementation and falsification cost at micro-experiment scale | 1.5 | Fast cheap kills are valuable |
| D6 | Novelty headroom after prior art (what would remain genuinely ours) | 1.0 | Mission demands a defined mechanism, not a rename |

## 2. Master architecture-comparison table

| Mechanism | Mathematical idea | Prior art (closest) | Expected compute cost | Memory cost | Learning properties | Failure modes | Experimental evidence | Current status |
|---|---|---|---|---|---|---|---|---|
| **C1. EGC (event-gated consolidation)** | Surprise-tail gating (statistical, per-channel budget g); delayed local updates over credit spans K_min=65; version-pinned exactness via emission snapshots | e-prop eligibility traces (Bellec 2020); magnitude-sparse training; frozen-error local updates (Akrout 2019); PC-adjacent local learning | BPTT forward + sparse event updates (Stage 2.5.1 measured: 0.32× flops of BPTT) | O(P) + event queues + VP snapshot bound (spec §E.2a) | Local, delayed, gated; no global backward | Stage 2.5: near-chance Copy-64 (0.015–0.017), slow CE budget, variance oscillation | Negative at 115k-param scale (memos 04–07); Stage 2.6 GRU form unimplemented | **HOLD** — owner decisions O-1/2/3/6/9/11 pending; not a Stage-1 starter |
| **C2. Test-time-trained fast-state model (TTT/DeltaNet/Titans family)** | Hidden state is itself a small learned memory M; per-token local update M ← M − η·s_t·∇ℓ(M; k_t, v_t) (delta-rule/gradient write), possibly with learned gating | TTT (arXiv 2407.04620); Titans (arXiv 2501.00663); DeltaNet/Gated DeltaNet (arXiv 2412.06464); fast weights (arXiv 1610.06258) | Forward = state update per token, O(state) MACs; outer training = standard BPTT over short windows | O(state) — constant in sequence length | Writes are error-correcting (one-shot-ish); learning continues at inference | Recall capacity limits; inner-loop cost; outer BPTT still needed | Strong external LM evidence (2024–2025); no project-local evidence yet | **Stage-1 starter** — strongest evidenced candidate |
| **C3. Predictive coding / Z-IL recurrent** | Layer-local prediction errors; iterative inference settles to ≈BP gradients (Z-IL: exact BP on recurrent nets) | PC ≈ BP (arXiv 2006.04182); Z-IL (arXiv 2103.03725); PC review (arXiv 2107.10479) | K inference iterations × forward per token; no backward sweep | O(P) — no trajectory storage | Local objectives; biologically grounded; gradient-exact in limit | Iteration count explosion; inference-phase compute; stability of settling | External: ≈BP equivalence + RNN exactness; internal: none | **Stage-1 starter** |
| **C4. Equilibrium propagation (recurrent)** | Energy-based settle → output nudge (β) → contrastive local updates; EP updates match BPTT gradients in RNNs | arXiv 1602.05179; Ernoult et al. NeurIPS 2019 | 2 settling phases × iterations | O(P) | Local contrastive; energy-defined | Settling cost; β tuning; needs energy-compatible architecture | External RNN evidence; internal: none | Stage-1 alternate (if C3 settling is unstable) |
| **C5. Forward-Forward layer-local** | Goodness G=Σz²; positive/negative passes; no backward | Hinton arXiv 2212.13345; PEPITA arXiv 2201.11665 | ~2–3× forward | O(P) | Layer-local, non-contrastive-ish | **No sequence/recurrent formulation**; negative-data engineering | External: MLP/vision only | Secondary — falsify cheaply, low D1 score |
| **C6. Associative-memory subsystem (modern Hopfield / SDM / VSA binding)** | One-shot writes; retrieval ξ=Xβ or activated-location sums; compositional binding z=x⊙y | arXiv 2008.02217; Kanerva SDM 1988; arXiv 2111.05498; Plate HRR | Cheap writes; retrieval O(d)–O(n) | Store can exceed RAM in superposition | One-shot, interference-limited | Interference/capacity; learned encodings unresolved; no compositional LM | External theory + attention-equivalence; internal: none | Component candidate (memory subsystem), not whole system |
| **C7. Constructive learning (cascade-correlation style)** | Grow units on residual error; freeze subordinates; train readouts only | Fahlman & Lebiere 1990 | Only needed units trained | grows with task | Greedy; cheap early | Per-unit greedy traps; no modern sequence evidence | External classic; internal none | Component (training-economics experiments) |
| **C8. Reservoir computing (ESN/LSM)** | Fixed random recurrent reservoir + trained readout | Jaeger 2001; Maass 2002 | Readout-only training | reservoir state | No representation learning | Cannot form task-adapted features | Classic | **Baseline only** |
| **C9. Neuroevolution / ES** | Population perturbation; rank-based selection | NEAT 2002; ES arXiv 1703.03864 | Many full evaluations | population | Gradient-free | Sample-inefficient at scale | External RL-scale | **Baseline only** |
| **C10. Compression/grammar induction (structure component)** | MDL structure discovery (Sequitur/ADIOS); compression-as-objective | arXiv 2309.10668; Legg & Hutter | Cheap, symbolic | small | Learns form, not grounded semantics | No numeric substrate alone | External | Component (objectives/evaluation) |

## 3. Candidate dossiers (directive items 1–10)

### C1 — EGC (Event-Gated Consolidation) — *preserved candidate, currently blocked*

1. **Central idea (as designed, not as achieved):** spend compute on *surprising* tokens only — a statistical gate (tail quantile of normalized prediction error, per-channel budget) fires events; each event schedules a delayed local update over a credit span; version pinning (emission snapshots) makes delayed updates exact w.r.t. the declared objective.
2. **Mathematical formulation:** Stage 2.6 spec v1.3.5 §D (declared local objective §D.2/§D.6, K-step chain backward §D.3, credit spans §D.7, K_min=65). Frozen — not restated here.
3. **Learning algorithm:** event fire → queue → span recompute (or certified fast path) → sparse Adam application at D10 deadlines; invariants §D.10/§D.10a.
4. **Training complexity:** measured prototype: 272,191 flops/token vs BPTT 845,957 (0.32×) at 115k params [P-emp]; GRU-form counts in spec §E.3.
5. **Inference complexity:** identical to forward (no mechanism change).
6. **Memory complexity:** O(P) + queues + VP snapshot bound (spec §E.2a).
7. **Expected advantages:** update/event sparsity; no trajectory storage; measured op ratio.
8. **Failure modes (measured):** near-chance Copy-64; CE-budget starvation on Shakespeare; oscillation; float32 chain-norm overflow zeroing events silently (memo 07 §4).
9. **Related research:** memo 07 §7 list (e-prop family; frozen-error two-phase updates; magnitude-sparse training).
10. **Minimal falsification experiment:** **already partially run and failed** at prototype scale on the long-range task; the GRU-form falsification (spec §G.5 EGC correctness gate → §G.4-style runs) is *blocked on owner decisions* — not scheduled here. Standing rule: EGC gets no budget until O-items resolve.

### C2 — Test-time-trained fast-state memory (TTT/DeltaNet/Titans family, tiny-scale replication first)

1. **Central idea to test:** knowledge acquisition as *local error-correcting writes to a fast state* M that is part of the model, with standard outer training only over short windows — attacking A2 (no long trajectory), A3 (state as memory), A5 (learning at test time).
2. **Formulation (family; to be instantiated exactly before implementation):** per token, read k_t = K·x_t, v_t = V·x_t; update M ← M − η_t·s_t·(k_t·(Mᵀk_t − v_t))ᵀ (delta-rule form) or M ← M − η_t·∇_M ℓ_mem(M; k_t, v_t) (gradient form); readout y_t = Mᵀ q_t; s_t a scalar (or learned) modulation — *gating candidate* connects to C1's surprise statistics.
3. **Learning algorithm:** outer Adam-BPTT over windows T_w (short), inner updates unrolled exactly; no long-horizon trajectory storage.
4. **Training complexity:** ≈ forward(state update) + short-window backward; per-token ~O(d·d) writes class at d=128 (like DeltaNet).
5. **Inference complexity:** same as training forward — constant per token, no separate phase.
6. **Memory complexity:** O(state) = O(d_k·d_v); **no O(T·L·H) storage** — the DDR3-relevant property.
7. **Expected advantages:** strongest external LM evidence of any family (2024–2025); one-pass-ish retention; constant memory.
8. **Failure modes:** recall capacity bounds (documented in Gated DeltaNet paper); inner-loop cost at larger states; outer training is still conventional BP (not a new mechanism by itself — the *project-relevant* question is whether gated/event-driven variants of the write rule change the economics).
9. **Related research:** TTT arXiv 2407.04620; Titans arXiv 2501.00663; DeltaNet/Gated DeltaNet arXiv 2412.06464; fast weights arXiv 1610.06258.
10. **Minimal falsification experiment:** E2 in the protocol — tiny fast-state model (state d_k=d_v=64, outer H=128) on Copy-64/delayed-recall/associative-recall vs the frozen GRU+BPTT baseline at equal tokens/compute. Invalidated if it cannot clear the constant-symbol ceiling (0.125) where the GRU baseline can (0.127 at prototype; clear marker 0.5).

### C3 — Predictive coding / Z-IL recurrent learning

1. **Central idea to test:** replace BPTT's *stored trajectory* with *iterative local settling* — credit assignment becomes inference; memory traffic collapses to O(P) (attacks A2 + A7 directly; the DDR3 trade).
2. **Formulation:** layers l with activities a_l; errors e_l = a_l − f(W_l a_{l-1}); dynamics ȧ_l = −∂E/∂a_l with E = ½Σ‖e_l‖²; iterate K steps to (near) equilibrium; weights update locally dW_l = e_l·a_{l-1}ᵀ. Z-IL variant gives *exact* BP on recurrent nets at a declared inference moment (arXiv 2103.03725).
3. **Learning algorithm:** per window: iterate inference to tolerance; apply local weight updates; no reverse sweep, no activation tape.
4. **Training complexity:** K_infer × forward per token (K_infer the binding cost unknown at this scale — an experiment, not an assumption).
5. **Inference complexity:** one forward pass (settling only needed during learning).
6. **Memory complexity:** O(P) + current-layer states; no trajectory.
7. **Expected advantages:** exactness theory (≈BP; exact on RNNs in Z-IL); storage → compute trade suited to bandwidth-limited DDR3.
8. **Failure modes:** K_infer explosion; settling instability in recurrent dynamics; wall-clock worse than BPTT even when memory wins.
9. **Related research:** arXiv 2006.04182; arXiv 2103.03725; arXiv 2107.10479; deep-PC arXiv 2506.23800.
10. **Minimal falsification experiment:** E3 in the protocol — same backbone as C2's baseline comparisons; invalidated if K_infer required for Copy-64 learning exceeds the point where (wall-clock, traffic) product already exceeds the GRU+BPTT baseline at equal quality.

### C4 — Equilibrium propagation (recurrent energy form)

As C3 but contrastive (free phase + nudged phase, β-scaled): settled-state difference gives local updates; RNN evidence exists (Ernoult et al. 2019). Falsified cheaply by the same E3 battery if settling phases cost more than PC iterations or β tuning is brittle. Kept as the alternate if C3's iterative inference proves unstable — **not** a parallel starter (D5 cost).

### C5 — Forward-Forward / PEPITA (layer-local, no backward)

1. **Idea to test:** layer-local goodness or error-modulated input, zero backward machinery.
2. **Falsification experiment (E4):** on the *non-temporal* portion only (head/readout adaptation tasks); the candidate is **invalidated as a central mechanism** if no sequence formulation can be defined that beats the trivial ceiling on the delayed-recall family — expected outcome given current literature; cheap to confirm.

### C6 — Associative-memory subsystem (modern Hopfield / SDM / VSA)

Component candidate: one-shot associative writes for a *memory subsystem* beneath a C2/C3 learner; binding (VSA) tested for compositional tasks. Falsification: capacity/interference micro-bench (E5): store m patterns at d=256, measure recall error vs m and vs corruption; invalidated for Stage-1 core if learned encodings cannot beat random-projection encodings on held-out recall at equal memory.

### C7–C10 — components and baselines

Cascade-correlation-style constructive training (C7) becomes a training-economics experiment (E6: parameter efficiency at equal quality); reservoir computing (C8) and ES/neuroevolution (C9) are **declared baselines** for prediction tasks (cheap reference points, expected to fail memory/composition); compression/grammar induction (C10) supplies an MDL evaluation lens and a structure-discovery probe (E7), not a mechanism.

## 4. Scoring and ranking (weights per §1; scores 1–5 with one-line justification)

| Candidate | D1 (×3) | D2 (×2.5) | D3 (×2) | D4 (×2) | D5 (×1.5) | D6 (×1) | Weighted total |
|---|---|---|---|---|---|---|---|
| **C2 fast-state (TTT family)** | 4 (external LM evidence incl. recall tasks) | 4 (constant state; inner-loop cost is the unknown) | 5 (O(state), no trajectory) | 5 (multiple 2024–25 papers) | 4 (tiny replication straightforward) | 2 (family is prior art; gated-write variant is the open slot) | **41.5** |
| **C3 predictive coding/Z-IL** | 4 (≈BP theory + RNN exactness) | 3 (K_infer unknown; may be worse wall-clock) | 4 (O(P), traffic trade favorable) | 4 (theory + 2025 depth push) | 3 (settling tuning nontrivial) | 3 (CPU-scale wall-clock unmeasured — measurable gap) | **35.0** |
| C1 EGC (blocked) | 2 (negative long-range record at prototype; GRU form untested) | 3 (op ratio measured, quality absent) | 4 (O(P)+snapshots) | 2 (internal negatives only) | 5 (all math frozen; but implementation blocked) | 3 (narrow variations remain) | 30.0 — **HOLD, not ranked for execution** |
| C4 equilibrium prop | 3 (RNN evidence exists) | 3 (two settling phases) | 4 | 3 | 2 (energy architecture rewrite) | 3 | 27.0 |
| C6 Hopfield/SDM/VSA component | 2 (no from-scratch LM) | 4 (cheap writes) | 4 | 3 | 4 (micro-bench cheap) | 3 | 28.5 as component |
| C5 forward-forward | 2 (no sequence form) | 3 | 4 | 3 | 4 | 3 | 26.0 |
| C7 constructive | 2 | 3 (training-time economics only) | 3 | 3 | 3 | 3 | 23.5 |
| C8 reservoir | 1 (no representation learning) | 2 | 3 | 4 | 5 | 1 | 21.0 — baseline |
| C9 ES/NE | 1 | 1 | 2 | 4 | 3 | 1 | 15.5 — baseline |
| C10 compression component | — | — | — | — | — | — | component only |

**Resulting order for Stage-1 micro-experiments:** C2 → C3 → (C4 alternate) → components C6/C7 → baselines C8/C9 → C5 falsification confirm. EGC (C1) re-enters only when owner decisions unblock it, at which point it is scored on the same D1–D6 table with fresh evidence. **This ranking is a prioritization of falsification effort, not a verdict of viability.**

## 5. Explicit decision rules going forward

1. A candidate is *killed* (recorded negative, budget moved) the moment its pre-registered invalidation condition fires — protocol §3/§6.
2. A candidate may be *merged* as a component (e.g., C6 memory under C2 learner; C1's gating statistics as the write gate of C2) — merges are declared in the comparison table with their prior-art status re-checked (novelty risk (a) in the review §6 applies to any gated-write claim).
3. The table in §2 is the living record: every new candidate enters with all nine dossier items before any code exists.
4. No candidate's dossier may claim a "central conceptual breakthrough" that its own prior-art row contradicts.
