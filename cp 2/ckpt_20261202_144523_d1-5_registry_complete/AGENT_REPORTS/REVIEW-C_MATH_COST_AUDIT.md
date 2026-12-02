# REVIEW-C — Mathematical Validity & Hidden-Cost Audit

**Status:** Days 1–5 **INITIAL audit** (to be extended Days 6–9 during mathematical screening of the top candidates).
**Auditor:** REVIEW-C (independent reviewer; wrote no registry or agent files).
**Inputs:** `registry/500_IDEA_REGISTRY.jsonl` (500 entries, sliced/sampled in Python — never read whole), `AGENT_SPEC.md` (schema + honesty rules), `AGENT_REPORTS/*.md` (self-flagged weaknesses), prov_id → IDEA id mapping from the registry.
**Date of audit:** 2026-12-02 (Asia/Kolkata program clock).

---

## 1. Mandate and independence

This audit attacks three things per sampled entry: (a) **math coherence** — could a careful implementer attempt the sketch (states, updates, dimensions defined and consistent)? (b) **learnability** — do acquisition/retention/adaptation tell one consistent story? (c) **hidden costs** — unstated storage, unstated per-step compute (argmins, inner solves, sampling loops, pairwise comparisons), unstated memory traffic, with rough magnitudes. No registry or agent file was modified; this document is the only output.

---

## 2. Sampling methodology (deterministic, reproducible)

- **Stratified:** 11 entries per domain × 10 domains = **110 sampled**.
- **Weighting:** Efraimidis–Spirakis weighted sampling without replacement, `random.seed(42)`, registry order fixed. Weight = confidence-base × (1 + optimism), where confidence-base ∈ {low: 5.0, medium-low: 3.0, medium: 1.5, medium-high: 0.75} and **optimism** ∈ [0,6] scores `computational_hypothesis` wording that *sounds* cheap ("no backward pass", "~1.2x forward", "O(1)", "cheap/tiny/minimal") minus wording that openly admits heavy operations ("argmin", "quadratic", "inner loop", "MCMC", "pairwise").
- **Resulting mix:** 60 medium-low, 39 medium, 11 low confidence; 98 Type A, 12 Type B; all 20 origin agents represented (TEAM-05 and TEAM-07 contribute 11 each).

**Sampled IDEA ids (reproducibility; ordered by domain 1→10):**
IDEA-0005, 0012, 0016, 0021, 0025, 0029, 0031, 0032, 0034, 0037, 0039 | IDEA-0054, 0061, 0073, 0077, 0087, 0097, 0099, 0100, 0110, 0115, 0116 | IDEA-0121, 0123, 0128, 0133, 0134, 0138, 0144, 0151, 0164, 0165, 0168 | IDEA-0171, 0174, 0183, 0194, 0199, 0201, 0202, 0203, 0210, 0215, 0216 | IDEA-0221, 0224, 0228, 0230, 0237, 0241, 0244, 0246, 0255, 0256, 0260 | IDEA-0261, 0262, 0265, 0266, 0267, 0268, 0269, 0274, 0286, 0287, 0300 | IDEA-0301, 0308, 0311, 0316, 0318, 0322, 0324, 0328, 0333, 0336, 0338 | IDEA-0346, 0347, 0351, 0353, 0355, 0357, 0361, 0370, 0372, 0373, 0380 | IDEA-0385, 0389, 0391, 0392, 0404, 0405, 0409, 0412, 0413, 0418, 0419 | IDEA-0430, 0434, 0438, 0440, 0442, 0444, 0451, 0479, 0480, 0484, 0486.

---

## 3. Verdict rubric and distribution

Verdict mapping: coherent sketch + consistent learning story → **COHERENT+LEARNABLE**; sketch coherent but learning story, probe locality, or a key estimator undefined → **NEEDS-DEVELOPMENT**; sketch as written cannot be executed (undefined object, contradictory rule) → **INCOHERENT**; math coherent but no plausible learning at any useful scale → **CANNOT-LEARN**.

| Verdict | Count | Share |
|---|---|---|
| COHERENT+LEARNABLE | 50 | 45% |
| NEEDS-DEVELOPMENT | 55 | 50% |
| INCOHERENT | 2 | 2% |
| CANNOT-LEARN | 3 | 3% |

Domain-wise: Domain 5 (TEAM-05) is the most execution-ready (9/11 coherent-learnable); Domain 10 is the weakest (only 2/11 coherent-learnable: 8 need development, 1 incoherent). The two INCOHERENT verdicts and all three CANNOT-LEARN verdicts are justified individually below.

---

## 4. Per-entry results

Legend — Math: C=coherent, D=needs development, I=incoherent. Learn: L=learns-in-principle, U=unclear, N=cannot-learn. HC = hidden costs (magnitude estimates are for CPU-scale experiments, order-of-magnitude only).

### Domain 1 — Alternative credit assignment

| ID | Name | Math | Learn | Verdict | Hidden costs (beyond stated CH) |
|---|---|---|---|---|---|
| 0034 | Prefix-Ensemble Boosting Across Depth | C | L | COHERENT+LEARNABLE | K ridge solves are O(d_k²·B + d_k³) per layer per pass — for width-heavy layers this exceeds the "linear in depth" claim; "coordinate descent over depth" implies multi-pass epochs (count unstated); residual/mixture buffers O(B·d_out); adequacy-delta step is vague. |
| 0025 | Leave-One-Out Target Validation | D | L | NEEDS-DEVELOPMENT | Probe locality unresolved: measuring the candidate's loss delta requires either a strictly local loss (then validation pressure is on local loss only, not the outcome) or a downstream forward per candidate — K×(L−k) hidden passes. K candidate matrices O(K·B·d_k) per layer per round. |
| 0021 | Shared Structured Perturbation Basis | C | L | COHERENT+LEARNABLE | Per-step "2× forward" is honest, but variance limits progress per step: effective cost = #steps×2 forwards, sample complexity blowup vs backprop (1–3 orders of magnitude on small nets); family re-weighting multiplies probe count by #families. |
| 0039 | Adjacent-Layer Canonical Rotation Credit | D | U | NEEDS-DEVELOPMENT | Streaming whitening S^(−1/2) numerically delicate (agent admits); each probe direction = 2 partial forwards per pair (probe count per pair unstated); rank-r SVD refresh O(d·r²) on schedule is fine, but whitening instability can silently corrupt the objective. |
| 0037 | Cross-Layer Vote Disagreement Credit | D | U | NEEDS-DEVELOPMENT | The layer's actual update is borrowed ("local target-chasing deltas" — undefined here); probe labels needed every batch; vote machinery itself cheap O(L·c). |
| 0031 | Cross-Clock Target Interpolation | C | L | COHERENT+LEARNABLE | Reliability EMAs need a fast-loss evaluation per teacher consumption window → ~O(n_slow) extra evals per window (semi-stated); slow-emission buffer O(n_slow·window); slow-unit bootstrap (their own targets) mild circularity. |
| 0029 | Error-Budgeted Rank-Growing Backward Maps | D | U | NEEDS-DEVELOPMENT | Backward-channel math is clean (FD sketch + ridge, O(d·r²)/layer/batch stated), but the base "local target mechanism" it serves is delegated/undefined; rank thrash risk. |
| 0032 | Order-Statistics Credit Oracle | D | U | NEEDS-DEVELOPMENT | **Internal contradiction:** sketch writes θ_o ← θ_o + β(ΔL)·∂g/∂θ_o — a gradient through the oracle — while prose claims "no backward pass anywhere". Executable via autograd through the tiny oracle, but then the no-gradient claim is false as stated. Paired trials = 2 extra probe evals per oracle round, noisy. |
| 0005 | Adjacent-Layer Agreement Vote | D | U | NEEDS-DEVELOPMENT | Degenerate optimum: cosine agreement is maximized by near-zero directions (agent lists it as a failure mode but the sketch omits the normalization constraint that fixes it). K simulated downstream evals O(K·d) per layer per step (stated). |
| 0016 | Learned Relay Automaton Credit | D | N | CANNOT-LEARN | π in the sketch is undefined (what distribution do relays sample?); reinforcement over O(E) relay parameters with a single scalar outcome is astronomically high-variance credit assignment — no plausible learning beyond noise-fitting; agent self-flags "highest-variance idea" — agreed. k relay rounds O(E·k) per pass; probe batches for relay reinforcement. |
| 0012 | Prediction-Market Critic Sensitivity | C | L | COHERENT+LEARNABLE | Readout-descent is gradient descent on the critic's surrogate V, not on L — coherent but the equivalence framing is loose; critic refit O(d·L) per step, cheap; CH "1.5× forward" roughly honest (OPT 4.5 mildly inflated). |

### Domain 2 — Fundamentally different learning mechanisms

| ID | Name | Math | Learn | Verdict | Hidden costs |
|---|---|---|---|---|---|
| 0087 | Chart-Atlas Manifold Descriptors | C | L | COHERENT+LEARNABLE | Transition maps over the overlap graph: up to **O(m²)** transition maps for m charts (memory — unstated in CH); chart eigendecomposition O(n_i·k²+k³) per refit; m grows unboundedly with data (non-parametric store, agent admits chart explosion). |
| 0097 | Learned Symmetry Group Reasoning | D | U | NEEDS-DEVELOPMENT | Orbit canonicalization argmin over the group generated by k generators is exponentially large unless the orbit walk is bounded — CH's "O(k) actions per query" assumes this without justification; invariance tests need a pre-existing `pred` (chicken-and-egg); closure estimation of the structure table unspecified. |
| 0054 | Maxwell Demon Information Ratchet | C* | N | CANNOT-LEARN | Arithmetic coherent but it is exactly sign-gated random search ((1+1)-ES at 1-bit granularity); the "ledger" constraint mixes parameter-space work with k_B·T·ln2·bits with no causal enforcement in silico — decorative bookkeeping, not a mechanism. 2 forwards/update (stated). Agent honestly labels it a breadth slot — agreed. |
| 0061 | Inverse-Resolution Update Foundation | C | L | COHERENT+LEARNABLE | Bottom-clause construction O(|e|·|B|) (stated); sampled consistency checks per clause operation — sample needs unbounded for high precision; coverage tables grow O(program×facts); mislabeled example damage real. ILP genuinely learns; language design dominates (agent admits). |
| 0110 | Offline Global Re-Basing Alignment | D | U | NEEDS-DEVELOPMENT | Content acquisition is "online as usual" (undefined); alignment itself coherent. **Persistent per-item frames O(|K|·d²)** — d² floats per item; for 10⁵ items at d=256 that is ~50 GB — the O(1)-hint framing hides that frames dominate. Offline solve O(iter·|hints|·d²) per cycle. |
| 0116 | Type-Inference Composition Substrate | D | U | NEEDS-DEVELOPMENT | Plan search "bounded by axiom coverage" — unbounded when sparse (admitted); execution-verification loop cost per composition trial; Type B substrate, judgment model itself is fine. |
| 0077 | Joule-Heat Conductance Learning | I | N | INCOHERENT | `e_local` (terminal error) is defined only at clamped output terminals; how interior conductances observe local error is **never specified** — the credit problem is assumed away; drift law shown for no objective (agent admits no convergence guarantee). Simulation cost understated: explicit-Euler drift requires re-relaxation after each drift micro-step → tens-to-hundreds of sparse solves per presentation, vs CH's "one relaxation solve per update step". |
| 0099 | Streaming Sufficient-Statistic Concepts | C | L | COHERENT+LEARNABLE | Merge/split maintenance is **pairwise over concepts: O(m²·d²) per maintenance pass** — CH says O(d²) "pairwise" without the m² factor or pass frequency; m grows with concepts. Otherwise clean exp-family algebra. |
| 0100 | Stability-Driven Gradient-Free Tree Growth | C | L | COHERENT+LEARNABLE | Split scoring O(\|candidates\|·W windows) per stall event — "amortized O(1)" optimistic at stall bursts; bootstrap-over-counts trick makes it feasible on CPU; provenance store small. |
| 0073 | Universal-Prior Program Mixture | C | L | COHERENT+LEARNABLE (toy scale only) | Per-datum execution of all live programs O(|S|·p_i); frontier expansion dominates; tolerance-kernel scale quietly controls everything (agent admits). Math is exact Solomonoff-style; compute-intractable beyond toy sequences — stated honestly. |
| 0115 | Change-of-Basis Knowledge Library | D | U | NEEDS-DEVELOPMENT | No fallback defined when a cluster admits no diagonalizing basis (admitted); "reasoning" = chain application — task interface undefined; O(d³) joint-diagonalization per new basis; O(m²) chain search; O(m·d²) persistent. Type B. |

### Domain 3 — Memory and knowledge acquisition

| ID | Name | Math | Learn | Verdict | Hidden costs |
|---|---|---|---|---|---|
| 0151 | Replay-Abstracted Schema Nodes | C | L | COHERENT+LEARNABLE | Replay mining O(R·k·d) per pass; **each schema creation triggers re-encoding of all instantiating episodes O(N·d)** — periodic O(N) sweeps with growing N (semi-stated); schema-explosion risk (agent admits). MDL gain formula clean. |
| 0134 | Utility-Split Suffix Memory | D | U | NEEDS-DEVELOPMENT | Split/merge criteria fine (KL-based, PST lineage honest), but "node states feed a learner" — the downstream learner and the criterion-training signal (held-out prediction loss) are unspecified; split event O(alphabet·subtree). |
| 0144 | Hindsight-Importance Capacity Splitter | D | U | NEEDS-DEVELOPMENT | Core signal — "read contributed to rewarded outcome" — is confounded attribution (agent admits); without a clean contribution estimator the importance predictor learns noise. Migration copy O(d); estimator refits periodic. |
| 0123 | Error-Correlated Metaplastic Thresholds | D | U | NEEDS-DEVELOPMENT | `dErr_local` per synapse requires an error probe attributable to one synapse while all others also change — confounded (agent admits); probe O(d) every k steps; threshold state O(n) (stated). OPT 4.0 optimistic. |
| 0121 | Learned Synaptic Cascade Schedules | D | U | NEEDS-DEVELOPMENT | Rate update needs dL_surrogate/dλ — surrogate undefined; "no backward pass through the full network" is evasive (a gradient through the surrogate still exists). **K cascade variables per synapse = K× parameter memory** (stated, but the compression story ignores it). |
| 0164 | TT-Core Episodic Codec | D | U | NEEDS-DEVELOPMENT | Sketch's argmin over TT-rank-bounded cores per insertion is a hard non-convex problem — the actual update is the TT-SVD residual approximation, which is *not* the argmin and whose rank bookkeeping is unstated; insertion O(d·R³) worst case (stated). Type B. |
| 0168 | Fractional-Rank Ordinal Codes | D | U | NEEDS-DEVELOPMENT | Axis training loss is **pairwise over items: O(N²) per training round** unless sampled (unstated); adversarial insertions force frequent O(k·log k) rebalances (agent admits). Type B. |
| 0133 | Presence-Bloom Plasticity Gate | C | L | COHERENT+LEARNABLE | Near-zero overhead: O(#hash) per update, m-bit array at kilobyte scale (stated, honest); saturation on long streams (agent admits; counting variant fixes). Hash-family training telemetry vague but small. One of the cheapest honest entries in the registry. |
| 0165 | Adaptive Measurement Episodic Codec | D | U | NEEDS-DEVELOPMENT | Subset selection policy mechanism (combinatorial \|S\|≤B from m candidates) unspecified — REINFORCE? relaxation? unstated; per-episode subset search cost hidden. Type B. |
| 0138 | Variance-Gated Plasticity Units | C | L | COHERENT+LEARNABLE | O(1) per unit per step (EMA), O(2n) state (stated, honest); ψ training through the EMA is straight-through hand-waving but small. Adjacent to Adam/Synaptic Intelligence — distinction is thin but the rule is implementable today. |
| 0128 | Recurrence-Priced Fast Weights | D | U | NEEDS-DEVELOPMENT | **Offender.** Per-trace heterogeneous decay λ_i breaks the fast-weight matrix recursion: either store every trace (O(T·d²)) or do per-trace decay bookkeeping (O(T·d) per step) — CH claims O(d·r) per step. Agent admits "requiring per-trace bookkeeping" in failure_modes but CH/memory_hypothesis still claim O(d·r)/O(d²). ψ update needs reuse labels (BPTT/e-prop training of the base net — a full backward pipeline, unstated in CH). |

### Domain 4 — Representation learning

| ID | Name | Math | Learn | Verdict | Hidden costs |
|---|---|---|---|---|---|
| 0199 | Holonomy-Minimizing Bundle Transport | D | U | NEEDS-DEVELOPMENT | Readout f must pre-exist to define transport residuals (unspecified); loop sampling in continuous spaces costly (agent admits); **atlas grows O(#charts·d²) with visited base points — unbounded with environment coverage**; loop audits O(len·d²) × sampled loops. |
| 0216 | Rank-Only Isotonic Reconstruction States | C | L | COHERENT+LEARNABLE | Rank tables grow with comparison events — pair storage approaches O(N²) for many items (mitigation unstated; agent flags reconstruction-bottleneck doubt honestly); cycle repair over dense violation graphs. Isotonic reconstruction itself O(A·log A) per query — fine. |
| 0210 | Incremental Hankel Power-Series States | D | U | NEEDS-DEVELOPMENT | "Refit factors by elimination" unspecified (cost grows ≥ O(k³) naively); **persistent count tables O(events) — the whole stream's prefix-suffix statistics are retained**, contradicting the compression framing (stated in memory_hypothesis but not in CH). Basis additions O(k²) amortized. |
| 0183 | Prototype-Plus-Error-Archetype Codes | C | L | COHERENT+LEARNABLE | O(C·d) prototype match + O(A_c·d) archetype match per event (stated); archetype budgets bounded; cheap, inspectable, honest prior art (Prototypical Nets, TEAM03A-10 adjacency flagged). Strong small-scale candidate. |
| 0201 | Residual-Carved Energy Basin Codes | D | U | NEEDS-DEVELOPMENT | Saddle estimation s_ij = argmax over the descent path — path integration cost per candidate merge unstated; descent step count unbounded in high-d (curse of dimensionality admitted); merge irreversibility (agent admits). O(steps·A·d) per prediction. |
| 0215 | Error-Steered Wavelet Packet States | D | U | NEEDS-DEVELOPMENT | Child-filter "closed-form pooling of residual pairs" is the load-bearing update and is unspecified; scope effectively 1-D signals; split/prune events otherwise cheap. |
| 0171 | Learned Per-Relation Binding Algebra | C | L | COHERENT+LEARNABLE | Per-fact O(n) or O(n·log n) bind/unbind (stated); re-assignment passes with switching cost; scope modest (algebra choice among 3) — coherent and cheap; payoff to task accuracy unproven. |
| 0194 | p-Adic Carry Abstraction Events | C | L | COHERENT+LEARNABLE | Sibling-correlation windows O(b²) per position per step (stated); carry cascades can inflate code count (agent admits); count-mass transfer loses child detail (admitted). Cheap on categorical streams. |
| 0174 | Learned Role Commutation Algebra | D | U | NEEDS-DEVELOPMENT | The central claimed property — exclusivity enforcement by anticommutation — is **never derived**: the sketch displays the Grassmann sector but no argument connects decode error to slot exclusivity; operator-vector update rule vague; reflexive-binding false negatives admitted; agent calls it "most speculative" — agreed. |
| 0202 | Transition-Composed Flow Field States | C | L | COHERENT+LEARNABLE (small d) | Sink recomputation O(steps·K·d) after material primitive-set changes; long-horizon integration cost (admitted); contradiction-cancellation as uncertainty is a genuine design idea; kernel bandwidth sensitivity (agent admits). |
| 0203 | Collision-Harvested Tensor Sketch States | D | U | NEEDS-DEVELOPMENT | The verification test — "outcome-count test on the colliding pair" — needs per-candidate outcome tables that the sketch does not define (bucket sketches destroy per-key outcomes by design); collision log growth; promotion budget. OPT 4.0 with O(1) claims optimistic. |

### Domain 5 — Prediction-based learning

| ID | Name | Math | Learn | Verdict | Hidden costs |
|---|---|---|---|---|---|
| 0255 | Transformation-Dictionary Stream Prediction | C | L | COHERENT+LEARNABLE | Per-step code refit is an **L1-regularized LS inner solve: 10–100 iterations × O(K·d²) per step** — CH says "sparse least squares" without the iteration factor; **code log O(T·K) grows unboundedly**; dictionary update amortized. CH admits "heavier than state prediction" — direction honest, magnitude not. Offender (moderate). |
| 0256 | Order-Free Set Prediction | D | U | NEEDS-DEVELOPMENT | Multiset claim mathematically incomplete: Hungarian/OT matching handles sets, not multiplicities — the entry itself says duplicate-aware matching is "needed" (admitted gap); Sinkhorn iterations ×K² per window (stated); matching non-smoothness. |
| 0230 | Revised-State Self-Supervision | C | L | COHERENT+LEARNABLE | Filter design ("lightweight recurrent filter", revision process) unspecified but instantiable (e.g., Kalman); predictor update per step O(\|s\|·\|h\|); revision log bounded (stated). Clean decoupling of losses. |
| 0221 | Metric-Whitened Predictive Coding | C | L | COHERENT+LEARNABLE | O(d²) memory per layer + O(d³) Cholesky refresh (stated honestly, prohibitive for wide layers — agent admits); early-covariance noise amplification risk (admitted). One of the most cost-honest entries sampled. |
| 0244 | Future-Cluster Distribution Prediction | C | L | COHERENT+LEARNABLE | O(K·d) assignment + O(K) head per step (stated); moving-target instability admitted; split/merge re-warming cost small. Trivially CPU-implementable. |
| 0260 | Error-Anatomy Basis Growth | C | L | COHERENT+LEARNABLE | Per-batch ridge + gradient (stated); growth events gated by residual anatomy; rank-vs-diversity falsification test concrete. Type B, CPU-viable for 1D–2D fields (agent states). |
| 0237 | Twin-Pair Intervention Prediction | C | L | COHERENT+LEARNABLE | 2× forwards + twin synthesis domain-dependent (stated honestly); Δ-head entanglement with f (agent admits); twin validity outside support flagged by uncertainty — good. |
| 0246 | Meta-Predicted Error Surprise | C | L | COHERENT+LEARNABLE | Per-unit meta-forecasters: O(d·params_m) persistent — for per-unit quantile mixtures this can rival weight memory (stated "tiny m" but unverified); two-timescale oscillation risk (admitted); error-of-error gating is a genuinely novel statistic. |
| 0228 | Operation-Masked Signature Prediction | C | L | COHERENT+LEARNABLE | Graph re-runs unmasked for ground truth → 2× graph executions per batch (stated); op-vocabulary design is a hidden hand-craft (agent admits); payoff is an op library, not task competence — scope honest. |
| 0224 | Minimal-Correction World Models | C | L | COHERENT+LEARNABLE | Standard sequence training: BPTT through rollout windows O(window·latent²) (semi-stated); λ-annealing collapse risks (agent admits); correction quantization for explicit bit-cost — nice honesty touch. |
| 0241 | Predictive-Value Memory Writes | D | U | NEEDS-DEVELOPMENT | **Offender.** Retrospective labels require per-item counterfactual ablation ("error increase when i masked from retrieval context") — O(store) replay per item per training cycle; the CH line "ablation estimator adds replay cost during training only" hides that this is the *only* learning signal and scales with store×items. **Exclusion-flag disagreement:** retrieval-assisted prediction + masked-retrieval labels make "external-retrieval"/"lookup-based" review mandatory; entry carries `["none"]`. |

### Domain 6 — Dynamical systems and recurrent learning

| ID | Name | Math | Learn | Verdict | Hidden costs |
|---|---|---|---|---|---|
| 0268 | Synchrony-Error Credit Assignment | D | U | NEEDS-DEVELOPMENT | B's own refit ("periodically refit B so its template tracks the task distribution") is undefined; degenerate-copy failure (B ⇒ trivial copy generator) has no guard; 2× forwards + trajectory buffers O(T·n) (stated). |
| 0274 | Interface-Front Rule Learning | C | L | COHERENT+LEARNABLE | Learning cost O(F) front cells only (stated, honest); rule table \|C\| = 2^(2k+1) bounded; scope honestly limited to front-defined ground truth (the falsification test is unusually honest — it *expects* failure on bulk-defined rules). |
| 0287 | Noise-Gated Transition Learning | D | U | NEEDS-DEVELOPMENT | Self-referential inconsistency: Kramers rate formula assumes quasi-static barriers, but barriers change every update window → measured r_obs conflates learning progress with physics; rate estimation from rare events needs ~10³–10⁴ steps per estimate (per-update cost in *samples*, not FLOPs); dwell histograms O(N·bins). |
| 0265 | Bifurcation-Probing Sign Descent | D | U | NEEDS-DEVELOPMENT | K relaxations of length T per update = K·T× forward cost per update (stated, but per-progress cost is enormous); **direction pool e_i selection (K≪d) unspecified** — what candidates are probed is the whole method; vote noise explodes as δ→0 (agent admits). |
| 0261 | Surprise-Gated Reservoir Growth | C | L | COHERENT+LEARNABLE | Spectral renormalization per edit = power iteration O(n·k) per edit (fine); **readout ridge refits O(n²·T + n³) "at coarse intervals" — cost spikes with grown n** (agent admits refit spikes); unbounded growth in noisy streams (admitted). |
| 0262 | Error-Correlation Delay Alignment | C | L | COHERENT+LEARNABLE (temporal toys) | **Ridge readout refits between every delay-move block: #blocks×#edges refits, each O(n²·T)-class — the refit schedule dominates and is unstated in CH**; window buffers O(n·W) (stated); slotwise one-step delay moves converge slowly. |
| 0286 | Attractor-Swap Symbol Manipulation | D | U | NEEDS-DEVELOPMENT | Training signal is "differentiating through the escape dynamics surrogate" — **the surrogate is never defined** (jump-rate approximation? noise scale?); O(N²) barrier params worst case (sparse stated); spurious swaps corrupt strings (admitted). |
| 0266 | Hysteresis-Threshold Decision Sculpting | D | U | NEEDS-DEVELOPMENT | Decisive-flip blame is a heuristic (last-flip or rapid ablation — ablation = replay per flip, expensive); expressivity of threshold-geometry-only learning likely tiny (agent's own toy test concedes possible failure); state history O(T·n) for attribution. |
| 0300 | ISS-Gain Forgetting Hierarchy | D | U | NEEDS-DEVELOPMENT | Module content update rules delegated (store designs are TEAM-03's); certificate fitting from short episodes underestimates long-term decay (agent admits — this undermines the "certified forgetting" promise); per-write certification O(episode·module). Type B. |
| 0269 | Phase-Lock Gated Memory Writes | C | L | COHERENT+LEARNABLE — **but exclusion flag due** | Write rule Δw = η·s_ij·x_i·x_j − λw is a plain Hebbian outer product gated by cos-phase; the claimed novelty is the gate. Agent pre-concedes: "if reviewers judge otherwise, the hebbian-only exclusion flag applies" — **REVIEW-C judges it applies** (see §8). Hidden cost: candidate-pair set selection unstated — O(P) per step with P up to n² if all pairs. |
| 0267 | Susceptibility-Gated Plasticity Windows | D | U | NEEDS-DEVELOPMENT | **Offender.** Perturbation-based susceptibility needs one extra forward per unit per step ≈ n× per-step cost (CH compresses this to "O(n) per step" — technically true, practically fatal); the O(1) variance-based alternative degenerates to activity variance (BCM-adjacent, contradicting the claimed distinction); local error source ("targets or a local contrastive signal") vague. |

### Domain 7 — Information-theoretic learning

| ID | Name | Math | Learn | Verdict | Hidden costs |
|---|---|---|---|---|---|
| 0324 | Non-Adversarial Mutual-Info Co-Training | C | L | COHERENT+LEARNABLE | O(b²) pair scores per batch (stated); NWJ high variance → large batches needed (hidden sample cost, agent admits); collapse-to-trivial-summaries risk (admitted). |
| 0322 | Fisher-Scaled Local Plasticity | C | L | COHERENT+LEARNABLE | O(d) EWMA + division (stated, honest); essentially Adam-style scaling + EWC-style anchoring — coherent; novelty thin (for REVIEW-A), math fine. |
| 0316 | Learned-Distortion Rate Adaptation | D | U | NEEDS-DEVELOPMENT | Encoder-vs-distortion-model gaming loop (encoder optimizes against a metric fit on past mistakes → nonstationary coupling) has no specified stabilization; reward deltas sparse/noisy teacher (agent admits); mistake-reward pairing buffer. |
| 0333 | Guessing-Order Acquisition | D | U | NEEDS-DEVELOPMENT | Candidate generation for large vocabularies undefined (context-hashed ordered lists only scale for small discrete spaces); **exclusion disagreement: inference is context-indexed list lookup — "lookup-based" review warranted despite agent's pre-defense** (see §8); #ctx×k storage grows with stream (cold-list compression mitigates). Fenwick MTF O(log k) (stated). |
| 0308 | Most-Compressible-First Curriculum | C | L | COHERENT+LEARNABLE | Codelengths free from loss; sort O(N·log N) per epoch (stated); replay of absorbed strata low-rate (stated); starvation failure mode (agent admits). Cheap scheduling overlay — honest. |
| 0338 | Structure-Function Representation Selector | D | U | NEEDS-DEVELOPMENT | **Ladder = R encoders maintained: R× training memory and R× periodic evaluation passes** (stated but the CH "overhead amortized small" understates); knee detection unstable on noisy frontiers (agent admits); Type B. |
| 0336 | Entropic Trust Region Descent | C | L | COHERENT+LEARNABLE (optimizer, toy scale) | m=8–32 forwards per step (stated, honest); entropy-constraint gaming by output flattening (agent admits — real); ranking noise at small m. |
| 0318 | Information-Asymmetry Bargaining Modules | D | U | NEEDS-DEVELOPMENT — **Offender #1** | Pricing π = κ(H_before − H_after) per message: **differential entropy of learned representations is not estimable from a single message** — requires sampling/KDE (10–100× forwards per message) or unverifiable parametric assumptions. CH claims "two entropy estimates per message O(e); ~1.3× plain message passing" — grossly optimistic; as written the payment signal is unmeasurable. |
| 0301 | Local Non-Variational Bottleneck Modules | C | L | COHERENT+LEARNABLE | O(n·d) assignment + O(k²) accumulators per module (stated); batch entropy bias distorts the bottleneck at small batch (agent admits); projected-gradient argmin fine. |
| 0311 | Two-Part Code Budget Allocation | D | U | NEEDS-DEVELOPMENT | Marginal savings per single bit requires bit-level ablation/re-quantization trials — estimator undefined and noisy (agent admits "extremely noisy"); re-quantization spikes; the allocation rule is dual ascent on an unmeasurable quantity as specified. |
| 0328 | Description-Length Equalized Multi-Task | C | L | COHERENT+LEARNABLE | Probe cost O(P) forwards per round (stated); budget update O(T); codelength gaming by spurious predictability (agent admits); round-based allocation slows wall-clock (admitted). |

### Domain 8 — Alternative optimization mechanisms

| ID | Name | Math | Learn | Verdict | Hidden costs |
|---|---|---|---|---|---|
| 0351 | Acceptance-Trained Proposal Annealing | C | L | COHERENT+LEARNABLE (optimizer) | ψ policy-gradient from outcome batches needs many steps to shape proposals; detailed balance broken (fine for optimization, stated); tiny-move collapse mode (agent admits). |
| 0353 | Elite-Grid Training Archive | D | U | NEEDS-DEVELOPMENT — **Offender** | **Archive IS the model: O(C·d) persistent = C full parameter vectors** (C=1000 niches × 10⁵ params = 400 MB); mutation-only training needs ~C× evaluations per generation; inference = nearest-descriptor elite routing + kernel blending → **retrieval-flavored deployment** (agent self-flags the lookup tension — correct); descriptor moving-target instability. |
| 0355 | Intra-Network Hyperparameter Castes | D | U | NEEDS-DEVELOPMENT | Masked-ablation fitness is confounded by parameter entanglement (agent flags as make-or-break — correct); ablations ≈ 1 extra pass per round amortized (stated); exploit duplication wastes capacity. |
| 0347 | Subspace-Shared Zeroth-Order Descent | C | L | COHERENT+LEARNABLE (optimizer) | 2 forwards/step + B update O(d·k²) every R steps (stated); self-confirming subspace blindness (agent admits); k growth rule ad hoc. Near-duplicate with IDEA-0021 (both sampled) — registry should dedup-family them. |
| 0370 | Structured Hyperplane Bit-Flip Search | C | L | COHERENT+LEARNABLE (BNN toys) | 1 probe-batch forward per move (stated); acceptance noise; structured flips too coarse near convergence (agent admits). |
| 0357 | Perpetual Hypergradient Gain Governance | D | U | NEEDS-DEVELOPMENT | Hypergradient needs Σ_{s≤t} g_s,i·g_t,i per coordinate — **exact cost O(d·t), unbounded accumulators**; CH claims O(d) correlation accumulators without a window/normalization (unstated); never-freeze drift on deployment data without ground truth (agent admits). Forward-gain divergence funnel admitted. |
| 0361 | Self-Annealing Kernel Smoothing Descent | C | L | COHERENT+LEARNABLE (optimizer) | 2m evaluations per step (stated, honest); per-coordinate variance from shared random directions couples coordinate estimates; premature σ collapse (agent admits). |
| 0372 | Policy-Controlled Gradient-Free Trust Regions | D | U | NEEDS-DEVELOPMENT | **Quadratic local models O(d²) temporary** (stated — d=10⁴ ⇒ ~800 MB); policy trained on surrogate episodes may cost more evaluations than it saves (agent admits); region-metric distortion. 5–15 evals/iteration (stated). |
| 0380 | Learned Spectral Response Preconditioning | C | L | COHERENT+LEARNABLE (Type B optimizer) | QR O(k·P) per cycle + 2k value probes (stated); basis G O(k·P) temporary (k=50, P=10⁶ ⇒ ~400 MB transient — stated); value-only probes noisy for tiny curvature (agent admits). |
| 0346 | Counterfactual Regret Parameter Play | C* | N | CANNOT-LEARN | Math is coherent regret-matching, but d coupled players × 3 quantized actions × counterfactual estimates each costing extra forwards, with each parameter touched every d/p batches → no plausible convergence beyond logistic-regression toys; agent admits "chaotic non-equilibrium dynamics". Regret tables = 3× parameter memory (stated). p·\|A\| extra forwards per batch (stated). |
| 0373 | Monotone Improvement Operator Iteration | C | L | COHERENT+LEARNABLE (L2O scope) | Training needs many K-step rollouts (stated); on-policy distribution collapse to easy regions (agent admits); per-application O(P) fine; transfer-across-scale claims optimistic. |

### Domain 9 — Concept formation and compositional learning

| ID | Name | Math | Learn | Verdict | Hidden costs |
|---|---|---|---|---|---|
| 0389 | Residual-Driven Primitive Splitting | D | U | NEEDS-DEVELOPMENT | Split-proposal search (which two children maximize Δ log-likelihood?) unspecified — a search inside a search; re-parse of affected images per candidate (semi-stated); SMC parse O(K·steps) per image (stated); residual attribution error (agent admits). |
| 0404 | Transfer-Criterion Schema Grammar Composition | C | L | COHERENT+LEARNABLE | Validation rollouts O(C·H) per batch of candidates (stated); guard learning = minimal-conjunction covering (set-cover-ish, cost unstated); grammar growth → matching cost + arbitration (agent admits). Transfer-test admission gate is a genuinely good design. |
| 0405 | Concept-Permanence Retention Operator | D | U | NEEDS-DEVELOPMENT | **The utility-at-return label has no defined source** (what event measures u_return? task reward? reconstruction gain?) — the core supervision is missing; promotion inflation → storage blowup (agent admits); O(N) audits (stated). |
| 0413 | Timescale-Stability Abstraction Laddering | D | U | NEEDS-DEVELOPMENT — **Offender** | Recomputation = **O(V·T) predictive fits** (V variables × T horizons, each a model fit); CH calls them "cheap" — at V=100, T=20 that is 2000 fits per recomputation, frequency unstated; spurious stability maxima → rung churn (agent admits); multi-timescale buffers O(V·T). |
| 0419 | Shrinkable Exception-List Substrate | C | L | COHERENT+LEARNABLE | Maintenance O(R·m) per batch (stated); reservoirs O(R·m) exemplars (stated); demote/delete oscillation under noise (agent admits). Honest RIPPER adjacency; cheap Type B. |
| 0412 | Sensorimotor Contingency Predicate Induction | C | L | COHERENT+LEARNABLE (embodied scope) | Candidate evaluation O(A·d) per batch (stated); cold-start (no contingency signal until outcome models exist — agent admits); intervention logs grow with experience (pruning unstated). |
| 0391 | Error-Anisotropy Prototype Fission Tree | C | L | COHERENT+LEARNABLE | Per-node second-moment O(d²) (stated) — fine at small d; split significance gates; routing-error corruption of subtree stats (agent admits). Clean GNG-adjacent design, CPU-friendly. |
| 0392 | Per-Exemplar Attention Similarity Growth | C | L | COHERENT+LEARNABLE (small scale) | **O(M·d) per trial with the exemplar store M growing unboundedly** (pruning mentioned, budget unstated); per-exemplar attention vectors O(M·d) memory; multiplicative-update bound collapse (agent admits). Store-based classification — lookup-flavor for REVIEW-A to weigh. |
| 0418 | Convexity-Fit Conceptual Metric Tensor | D | U | NEEDS-DEVELOPMENT | Convexity-violation energy operationalized as hull misassignment counts — hulls under a *learned* metric make the objective self-referential; identifiability from few concepts doubtful (agent admits, low confidence); O(N·C·hull) per step (stated). Type B. |
| 0385 | Probe-Budgeted Lattice Growth | D | U | NEEDS-DEVELOPMENT | Probe score needs ΔL = number of lattice changes per candidate cell → **simulating the incremental lattice update per candidate: O(\|O\|·\|A\|·\|L\|) per step** vs CH's O(\|O\|·\|A\|); FCA lattice size \|L\| can be exponential in the context; implication-confidence feedback loops (agent admits early misleads). |
| 0409 | Counterfactual-Validated Behavior Distillation | C | L | COHERENT+LEARNABLE | O(\|candidates\|·m) behavioral queries per consolidation (stated); probe design ("minimal edits") needs an edit generator — vague; narrow probes promote weakly-tested rules (agent admits). Consolidation-phase design is sensible. |

### Domain 10 — Unconventional and previously unexplored directions

| ID | Name | Math | Learn | Verdict | Hidden costs |
|---|---|---|---|---|---|
| 0442 | Innate Receptor Repertoire Teaching Layer | D | U | NEEDS-DEVELOPMENT | Receptor utility credit ("did downstream learning succeed when r_i fired?") is confounded — receptors may drift randomly (agent admits); receptor pass O(R·d) per input (stated); cytokine buffers O(batch·R). |
| 0434 | Dispersal-Kernel Hypothesis Seeding | D | U | NEEDS-DEVELOPMENT | "Hypothesis template with free slots" and "zero-training germination probe" are the two load-bearing objects and are both vague; early-fit bias (germination ≠ post-training value) admitted; per-seed evaluation × scatter volume is the true cost. |
| 0430 | Clonal Detector Population Memory | D | U | NEEDS-DEVELOPMENT — **flag disagreement** | Inference = nearest-key patch application over a spatial index → **lookup-based central mechanism** (agent flags cross-team dedup but not the exclusion; REVIEW-C disagrees — see §8); spatial-index maintenance under continuous clone/death churn (unstated); conflicting-neighbor patch jitter (admitted). |
| 0486 | Concepts As Coalgebra Behaviors | D | U | NEEDS-DEVELOPMENT | γ' = argmin over merges/splits of edit-cost — a combinatorial search over graph edits, unimplementable as stated; partition refinement O(n·\|A\|·log n) per batch (stated); graph growth with probe-type diversity (agent admits); edit thrash under shift (admitted). |
| 0444 | Guide-Synthesized CRISPR Network Editing | D | U | NEEDS-DEVELOPMENT | "Repair template produced by a repair network" undefined; edit-outcome credit sparse (one scalar per edit); off-target binding risk (agent admits); O(N·d) key scan per error (stated); editor pretraining on synthetic errors. |
| 0479 | Log-Ratio Gear Skill Composition | C | L | COHERENT+LEARNABLE (1-D toy) | Exact log-space set-cover; k-term search O(m·k) greedy (stated); **expressiveness 1-D only** (agent honestly flags; multidimensional extension "future work" — so as a general learning mechanism it is thin). |
| 0438 | Error-Triggered Clonal Hypothesis Expansion | D | U | NEEDS-DEVELOPMENT | **Payload mutation direction undefined** — expanding the most-active-wrong clone requires a correctness-seeking mutation operator; as written, cloning wrong hypotheses amplifies them; noise-as-antigen over-expansion (agent admits); clone table growth without principled pruning (admitted). |
| 0451 | Validated Tolerance Non-Response Learning | D | U | NEEDS-DEVELOPMENT | Generative counterfactual validator G is the safety crux and is unspecified; false tolerance = permanent silent competence gap (agent admits — the fundamental risk); matcher O(T·d) per input (stated). Cheap when it works; validation cost per candidate unstated. |
| 0480 | Pneumatic Delay-Coincidence Learner | I | U | INCOHERENT | Feedback pulse "from the output end" must reach interior junctions, but in a feedforward graph **no path exists from output back to junction j** — the credit condition \|t_b,j − t_f,j\| < Δ evaluates an undefined arrival; pulse routing for feedback is never specified. Delay self-loops and throughput limits honestly noted; STDP-family flag noted by agent. |
| 0484 | Max-Plus Relevance Closure | D | U | NEEDS-DEVELOPMENT — **Offender** | **Kleene-star closure O(d³) per rebuild** (stated as worst case, but rebuild frequency unstated); **persistent W and pruned W* approach d² entries** (d=10⁴ ⇒ ~0.4–0.8 GB) while CH headlines O(k²) per-example updates; "explicit periodic decay subtracts a constant" is *outside* max-plus algebra — breaks the idempotent no-subtraction story and forces full closure recomputation; Hebbian-form outer-product write (agent flags for reviewer judgment — see §8). |
| 0440 | Junctional Splicing of Hypothesis Fragments | C | L | COHERENT+LEARNABLE | Adapter training per splice O(\|chain\|·d) × most-splices-are-junk hit rate (agent admits the economics); library growth/bloat (decay mentioned, unstated rule); junction noise σ schedule unspecified. |

---

## 5. TOP-10 hidden-cost offenders (true cost most exceeds claim)

Ranking combines (i) gap between `computational_hypothesis` and the mechanism's actual arithmetic/memory, (ii) whether the gap is load-bearing (the hidden part is the learning signal itself, not overhead).

| # | ID | prov/agent | Name | Claimed | Actual / hidden |
|---|---|---|---|---|---|
| 1 | 0318 | TEAM07-22 | Information-Asymmetry Bargaining Modules | "2 entropy estimates per message, ~1.3× message passing" | Per-message realized entropy reduction is unmeasurable without sampling/KDE (10–100× forwards) — the *pricing signal itself* is the hidden cost; as specified, unimplementable. |
| 2 | 0128 | TEAM03A-08 | Recurrence-Priced Fast Weights | O(d·r)/step, O(d²) full | Heterogeneous per-trace decay needs per-trace bookkeeping O(T·d)/step or O(T·d²) storage; base-net training requires BPTT/e-prop (full backward pipeline) — none in CH. |
| 3 | 0484 | TEAM10E-01 | Max-Plus Relevance Closure | O(k²) update, "no multiplications" | Closure O(d³) per rebuild; persistent closure → d² entries (0.4–0.8 GB at d=10⁴); decay step lies outside the algebra, forcing recomputation; SCC extraction each concept-audit pass. |
| 4 | 0353 | TEAM08A-18 | Elite-Grid Training Archive | "no backward pass for elites; archive is the model" | Persistent O(C·d) = C full parameter copies (hundreds of MB at toy scale); ~C× evaluations per generation; deployment = nearest-elite retrieval (lookup-flavored). |
| 5 | 0077 | TEAM02A-29 | Joule-Heat Conductance Learning | "one relaxation solve per update step" | Explicit-Euler drift needs re-relaxation per micro-step → tens–hundreds of sparse solves per presentation; e_local undefined for interior edges; no objective guaranteed. |
| 6 | 0267 | TEAM06A-08 | Susceptibility-Gated Plasticity Windows | "O(n) extra per step" | Perturbation-based susceptibility ≈ one extra forward per unit per step = n× per-step cost; the O(1) alternative collapses to activity variance (contradicting the claimed novelty). |
| 7 | 0241 | TEAM05-26 | Predictive-Value Memory Writes | "ablation estimator adds replay cost during training only" | The only learning signal is per-item masked-retrieval ablation: O(store) replay per item per cycle — scales store×items; also retrieval-exclusion risk. |
| 8 | 0413 | TEAM09B-20 | Timescale-Stability Abstraction Laddering | "O(V·T) cheap predictability fits" | Each fit is a model fit; 2000 fits per recomputation at moderate V,T with unstated recomputation frequency — discovery cost dominates the ladder's value. |
| 9 | 0110 | TEAM02B-34 | Offline Global Re-Basing Alignment | "hint accumulation O(1) per interaction" | Persistent per-item frames O(\|K\|·d²) — d² floats per item (≈50 GB at 10⁵ items, d=256); offline solve O(iter·\|hints\|·d²) per cycle. |
| 10 | 0255 | TEAM05-44 | Transformation-Dictionary Stream Prediction | "sparse least squares per step" | LASSO inner solver 10–100 iterations × O(K·d²) per step; unbounded code log O(T·K); dictionary redundancy maintenance. |

Honorable mentions: IDEA-0265 (K·T× forwards per update), IDEA-0385 (lattice-update simulation per probe candidate), IDEA-0087 (O(m²) transition maps), IDEA-0430 (spatial-index churn), IDEA-0333 (context-table growth).

---

## 6. Top-10 CPU-implementable candidates (recommendation for Days 10–14 specifications)

Recommendation only — not a verdict on the unsampled 390. Chosen for: fully defined state/updates, no dominant hidden cost at small scale, cheap falsification test, CPU-friendly arithmetic.

| # | ID | Name | One-line justification |
|---|---|---|---|
| 1 | 0244 | Future-Cluster Distribution Prediction | Streaming k-means + classifier head, O(K·d)/step, moving-target risk is testable on toy switching dynamics in an afternoon. |
| 2 | 0138 | Variance-Gated Plasticity Units | A per-unit EMA gate bolted onto SGD on a small MLP; the Adam-redundancy ablation is cheap and decisive. |
| 3 | 0133 | Presence-Bloom Plasticity Gate | Kilobyte-scale state, O(#hash) per update; continual-learning forgetting test with fixed vs gated learning rate is trivial to run. |
| 4 | 0183 | Prototype-Plus-Error-Archetype Codes | Prototype + residual-archetype lists, O(C·d) per event; interpretable state; confusion-mode recovery observable is concrete. |
| 5 | 0391 | Error-Anisotropy Prototype Fission Tree | Gated eigenvector splits on error second moments at small d; O(nodes·d²) fits a laptop; radial-typicality observable measurable. |
| 6 | 0322 | Fisher-Scaled Local Plasticity | Per-parameter Fisher EWMA scaling is a 20-line optimizer change; two-task retention test at equal B-performance is well-defined. |
| 7 | 0100 | Stability-Driven Gradient-Free Tree Growth | Pure count statistics + split scoring over bootstrap windows; planted-transient-feature observable is cleanly falsifiable on CPU. |
| 8 | 0194 | p-Adic Carry Abstraction Events | Integer count tables + carry events on categorical streams; no matrix ops; the merge-vs-ablation test is tiny. |
| 9 | 0301 | Local Non-Variational Bottleneck Modules | Soft-assignment entropies with small k; the MNIST vs backprop-bottleneck-at-2×-wallclock test is already specified. |
| 10 | 0274 | Interface-Front Rule Learning | CA rule-table updates at front cells only; O(F)≪O(N); the two-ground-truth-CA falsification test is unusually honest and cheap. |

Runner-ups: IDEA-0099 (sufficient-statistic concepts), IDEA-0419 (shrinkable exception lists), IDEA-0328 (DL-equalized multi-task), IDEA-0404 (schema grammar, if an RL grid-world harness exists).

---

## 7. Verdict contrasts with agent self-assessments (explicit disagreements)

1. **IDEA-0269 (Phase-Lock Gated Memory Writes, TEAM-06A):** agent pre-concedes the hebbian-only flag decision to reviewers. **REVIEW-C verdict: the flag applies.** The persistent write rule is a plain Hebbian outer product; the phase-lock gate modulates plasticity but the storage mechanism is Hebbian, which the spec names as a never-central mechanism.
2. **IDEA-0484 (Max-Plus Relevance Closure, TEAM-10E):** agent flags the Hebbian-form write for reviewer judgment but centers novelty on the closure. REVIEW-C: the closure is the real novelty, but it is also the hidden cost (O(d³), d² memory) and the decay operation breaks the algebra — the entry needs development either way.
3. **IDEA-0333 (Guessing-Order Acquisition, TEAM-07):** agent argues "not lookup-based: the mechanism is the adaptive ordering rule." REVIEW-C partially disagrees: acquisition is ordering learning, but inference is context-indexed list lookup; under the spec's central-mechanism test the entry should carry `lookup-based` for exclusion review.
4. **IDEA-0430 (Clonal Detector Population Memory, TEAM-10A):** agent flags cross-team dedup (vs TEAM10B-01) but not exclusion. REVIEW-C: nearest-key patch retrieval is the central mechanism → `lookup-based` flag warranted; also note TEAM-02B's own reading ("retrieval must not be the acquisition mechanism") — here acquisition *is* keyed retrieval of patches.
5. **IDEA-0241 (Predictive-Value Memory Writes, TEAM-05):** carries `["none"]`; retrieval is framed as "an OPTION, not the core." REVIEW-C: the value labels are computed via masked-retrieval ablations, so the learning signal is defined relative to a retrieval store → exclusion review (external-retrieval / lookup-based) should be opened.
6. **IDEA-0032 (Order-Statistics Credit Oracle, TEAM-01B):** prose claims "no backward pass anywhere in the loop"; the sketch's oracle update uses ∂g/∂θ_o. The agent did not flag this internal contradiction; the fix (bandit-style oracle training) is easy but must be written.
7. **IDEA-0480 (Pneumatic Delay-Coincidence Learner, TEAM-10D):** agent frames the issues as throughput costs "honestly noted." REVIEW-C: the problem is structural — the feedback-pulse routing object is undefined for feedforward graphs → INCOHERENT as written, not merely costly.
8. **IDEA-0413 / IDEA-0267 / IDEA-0318 (TEAM-09B / TEAM-06A / TEAM-07):** all carry high optimism scores (4.0–4.5) while their dominant costs (O(V·T) fits, n× forwards, unmeasurable entropies) go unacknowledged in the CH fields; failure_modes acknowledge softer versions of these but CH remains misleading.
9. **Corroboration (no disagreement):** TEAM-01A's memory honesty on cache/tag entries, TEAM-05's "deliberate price" framing on 05-44, TEAM-10A's admission that population-bookkeeping ideas sit awkwardly with the 4 GB laptop target, and TEAM-02B's careful boundary reading of the retrieval exclusion are all borne out by this audit.

---

## 8. Cross-cutting findings (feed into Days 6–9)

1. **The registry's weakest point is not math symbols but estimator definitions.** 55/110 entries have a coherent skeleton whose *learning signal* (a label, an attribution, a probe, a surrogate) is undefined: 0144, 0405, 0438, 0434, 0442, 0451, 0311, 0316, 0480, 0286, 0037, 0029, 0268, 0266, 0355, 0215, 0201, 0203, 0385, 0389, 0486, 0444, 0123, 0121, 0134, 0165, 0168, 0418, 0115, 0097, 0116, 0333, 0338, 0372, 0357, 0265, 0287, 0300, 0164, 0256, 0199, 0210, 0413, 0025, 0039, 0032, 0005, 0430. Days 6–9 screening should gate on "is the supervision signal computable?" before elegance.
2. **Exclusion-flag misses (this sample):** 0269 (hebbian-only), 0333 + 0430 (lookup-based), 0241 (external-retrieval review). Registry-wide scan for these three patterns is cheap and recommended.
3. **CH fields systematically omit iteration factors** (inner solvers: LASSO 0255, Sinkhorn 0256, ridge refits 0262/0261) and **unbounded growing state** (count tables 0210, rank tables 0216, code logs 0255, transition maps 0087, exemplar stores 0392). A one-line "growing-state audit" per entry would catch most of the top-10 offenders.
4. **Schema drift:** multiple teams wrote 26 keys against the spec's 24 (TEAM-02A, TEAM-05, TEAM-10E self-report this); merged entries carry 27 (with `id`). Harmless here, but the merge validator should pin the canonical key set.
5. **Confidence calibration is broadly sane** (no `high` anywhere in the registry; 5 `medium-high`), and the optimism heuristic confirms it: high-optimism CH wording clusters in metaphor-driven domains (10, parts of 6) while TEAM-05/TEAM-07 entries state costs unusually honestly. The 2 INCOHERENT + 3 CANNOT-LEARN entries were all already `low` confidence — agent self-assessment is well-correlated with audit outcomes.
6. **The 4 GB DDR3 CPU-only long-term target:** nothing sampled *requires* GPU/cloud, but the population/archive families (0353, 0430, 0438, 0434, 0442) and any d²-state family (0221, 0391, 0484, 0110) will need aggressive small-d or budgeted variants; that is a Days 10–14 specification constraint, not a Day 1–5 disqualifier.

## 9. Limitations

- 110/500 entries (22%), stratified but weighted toward low confidence and optimistic CH wording — the coherent+learnable share among the *un-sampled* 390 is plausibly somewhat higher than the 45% observed here.
- Judgments are design-level; no entry was implemented. "CANNOT-LEARN" means no plausible learning signal at useful scale, not a proof.
- Magnitudes assume CPU-scale experiments (d ≤ 10³–10⁴, streams ≤ 10⁷ events); hardware/thermodynamic entries (0077, 0054, 0480) were audited as simulation specs.
- Hidden-cost magnitudes are order-of-magnitude estimates, sufficient to rank offenders, not to benchmark.

— REVIEW-C, independent mathematical-validity & hidden-cost audit, Days 1–5 INITIAL (extend during Days 6–9 mathematical screening).
