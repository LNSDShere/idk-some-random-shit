# TOP 30 — COMPUTATIONAL COST COMPARISON (WU3)

Independently derived by TEAM-H from the update equations; registry cost claims were recomputed, not accepted (12 claims overturned — flagged below). Baseline per candidate: conventional SGD/backprop training of the stated architecture. Theoretical complexity vs measured cost is labeled; COST_NOT_DERIVABLE means the sketch does not specify a procedure.

## Summary table

| Rank | ID | Name | H verdict | Multiplier | Dominant scaling term |
|---|---|---|---|---|---|

| 1 | IDEA-0129 | Known-Item Suppressed Delta Writes | PARITY | 1.0-1.1 (gate check O(d) + theta O(1) are the only additions; both branches write, so the claimed write-sparing does not exist) | d^2 read/write dominates candidate and baseline identically; linear in T; low-rank r reduces both equally — no asymptotic edge. |
| 2 | IDEA-0183 | Prototype-Plus-Error-Archetype Codes | DISADVANTAGE | 1.5-3.0 (matching cost = prototype baseline + A_c*d archetype layer + promotion/merge machinery; worse still if f needs a backward) | A_c*d grows with recurring exceptions; merge events O(A_c^2) burst under budget pressure; C*d matching dominates inference as classes grow. |
| 3 | IDEA-0435 | Dormancy-Consolidation Memory States | PARITY | 1.0-1.3 compute parity (scan cost comparable to ANN-index baseline); the real win is persistent-memory reduction N*d -> N_a*d + N_d*s, not compute | N*q cue scan grows with TOTAL items; persistent footprint shrinks with dormancy fraction; recompression amortized over transitions. |
| 4 | IDEA-0453 | Combinatorial Patterning Code Growth | ADVANTAGE | 0.2-0.5 (approx 1/#zones + routing overhead; contingent on routing correctness and freeze discipline — drift-induced re-thawing would erase it) | Per-step cost stays at n_z as zones grow with dataset (advantage grows with #zones); routing O(#factors) linear; K factor integrators. |
| 5 | IDEA-0479 | Log-Ratio Gear Skill Composition | DISADVANTAGE | 1.5-2.5 (subset-sum search overhead vs direct fits; flips to large ADVANTAGE ONLY if the conventional alternative is forced to be a backprop composer) | m*k greedy search per task; workspace m^k worst case; catalog growth vs pruning trade-off. |
| 6 | IDEA-0224 | Minimal-Correction World Models | ADVANTAGE | 0.4-0.8 (~ (f + g + d)/(enc + f + dec) with a tiny g; EXACTLY 1.0 vs plain backprop on its own architecture — an architecture swap, not an algorithmic advantage) | T_win x latent activation storage for BPTT; W compute; the saved term is encoder size. |
| 7 | IDEA-0391 | Error-Anisotropy Prototype Fission Tree | ADVANTAGE | 0.3-0.5 (~ (d^2 + depth*d)/6d^2; caveat: a diagonal-statistics growing tree — the cheaper conventional cluster baseline — runs O(d)/step and would beat this mechanism ~d-fold on compute) | d^2 covariance accumulation per instance; nodes*d^2 persistent; d^3 eigendecomposition spikes per split event. |
| 8 | IDEA-0130 | Gist-Exception Online Splitter | PARITY | 0.9-1.3 (per-step parity: RLS update = SGD update in MACs; RLS's genuine edge is one-shot CONVERGENCE vs multi-epoch SGD — sample efficiency, not step cost; exception store + dual-readout tuning add small overhead) | |S|*d exception matching dominates as exceptions accumulate (LSH keeps it ~amortized O(1)); d*k core. |
| 9 | IDEA-0143 | Surprise-Bounded Reconsolidation | ADVANTAGE | 0.5-0.8 (~ (1 + phi)/2 with phi = surprise-gate open rate; risk: sub-tau drift never corrected — a learning-quality risk, not a cost) | d^2 read dominates; phi*d^2 writes shrink on consolidated regimes; d/r low-rank reduces both equally. |
| 10 | IDEA-0246 | Meta-Predicted Error Surprise | ADVANTAGE | 0.4-0.7 (~ (1 + phi_s)/3 with locally computed errors; ~1.1-1.3 DISADVANTAGE if the architecture is deep and e_i needs backprop) | Forward O(W) constant floor; phi_s*W updates shrink toward zero on stationary data (advantage grows); nonstationarity keeps phi_s high -> parity. |
| 11 | IDEA-0394 | Constructed-Counterexample DNF Growth | COST_NOT_DERIVABLE | n/a | NOT DERIVABLE — missing specifications: (1) representation/maintenance of the consistent-hypothesis ensemble H' over which BOTH the query objective and the termination entropy are computed (version spaces are exponential in general); (2) solver budget/encoding for the quantified objective (#SAT, #P-hard); (3) constructed-query frequency policy. Registry's 'one SAT call, cheap for small n' is contradicted by its own math. |
| 12 | IDEA-0395 | Calibration-Triggered Rule Specialization | PARITY | 0.8-1.2 (matching cost identical to the conventional rule pool; event-gated beam ~ amortized batch re-induction; drift monitoring adds small overhead) | R * literals matching linear in rule count; beam bounded per drift event; drift frequency scales with nonstationarity. |
| 13 | IDEA-0405 | Concept-Permanence Retention Operator | PARITY | 1.0-1.2 (same O(1) per-access machinery + amortized audits; revocation mistakes cause re-acquisition spikes) | N*bins P_hat table; audit O(N) per cycle; re-acquisition cost scales with revocation error rate. |
| 14 | IDEA-0446 | Anticipatory Apoptosis Viability Auction | DISADVANTAGE | 1.2-2.0 per training step (baseline backprop + auction + probes; drops below baseline only late in training as W_t falls); inference ~0.6-0.9 after deletions | W_t shrinking; probe_rate x forward per epoch dominates the added cost; auction O(N*h) per step. |
| 15 | IDEA-0447 | Effector Class Switching Memory | DISADVANTAGE | 1.2-1.5 (same data partitioned across effectors ~ one module's training + policy-gradient overhead + switch bookkeeping) | C*h switch cost; class-dependent effector cost at inference; N*d specificity store. |
| 16 | IDEA-0469 | Entropy-Budget Thermodynamic Learner | DISADVANTAGE | 1.2-2.0 per step after repair (+ effectively 2-5x steps-to-target: Langevin noise mixes slower than SGD); AS WRITTEN: no learning at any cost | n x (KL + renormalization + noise) per step; gain-probe forwards; the convergence gap vs SGD dominates as parameters/data grow. |
| 17 | IDEA-0197 | Error-Driven Quotient Partition States | PARITY | 1.0-1.3 (same order as VFDT; exact-count per-split scoring slightly heavier than Hoeffding bounds; beats a backprop MLP ~3-5x on raw MACs, but that is the representation class, not the mechanism) | #classes * attributes * outcomes persistent tables; per-step attributes*outcomes scoring on touched classes. |
| 18 | IDEA-0222 | Contract-Widening Predictive Coding | ADVANTAGE | 0.5-0.8 (~ (1 + theta)/2 with theta = violation rate 5-50%; theta shrinks as bands tighten, advantage grows on consolidated regimes) | Forward O(W) constant floor; theta(t)*W updates decay as contracts widen; nonstationarity re-inflates theta. |
| 19 | IDEA-0449 | Lineage-Committed Memory Lifetimes | DISADVANTAGE | 1.3-2.0 (plasma per-step writes + commitment-net backward + lifecycle bookkeeping on top of the unchanged trainer) | |M_p|*d per-step plasma writes grow with plasma demand; N*d dormant store cheap; migration churn. |
| 20 | IDEA-0450 | Regulatory T-Cell Interference Suppression | DISADVANTAGE | 1.1-1.3 vs naive SGD (gating + probes are pure additions); ~0.8-1.0 vs a replay baseline of comparable protection | K*h suppressor evaluation grows with accumulated interference events; probe cost scales with probe interval and old-batch size. |
| 21 | IDEA-0125 | Conflict-Controlled Replay Dosage | DISADVANTAGE | 1.3-2.0 vs plain SGD (anchor gradient + controller + dosed replay); ~1.1-1.3 vs fixed-replay (the added anchor gradient is the marginal cost) | W_anchor gradient per step; replay dosage n_t; anchor refits every N steps. |
| 22 | IDEA-0404 | Transfer-Criterion Schema Grammar Composition | DISADVANTAGE | 1.3-2.0 (RL baseline + C x H validation rollouts per batch + mining; the purchased good is compositional generalization, not per-step compute) | C x H validation rollouts per batch dominate; #schemas growth; guard matching |G| at inference. |
| 23 | IDEA-0457 | Cell-Lineage Differentiation Tree | ADVANTAGE | 0.3-0.6 (~ W_leaf/W_total + routing + monitors; contingent on masked-only training actually converging — a quality risk) | Per-step cost tracks the routed leaf; tree depth grows log-wise; mask overlap inflates persistent memory; division events O(W_slice) bursty. |
| 24 | SUR-0021 | Interference Pre-Compensation Writes | ADVANTAGE | 0.2-0.5 vs rehearsal baseline (~ (d*r + 3k*d)/(k*d*r)); 1.1-1.3 vs the unprotected plain write | k*d per write with entanglement width k; coupling sketch k*N persistent; compensator accuracy degrades as k grows. |
| 25 | IDEA-0181 | Learned-Period Residue Embeddings | ADVANTAGE | 0.1-0.3 (closed-form counts vs iterative SGD descent on P features; period tests amortize; limited to integer-period structure — a coverage restriction, not a cost) | sum_p p*outcomes persistent tables; periodic test sweeps candidates x window; k stays small. |
| 26 | IDEA-0194 | p-Adic Carry Abstraction Events | PARITY | 1.0-1.5 (correlation sweeps ~ CTW-style mixture overhead; the carry machinery is real added work vs a plain count model, offset by CTW's own weighting costs) | #codes * outcomes persistent; L*b*outcomes correlation sweeps per step; b^2 windows per position. |
| 27 | IDEA-0274 | Interface-Front Rule Learning | PARITY | 0.8-1.0 (the O(N) detection sweep consumes most of the claimed O(F) saving; residual saving only on update writes, fraction F/N) | O(N) per-step sweeps (run + detect); F/N update fraction; |C| rule table. |
| 28 | IDEA-0454 | Wound Closure Self-Repair | DISADVANTAGE | 1.2-2.0 (continuous monitoring tax + iterative repair episodes of unspecified length; episode length is the un-derivable term) | repair_steps x N x neighbors*d per episode; monitoring O(N)/probe; closure scan O(grid). |
| 29 | IDEA-0402 | Learned Commutation License Algebra | DISADVANTAGE | 1.1-1.5 (scheduled 4n-forward probes on top of unchanged training; the purchased good is algebraic transfer, not compute) | 4n module forwards per license test x test schedule; |L| rewrite checks per composition; license-set growth. |
| 30 | IDEA-0399 | Probe-Then-Merge Behavior Grammar | PARITY | 1.0-1.3 (online parse + event-gated probes ~ amortized EM re-passes; probes add environment cost that batch induction defers into data collection) | len * G parse cost; G growth at merges; probe count scales with grammar failure rate. |

## Per-candidate derivations


### 1. IDEA-0129 — Known-Item Suppressed Delta Writes (PARITY, 1.0-1.1 (gate check O(d) + theta O(1) are the only additions; both branches write, so the claimed write-sparing does not exist))
- Forward: Read e = v - M*k: O(d^2) MACs (O(d*r) low-rank) EVERY step — the gate signal is the read error, so the read is unconditional; gate check ||e|| O(d).
- Update: OVERRIDDEN CLAIM: registry says 'write the same order only when the gate opens', but the sketch's ELSE branch is also a full rank-1 outer product M += gamma*(theta-||e||)*e*k^T (gamma<<eta changes magnitude, not cost) — so the write is O(d^2) EVERY step; theta update O(1) from error histogram (closed-form scalar SA).
- Backward required: None — verified. Delta rule IS the closed-form gradient of the linear readout loss; theta adapts by scalar stochastic approximation on histogram telemetry; no derivative of any parametric function is needed.
- Memory traffic: Dominant: M read O(d^2) words + M write O(d^2) words per step (BOTH branches); error histogram O(d). No write-traffic saving vs plain delta memory — the mechanism's own math negates it.
- Persistent memory: M: O(d^2) (or O(d*r) low-rank) + theta + histogram O(d).
- Temporary memory: Readout/error buffer O(d).
- Inference cost: O(d^2) matrix-vector read (O(d*r) low-rank); optional iterative cleanup identical to standard associative recall — no savings.
- Baseline: Plain delta-rule associative memory of the same size, trained online (its conventional trainer IS the delta rule; backprop does not apply to opaque-address stores): 1 read O(d^2) + 1 write O(d^2) per presentation.
- Scaling: d^2 read/write dominates candidate and baseline identically; linear in T; low-rank r reduces both equally — no asymptotic edge.


### 2. IDEA-0183 — Prototype-Plus-Error-Archetype Codes (DISADVANTAGE, 1.5-3.0 (matching cost = prototype baseline + A_c*d archetype layer + promotion/merge machinery; worse still if f needs a backward))
- Forward: Prototype prediction f(proto_c) + residual e = x - proto: O(d); archetype nearest-search argmin_k ||e - a_k||: O(A_c*d) per event; f evaluation O(cost(f)).
- Update: Prototype running mean O(d); archetype creation O(d); promotion test O(1) on success counts; budget merges O(A_c^2 * d) amortized (bursty); demotion/archival O(1).
- Backward required: CONDITIONAL. Prototype/count/promotion machinery is closed-form (no gradient), BUT the head f in yhat = f(proto + a_khat) is a learned function whose fitting procedure the sketch never specifies: if f is a trained parametric head, a backward pass through f is REQUIRED and the registry's 'no backward pass' claim fails; only a fixed or linear-delta-rule f is gradient-free. Missing specification named: f's training procedure.
- Memory traffic: Dominant: archetype-match reads O(A_c*d) words/event + prototype row O(d); update writes O(d); merge events burst O(A_c*d).
- Persistent memory: Prototypes C*d + archetypes ~A*d (sparse) + success statistics O(C*A).
- Temporary memory: Residual buffer O(d); merge workspace O(A_c*d).
- Inference cost: O(C*d) prototype match + O(A_c*d) archetype match + f eval — strictly more than prototype-only readout.
- Baseline: Nearest-prototype classifier with running-mean updates (the same substrate minus the archetype layer — the conventional trainer of this representation; no backprop applies): match O(C*d) + update O(d) per example.
- Scaling: A_c*d grows with recurring exceptions; merge events O(A_c^2) burst under budget pressure; C*d matching dominates inference as classes grow.


### 3. IDEA-0435 — Dormancy-Consolidation Memory States (PARITY, 1.0-1.3 compute parity (scan cost comparable to ANN-index baseline); the real win is persistent-memory reduction N*d -> N_a*d + N_d*s, not compute)
- Forward: Cue match: query vs stored cue signatures of ALL states (dormant + deep-dormant + active): O(N*q) tiny dot products per query (q << d), sublinear only with LSH; active item serve O(d).
- Update: Usage/EMA logging O(1) per touched item; dormancy policy (a,b,c,d scalars) updated by incremental regret rules O(1) — closed-form; recompression O(item size) on dormancy transitions (rare); cue-profile update O(q) after reactivations.
- Backward required: None — verified. Content never receives gradients (writes are stores, not gradient steps); the sigmoid policy is EVALUATED, never differentiated; adaptation is 4-scalar stochastic approximation on measured regret.
- Memory traffic: Dominant: cue-signature scan O(N*q) reads per query — touches ALL N items regardless of dormancy (registry's 'steady-state cost scales with the active fraction only' PARTIALLY OVERTURNED: true for serves/reads, false for the scan, which scales with total items); transitions O(item size) rare.
- Persistent memory: Active items N_a*d full precision + dormant sketches N_d*s + deep-dormant O(1) pointers — strictly LESS than the flat N*d store: the genuine advantage of this mechanism.
- Temporary memory: Reactivation buffers O(d).
- Inference cost: O(N*q) cue scan + O(d) active serve (LSH → sublinear); same machinery at inference.
- Baseline: Full-precision store with conventional management (hashed O(1) access + O(d) read, LRU/LFU); content-based reactivation conventionally = exhaustive full-size scan O(N*d) or an ANN index O(log N * d).
- Scaling: N*q cue scan grows with TOTAL items; persistent footprint shrinks with dormancy fraction; recompression amortized over transitions.


### 4. IDEA-0453 — Combinatorial Patterning Code Growth (ADVANTAGE, 0.2-0.5 (approx 1/#zones + routing overhead; contingent on routing correctness and freeze discipline — drift-induced re-thawing would erase it))
- Forward: Factor-signature routing O(K) rank comparisons; ONE active-zone forward O(n_z*d) per step (top-2 blend at inference: 2 zone forwards).
- Update: The sketch contains an EXPLICIT gradient: theta_zone += eta*grad_zone(L_routed) — per-zone backprop through n_z params IS required. Registry's 'no full-network backward pass' is literally true but hides a real backward (OVERTURNED as misleading). Factor-level updates O(K) from input statistics; novelty/quantile updates O(K); zone opening O(1) + fresh program.
- Backward required: Yes — backward through the ACTIVE zone program only (~2x zone forward); frozen zones need none. Zero-backward claim rejected.
- Memory traffic: Dominant: active-zone params read/write O(n_z) per step; frozen zones write-protected (0 traffic) — genuine traffic reduction vs full-network training; factor integrators O(K).
- Persistent memory: Per-zone programs sum(n_z) ~= W total + boundaries O(K) + factor levels O(K).
- Temporary memory: Factor-level integrators O(K); novelty-detector state O(K).
- Inference cost: Routing O(K) + 1-2 zone forwards O(n_z*d) — genuine sparse inference.
- Baseline: Same total parameter budget W = sum(n_z) trained by conventional SGD/backprop on every example: 1 fwd + 1 bwd over all W per step.
- Scaling: Per-step cost stays at n_z as zones grow with dataset (advantage grows with #zones); routing O(#factors) linear; K factor integrators.


### 5. IDEA-0479 — Log-Ratio Gear Skill Composition (DISADVANTAGE, 1.5-2.5 (subset-sum search overhead vs direct fits; flips to large ADVANTAGE ONLY if the conventional alternative is forced to be a backprop composer))
- Forward: Log demanded ratio O(1); k-term subset-sum decomposition in log space: greedy O(m*k) (meet-in-the-middle O(m^(k/2)), naive O(m^k)) — a genuine inner SEARCH loop per task that the stripped baseline does not pay.
- Update: Corrective-gear insertion O(1); pruning sweep O(m) periodic; coverage-cache update O(1).
- Backward required: None — verified. Gears are scalars; decomposition is combinatorial search; insertion closed-form; no fitted parametric function anywhere.
- Memory traffic: Catalog scan O(m) scalar reads per search; write O(1); coverage cache.
- Persistent memory: Catalog O(m) scalars + coverage cache — minimal.
- Temporary memory: Decomposition search workspace O(m^k) worst case (O(m^(k/2)) meet-in-the-middle).
- Inference cost: O(k) lookup + multiplies — near-zero; genuine.
- Baseline: Direct per-gear scalar fitting by delta rule on log-residuals: O(m) mul-adds per task with NO search (conventional when skills are directly parameterizable); a backprop composer (2-layer MLP over log-features, ~3 fwd-units of 2d^2) solves a broader class but is the only reading under which this mechanism shows a large advantage.
- Scaling: m*k greedy search per task; workspace m^k worst case; catalog growth vs pruning trade-off.


### 6. IDEA-0224 — Minimal-Correction World Models (ADVANTAGE, 0.4-0.8 (~ (f + g + d)/(enc + f + dec) with a tiny g; EXACTLY 1.0 vs plain backprop on its own architecture — an architecture swap, not an algorithmic advantage))
- Forward: Per step: dynamics rollout f(z_t) O(latent^2) (or MLP f); small corrector g(o_t, zhat); decoder d for the loss — one forward of the (f+g+d) stack; correction magnitude ||c||_1 O(latent); entropy-coding of corrections O(latent).
- Update: Standard sequence training over rollout windows = FULL BPTT through f, g, d over T_win steps (this is exactly conventional backprop training of its own architecture); lambda annealing O(1). Registry's 'no second forward pass of the full network' is accurate but the mechanism is not cheaper than backprop — it IS backprop.
- Backward required: Yes — full BPTT over the rollout window (~2x forward cost); activations stored for T_win steps. The registry's COMP field quietly concedes this ('standard sequence training').
- Memory traffic: Dominant temporary: rollout activations O(T_win * latent) for BPTT; parameter traffic O(W) per step.
- Persistent memory: f, g, d parameters O(W).
- Temporary memory: z_t, c_t, rollout buffers O(T_win * latent).
- Inference cost: Open-loop roll of f O(latent^2)/step; corrections consumed when available; decoder on demand — standard world-model inference.
- Baseline: Conventional encoder-based recurrent world model for the SAME function (full encoder per step + dynamics + decoder) trained by BPTT: 1 fwd + 1 bwd over (enc + f + dec) per step.
- Scaling: T_win x latent activation storage for BPTT; W compute; the saved term is encoder size.


### 7. IDEA-0391 — Error-Anisotropy Prototype Fission Tree (ADVANTAGE, 0.3-0.5 (~ (d^2 + depth*d)/6d^2; caveat: a diagonal-statistics growing tree — the cheaper conventional cluster baseline — runs O(d)/step and would beat this mechanism ~d-fold on compute))
- Forward: Routing down the tree O(depth*d) distance computations; radial typicality O(depth) at the leaf.
- Update: Prototype move O(d); residual second-moment accumulation E_u += r r^T: O(d^2) PER INSTANCE at the assigned node — the anisotropy criterion lambda1/lambda2 requires the full covariance, this is the hidden per-step cost; split test: eigendecomposition of E_u O(d^3) per split event (amortized, an iterative linear solve, not a gradient); merge tests O(d); significance gates O(1).
- Backward required: None — verified. Running means, covariance accumulation, eigenvector splits and count-gated merges are closed-form or standard linear algebra; no derivative of a learned function is required. 'No backpropagation' claim HOLDS.
- Memory traffic: Dominant: leaf second-moment matrix read/write O(d^2) words per instance; path stats O(depth*d).
- Persistent memory: Tree with per-node second moments O(nodes * d^2) + centers O(nodes*d) — heavy vs diagonal-statistics trees.
- Temporary memory: Routing buffers O(d).
- Inference cost: O(depth*d) routing + O(depth) typicality — cheap.
- Baseline: 2-layer MLP classifier (d in, d hidden) trained by SGD/backprop: fwd ~2d^2 MACs + bwd ~4d^2 MACs per example (6d^2 total).
- Scaling: d^2 covariance accumulation per instance; nodes*d^2 persistent; d^3 eigendecomposition spikes per split event.


### 8. IDEA-0130 — Gist-Exception Online Splitter (PARITY, 0.9-1.3 (per-step parity: RLS update = SGD update in MACs; RLS's genuine edge is one-shot CONVERGENCE vs multi-epoch SGD — sample efficiency, not step cost; exception store + dual-readout tuning add small overhead))
- Forward: Gist projection r = x - L*q: O(d*k); exception check over S with LSH prefilter O(1) amortized (O(|S|*d) worst); read y = Lq + sum_j match(q,q_j)*r_j: O(d*k + hits*d).
- Update: Rank-1 recursive least squares L += alpha*r*q^T/(1 + alpha*q^T*q): O(d*k) per step; exception add O(d); threshold tuning compares L-only vs S-overridden readouts — a DUAL readout O(d*k + match) per tuning step the registry does not count (flagged).
- Backward required: None — verified. RLS is the closed-form recursive EXACT solution of ridge regression (an algebraic solve, not gradient descent); no parametric chain requires a derivative.
- Memory traffic: Dominant: L read/write O(d*k) words per step + exception scan O(|S|*d) worst (LSH-tamed); residual O(d).
- Persistent memory: L factors O(d*k) + exceptions O(|S|*d).
- Temporary memory: Residual vectors O(d); LSH tables.
- Inference cost: O(d*k) projection + match-and-override — cheap, same order as the training read.
- Baseline: The SAME rank-k linear readout trained by SGD (its conventional trainer): 1 fwd O(d*k) + 1 gradient O(d*k) per step — identical per-step MACs to the RLS update.
- Scaling: |S|*d exception matching dominates as exceptions accumulate (LSH keeps it ~amortized O(1)); d*k core.


### 9. IDEA-0143 — Surprise-Bounded Reconsolidation (ADVANTAGE, 0.5-0.8 (~ (1 + phi)/2 with phi = surprise-gate open rate; risk: sub-tau drift never corrected — a learning-quality risk, not a cost))
- Forward: PE = ||y_obs - read(k)||: read O(d^2) (O(d*r) low-rank) EVERY step — the surprise gate needs the error; norm O(d).
- Update: Gated write M += eta_t*PE*v*k^T: O(d^2) ONLY when PE > tau AND window open (expected fraction phi); eta_t exponential decay O(1); rewrite-mass bookkeeping O(1)/trace; window/budget params tuned by updated-vs-frozen ablation probes (2 extra reads, amortized/periodic — finite-difference, not gradients).
- Backward required: None — verified. PE-gated delta write is closed-form; ablation tuning is probing, not backprop. Claim HOLDS (unlike IDEA-0129, the gate here truly SKIPS the write: no refresh branch).
- Memory traffic: Dominant: M read O(d^2) words every step; M write O(d^2) only on the surprise fraction phi — genuine write-traffic reduction vs always-write delta memory.
- Persistent memory: M O(d^2) (or d*r) + per-trace window metadata (a few scalars).
- Temporary memory: PE computation buffer O(d).
- Inference cost: O(d^2) read; retrieval opens the correction window — no extra cost.
- Baseline: Plain delta-rule AM writing on EVERY presentation: 1 read O(d^2) + 1 write O(d^2) per step.
- Scaling: d^2 read dominates; phi*d^2 writes shrink on consolidated regimes; d/r low-rank reduces both equally.


### 10. IDEA-0246 — Meta-Predicted Error Surprise (ADVANTAGE, 0.4-0.7 (~ (1 + phi_s)/3 with locally computed errors; ~1.1-1.3 DISADVANTAGE if the architecture is deep and e_i needs backprop))
- Forward: Main model forward O(W) EVERY step (errors e_t needed for both the meta-model and the gate); meta-forecast m(e_<t) per unit O(params_m) (tiny quantile mixture); surprise s_t O(params_m).
- Update: Meta update m += eta_m*(e_t - ehat)*grad_m EVERY step: for a linear forecaster grad_m = its input features — closed-form O(params_m), NOT backprop through W; weight update w_ij += eta*s_t*e_i*x_j on surprise events (fraction phi_s): closed-form local delta O(W_event); rate controller O(1).
- Backward required: MINIMAL/CONDITIONAL. The sketch's m-update literally contains grad_m, but for a linear/quantile forecaster this is the feature vector (closed form, no chain rule). No backward through W is needed IF e_i are locally computable (single-layer/local-readout reading of the sketch); for a deep architecture, per-unit errors e_i require backprop and the claimed advantage collapses to parity + meta overhead. Missing specification: how e_i is obtained at depth.
- Memory traffic: Dominant: main-model forward reads O(W) + surprise-event writes phi_s*O(W); meta params O(units*params_m) written every step (small).
- Persistent memory: W + per-unit meta-forecaster m O(units * params_m).
- Temporary memory: Short error-history buffers O(units * window).
- Inference cost: Forward only; m idle; optional novelty report O(1).
- Baseline: Same W trained by full backprop every step: 1 fwd + 1 bwd ~ 3 forward-equivalent units.
- Scaling: Forward O(W) constant floor; phi_s*W updates shrink toward zero on stationary data (advantage grows); nonstationarity keeps phi_s high -> parity.


### 11. IDEA-0394 — Constructed-Counterexample DNF Growth (COST_NOT_DERIVABLE, n/a)
- Forward: DNF evaluation O(cubes * literals) per example — cheap and derivable.
- Update: Query synthesis x* = argmax_x sum_{H' consistent} 1[H'(x) != H(x)] under a Hamming budget, claimed 'solved as SAT': in fact the objective quantifies over the ENTIRE consistent-hypothesis ensemble — a model-counting/MaxSAT query (#P-hard worst case), NOT one SAT call (OVERTURNED). Cube growth O(literals); blocking cube O(1); termination needs disagreement entropy over the SAME ensemble.
- Backward required: None (symbolic).
- Memory traffic: Cubes + constraint set O(cubes * n); SAT/#SAT solver workspace — practically large, worst case unbounded.
- Persistent memory: Cubes + constraint set O(cubes * n).
- Temporary memory: SAT solver state — size unspecified; can dominate in practice.
- Inference cost: O(cubes * literals) OR-of-cube-tests — cheap.
- Baseline: Conventional DNF/rule induction (greedy information-gain search, CN2/AQ-style) or a backprop MLP on the same boolean features.
- Scaling: NOT DERIVABLE — missing specifications: (1) representation/maintenance of the consistent-hypothesis ensemble H' over which BOTH the query objective and the termination entropy are computed (version spaces are exponential in general); (2) solver budget/encoding for the quantified objective (#SAT, #P-hard); (3) constructed-query frequency policy. Registry's 'one SAT call, cheap for small n' is contradicted by its own math.


### 12. IDEA-0395 — Calibration-Triggered Rule Specialization (PARITY, 0.8-1.2 (matching cost identical to the conventional rule pool; event-gated beam ~ amortized batch re-induction; drift monitoring adds small overhead))
- Forward: Rule matching O(R * literals) per example; pooled Beta predictives O(matched rules).
- Update: Beta posterior count updates O(1) per matched rule (closed form); drift monitor D_r O(1) per rule per window; specialization beam O(beam * candidates * window) ONLY on drift events (fraction phi_d); held-out pooled evaluation forward-only.
- Backward required: None — verified. Beta posteriors are closed-form counts; l* = argmax E[log-likelihood after split] is computed from window counts; beam search is bounded combinatorial search. No derivative anywhere.
- Memory traffic: Rule counts O(R) read/write per example; drift monitor O(R) per window; beam frontier per drift event O(beam * L).
- Persistent memory: Rules with 2 count parameters each: O(R) — tiny.
- Temporary memory: Beam frontier per drift event.
- Inference cost: O(R * literals) matching + Beta pooling with rule provenance.
- Baseline: Rule pool with fixed thresholds plus periodic batch re-induction (RIPPER-style grow/prune, amortized over the batch); or a linear/MLP classifier over rule-match features trained by backprop (~3 fwd-units of R*literals).
- Scaling: R * literals matching linear in rule count; beam bounded per drift event; drift frequency scales with nonstationarity.


### 13. IDEA-0405 — Concept-Permanence Retention Operator (PARITY, 1.0-1.2 (same O(1) per-access machinery + amortized audits; revocation mistakes cause re-acquisition spikes))
- Forward: Normal execution (inherited); utility-at-return telemetry O(1) per event.
- Update: P_hat(C,a) += eta*(u_return - P_hat): O(1) stochastic approximation per re-invocation; decay update O(1) per access; promotion/revoke tests O(1)-O(bins) (utility integral maintained incrementally); audit cycles O(N) per cycle (amortized).
- Backward required: None — verified. All updates are scalar stochastic approximation on table entries; threshold recalibration replays statistics (a measurement, not a gradient).
- Memory traffic: P_hat entry read/write O(1) per access; audit sweep O(N) per cycle — dominant at audit time.
- Persistent memory: Permanent store + P_hat table O(N * bins).
- Temporary memory: Working store with per-concept decay state O(N).
- Inference cost: Normal execution; HIDDEN COST: re-acquisition of wrongly-decayed concepts (full relearning) — an episodic compute bill fed back as telemetry, not counted in steady state.
- Baseline: Conventional memory manager (LRU/LFU decay, fixed allocation): O(1) per access + O(1) bookkeeping.
- Scaling: N*bins P_hat table; audit O(N) per cycle; re-acquisition cost scales with revocation error rate.


### 14. IDEA-0446 — Anticipatory Apoptosis Viability Auction (DISADVANTAGE, 1.2-2.0 per training step (baseline backprop + auction + probes; drops below baseline only late in training as W_t falls); inference ~0.6-0.9 after deletions)
- Forward: Standard network forward O(W_t) per training step; viability net N_phi over per-unit stats O(N*h) per auction; hindsight labels y_i = F(model) - F(model - {i}): 2 probe FORWARDS per probed unit on the probe batch.
- Update: Weights train BY GRADIENT (TRAIN field: 'alternate gradient epochs') — full backprop O(2x fwd) every step, which the registry's computational_hypothesis omits ENTIRELY (OVERTURNED: it lists only viability eval + probes + shrinking inference); phi trained by grad of (N_phi(stats) - y)^2: tiny backward O(h); auction argmin O(N log N); probe ablations = probe_rate x extra forwards per epoch.
- Backward required: Yes — main-model backprop (mandatory, omitted by registry) + small grad phi.
- Memory traffic: Dominant: standard training traffic O(W_t) + per-unit stats buffers O(N*h) + probe batch/labels O(batch).
- Persistent memory: Weights O(N_t) shrinking over time + viability params O(h).
- Temporary memory: Stats buffers, probe outcome labels O(batch).
- Inference cost: Standard forward on the SURVIVING network — genuine structural speedup ~ (1 - deleted fraction). This part of the claim is REAL (structural deletion, not masking).
- Baseline: Same network trained by plain SGD/backprop at fixed width W: 1 fwd + 1 bwd per step, forever.
- Scaling: W_t shrinking; probe_rate x forward per epoch dominates the added cost; auction O(N*h) per step.


### 15. IDEA-0447 — Effector Class Switching Memory (DISADVANTAGE, 1.2-1.5 (same data partitioned across effectors ~ one module's training + policy-gradient overhead + switch bookkeeping))
- Forward: Switch choice pi(c | ctx, s): O(C*h); specificity lookup O(log N); effector execution class-dependent (recall O(1)-O(log N), recompute O(task), escalate O(k*task)).
- Update: Policy-GRADIENT theta += eta*r*grad log pi: backward through the switch policy O(2 x C*h) per step — omitted by the registry's computational_hypothesis (OVERTURNED: it lists only choice + effector + lookup costs, no training costs at all); effector modules trained on class-specific objectives: backward through each effector (inherited standard cost, also unlisted); successor-constraint masking O(1); specificity records untouched (no gradient) — verified.
- Backward required: Yes — policy gradient through pi + effector training backward; the registry's cost hypothesis covers inference only.
- Memory traffic: Dominant: specificity store reads O(log N) (indexed); policy params O(C*h) r/w per step; effector params per class use.
- Persistent memory: Specificity records O(N*d) + effector modules + switch params O(C*h) — total machinery exceeds a single fixed module.
- Temporary memory: Context buffers, class scores O(C).
- Inference cost: O(C*h) switch + one effector — genuinely cheap for the recall class; the cost-ADAPTIVE inference claim vs always-recompute is real.
- Baseline: Single fixed module trained on all data by standard backprop: 1 fwd + 1 bwd per step.
- Scaling: C*h switch cost; class-dependent effector cost at inference; N*d specificity store.


### 16. IDEA-0469 — Entropy-Budget Thermodynamic Learner (DISADVANTAGE, 1.2-2.0 per step after repair (+ effectively 2-5x steps-to-target: Langevin noise mixes slower than SGD); AS WRITTEN: no learning at any cost)
- Forward: Loss/KL evaluation per subsystem O(n) per step; information gain I_i = KL(q_i(theta_t+1) || q_i(theta_t)) O(n) (diagonal-Gaussian q assumed — q's parametrization unspecified); noise draw O(n).
- Update: theta_i += sqrt(2*T_i*gamma)*xi — AS WRITTEN this is zero-mean noise: E[delta theta] = 0, so the update CANNOT reduce loss; the learning claim contradicts the update equation (registry's 'no backward pass if gains are estimated forward-only' OVERTURNED: gain estimation feeds the TEMPERATURE allocation, not a drift direction — without a gradient or finite-difference drift the system is a random walk with reallocated covariance). Budget renormalization O(n) per step. Repairs: standard SGLD gradient (1 bwd ~ 2 fwd-units) or SPSA 2-forward probes — each restores learning at >= baseline cost.
- Backward required: REQUIRED BUT OMITTED — any repair that makes the update learn needs a drift term: a gradient (backward) or 2-forward finite-difference probes per step.
- Memory traffic: Params + temperature vector r/w O(n) x 3 passes (measure, renormalize, update); gain estimates O(n).
- Persistent memory: Parameters n + temperature vector n (8-bit quantizable).
- Temporary memory: Gain estimates O(n) per step.
- Inference cost: Deterministic forward O(n) with temperatures frozen; temperature map exposed as uncertainty — fine.
- Baseline: Plain SGD on the same n parameters: 1 fwd + 1 bwd per step.
- Scaling: n x (KL + renormalization + noise) per step; gain-probe forwards; the convergence gap vs SGD dominates as parameters/data grow.


### 17. IDEA-0197 — Error-Driven Quotient Partition States (PARITY, 1.0-1.3 (same order as VFDT; exact-count per-split scoring slightly heavier than Hoeffding bounds; beats a backprop MLP ~3-5x on raw MACs, but that is the representation class, not the mechanism))
- Forward: Signature match (interval containment) O(depth * attributes) per example; outcome distribution read O(outcomes); abstention O(1).
- Update: Count-table increments O(1) per example; split test per touched class: purity + impurity-drop argmax O(attributes * outcomes) with exact stored counts; merge test KL(N(C1,.)||N(C2,.)) O(outcomes) + signature overlap O(attributes).
- Backward required: None — verified. Counts, argmax impurity and closed-form KL on count vectors; genuinely gradient-free and matrix-free (an online Hoeffding-tree/CHAID counterpart).
- Memory traffic: Dominant: count-table rows O(attributes * outcomes) read/write per touched class per step (needed to score every split candidate).
- Persistent memory: Class signatures + count tables O(#classes * attributes * outcomes) integers.
- Temporary memory: None beyond the current example (claim verified).
- Inference cost: O(depth * attributes) match + distribution + abstention — cheap.
- Baseline: Streaming decision tree (Hoeffding-tree style) — the conventional gradient-free counterpart with identical per-example cost and amortized split tests.
- Scaling: #classes * attributes * outcomes persistent tables; per-step attributes*outcomes scoring on touched classes.


### 18. IDEA-0222 — Contract-Widening Predictive Coding (ADVANTAGE, 0.5-0.8 (~ (1 + theta)/2 with theta = violation rate 5-50%; theta shrinks as bands tighten, advantage grows on consolidated regimes))
- Forward: Predictive forward per layer O(d * fan_in) EVERY step (errors e_i are needed to evaluate the gate); band bookkeeping |e_i| vs tau_i O(d) per layer; violation-rate estimation O(d).
- Update: Gated delta w_ij += eta*e_i*x_j*1[|e_i| > tau_i]: O(d * fan_in) on the theta-fraction of steps ONLY; tau adaptation O(d) per step. Registry's 'expected update cost ~ theta x full update' is accurate for the WRITE, but the forward/error pass still runs every step — the saving is on updates only, not the forward.
- Backward required: None under the sketch's single-pass local-error reading (closed-form local delta) — CONDITIONAL: full predictive coding conventionally requires an iterative inference (relaxation) loop to settle e_i; if that loop is needed, multiply by the iteration count and the advantage disappears. Assumption flagged.
- Memory traffic: Dominant: forward reads O(W) every step + gated writes theta*O(W) — genuine write-traffic reduction; tau/counters O(d).
- Persistent memory: W + tau ~ 2d floats per layer.
- Temporary memory: Violation counters O(d) + rate history.
- Inference cost: Feedforward only; bands idle (optional confidence flag) — verified.
- Baseline: Uncontracted trainer on the same W: 1 fwd + full delta update every step (~2 fwd-units local-delta; 3 with backprop).
- Scaling: Forward O(W) constant floor; theta(t)*W updates decay as contracts widen; nonstationarity re-inflates theta.


### 19. IDEA-0449 — Lineage-Committed Memory Lifetimes (DISADVANTAGE, 1.3-2.0 (plasma per-step writes + commitment-net backward + lifecycle bookkeeping on top of the unchanged trainer))
- Forward: Normal solve (inherited) + plasma secretion h_down += g(m_p) EVERY STEP at cost c_p x |M_p| — the expensive lineage pays per-step forever; dormant probe O(log N) on key match; commitment evaluation O(h) per solved problem.
- Update: Commitment network phi += eta*(realized - predicted)^2: REQUIRES grad phi — a backward through the commitment net per outcome (omitted by the registry's computational_hypothesis — OVERTURNED); effector decay O(1); migration argmax O(#lineages); plasma cost-utility review periodic.
- Backward required: Yes — grad phi (small); plasma/decay writes closed-form.
- Memory traffic: Dominant: plasma writes O(|M_p| * d) words EVERY step (continues at inference too); dormant store O(log N) lookups; effector traces O(|E|).
- Persistent memory: Dormant O(N*d) (cheap) + plasma O(|M_p|*d) + phi — the plasma set is persistent state with an ONGOING compute bill.
- Temporary memory: Effector traces O(|E|).
- Inference cost: Three stores consulted in parallel + plasma secretion CONTINUES — inference permanently carries the plasma overhead; the registry's 'three cheap lookups' framing hides this.
- Baseline: Plain model + single-store memory: 1 fwd + 1 bwd per step, no per-step secretion.
- Scaling: |M_p|*d per-step plasma writes grow with plasma demand; N*d dormant store cheap; migration churn.


### 20. IDEA-0450 — Regulatory T-Cell Interference Suppression (DISADVANTAGE, 1.1-1.3 vs naive SGD (gating + probes are pure additions); ~0.8-1.0 vs a replay baseline of comparable protection)
- Forward: Unchanged model forward O(W); suppressor evaluation prod(1 - sigmoid(T_wk(g, ctx))) O(K*h) per update step; old-task probe loss O(old batch) per interval; gated-vs-ungated precision tests: 2 gradient applications + 2 loss evals on the old batch, periodic.
- Update: Main-task training BY GRADIENT unchanged (full backprop — the baseline cost, correctly absent from the registry's delta claim); suppressor scalar weights w_k += eta*delta_L_old: O(1) per interference event; suppressor merge O(K*d) periodic; prototype update O(d) per event. Suppressor FUNCTIONS T_wk: their own training is unspecified (scalar-weight reading assumed — if they are trained nets, add backward). Missing specification: T_wk fitting.
- Backward required: Yes — the main task trains by standard backprop (unchanged); probes apply gradients to the old batch periodically; suppressor gating itself is forward-only.
- Memory traffic: Dominant: standard training traffic O(W) + suppressor reads O(K*h) per step + probe batches per interval.
- Persistent memory: W + suppressor bank O(K*(h + d)) — grows with interference events.
- Temporary memory: Probe batches, damage buffers.
- Inference cost: Unchanged forward — verified.
- Baseline: Naive SGD fine-tuning on the new task: 1 fwd + 1 bwd per step, no interference machinery (conventional no-protection baseline); replay-based protection conventionally costs ~2x per step.
- Scaling: K*h suppressor evaluation grows with accumulated interference events; probe cost scales with probe interval and old-batch size.


### 21. IDEA-0125 — Conflict-Controlled Replay Dosage (DISADVANTAGE, 1.3-2.0 vs plain SGD (anchor gradient + controller + dosed replay); ~1.1-1.3 vs fixed-replay (the added anchor gradient is the marginal cost))
- Forward: Batch forward O(W); conflict c_t needs g_new (backward on the batch) AND g_mem (forward+backward on the anchor set) EVERY step; cosine O(W); controller O(1).
- Update: Dosage n_t update O(1); training step applies n_t replay samples: forward+backward on the replay batch (the anti-forgetting machinery itself); anchor refit every N steps O(anchor).
- Backward required: Yes — TWO backward passes per step minimum (new batch + anchor set) plus the replay-batch backward when dosed. The registry's 'one extra gradient on a small anchor set' is honest, but the per-step total is strictly above baseline.
- Memory traffic: Dominant: two gradient buffers O(2W) per step + anchor-set reads O(W_anchor) + replay reads.
- Persistent memory: Weights O(W) + anchor set O(W_anchor).
- Temporary memory: Two gradient buffers O(2W); conflict scalars.
- Inference cost: Forward only; controller inactive — verified.
- Baseline: Plain SGD: 1 fwd + 1 bwd per step (no anchors, no replay); a fixed-size replay baseline adds 1 fwd + 1 bwd on the replay batch.
- Scaling: W_anchor gradient per step; replay dosage n_t; anchor refits every N steps.


### 22. IDEA-0404 — Transfer-Criterion Schema Grammar Composition (DISADVANTAGE, 1.3-2.0 (RL baseline + C x H validation rollouts per batch + mining; the purchased good is compositional generalization, not per-step compute))
- Forward: Option RL training inherited (environment steps + policy fwd/bwd — the dominant baseline cost); candidate mining from logs O(1) counting; guard matching O(|G|) at decision time.
- Update: Validation: O(C) candidate productions per batch, EACH costing a full rollout of horizon H on held-out contexts — REAL environment rollouts, the hidden per-step cost; admission test = composed-vs-best-single comparison (2 rollouts x H); guard learning = minimal-conjunction cover, greedy O(|K| * features); usage-prior update O(1).
- Backward required: None through the grammar layer (verified — admission is a measured rollout comparison); the base options inherit standard RL backprop (baseline cost).
- Memory traffic: Dominant: validation rollout buffers O(H) per candidate; experience logs; guards O(|G|).
- Persistent memory: Productions + guards + success ledgers O(#schemas) + option params (inherited).
- Temporary memory: Validation rollout buffers O(H).
- Inference cost: O(|G|) guard match + composed schema executed as one unit — genuine inference saving vs executing o1 then o2 separately (modest).
- Baseline: Base options trained by standard RL with NO grammar machinery: same environment interaction, no validation rollouts, no mining.
- Scaling: C x H validation rollouts per batch dominate; #schemas growth; guard matching |G| at inference.


### 23. IDEA-0457 — Cell-Lineage Differentiation Tree (ADVANTAGE, 0.3-0.6 (~ W_leaf/W_total + routing + monitors; contingent on masked-only training actually converging — a quality risk))
- Forward: Routing O(depth) via cluster statistics; leaf program forward O(W_leaf); optional parent blend.
- Update: Children refine the masked slice: theta_uL -= eta*masked_grad — leaf-LOCAL BACKPROP through the leaf program O(2 x W_leaf) on routed data only (the sketch's own masked_grad; registry's 'no global backward pass' is literally true but a local backward is NOT zero — PARTIALLY OVERTURNED); residual monitors O(d) along the routed path per step (if maintained at ALL nodes: O(nodes*d) — flagged, unspecified); silhouette check O(cluster^2 * d) per division test (periodic); division = masked copies O(W_slice).
- Backward required: Yes — leaf-local masked backprop (per trained leaf); no global backward.
- Memory traffic: Dominant: routed leaf params read/write O(W_leaf) per step — a shrinking fraction of W_total as the tree grows; routing stats O(depth); division copies O(W_slice).
- Persistent memory: Nodes with masks + stats: worst case O(N*d) with mask overlap >= 1 — overlapping commitments can inflate storage ABOVE a flat model (flagged).
- Temporary memory: Per-node residual monitors O(depth*d) along the path (O(nodes*d) if global — unspecified).
- Inference cost: Descend O(depth) + leaf forward O(W_leaf) — genuine sparse inference.
- Baseline: Flat network of the same total parameters trained by SGD/backprop: 1 fwd + 1 bwd over W_total per step.
- Scaling: Per-step cost tracks the routed leaf; tree depth grows log-wise; mask overlap inflates persistent memory; division events O(W_slice) bursty.


### 24. SUR-0021 — Interference Pre-Compensation Writes (ADVANTAGE, 0.2-0.5 vs rehearsal baseline (~ (d*r + 3k*d)/(k*d*r)); 1.1-1.3 vs the unprotected plain write)
- Forward: Per write: interference footprint on k entangled entries via learned coupling rows C_j: O(k*d); compensation deltas delta_j = -alpha*C_j*x_new O(k*d); drift verification needs readout_j BEFORE and AFTER: 2 x k readouts O(k*d) — omitted by the registry's footprint figure (flagged).
- Update: Bundle write: new trace O(d*r) + k compensation deltas O(k*d); coupling/compensator trained from logged (footprint, delta, realized-drift) tuples — closed-form/RLS ASSUMED (if a fitted neural compensator: small backward, conditional); tolerance eps annealed O(1). Missing specification: compensator fitter.
- Backward required: None under the closed-form compensator reading — CONDITIONAL: 'train C, alpha from logged tuples' is unspecified; least-squares/RLS keeps it gradient-free, a neural compensator would need a (small) backward.
- Memory traffic: Dominant: coupling-row reads O(k*d) + delta writes O(k*d) + drift re-reads O(k*d) per write — ~3k*d words/write.
- Persistent memory: Entries O(N*d) + sparse coupling sketch O(k*N) + compensator params.
- Temporary memory: Drift measurement buffers O(k*d).
- Inference cost: Unchanged readout O(d) — verified; stability lives entirely in the write path.
- Baseline: Conventional interference control for AMs = interleaved rehearsal: k old entries re-read and re-written per new write, O(k*d*r) per write (still leaves residual drift); the no-protection baseline is a plain write O(d*r).
- Scaling: k*d per write with entanglement width k; coupling sketch k*N persistent; compensator accuracy degrades as k grows.


### 25. IDEA-0181 — Learned-Period Residue Embeddings (ADVANTAGE, 0.1-0.3 (closed-form counts vs iterative SGD descent on P features; period tests amortize; limited to integer-period structure — a coverage restriction, not a cost))
- Forward: Residue reduction x -> (x mod p_1, ..., x mod p_k) O(k); table aggregation + normalization O(k).
- Update: Per-event table increments O(k) (closed-form counts); period tests: delta-NLL(bins mod p) per candidate O(candidates * window) per test event (periodic, event-gated); retirement O(1) when gain vanishes.
- Backward required: None — verified. Count tables and NLL-threshold adoption tests are closed-form; period discovery is histogram comparison, not gradient descent.
- Memory traffic: O(k) table rows per event; period-test sweeps O(candidates * bins) periodic — dominant at test time.
- Persistent memory: Per-(modulus, residue) tables O(sum_p p * outcomes) for adopted periods; retirement prunes.
- Temporary memory: Test statistics per candidate period O(candidates * bins).
- Inference cost: O(k) residues + aggregation; modular next-occurrence queries O(1) — genuinely tiny.
- Baseline: Fourier-feature (preset harmonics over the candidate period set) + linear softmax trained by SGD: fwd + bwd over P features ~ 3 forward-units of P per step, plus the period-selection hyperparameter search the candidate performs online.
- Scaling: sum_p p*outcomes persistent tables; periodic test sweeps candidates x window; k stays small.


### 26. IDEA-0194 — p-Adic Carry Abstraction Events (PARITY, 1.0-1.5 (correlation sweeps ~ CTW-style mixture overhead; the carry machinery is real added work vs a plain count model, offset by CTW's own weighting costs))
- Forward: Longest-prefix code match O(depth * b); per-example matching-code count updates O(L * b).
- Update: Sibling carry tests: corr(N(v1,.), N(v2,.)) over outcome tables — O(outcomes) per pair x O(b) pairs x L positions per step = O(L * b * outcomes) — the hidden per-step cost (~outcomes x a plain count update); carry event: parent creation + count merge O(outcomes); cascading carries O(depth * outcomes) event-based.
- Backward required: None — verified. Counts and correlation thresholds; carry creation is table merging.
- Memory traffic: Dominant: sibling correlation sweeps O(L * b * outcomes) reads per step + count writes O(L*b); correlation windows O(b^2 * outcomes) per position temporary.
- Persistent memory: Per-code count tables O(#codes * outcomes); codes grow at carry events.
- Temporary memory: Sibling correlation windows O(b^2 * outcomes) per position.
- Inference cost: O(depth * b) wildcard match + distribution — cheap.
- Baseline: Context-tree weighting / hierarchical count models over the same digit contexts — the conventional adaptive-abstraction count baseline, O(tree size) per symbol, which achieves soft context-length adaptation without explicit carry events.
- Scaling: #codes * outcomes persistent; L*b*outcomes correlation sweeps per step; b^2 windows per position.


### 27. IDEA-0274 — Interface-Front Rule Learning (PARITY, 0.8-1.0 (the O(N) detection sweep consumes most of the claimed O(F) saving; residual saving only on update writes, fraction F/N))
- Forward: Run the CA itself: O(N) cell updates per step (inherited predictor cost); front detection m_i = neighborhood-variance flag: O(N) sweep per step (reusing forward neighborhood aggregates) — registry's 'learning overhead only at fronts, O(F)' OVERTURNED: detection is O(N), not O(F).
- Update: Front-local delta r_c += eta*m_i*(y_i - sigma(r_c))*xbar_c: O(F * neighborhood) — closed-form logistic delta on independent rule entries (no chain rule needed); confidence counts O(1); freeze O(1); threshold anneal O(1).
- Backward required: None — verified. Each rule entry is a logistic readout on neighborhood features; the (y - sigma(r))*xbar form is the exact local gradient computed in closed form.
- Memory traffic: Dominant: rule-table reads O(N) for the CA run (inherited) + O(F) entry writes; variance sweep O(N).
- Persistent memory: Rule table O(|C|) + confidence counts O(|C|).
- Temporary memory: Predictor states O(N).
- Inference cost: Run the learned CA O(N) — inherited.
- Baseline: CA rule table fitted by delta updates at EVERY cell every step: O(N) error+update ops (~2N fwd-equivalents) — the 'grind everything' baseline the mechanism critiques.
- Scaling: O(N) per-step sweeps (run + detect); F/N update fraction; |C| rule table.


### 28. IDEA-0454 — Wound Closure Self-Repair (DISADVANTAGE, 1.2-2.0 (continuous monitoring tax + iterative repair episodes of unspecified length; episode length is the un-derivable term))
- Forward: Normal coverage learning (inherited) + continuous coverage-field monitoring: probes via spatial hashing O(N) per probe (probe schedule unspecified — if per-step, a real per-step tax); wound detection threshold O(1).
- Update: Repair episode: migration dynamics v_i = chi*grad(rho_gap) - mu*v_i per unit O(neighbors * d) per repair step x N units; proliferation spawns O(1) each; closure test max_x rho_gap < delta: global field scan O(grid) per repair step — an ITERATIVE DYNAMICAL SOLVE with UNSPECIFIED episode length (the missing cost term; flagged, not rewarded).
- Backward required: None — verified (kernel-field gradients are closed-form analytic; proliferation is structural). But gradient-free is not cheap: repair is an iterative solve of unspecified length.
- Memory traffic: Dominant during repair: unit positions O(N) reads + coverage-grid writes O(grid) per repair step; monitoring reads O(N) per probe during normal operation.
- Persistent memory: Unit positions, radii, summary stats O(N) — light.
- Temporary memory: Coverage-field grid during repair — representation over d-dim space UNSPECIFIED (a dense grid is exponential in d; hashed/local is assumed) — flagged.
- Inference cost: Aggregate over units whose coverage contains the input O(neighbors) — cheap.
- Baseline: Conventional capacity repair: insert unit(s) at the gap and fit locally by SGD on resampled region data (1 fwd + 1 bwd per new-unit example); no continuous monitoring.
- Scaling: repair_steps x N x neighbors*d per episode; monitoring O(N)/probe; closure scan O(grid).


### 29. IDEA-0402 — Learned Commutation License Algebra (DISADVANTAGE, 1.1-1.5 (scheduled 4n-forward probes on top of unchanged training; the purchased good is algebraic transfer, not compute))
- Forward: Normal module predictions (inherited); per composition: license rewrite checks O(|L|) — negligible.
- Update: Per license test: TWO composed evaluations x n >= m samples = 4n module forwards (the registry's 'two composed predictions' undercounts by the factor n — OVERTURNED as stated; its own math requires n paired samples) + O(n*d) outcome distances; scheduling order-swap experiments inside the stream; license table update O(1).
- Backward required: None for the license layer — verified (equivalence tests are measurements); the modules themselves train conventionally (inherited backprop, baseline cost).
- Memory traffic: Sample buffers O(n*d) per test; license table O(|L|) checks per composition.
- Persistent memory: License table with context guards O(|L| * guard size).
- Temporary memory: Equivalence-test sample buffers O(n*d).
- Inference cost: O(|L|) rewrite checks + canonical execution — near-zero overhead; canonical form enables caching (potential saving, unrealized in the sketch).
- Baseline: Same modules trained conventionally with design-fixed composition order: no order-swap probes, no license machinery.
- Scaling: 4n module forwards per license test x test schedule; |L| rewrite checks per composition; license-set growth.


### 30. IDEA-0399 — Probe-Then-Merge Behavior Grammar (PARITY, 1.0-1.3 (online parse + event-gated probes ~ amortized EM re-passes; probes add environment cost that batch induction defers into data collection))
- Forward: Parse each episode O(len * G) (chart/stack); response prediction via grammar O(G).
- Update: On failure: candidate enumeration O(k); probe selection argmax separation O(k * |A|); the probe itself is a REAL environment interaction (registry counts this honestly: 'probe costs are real environment steps'); posterior update pi_j ~ pi_j * P_j(r | a*) O(k) closed-form; merge apply + reparse O(len * G); reinforcement of productions on successes: count/weight increments O(1) (closed-form Bayesian reading; a policy-gradient reading would add backward — flagged as underspecified).
- Backward required: None under the Bayesian count reading — verified; 'reinforce productions' is underspecified: any gradient-based reinforcement would add backward through production parameters.
- Memory traffic: Grammar O(G) reads per parse; chart O(len * G); probe value tables O(states).
- Persistent memory: Grammar productions O(G) + probe values O(states).
- Temporary memory: Parse stacks/chart O(len * G); candidate lists O(k).
- Inference cost: Parse O(len * G) per episode; the grammar also compresses logs (storage saving).
- Baseline: Batch grammar induction (EM / inside-outside over the logged corpus, multiple full passes) — the conventional counterpart, amortized ~ passes x corpus x G; or a sequence model trained by backprop.
- Scaling: len * G parse cost; G growth at merges; probe count scales with grammar failure rate.
