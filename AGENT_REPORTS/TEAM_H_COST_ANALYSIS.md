# TEAM-H — COMPLETE COMPUTATIONAL & MEMORY COST ANALYSIS (MASTER DIRECTIVE 2, Task 9-h)

**Unit:** `ckpt_20261202_213658_ist_wu3_full_audit_screening`
**Input:** `data/top30_core.jsonl` (30 registry entries)
**Output:** `data/cost_analysis.json` (machine-readable) + this report
**Reviewer:** TEAM-H, computational economist
**Method rule applied throughout:** registry cost claims were treated as *hypotheses to falsify*, never as data. Every per-step cost below is re-derived from the record's own `mathematical_sketch`, `training_process` and `inference_process`. Where a mechanism's own update equations contradict its cost claim, the equations win.

---

## 1. Accounting conventions

- **Unit of cost:** multiply–accumulate operations (MACs) per learning step (= one presentation / one environment transition / one task event, per each record's own training loop). 1 forward of a d-wide 2-layer MLP ≈ 2·d² MACs; 1 backward ≈ 2× forward; **baseline = 1 forward + 1 backward ≈ 3 forward-equivalent units (FEU)**.
- **Baseline rule (stated per candidate):** the conventional SGD/backprop trainer of the smallest standard architecture delivering the same observable function — a 2-layer MLP / d-parameter linear model for supervised mappings; the plain delta-rule memory for associative-memory substrates (backprop does not apply to opaque-address stores); streaming decision-tree / count-model / EM-grammar counterparts for symbolic substrates (backprop does not apply there either).
- **Verdict rule:** **ADVANTAGE** requires the candidate to *remove or skip work the baseline must do every step* (gated/sparse/frozen writes, closed-form replacing iterative descent, structural shrinkage). Mechanisms that *add* machinery on top of an unchanged trainer are **DISADVANTAGE**. Equal per-step work vs the matched conventional counterpart is **PARITY**. If a cost term in the sketch cannot be instantiated from the sketch itself, **COST_NOT_DERIVABLE** and the missing specification is named.
- **Symbols:** d representation dimension, L depth, T sequence/steps, W trainable parameters, C concepts/classes/prototypes, A(A_c) archetypes (per class), N items/units/cells, k rank or composition terms, m catalog size, φ event-gate open rate, n_z zone-program size, q cue-signature width, B batch.

---

## 2. Headline results

| Verdict | Count | Members |
|---|---|---|
| ADVANTAGE | **9** | IDEA-0181, IDEA-0453, SUR-0021, IDEA-0391, IDEA-0457, IDEA-0246, IDEA-0224, IDEA-0222, IDEA-0143 |
| PARITY | **9** | IDEA-0129, IDEA-0130, IDEA-0395, IDEA-0194, IDEA-0399, IDEA-0435, IDEA-0405, IDEA-0197, IDEA-0274 |
| DISADVANTAGE | **11** | IDEA-0183, SUR… — precisely: IDEA-0183, IDEA-0479, IDEA-0446, IDEA-0447, IDEA-0469, IDEA-0449, IDEA-0450, IDEA-0125, IDEA-0404, IDEA-0454, IDEA-0402 |
| COST_NOT_DERIVABLE | **1** | IDEA-0394 |

**Top-5 most cost-efficient candidates (by mid-range multiplier vs the fair baseline):**

| Rank | Candidate | Multiplier | Why the advantage is real |
|---|---|---|---|
| 1 | **IDEA-0181** Learned-Period Residue Embeddings | **~0.2×** (0.1–0.3) | Count tables are closed-form; the conventional counterpart (Fourier features + linear head) must run SGD descent over P features every step; period discovery is event-gated histogram tests. |
| 2 | **IDEA-0453** Combinatorial Patterning Code Growth | **~0.35×** (0.2–0.5) | Frozen, write-protected zones mean each step trains/reads only the active zone: per-step cost ≈ 1/#zones of full-network backprop + routing. |
| 3 | **SUR-0021** Interference Pre-Compensation Writes | **~0.35×** (0.2–0.5) | Per write O(d·r + 3k·d) vs rehearsal's O(k·d·r): the k old entries are *compensated analytically*, not re-trained. |
| 4 | **IDEA-0391** Error-Anisotropy Prototype Fission Tree | **~0.4×** (0.3–0.5) | Routing + closed-form covariance accumulation ≈ (d² + depth·d) vs 6d² MACs for backprop through a comparable MLP; no gradient chain anywhere. |
| 5 | **IDEA-0457** Cell-Lineage Differentiation Tree | **~0.45×** (0.3–0.6) | Leaf-local masked training: per-step compute ≈ W_leaf/W_total of a flat network, plus O(depth) routing. |

Honest caveats attached to each: 0181 is restricted to integer-period structure; 0453/0457 assume routing correctness and (for 0457) that masked-only training converges; 0391's advantage is vs the backprop baseline — a diagonal-statistics growing tree would beat it ~d-fold; SUR-0021's advantage is vs the rehearsal baseline, not the unprotected plain write.

---

## 3. Registry cost claims OVERTURNED (recomputed from the update equations)

1. **IDEA-0129 — "write the same order only when the gate opens." FALSE.** The sketch's *else* branch is `M ← M + γ(θ−||e||)·e·kᵀ`, a full O(d²) rank-1 write executed on **every** sub-threshold step. γ ≪ η scales magnitude, not cost. Consequence: the mechanism is compute-identical to a plain delta-rule memory (PARITY), not write-sparing. Contrast IDEA-0143, whose gate has *no* else-branch and genuinely skips writes.
2. **IDEA-0394 — "query synthesis: one SAT call, cheap for small n." MISLEADING / NOT DERIVABLE.** The objective `x* = argmax_x Σ_{H' consistent} 1[H'(x)≠H(x)]` quantifies over the *entire consistent-hypothesis ensemble*: that is a model-counting / MaxSAT query (#P-hard in general), and the ensemble H' itself must be represented and maintained — unspecified, and exponential for version spaces in general. The termination criterion (disagreement entropy over H') inherits the same gap. → COST_NOT_DERIVABLE.
3. **IDEA-0446 — computational_hypothesis omits the main-model backprop entirely.** Its own `training_process` says "alternate gradient epochs." True per-step training cost = full backprop (2× fwd) + auction O(N·h) + probe ablations (2 forwards per probed unit) + stats. Per training step this is strictly above the plain-SGD baseline (DISADVANTAGE), even though the *inference* claim (shrinking network via structural deletion) is genuine.
4. **IDEA-0447 — computational_hypothesis lists only inference-side costs.** The math contains `θ ← θ + η·r·∇θ log π`: a policy-gradient backward through the switch policy, plus effector-module training backward — both omitted. Per learning step > single-module baseline.
5. **IDEA-0469 — "no backward pass if gains are estimated from forward-only loss deltas." CONTRADICTED BY ITS OWN MATH.** The update `θ_i += √(2T_iγ)·ξ` is zero-mean noise: E[Δθ]=0, it cannot reduce loss. Gain estimation feeds the *temperature allocation*, not a drift direction. Every repair (SGLD gradient or 2-forward SPSA probes) restores learning at ≥ baseline cost, and Langevin mixing converges slower than SGD. As written: no learning at any cost.
6. **IDEA-0449 — computational_hypothesis omits (a) the commitment-network gradient** — `φ ← φ + η(realized−predicted)²` needs ∇φ — **and (b) the plasma per-step secretion at inference**, which the "three cheap lookups" framing hides. Plasma writes O(|M_p|·d) run *every step, forever*, train and test.
7. **IDEA-0274 — "learning overhead only at fronts, O(F)." FALSE.** Finding the fronts (`m_i` = neighborhood-variance flag) requires an O(N) sweep every step. The residual saving is only on update writes (fraction F/N) → PARITY, not the claimed near-free learning.
8. **IDEA-0402 — "per license test: two composed predictions." UNDERCOUNTED.** Its own math: equivalence over `n ≥ m` samples → 2n composed evaluations = **4n module forwards** per license test + O(n·d) distances.
9. **IDEA-0435 — "steady-state cost scales with the active fraction only." HALF-TRUE.** Serves/reads scale with the active fraction, but the cue scan touches **all** N items' signatures every query (O(N·q)); dormancy shrinks per-item cost, not the scan count (sublinear only via LSH).
10. **IDEA-0453 — "no full-network backward pass." Technically true, substantively misleading.** The sketch contains `θ_zone += η·grad_zone(L_routed)`: a real backward through the active zone program (~2× zone forward) is mandatory.
11. **"No backward pass" claims made *conditional* by re-derivation (not fully overturned, but no longer unconditional):**
    - **IDEA-0246:** `m ← m + η_m(e_t − ê)·grad_m` — closed-form only for a linear forecaster (grad = features); and per-unit errors e_i require backprop in any deep architecture. Holds for the 1-layer local reading only.
    - **IDEA-0183:** `yhat = f(proto + a)` — if f is a trained parametric head, its fitting needs a backward; sketch never specifies f's fitter.
    - **IDEA-0222:** holds only under single-pass local errors; full predictive-coding relaxation loops would multiply cost by the iteration count.
    - **SUR-0021:** holds only if the compensator is fit in closed form (RLS/least squares); "train C, α from logged tuples" is unspecified.
    - **IDEA-0457:** "no global backward pass" is true, but the sketch's own `masked_grad` requires leaf-local backprop — backward cost is small, not zero.
    - **IDEA-0399:** holds under the Bayesian count reading; "reinforce productions on successes" is underspecified and any gradient reading adds a backward.

**Verified (claims that survived re-derivation):** IDEA-0143 (gate truly skips writes), IDEA-0197 (gradient-free, matrix-free), IDEA-0391 (closed-form stats/splits), IDEA-0130 (RLS closed-form), IDEA-0405 (scalar stochastic approximation), IDEA-0222's update-gating arithmetic, IDEA-0125's own honest "one extra gradient," IDEA-0399's honest "probe costs are real environment steps," IDEA-0446's inference-shrinkage claim.

---

## 4. Per-candidate derivations (condensed; full fields in `cost_analysis.json`)

Notation per candidate: cost per learning step = forward (read/predict path) + update (writes, searches, solves, probes) + backward (derivatives genuinely required) + memory traffic (dominant term) + persistent/temporary memory + inference cost, then verdict vs the stated baseline.

### 4.1 Memory-write family (delta-rule associative memories)

- **IDEA-0129 (Known-Item Suppressed Delta Writes).** Fwd O(d²) read (unconditional — the gate consumes the read error). Update: **O(d²) every step** — both branches are rank-1 outer products (see overturned claim #1). Bwd: none (delta rule = closed-form gradient). Traffic: d² read + d² write per step. Persistent O(d²) (or d·r). Inference O(d²). Baseline: plain delta-rule AM (1 read + 1 write per presentation). **PARITY, 1.0–1.1×.** Scaling: d² identical on both sides; no asymptotic edge.
- **IDEA-0143 (Surprise-Bounded Reconsolidation).** Fwd O(d²) read every step (PE needed). Update O(d²) only on the surprise fraction φ — the gate has *no* refresh branch, so writes are genuinely skipped. Bwd: none; window/budget tuning by ablation probes (amortized finite differences). Traffic: d² read + φ·d² write. Baseline: delta-rule AM writing every presentation. **ADVANTAGE, (1+φ)/2 ≈ 0.5–0.8×.** Risk: sub-τ drift is never corrected (quality risk, not cost). Scaling: d² read floor; φ·d² writes shrink on consolidated regimes.
- **SUR-0021 (Interference Pre-Compensation Writes).** Fwd per write: footprint O(k·d) + compensation deltas O(k·d) + before/after drift readouts 2·k·d (omitted by registry — flagged). Update: bundle write O(d·r + k·d); compensator fit assumed closed-form (RLS) — conditional. Bwd: none under that reading. Traffic ≈ 3k·d words/write. Baseline: rehearsal-based interference control O(k·d·r) per write. **ADVANTAGE, 0.2–0.5× vs rehearsal; 1.1–1.3× vs unprotected plain write.** Scaling: k·d per write; coupling sketch k·N.
- **IDEA-0130 (Gist-Exception Online Splitter).** Fwd O(d·k) projection + LSH-tamed exception match. Update: rank-1 RLS O(d·k) — the closed-form exact ridge solution. Bwd: none (verified). Hidden cost: threshold tuning needs dual readouts (L-only vs S-overridden). Baseline: SGD on the same rank-k linear readout — *identical per-step MACs*. **PARITY, 0.9–1.3×.** RLS's genuine edge is one-shot convergence (sample efficiency), which is not a per-step saving. Scaling: |S|·d exception scans dominate as S grows.
- **IDEA-0435 (Dormancy-Consolidation).** Fwd: cue scan O(N·q) over *all* items' signatures (overturn #9) + active serve O(d). Update: O(1) policy SA, O(item) rare recompression. Bwd: none (policy is 4 scalars, sigmoid evaluated not differentiated). Traffic: O(N·q) reads/query. Persistent: N_a·d + N_d·s + O(1) pointers — genuinely below the flat N·d store. Baseline: hashed full-precision store; content reactivation conventionally O(N·d) scan or ANN index. **PARITY, 1.0–1.3× compute; real persistent-memory reduction.** Scaling: N·q scan; footprint shrinks with dormancy fraction.

### 4.2 Gated-update / meta-gated network training

- **IDEA-0222 (Contract-Widening Predictive Coding).** Fwd O(W) every step (errors needed to evaluate the gate) + band bookkeeping O(d)/layer. Update: gated delta θ-fraction of steps only. Bwd: none under single-pass local errors (conditional — PC relaxation loops would multiply by iteration count, flagged). Traffic: O(W) reads + θ·O(W) writes. Baseline: uncontracted trainer (fwd + full update every step ≈ 2–3 FEU). **ADVANTAGE, (1+θ)/2 ≈ 0.5–0.8×.** Scaling: θ(t)·W → small as bands tighten; nonstationarity re-inflates θ.
- **IDEA-0246 (Meta-Predicted Error Surprise).** Fwd O(W) every step + tiny meta O(params_m)/unit. Update: closed-form meta (linear forecaster) every step + closed-form local delta on the surprise fraction φ_s. Bwd: conditional (see overturn #11). Baseline: full backprop on same W (3 FEU). **ADVANTAGE, (1+φ_s)/3 ≈ 0.4–0.7×** with local errors; ~1.1–1.3× (DISADVANTAGE territory) for deep architectures. Scaling: forward O(W) floor; φ_s·W updates decay on stationary data.
- **IDEA-0125 (Conflict-Controlled Replay Dosage).** Fwd batch O(W); update: **2 backwards per step** (batch + anchor set) + dosed replay fwd+bwd + controller O(1). Bwd: yes, doubled. Traffic: 2 gradient buffers + anchor reads. Baseline: plain SGD (or fixed replay). **DISADVANTAGE, 1.3–2.0× vs plain SGD; ~1.1–1.3× vs fixed replay.** The registry's own claim ("one extra gradient") is honest — the total is still above baseline. Scaling: W_anchor gradient per step; refits every N.

### 4.3 Sparse-training / structural-growth family

- **IDEA-0453 (Combinatorial Patterning Code Growth).** Fwd: routing O(K) + one zone O(n_z·d). Update: **per-zone backprop** (overturn #10) + O(K) factor stats; frozen zones: zero traffic. Baseline: SGD/backprop over all W = Σn_z every step. **ADVANTAGE, 0.2–0.5×** ≈ 1/#zones. Scaling: per-step cost flat as zones grow (advantage grows with #zones); routing O(#factors); re-thawing on drift erases the edge.
- **IDEA-0457 (Cell-Lineage Differentiation Tree).** Fwd: routing O(depth) + leaf O(W_leaf). Update: leaf-local masked backprop (overturn #11) + monitors O(depth·d) (or O(nodes·d) if global — flagged) + division copies O(W_slice) + silhouette O(cluster²·d) per test. Baseline: flat network, backprop over W_total. **ADVANTAGE, 0.3–0.6×.** Scaling: per-step tracks routed leaf; mask overlap (m_L + m_R ≥ 1) can inflate persistent memory *above* a flat model — flagged.
- **IDEA-0446 (Anticipatory Apoptosis).** Per training step = full backprop (omitted by registry — overturn #3) + auction O(N·h) + probes (2 forwards per probed unit) + stats. Inference on the surviving network is genuinely cheaper. Baseline: fixed-width SGD. **DISADVANTAGE, 1.2–2.0× per training step** (drops below baseline only late as W_t falls); inference ≈ 0.6–0.9×. Scaling: probe_rate × forward dominates overhead; W_t shrinks.
- **IDEA-0224 (Minimal-Correction World Models).** Fwd f+g+d per step; update: **full BPTT over the window** (registry concedes "standard sequence training"). Baseline: encoder-based recurrent world model (full encoder per step). **ADVANTAGE, 0.4–0.8×** ≈ (f+g+d)/(enc+f+dec) with tiny g — an architecture swap, exactly 1.0× vs backprop on its own architecture. Scaling: T_win × latent activation storage; W compute.

### 4.4 Added-machinery family (mechanisms layered on an unchanged trainer)

- **IDEA-0447 (Effector Class Switching).** Per step: switch fwd O(C·h) + effector (class-dependent) + **policy-gradient backward through π + effector training backward** (omitted by registry — overturn #4). Baseline: one module trained on all data. **DISADVANTAGE, 1.2–1.5×.** Inference is genuinely cost-adaptive (recall class O(log N)). Scaling: C·h switch; N·d specificity.
- **IDEA-0449 (Lineage-Committed Lifetimes).** Per step: plasma secretion O(|M_p|·d) **every step, forever** (also at inference) + ∇φ backward (omitted — overturn #6) + lifecycle bookkeeping. Baseline: plain model + single store. **DISADVANTAGE, 1.3–2.0×.** Scaling: |M_p|·d plasma writes; dormant store cheap.
- **IDEA-0450 (Regulatory T-Cell Suppression).** Per step: unchanged backprop + suppressor gate O(K·h) + periodic probes (gated-vs-ungated = 2 gradient applications + 2 loss evals on the old batch). Suppressor function training unspecified (flagged). Baseline: naive SGD (1.1–1.3× above it) / replay (~parity). **DISADVANTAGE, 1.1–1.3×.** Scaling: K·h with accumulated interference events; probe intervals.
- **IDEA-0404 (Schema Grammar Composition).** Per step: inherited RL training + mining O(1) + **validation = C rollouts × horizon H per batch** (real environment steps). Grammar layer gradient-free (verified); options inherit RL backprop. Baseline: same RL without grammar. **DISADVANTAGE, 1.3–2.0×.** Inference: O(|G|) guard match + one-unit execution (modest real saving). Scaling: C×H rollouts dominate.
- **IDEA-0469 (Entropy-Budget Thermodynamic Learner).** Update as written is zero-drift noise — **cannot learn** (overturn #5). Repaired (SGLD): 1 fwd + 1 bwd + O(n) KL/renorm/noise per step ≥ baseline; Langevin mixes slower (2–5× steps-to-target). **DISADVANTAGE, 1.2–2.0× per step (+ effective 2–5×).** Scaling: n × (KL + renorm + noise); convergence gap dominates.
- **IDEA-0454 (Wound Closure).** Per step: continuous coverage monitoring O(N)/probe (schedule unspecified) + repair episodes = iterative dynamical solve, **episode length unspecified** (closure scan O(grid)/repair step). Bwd: none (verified — analytic field gradients), but gradient-free ≠ cheap. Baseline: unit insertion + local SGD fit; no monitoring. **DISADVANTAGE, 1.2–2.0×.** Missing specs flagged: probe schedule, coverage-field representation over d-dim space (dense grid is exponential in d), closure granularity.
- **IDEA-0402 (Commutation Licenses).** Per step: inherited module training + scheduled equivalence experiments = **4n module forwards per license test** (overturn #8) + O(n·d) distances + O(|L|) rewrite checks per composition. Bwd: none for the license layer (verified). Baseline: fixed composition order, no probes. **DISADVANTAGE, 1.1–1.5×.** Inference: canonicalization near-free; caching potential unrealized. Scaling: 4n forwards × test schedule; |L| growth.
- **IDEA-0183 (Prototype + Error Archetypes).** Per event: prototype match/update O(d) + **archetype layer O(A_c·d)** + promotion/merge machinery; f-head backward conditional (overturn #11). Baseline: prototype-only running means. **DISADVANTAGE, 1.5–3.0×.** Scaling: A_c·d with recurring exceptions; merges O(A_c²) bursty.

### 4.5 Symbolic / count-based family

- **IDEA-0181 (Learned-Period Residues).** Per event: O(k) closed-form count updates; period tests O(candidates·window) event-gated. Bwd: none (verified). Baseline: Fourier features + linear SGD (3 FEU of P per step). **ADVANTAGE, 0.1–0.3×.** Scaling: Σp·outcomes tables; test sweeps periodic; integer-period restriction is a coverage limit, not a cost.
- **IDEA-0194 (p-Adic Carry).** Per example: O(L·b) count updates + **carry tests O(L·b·outcomes)** (the hidden multiplier vs a plain count model). Bwd: none (verified). Baseline: context-tree weighting / hierarchical counts (the conventional adaptive-abstraction counterpart). **PARITY, 1.0–1.5×.** Scaling: correlation sweeps; #codes·outcomes persistent.
- **IDEA-0197 (Quotient Partition States).** Per example: O(depth·attr) match + O(1) counts + exact split/merge scoring O(attr·outcomes) per touched class. Bwd: none (verified — essentially an online Hoeffding-tree/CHAID). Baseline: Hoeffding tree. **PARITY, 1.0–1.3×.** Scaling: #classes·attr·outcomes tables.
- **IDEA-0395 (Calibration-Triggered Specialization).** Per example: matching O(R·literals) + closed-form Beta updates O(1) + drift monitor + event-gated beam. Bwd: none (verified). Baseline: rule pool + periodic batch re-induction (RIPPER-style). **PARITY, 0.8–1.2×.** Scaling: R·literals matching; beam bounded per drift event.
- **IDEA-0274 (Interface-Front Rule Learning).** Per step: CA run O(N) + **front detection O(N)** (overturn #7) + front-local closed-form logistic delta O(F). Bwd: none (verified). Baseline: delta updates at every cell every step (~2N ops). **PARITY, 0.8–1.0×.** Scaling: O(N) sweeps; F/N update fraction.
- **IDEA-0405 (Concept Permanence).** Per access: O(1) stochastic approximation + decay O(1); audits O(N)/cycle. Bwd: none (verified). Hidden cost: re-acquisition of wrongly revoked concepts (episodic). Baseline: LRU/LFU manager O(1)/access. **PARITY, 1.0–1.2×.** Scaling: N·bins table; audit O(N).
- **IDEA-0479 (Log-Ratio Gears).** Per task: ratio log O(1) + **subset-sum search O(m·k)** greedy (workspace O(m^k) worst) + insert O(1). Bwd: none (verified). Baseline: direct per-gear delta fits O(m) — no search. **DISADVANTAGE, 1.5–2.5×** (flips to large advantage only if forced to compare against a backprop composer — a broader, different function class). Inference O(k): genuinely tiny. Scaling: m·k search; workspace m^k.
- **IDEA-0399 (Probe-Then-Merge).** Per episode: parse O(len·G) + failure-triggered candidate/probe selection O(k·|A|) + **a real environment probe** (registry counts this honestly) + closed-form Bayesian merge updates. Bwd: none under the count reading (flagged). Baseline: batch EM grammar induction (multiple corpus passes). **PARITY, 1.0–1.3×.** Scaling: len·G parse; probe count with failure rate.
- **IDEA-0394 (Constructed-Counterexample DNF).** DNF eval O(cubes·literals) is derivable and cheap; the query synthesis and termination criteria are **not**: the quantified objective over the consistent-hypothesis ensemble is #SAT (model counting), and H' maintenance is unspecified/exponential. **COST_NOT_DERIVABLE** (overturn #2). Bwd: none (symbolic). Inference O(cubes·literals).
- **IDEA-0391 (Prototype Fission Tree).** Per instance: routing O(depth·d) + **full covariance accumulation O(d²)** at the assigned node + closed-form splits (eig O(d³) per split event, amortized). Bwd: none (verified). Baseline: backprop MLP (6d² MACs). **ADVANTAGE, 0.3–0.5×** — with the honest caveat that a diagonal-statistics growing tree (O(d)/step) would beat it ~d-fold. Scaling: d² per instance; nodes·d² persistent; d³ split spikes.

---

## 5. Scaling synthesis (what dominates as d, T, concepts, data grow)

- **d²-bound (no edge):** the delta-rule AM family (0129, 0143, SUR-0021 partially) — low-rank r reduces candidate and baseline equally; only *gating* (0143) changes the constant.
- **W-bound with a shrinking update fraction:** 0222, 0246 — the forward pass is an irreducible floor; the advantage is the gated fraction of updates, which decays toward zero on stationary data (advantage grows) and re-inflates under drift (parity).
- **Partition-bound (advantage grows with subdivision):** 0453, 0457 — per-step cost ≈ W_sub/W_total; the win scales with #zones/#leaves but is contingent on routing correctness; freeze/overlap bookkeeping is the failure surface.
- **k/N-bound:** 0130 (|S|·d exception scans), 0183 (A_c·d), 0479 (m·k), 0395 (R·literals) — symbolic state growth replaces gradient cost with *search/match* cost; LSH/prefilters decide whether these stay sublinear.
- **Environment-bound:** 0404 (C×H validation rollouts), 0399 (probes), 0446 (probe ablations) — hidden costs are measured in environment interactions, not FLOPs; these are the costs most likely to be underestimated in deployment.
- **Convergence-bound (per-step parity, total-cost disadvantage):** 0469 (Langevin mixing), 0130 (RLS: parity per step, big sample-efficiency win — the honest reading puts it in PARITY for step cost), 0129 (identical math to baseline).
- **Memory-footprint winners (persistent state genuinely below baseline):** 0435 (dormancy: N·d → N_a·d + sketches), SUR-0021 (sparse coupling k·N ≪ N²), 0395 (O(R) counts), 0181 (pruned residue tables). Note the one *anti*-winner: 0457's overlapping masks can push persistent memory *above* the flat model.

---

## 6. Limitations and honesty notes

- All costs are **theoretical complexity from the sketches** — no implementation measurements exist; multipliers are ranges over stated parameter regimes (gate rates, zone/leaf counts, k, A_c), not benchmark numbers.
- Where a sketch under-specifies a fitter (0183's head f, SUR-0021's compensator, 0450's suppressor functions T_wk, 0454's field representation, 0394's H' ensemble, 0246's e_i at depth), the **most conservative cost is quoted and the missing specification is named** rather than rewarded.
- Baselines are stated per candidate; where two defensible baselines exist (e.g., backprop MLP vs diagonal-stat tree for 0391; plain write vs rehearsal for SUR-0021; plain SGD vs replay for 0125/0450), both are given and the verdict uses the baseline that delivers the *same observable function*.
- Learning-quality effects (drift accumulation in 0143/0129, masked-training convergence in 0457, routing errors in 0453/0435) are flagged as quality risks; they are cost-*neutral* here by construction but would show up as extra re-learning steps in any end-to-end accounting.

**Machine-readable companion:** `data/cost_analysis.json` — 30 records × {forward, update, backward_required, memory_traffic, persistent_memory, temporary_memory, inference_cost, baseline, total_vs_baseline, multiplier_estimate, scaling_dominant_term, reviewer}.

*— TEAM-H, computational economist*
