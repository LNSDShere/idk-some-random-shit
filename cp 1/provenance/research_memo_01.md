# Research Memo 01 — Discovering a low-computation neural learning system

**Stage 1: plausibility assessment, literature mapping, three candidate mechanisms, selection, falsification design**
Date: 2026-11-28 · Hardware target: 4 GB DDR3 laptop, CPU-only, NumPy-class dependencies
Companion artifact: `scripts/cost_model.py` (all arithmetic below is computed there, not estimated by hand)

---

## 0. Scope and integrity statement

Nothing below is proven. Section 1 is an argument, Section 2 is verified literature, Sections 3–4 are hypotheses with preliminary mathematics, Section 5 is a pre-registered falsification design. Where a component of a candidate overlaps known work, the overlap is named explicitly. Where I could not verify whether prior art exists, that is stated as an open novelty risk, not assumed away.

---

## 1. Is the objective scientifically plausible?

**Verdict: partially plausible, with a quantifiable ceiling that must be stated up front.**

### 1.1 The forward-pass floor

Any learning system must, at minimum, run its own network once per token. If the forward pass costs `F` MACs (multiply-accumulates) per token, no learning mechanism can beat `1.0 × F` total training cost. Conventional backprop training costs approximately:

- forward: `1.0 × F`
- backward (BPTT/backprop): `≈ 2.0 × F` (both dWeights and dInputs passes)
- optimizer (Adam): `≈ 6 elementwise ops/parameter/step` — which, at small scale, is *not* negligible

The cost model (`cost_model.py`) makes this concrete at tiny scale (GRU-1L, d=128, char vocab 65):

| system | forward | learning | update | total | forward share |
|---|---:|---:|---:|---:|---:|
| GRU + BPTT(512) + Adam | 90,240 | 180,480 | 492,288 | 763,008 | **11.8%** |
| Transformer-2L + Adam | 671,872 | 1,343,744 | 2,458,368 | 4,473,984 | **15.0%** |

Two honest consequences:

1. **Mechanism-level savings from removing backprop are bounded at roughly 2–3×, not 10×.** The "dramatic" claims must therefore come from a *combination* of: (a) backward-pass elimination (≤ ~3×), (b) optimizer elimination or cheapening (large at small scale: Adam's update ops are 64% of the GRU's training cost here), (c) event-gated parameter touching, (d) second-order convergence (fewer passes over data), (e) better representation-per-MAC. A candidate that only removes the backward pass is not "dramatically cheaper" — it is ~2–3× cheaper at fixed quality, *if* it matches quality.
2. **Memory savings can be far larger than FLOP savings.** BPTT stores `O(T·L·d)` activations (16.1 GB at d=4096, L=80, T=2048); streaming mechanisms with O(P) memory need ~10 MB at the same scale. Memory, not FLOPs, is where "order-of-magnitude" claims are defensible.

### 1.2 Evidence that non-backprop learning can work at all

- Predictive coding is asymptotically equivalent to backprop on arbitrary graphs under iterative inference (Millidge, Tschantz & Buckley, 2020); in 2025 it is being pushed deep (arXiv 2506.23800; Sakana AI's Augmented-Lagrangian PC claims 1000-layer training without backprop).
- e-prop (Bellec et al., Nature Communications 2020) approximates BPTT with per-synapse eligibility traces at O(P) per-step cost and matches BPTT on several sequence tasks.
- Forward-Forward (Hinton, 2022) trains real networks with two forward passes and no backward pass, though not yet on language.
- Test-time-trained state models (TTT, arXiv 2407.04620; Titans, arXiv 2501.00663, NeurIPS 2025) show that *gradient learning inside the forward pass* measurably improves language modeling — evidence that "learning as computation" is a productive direction.

So: eliminating backprop is demonstrably possible; eliminating *quality loss* while doing so is the open problem.

### 1.3 What is NOT currently plausible (state of evidence, 2026)

- 10×+ FLOP reduction at equal perplexity: no verified published result achieves this for language modeling. I treat it as an open aspiration, not a plan.
- Frontier-scale training on a 4 GB laptop: excluded from scope; we develop and falsify *mechanisms* at 10⁴–10⁶ parameters and extrapolate honestly.

---

## 2. Literature review: closest existing approaches

All citations below were opened or verified this session (arXiv IDs only where directly confirmed).

| Approach | How it learns | Cost / step | Memory | Key weakness | Unresolved | Overlap with our goal |
|---|---|---|---|---|---|---|
| **Backprop/BPTT** (baseline) | reverse-mode chain rule over stored trajectory | ~3× fwd + optimizer | O(T·L·d) activations | trajectory storage; episode boundaries | — | the thing we replace |
| **Forward-Forward** (Hinton, arXiv 2212.13345, 2022) | per-layer local "goodness" on positive/negative passes | ~2–3× fwd, no backward | O(P), no trajectory | no accepted sequence/LM formulation; layer-greedy | scaling to LM; negative-data engineering | local, no-BPTT learning |
| **Predictive coding** (Rao & Ballard 1999; Millidge et al. 2020; 2025: arXiv 2506.23800, Sakana ALM-PC) | local prediction errors; iterative inference; ≈ BP in limit | K inference iters × fwd | O(P) | inference-phase cost; needs many settling iterations | LM-scale evidence still thin | local error-driven updates |
| **Equilibrium propagation** (Scellier & Bengio 2017) | settle to energy equilibrium, nudge output, contrastive local updates | 2 settle phases × iterations | O(P) | settling cost; contrastive pairs; no LM results | hardware promise vs CPU cost | implicit/energy credit |
| **e-prop** (Bellec et al., Nat. Comms 2020) | per-synapse eligibility traces × broadcast teaching signal | O(P)/step | O(P) | factorized approximation of RTRL; error must be broadcast | approximation fidelity in deep stacks | forward-time credit, streaming |
| **HiPPO** (Gu et al., arXiv 2008.07669, 2020) | online polynomial projections of history | O(N)/token | O(N) | fixed basis; basis is hand-designed math | learned compression of history | principled streaming memory |
| **S4/Mamba** (Gu et al. 2021; Gu & Dao, arXiv 2312.00752, 2023) | selective SSM state | O(d·N)/token | O(d·N) | associative recall / in-context retrieval weakness (documented in Gated DeltaNet paper) | retrieval-style recall | cheap long-range state — **excluded as "our" proposal (renamed SSM)** |
| **RWKV-7 "Goose"** (Peng et al., arXiv 2503.14456, 2025) | dynamic state evolution, constant memory | O(d)/token, channel-wise | O(d²)-ish | same family limits; still conventional training | — | **excluded (renamed RWKV)** |
| **DeltaNet / Gated DeltaNet** (Schlag et al. 2021; Yang et al., arXiv 2412.06464, ICLR 2025) | error-correcting (delta-rule) outer-product memory writes | O(d_k·d_v)/token | O(d_k·d_v) | recall capacity; trained by full backprop externally | capacity bounds | **the delta-rule write is prior art wherever I use local regression updates** |
| **Titans** (Behrouz et al., arXiv 2501.00663, NeurIPS 2025) | neural long-term memory trained by *surprise-gated gradient descent at test time* | memory update + inner SGD per token | O(mem) | inner-loop gradient cost; outer training still standard BP | how much of gains is test-time vs memory | surprise as a learning signal |
| **TTT** (Sun et al., arXiv 2407.04620, 2024) | hidden state = small net trained online by self-supervised inner SGD | inner K steps × fwd | O(inner net) | inner-loop FLOPs; meta-stability | cheap inner objectives | learning inside forward pass |
| **xLSTM** (Beck et al., arXiv 2405.04517, 2024) | exponential gating + matrix memory LSTM | LSTM-class | LSTM-class | LSTM family | — | **excluded (renamed LSTM)** |
| **DEQ / implicit learning** (Bai et al. 2019; Ling et al., ICML 2024) | fixed point + implicit function theorem gradients | k solver iters × fwd | O(P) | solver cost; **Ling et al. 2024: DEQs ≈ not-so-deep explicit models** (capability caution) | sequence-LM usage unclear from this session's searches | IFT-based credit (Candidate C1) |
| **RLS/Kalman lineage** (Lewis 1990; Williams 1990; Puskorius & Feldkamp 1994 NEDEKF; FORCE, Sussillo & Abbott 2009; Zhang et al., arXiv 2109.03220, 2021) | streaming second-order (covariance-inverse) updates | O(d²)/layer/step | O(d²)/layer | covariance memory wall; nonstationarity; Zhang 2021 still uses backprop for gradients, RLS only as adaptive preconditioner, MSE-only | deep streaming LM | second-order streaming (Candidate C3) |
| **BTSP** (Bittner et al., Science 2017; Maass-group BTSP-HDC preprint, bioRxiv 2025.05.15.654220; PubMed review 2026) | abrupt instructive signal tags a seconds-wide window; slow consolidation; *not* pre/post-correlation STDP | event-driven | tags only | no full ML training instantiation found for LM | translating to weight plasticity | **the anchor of Candidate C2** |
| **Event-gated local plasticity (EGLP)** ("Deep Without Gradients: A Forensic Analysis of Local Plasticity", 2026; also "Dynamic nested hierarchies", Jafari 2026) | surprise-triggered sparse weight updates | gated | O(P) | could not access full texts this session; details unverified | verification needed | **direct novelty risk for C2's gating component** |
| **Memory Layers at Scale** (arXiv 2412.09764) | trainable key-value lookup | sparse lookup | large | **lookup-based → excluded by our constraints** | — | excluded |
| **CALM** (Schuster et al. 2022) | token-level early exit | inference-only | — | saves inference, not learning | — | inference-side only |

**Reading of the field (November 2026):** every mainstream "efficient LM" line (Mamba, RWKV, Gated DeltaNet, Titans, TTT, xLSTM) keeps conventional backprop as the *outer* training mechanism and moves efficiency into the *state*. The learning-mechanism lines (FF, PC, eq-prop, e-prop) eliminate or approximate backprop but have either no language results, an expensive inference/settling phase, or a factorized approximation whose fidelity is unproven at depth. BTSP has reached computing (Maass group, 2025) but as a binding mechanism for hyperdimensional codes, not as a training rule for a predictive LM. Surprise-gated updates exist (Titans; EGLP 2026; three-factor SNN reviews), but "event-frozen tags + delayed consolidation as the *training* mechanism of a language model" is, per this session's searches, unclaimed — with EGLP flagged as the closest unverified neighbor.

---

## 3. Three candidate mechanisms

The skeleton networks below are deliberately generic (small recurrent stacks); the *architecture is not the claim* — the learning mechanism is. Every candidate: no backward pass, no stored activation trajectory, streaming, byte-level tokens, no retrieval, no hand-coded language rules.

### 3.1 Candidate C1 — "IDEL": Implicit-Depth Equilibrium Learner

**Fundamental learning principle.** Replace chain-rule credit assignment with implicit-function-theorem (IFT) credit at a *settled* per-token fixed point. The network's per-token computation is an iterative settling process (any number of micro-steps), and the cost of computing parameter sensitivities is *independent of how many settling steps were used*. Credit through time is deliberately *not* modeled (v1); the bet is that frequent small streaming updates make cross-time credit largely redundant at small scale (testable, Section 5).

**Mathematics.** Token embedding `x_t ∈ R^v`; state `z_t ∈ R^d`. Settling map per token:

```
u^(0) = z_{t-1}
u^(i) = (1-τ)·u^(i-1) + τ·tanh(W·u^(i-1) + U·x_t + b),   i = 1..K
z*_t := limit (unique if spectral radius ρ(D·W) < 1, D = diag(tanh'(a*)))
```

`ρ(W)` is bounded by spectral normalization (power iteration every N tokens: O(d²)/N, amortized). Prediction `p = softmax(C·z*_t)`, loss ℓ_t = CE(y_t, p). IFT gives, at the fixed point:

```
∂z*/∂θ = (I − D·W)⁻¹ · ∂f/∂θ
```

No backward pass and no trajectory are needed: the adjoint vector `u` solves `(I − (D·W)ᵀ)·u = g` with `g = Cᵀ(p − y)`, by Neumann iteration `u ← g + (D·W)ᵀ·u` (m steps; converges because ρ(D·W) < 1; truncation error O(ρ^(m+1))). Parameter updates are outer products of layer-local quantities:

```
ΔW = η·(u ⊙ D)·z*ᵀ        ΔU = η·(u ⊙ D)·x_tᵀ        ΔC = η·(y − p)·z*ᵀ
```

**Information flow.** Single forward direction only: input → settling → prediction → adjoint solve inside the same token. No phase distinction between training and inference (training = inference + m adjoint matvecs + update assembly).

**Parameter changes.** Local SGD on IFT gradients; no momentum, no Adam (deliberately, to keep the update term at 1 op/param — Adam would erase the advantage).

**Prediction errors.** `g = Cᵀ(p − y)` enters only the adjoint solve; error correction is the linear-solve solution, not a propagated gradient chain.

**Long-term dependencies.** Carried by the state with a *contraction bound*: a perturbation from token t−k decays like ρ^k. Computed bounds (`cost_model.py`): ρ=0.98 → 1/e-horizon 50 tokens, 1% -horizon 228; ρ=0.99 → 100/458. This is a *quantified limitation*, not a hand-wave: C1 in v1 targets local/mesoscopic structure (phrases, morphology, agreement), not chapter-length context.

**FLOP complexity per token (d=128, v=64, V=65, K=8, m=8, 1 layer).** forward 197,632; learning 163,968; update 197,376 → **total 558,976 MAC-equiv = 0.73× the BPTT-GRU baseline (763,008), 0.71× the depth-matched unrolled-settle reference (790,272)**. Credit cost is independent of K: at K=16 the baseline doubles again, C1 does not.

**Memory.** O(P + d): only the current iterate and adjoint (2 KB vs 3.1 MB activation store for BPTT-GRU).

**Why it might beat backprop-based training.** (a) no backward pass, no trajectory storage, fully streaming; (b) deep per-token computation at constant credit cost; (c) identical settle procedure in training and inference (same substrate, question F).

**Weaknesses.** (1) Contraction caps state memory (numbers above); (2) Neumann truncation bias; (3) dropped cross-time credit — bias grows with update step size; must be compared against TBPTT-64 at equal tokens; (4) at K=1 it is not cheaper than BPTT (parity); (5) novelty risk: DEQ/implicit networks are mature (Bai et al. 2019), and Ling et al. (ICML 2024) argue DEQs are "almost equivalent to not-so-deep explicit models" — i.e., settling depth may buy less capability than hoped. No sequence-LM instance of contraction-controlled IDEL surfaced in this session's searches, but the neighborhood is crowded.

**Nearest prior work:** DEQ (Bai et al. 2019), equilibrium propagation (Scellier & Bengio 2017 — different math: energy + contrastive nudging vs. direct IFT with no second phase), forward-mode/local-gradient RNN training (Lillicrap et al. 2020 survey).

---

### 3.2 Candidate C2 — "EGC": Event-Gated Consolidation network

**Fundamental learning principle.** Learning is *not* continuous. Each layer pursues its own local predictive objective; updates happen only at *surprise events* (gated by an adaptive quantile so the update *budget* is a controllable rate `g`), and each event triggers **two-stage, BTSP-style plasticity**: (i) at event time, freeze a *tag* = the layer-local data responsible for the prediction (input vector, prior state, error direction); (ii) over the next `Kc` tokens, *consolidate* the fix into weights with a decaying rate, conditioned on the system being globally "calm". Information about what to fix is carried by tags through time — **credit over a time window without backpropagation and without stored activations**.

**Mathematics.** Layer ℓ receives input `a_{ℓ,t}` (layer ℓ−1's output; layer 1: embedding), state:

```
z_{ℓ,t} = tanh(W_ℓ·a_{ℓ,t} + R_ℓ·z_{ℓ,t−1})          (generic skeleton)
```

Local objective — the layer must be able to predict its *next* input from its current state (predictive-state, slow-feature flavor after Wiskott & Sejnowski 2002):

```
J_ℓ = E_t ||a_{ℓ,t+1} − V_ℓ·z_{ℓ,t}||²
```

Top layer's local objective is next-token CE on `softmax(C·z_{L,t})` — **the LM objective is literally the top layer's local objective; no global loss exists**. Per-token surprise `s_{ℓ,t} = ||e_{ℓ,t}||²` (or CE at top). Gate: event iff `s_{ℓ,t} > θ_ℓ`, where `θ_ℓ` tracks a running quantile of `s` so that the expected gate rate is exactly the budget `g` (e.g. 5%): updates become an explicit compute knob rather than a hidden property. On event at t, freeze:

```
tag_ℓ = (a_{ℓ,t}, z_{ℓ,t−1}, e_{ℓ,t}),   e_{ℓ,t} = a_{ℓ,t+1} − V_ℓ·z_{ℓ,t}
```

Consolidation over the next Kc tokens (j = 1..Kc), applied only while the low-pass filtered surprise μ_t is below its own quantile ("consolidate when calm"):

```
ΔV_ℓ += η₀·γ^j · e_{ℓ,t} · z_{ℓ,t}ᵀ                                   (fix frozen prediction)
ΔW_ℓ += η₀·γ^j · (V_ℓᵀ·e_{ℓ,t} ⊙ tanh'(h_tag)) · [a_tag; z_prev_tag]ᵀ  (one-step LOCAL chain)
```

The second line uses only layer-internal quantities (its own V, its own activation derivative at the frozen token): **a local delta-rule on a local objective, not backpropagation** — no cross-layer message passes, ever. Top layer on CE event: `ΔC += η·(y − p)·z_topᵀ`.

**Information flow.** Strictly feed-forward per token (states recur within a layer). Errors never travel between layers; each layer sees only its own input stream's surprises. Cross-layer coordination is an *emergent* consequence of layer ℓ−1 changing the input distribution of layer ℓ. This is the core scientific bet.

**Parameter changes.** Only at events (rate g); only tagged-cohort outer products; plain SGD (no optimizer state); tag collisions capped (max concurrent tags per layer).

**Prediction errors.** Error enters three ways: each layer's own surprise (drives events + update direction), the top layer's CE (the actual LM error), and μ_t (global calmness gates *when* fixes are written, BTSP's behavioral-timescale separation after Bittner et al., Science 2017).

**Long-term dependencies.** Two carriers: the recurrent state z, and *weight consolidation* — long-range structure is supposed to migrate from activations into slow weights (the "learn, don't store" doctrine shared with Titans/TTT, but here applied to *all* parameters via local objectives). Explicitly a hypothesis to break, not a claim.

**FLOP complexity per token per layer.** forward `d² + dv + d² + Vd = 49,408` (recurrence + predictor + output, d=128); amortized learning `g·(2d² + dv + Vd) ≈ 2,464` at g=0.05; update ops `≈ P` (plain SGD). **Total ≈ 101,152 ≈ 0.13× the BPTT-GRU baseline.** Honest caveat: if consolidation re-applies over all Kc steps, learning cost rises up to `Kc×` → still ≤ 0.4× baseline. Savings grow with depth: backprop pays backward cost ∝ L; EGC pays none at any depth.

**Memory.** O(P) + tag buffers `Kc·3d` floats/layer (≈ 49 KB for 2 layers) vs 3.1 MB BPTT-GRU activations. No optimizer state.

**Why it might beat backprop-based training.** (a) no backward pass at any depth; (b) update cost proportional to *surprise frequency*, not parameter count (a new economics axis: a trained system's surprise rate should *fall* over time, so training accelerates); (c) no optimizer state; (d) O(P) memory.

**Weaknesses.** (1) purely local objectives — no theorem ties J_ℓ to the LM objective; greedy-representation risk is the top scientific risk; (2) gate bias: updates see a high-surprise-biased subsample (mitigation: stratified low-surprise sampling, an ablation); (3) quantile thresholds and Kc are new hyperparameters with quality/compute tradeoffs; (4) delayed consolidation may write stale fixes (nonstationarity); (5) novelty adjacency is real and must be tracked: surprise-gated plasticity exists (Titans' memory updates; EGLP 2026; three-factor SNN reviews), and Maass-group 2025 uses BTSP for binding in hyperdimensional computing. The unclaimed composition per this session's searches: **two-stage tag→delayed-consolidation weight plasticity + quantile-adaptive update budgeting + single-pass streaming LM with no inter-layer error flow.** This is a new *economics and mechanism of learning*, not a renamed e-prop (e-prop: per-step traces + broadcast global teaching signal) nor PC (PC propagates errors across layers with iterative inference per sample).

**Nearest prior work:** predictive coding family (Rao & Ballard 1999; Millidge et al. 2020; 2025 deep-PC lines), e-prop (Bellec et al. 2020), Titans (Behrouz et al. 2025), BTSP (Bittner et al. 2017; Maass-group 2025), EGLP (2026, unverified in detail), slow feature analysis (Wiskott & Sejnowski 2002).

---

### 3.3 Candidate C3 — "RLS-Stack": streaming regression with covariance-inverse feedback

**Fundamental learning principle.** Learning as *exact streaming estimation*, not optimization: every layer solves a regularized least-squares problem online by recursive least squares (RLS) with forgetting — no learning rate, no epochs, Newton-like convergence per step. The unclaimed trick (pending deeper search): **the covariance matrix that RLS already maintains is exactly the inverse-curvature object needed for local backward *targets* (target-propagation style pseudo-inverse feedback) — so target propagation costs O(d²) per layer with no extra matrix inversions and no backpropagation.**

**Mathematics.** Layer features `z_{ℓ,t} = tanh(W_ℓ·[a_{ℓ,t}; z_{ℓ,t−1}])`; readout `V_ℓ` predicts next input `â_{ℓ,t+1} = V_ℓ·z_{ℓ,t}` (top: token distribution). RLS on the readout, per token:

```
e_t = a_{t+1} − V·z_t
k_t = P·z_t / (λ + z_tᵀ·P·z_t)          # gain, O(d²)
V   ← V + k_t·e_tᵀ                       # O(d²)
P   ← (P − k_t·(P·z_t)ᵀ)/λ               # covariance, O(d²), exact streaming solution
```

`P ≈ (Σ λ^(t−s)·z_s z_sᵀ + P₀)⁻¹` is the empirical inverse autocorrelation of the layer's own representation. **Feedback targets for the features** use it directly:

```
z*_t = z_t + α·P·(Vᵀ·e_{t+1}) ⊙ tanh'(h_t)        # pseudo-inverse readout feedback (DTP-flavor, free from P)
ΔW_ℓ = η_c·(z*_t − z_t) ⊙ tanh'(h_t)·[a_t; z_{t−1}]ᵀ   # local Gauss-Newton step, O(d²)
```

Classical lineage (named for honesty): RLS for MLPs (Lewis 1990; Williams' parallel recursive prediction error, 1990), DEKF for RNNs (Puskorius & Feldkamp 1994), FORCE (Sussillo & Abbott 2009), and Zhang et al. (arXiv 2109.03220, 2021) — who, crucially, **still use backprop for gradients and RLS only as an adaptive learning-rate preconditioner, MSE-only**. C3's delta: no backprop anywhere; targets come from the maintained covariance; objectives are predictive-state; the substrate is streaming.

**Information flow.** Forward pass + within-layer regressions; feedback is *local* (own readout's pseudo-inverse), layer-coupling only through data streams.

**Prediction errors.** Errors are consumed by the RLS gain equation (which is *the* error-correction mechanism, with optimal step size per dimension); top-layer CE errors feed the token readout regression.

**Long-term dependencies.** The recurrence `z_{ℓ,t−1}` plus the forgetting factor λ: λ close to 1 preserves long-range statistics in the covariance (representational memory), at stability risk — a measurable tradeoff.

**FLOP complexity per token per layer.** forward 32,896; learning 65,536 (2·d² for RLS + 2·d² for feedback/update); no optimizer ops. **Total ≈ 98,432 ≈ 0.13× baseline** — *but* the honest pitch is not per-token cost; it is **pass-count**: RLS converges in ~1–3 passes where SGD needs dozens, so training-to-quality FLOPs could be 3–10× lower even at similar per-token cost.

**Memory.** O(P) weights + covariance `d²/layer` (131 KB at d=128, fp32 — fine here). **Hard scaling wall, computed:** d=4096, L=80 → 5.37 GB of covariance alone; C3 cannot reach frontier scale as formulated (mitigations like block-diagonal covariance collapse it toward Adam/Shampoo-family methods, i.e., lose the novelty).

**Why it might beat backprop-based training.** (a) second-order convergence (fewer epochs); (b) no learning-rate schedule search — a real, measurable engineering saving; (c) no backward pass, no optimizer state, streaming.

**Weaknesses.** (1) linear-in-parameters per layer: everything rides on self-organized features — highest scientific risk of the three; (2) covariance memory wall (computed above); (3) numerically delicate on fp32 (streaming covariance drift; needs jitter/regularization or fp64 for P); (4) nonstationary targets (features defined by earlier layers' current solutions) can destabilize RLS — forgetting factor is a partial fix; (5) **the family is old** (1990–2023); novelty is the composition, not the components; Zhang et al. 2021 must be read in full before prototype to certify the delta.

---

## 4. Comparison and selection

| criterion | C1 IDEL | C2 EGC | C3 RLS-Stack |
|---|---|---|---|
| credit mechanism | IFT at settled fixed point | event-frozen tags + delayed local consolidation | streaming exact LS + covariance-inverse feedback |
| backward pass | none | none | none |
| training cost vs BPTT-GRU baseline (computed) | 0.73× (0.71× depth-matched) | 0.13× (≤0.4× with full consolidation) | 0.13× per token; real pitch = fewer passes |
| training memory (computed) | O(P), 2 KB state | O(P), 49 KB tags | O(P) + 131 KB covariance |
| long-range story | contraction-bounded (ρ=0.98 → ~228 tokens at 1%) | state + weight consolidation (unproven) | forgetting-factor statistics (unproven) |
| main scientific risk | settling depth buys little (Ling et al. 2024 caution) | local objectives fail to organize LM representations | self-organized features insufficient |
| novelty risk | high (DEQ-saturated area) | medium (gating exists; composition unclaimed) | high (1990s family; Zhang 2021) |
| novelty *delta* if real | depth-free credit + streaming LM | learning-cost economics (event-driven, budgeted, two-stage) | covariance-inverse = free target-propagation |

**Selection: prototype C2 (EGC) first.** Reasons, in order of weight:

1. **It attacks the objective's core claim most directly.** The user's central question is whether learning can become dramatically cheaper at the mechanism level. C1's savings are 0.7× — respectable, not dramatic. C3's savings hinge on pass-count, which conflates optimizer efficiency with mechanism. C2 is the only candidate whose cost *structure* differs in kind: parameter-touching cost proportional to surprise events, zero backward cost at any depth, zero optimizer state — with a measured gate-rate knob to trade quality against compute explicitly.
2. **Clearest falsification design.** Every component that makes C2 "new" is separately removable (gate off; delay off; adaptive threshold off; calm-condition off), so ablations decide the claim, not taste.
3. **Real anchoring in neuroscience with an unclaimed ML instantiation** (BTSP: tag now, consolidate later, on behavioral timescales) — a genuinely different credit-assignment *timescale structure*, not another gradient variant.
4. **Cheapest to implement correctly** in NumPy at 10⁴–10⁵ parameters; every operation is a matmul + elementwise op on a 4 GB CPU.

C1 remains the rigorous-math fallback if C2's local objectives fail (it reuses the same evaluation harness); C3's RLS readout is worth building *inside* the harness regardless, as a fast-converging output-layer tool for all candidates.

**Honesty check against the reject list:** C2 is not a renamed e-prop (no per-step traces, no broadcast teaching signal, no continuous updates), not renamed PC (no inter-layer error propagation, no inference phase, single pass), not Titans (no test-time gradient training; gating applies to *weights* during *training* via local regression, not to a memory matrix via gradients), not Hebbian (updates are error-regression directions on frozen event cohorts, gated by a delay structure — pre/post correlation is not the signal), not sparse-NN-as-architecture, not retrieval, and the recurrent skeleton is explicitly declared generic scaffolding rather than the contribution.

---

## 5. Pre-registered falsification experiment for C2 (EGC)

**Data.** Tiny Shakespeare, byte-level (verified this session: 1,115,394 bytes, 65 symbols; uniform lower bound 6.022 bits/symbol). Train/val split 90/10, streaming (no reset between random chunks beyond state re-init).

**Models.** EGC: 2 layers, d=96–128, gate budget g ∈ {0.02, 0.05, 0.15}, Kc ∈ {8, 32, 128}. Baselines (same data, comparable parameters, measured — not claimed — compute):
- GRU-2L + Adam + TBPTT-64 (primary quality reference);
- Transformer-2L, d=128, context 128–256 (~4× EGC's parameters — reported with parameter count, per the "equal budget" caveat);
- Gated-DeltaNet-style fast-weight layer at d=128 as the state-space-family reference point.

**Measured metrics (all instrumented in code, not estimated):** MACs/token via a counting wrapper on every matmul; wall-clock seconds/token; peak RSS via `resource.getrusage(RUSAGE_SELF).ru_maxrss` sampled during training; validation bits-per-byte; loss-spike count per 10⁴ updates (stability); inference tokens/s; synthetic long-range probes (repeat/induction-head tasks at 256/1024/4096 tokens) scored streaming with no context limit.

**Ablations that decide the claim.** (i) gating off (g=1) → isolates the compute-economics claim; (ii) delay off (Kc=1) → isolates the BTSP two-stage bet; (iii) fixed vs adaptive quantile θ; (iv) calm-condition μ off; (v) single layer (is hierarchy needed?); (vi) stratified low-surprise sampling on/off (gate-bias check).

**Pre-registered decision rule.** EGC survives stage 1 iff, at equal parameter budget: validation BPB ≤ GRU-BPB + 0.15 bits/byte, at ≤ 0.5× GRU's measured training MACs, at ≤ 0.5× GRU's peak training RSS. If EGC reaches GRU-level BPB only with g→1 and Kc→1, the *mechanism* is falsified even if the model works — that outcome would mean "it's just local predictive coding with extra steps" and we pivot to C1. Thresholds are proposals; ChatGPT's review may amend them before the experiment runs.

**Quick falsification sketches for the other two.** C1: sweep settle depth K ∈ {1,2,4,8,16} at fixed params; if BPB does not improve monotonically with K beyond K=2, the "deep settling" premise is dead and C1 collapses to an RNN with an expensive gradient trick. C3: two-layer RLS-stack on the same corpus; if validation BPB after a *single* streaming pass is not already within ~0.5 bits/byte of its converged value, the "second-order pass-efficiency" pitch is dead.

---

## 6. Coverage of the seven research questions

| question | C1 | C2 | C3 |
|---|---|---|---|
| A. learn without per-step gradient calc | yes (IFT solve) | yes (gated local regression) | yes (RLS) |
| B. representation update with fewer ops | no (K·d² settle) | **yes** (updates only at events) | partial (d² RLS ≈ backward cost) |
| C. fundamentally different credit assignment | **yes** (implicit solve ≠ chain rule) | **yes** (temporal tag→consolidation, non-gradient) | yes (pseudo-inverse targets ≠ gradients) |
| D. efficient representation structure | settling depth per token | predictive-state layers | covariance-preconditioned layers |
| E. long-range without stored activations | bounded by contraction (quantified) | hypothesis: consolidation into weights | hypothesis: forgetting statistics |
| F. training = inference substrate | **yes** (same settle loop) | **yes** (same single pass) | **yes** (same regressions) |
| G. language from data, no retrieval | byte-level, parametric | byte-level, parametric | byte-level, parametric |

---

## 7. Open risks and the standing review questions for ChatGPT

1. **The local-objective risk is the existential one for C2.** Nothing above proves that "every layer predicts its own next input" induces features that help *top-layer next-token prediction*. The single-layer ablation tests it first and cheaply. Challenge to review: is there a theoretical argument (positive or negative) tying predictive-state local objectives to downstream LM quality?
2. **Novelty verification pending.** EGLP (2026) could not be opened in full this session; before the C2 prototype we must read it and the "Dynamic nested hierarchies" paper, and re-search specifically for "delayed consolidation" weight updates. If two-stage gating is already published, C2 narrows to the quantile-budget economics + LM instantiation, and we say so.
3. **The 0.13× number must not be oversold.** It is an analytic op count at one scale with plain SGD vs Adam; wall-clock on this laptop, and quality at equal *measured* MACs, are the numbers that count.
4. **Fairness of comparisons.** The Transformer baseline has ~4× parameters at matched d; we report parameter counts next to every result and add a parameter-matched transformer variant.
5. **Contraction bound vs long-range probes.** C1's ρ-bounded horizon (228–458 tokens at 1% retention for ρ=0.98–0.99) predicts *measurable* failure on ≥1024-token probes; that prediction is itself a test of the theory.

*End of memo. No claim above is established until the Section 5 experiment runs.*


