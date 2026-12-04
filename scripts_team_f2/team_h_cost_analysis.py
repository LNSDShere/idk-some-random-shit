#!/usr/bin/env python3
"""TEAM-H (computational economist) — per-step cost analysis for the 30 Top-30 candidates.
Recomputed from mathematical_sketch / training_process / inference_process; registry cost
claims are NOT accepted at face value. Writes data/cost_analysis.json.
"""
import json, os

BASE = "/home/z/my-project/download/500idea_program/ckpt_20261202_213658_ist_wu3_full_audit_screening"

R = []

R.append({
 "idea_id": "IDEA-0129", "name": "Known-Item Suppressed Delta Writes",
 "forward": "Read e = v - M*k: O(d^2) MACs (O(d*r) low-rank) EVERY step — the gate signal is the read error, so the read is unconditional; gate check ||e|| O(d).",
 "update": "OVERRIDDEN CLAIM: registry says 'write the same order only when the gate opens', but the sketch's ELSE branch is also a full rank-1 outer product M += gamma*(theta-||e||)*e*k^T (gamma<<eta changes magnitude, not cost) — so the write is O(d^2) EVERY step; theta update O(1) from error histogram (closed-form scalar SA).",
 "backward_required": "None — verified. Delta rule IS the closed-form gradient of the linear readout loss; theta adapts by scalar stochastic approximation on histogram telemetry; no derivative of any parametric function is needed.",
 "memory_traffic": "Dominant: M read O(d^2) words + M write O(d^2) words per step (BOTH branches); error histogram O(d). No write-traffic saving vs plain delta memory — the mechanism's own math negates it.",
 "persistent_memory": "M: O(d^2) (or O(d*r) low-rank) + theta + histogram O(d).",
 "temporary_memory": "Readout/error buffer O(d).",
 "inference_cost": "O(d^2) matrix-vector read (O(d*r) low-rank); optional iterative cleanup identical to standard associative recall — no savings.",
 "baseline": "Plain delta-rule associative memory of the same size, trained online (its conventional trainer IS the delta rule; backprop does not apply to opaque-address stores): 1 read O(d^2) + 1 write O(d^2) per presentation.",
 "total_vs_baseline": "PARITY",
 "multiplier_estimate": "1.0-1.1 (gate check O(d) + theta O(1) are the only additions; both branches write, so the claimed write-sparing does not exist)",
 "scaling_dominant_term": "d^2 read/write dominates candidate and baseline identically; linear in T; low-rank r reduces both equally — no asymptotic edge."
})

R.append({
 "idea_id": "IDEA-0183", "name": "Prototype-Plus-Error-Archetype Codes",
 "forward": "Prototype prediction f(proto_c) + residual e = x - proto: O(d); archetype nearest-search argmin_k ||e - a_k||: O(A_c*d) per event; f evaluation O(cost(f)).",
 "update": "Prototype running mean O(d); archetype creation O(d); promotion test O(1) on success counts; budget merges O(A_c^2 * d) amortized (bursty); demotion/archival O(1).",
 "backward_required": "CONDITIONAL. Prototype/count/promotion machinery is closed-form (no gradient), BUT the head f in yhat = f(proto + a_khat) is a learned function whose fitting procedure the sketch never specifies: if f is a trained parametric head, a backward pass through f is REQUIRED and the registry's 'no backward pass' claim fails; only a fixed or linear-delta-rule f is gradient-free. Missing specification named: f's training procedure.",
 "memory_traffic": "Dominant: archetype-match reads O(A_c*d) words/event + prototype row O(d); update writes O(d); merge events burst O(A_c*d).",
 "persistent_memory": "Prototypes C*d + archetypes ~A*d (sparse) + success statistics O(C*A).",
 "temporary_memory": "Residual buffer O(d); merge workspace O(A_c*d).",
 "inference_cost": "O(C*d) prototype match + O(A_c*d) archetype match + f eval — strictly more than prototype-only readout.",
 "baseline": "Nearest-prototype classifier with running-mean updates (the same substrate minus the archetype layer — the conventional trainer of this representation; no backprop applies): match O(C*d) + update O(d) per example.",
 "total_vs_baseline": "DISADVANTAGE",
 "multiplier_estimate": "1.5-3.0 (matching cost = prototype baseline + A_c*d archetype layer + promotion/merge machinery; worse still if f needs a backward)",
 "scaling_dominant_term": "A_c*d grows with recurring exceptions; merge events O(A_c^2) burst under budget pressure; C*d matching dominates inference as classes grow."
})

R.append({
 "idea_id": "IDEA-0435", "name": "Dormancy-Consolidation Memory States",
 "forward": "Cue match: query vs stored cue signatures of ALL states (dormant + deep-dormant + active): O(N*q) tiny dot products per query (q << d), sublinear only with LSH; active item serve O(d).",
 "update": "Usage/EMA logging O(1) per touched item; dormancy policy (a,b,c,d scalars) updated by incremental regret rules O(1) — closed-form; recompression O(item size) on dormancy transitions (rare); cue-profile update O(q) after reactivations.",
 "backward_required": "None — verified. Content never receives gradients (writes are stores, not gradient steps); the sigmoid policy is EVALUATED, never differentiated; adaptation is 4-scalar stochastic approximation on measured regret.",
 "memory_traffic": "Dominant: cue-signature scan O(N*q) reads per query — touches ALL N items regardless of dormancy (registry's 'steady-state cost scales with the active fraction only' PARTIALLY OVERTURNED: true for serves/reads, false for the scan, which scales with total items); transitions O(item size) rare.",
 "persistent_memory": "Active items N_a*d full precision + dormant sketches N_d*s + deep-dormant O(1) pointers — strictly LESS than the flat N*d store: the genuine advantage of this mechanism.",
 "temporary_memory": "Reactivation buffers O(d).",
 "inference_cost": "O(N*q) cue scan + O(d) active serve (LSH → sublinear); same machinery at inference.",
 "baseline": "Full-precision store with conventional management (hashed O(1) access + O(d) read, LRU/LFU); content-based reactivation conventionally = exhaustive full-size scan O(N*d) or an ANN index O(log N * d).",
 "total_vs_baseline": "PARITY",
 "multiplier_estimate": "1.0-1.3 compute parity (scan cost comparable to ANN-index baseline); the real win is persistent-memory reduction N*d -> N_a*d + N_d*s, not compute",
 "scaling_dominant_term": "N*q cue scan grows with TOTAL items; persistent footprint shrinks with dormancy fraction; recompression amortized over transitions."
})

R.append({
 "idea_id": "IDEA-0453", "name": "Combinatorial Patterning Code Growth",
 "forward": "Factor-signature routing O(K) rank comparisons; ONE active-zone forward O(n_z*d) per step (top-2 blend at inference: 2 zone forwards).",
 "update": "The sketch contains an EXPLICIT gradient: theta_zone += eta*grad_zone(L_routed) — per-zone backprop through n_z params IS required. Registry's 'no full-network backward pass' is literally true but hides a real backward (OVERTURNED as misleading). Factor-level updates O(K) from input statistics; novelty/quantile updates O(K); zone opening O(1) + fresh program.",
 "backward_required": "Yes — backward through the ACTIVE zone program only (~2x zone forward); frozen zones need none. Zero-backward claim rejected.",
 "memory_traffic": "Dominant: active-zone params read/write O(n_z) per step; frozen zones write-protected (0 traffic) — genuine traffic reduction vs full-network training; factor integrators O(K).",
 "persistent_memory": "Per-zone programs sum(n_z) ~= W total + boundaries O(K) + factor levels O(K).",
 "temporary_memory": "Factor-level integrators O(K); novelty-detector state O(K).",
 "inference_cost": "Routing O(K) + 1-2 zone forwards O(n_z*d) — genuine sparse inference.",
 "baseline": "Same total parameter budget W = sum(n_z) trained by conventional SGD/backprop on every example: 1 fwd + 1 bwd over all W per step.",
 "total_vs_baseline": "ADVANTAGE",
 "multiplier_estimate": "0.2-0.5 (approx 1/#zones + routing overhead; contingent on routing correctness and freeze discipline — drift-induced re-thawing would erase it)",
 "scaling_dominant_term": "Per-step cost stays at n_z as zones grow with dataset (advantage grows with #zones); routing O(#factors) linear; K factor integrators."
})

R.append({
 "idea_id": "IDEA-0479", "name": "Log-Ratio Gear Skill Composition",
 "forward": "Log demanded ratio O(1); k-term subset-sum decomposition in log space: greedy O(m*k) (meet-in-the-middle O(m^(k/2)), naive O(m^k)) — a genuine inner SEARCH loop per task that the stripped baseline does not pay.",
 "update": "Corrective-gear insertion O(1); pruning sweep O(m) periodic; coverage-cache update O(1).",
 "backward_required": "None — verified. Gears are scalars; decomposition is combinatorial search; insertion closed-form; no fitted parametric function anywhere.",
 "memory_traffic": "Catalog scan O(m) scalar reads per search; write O(1); coverage cache.",
 "persistent_memory": "Catalog O(m) scalars + coverage cache — minimal.",
 "temporary_memory": "Decomposition search workspace O(m^k) worst case (O(m^(k/2)) meet-in-the-middle).",
 "inference_cost": "O(k) lookup + multiplies — near-zero; genuine.",
 "baseline": "Direct per-gear scalar fitting by delta rule on log-residuals: O(m) mul-adds per task with NO search (conventional when skills are directly parameterizable); a backprop composer (2-layer MLP over log-features, ~3 fwd-units of 2d^2) solves a broader class but is the only reading under which this mechanism shows a large advantage.",
 "total_vs_baseline": "DISADVANTAGE",
 "multiplier_estimate": "1.5-2.5 (subset-sum search overhead vs direct fits; flips to large ADVANTAGE ONLY if the conventional alternative is forced to be a backprop composer)",
 "scaling_dominant_term": "m*k greedy search per task; workspace m^k worst case; catalog growth vs pruning trade-off."
})

R.append({
 "idea_id": "IDEA-0224", "name": "Minimal-Correction World Models",
 "forward": "Per step: dynamics rollout f(z_t) O(latent^2) (or MLP f); small corrector g(o_t, zhat); decoder d for the loss — one forward of the (f+g+d) stack; correction magnitude ||c||_1 O(latent); entropy-coding of corrections O(latent).",
 "update": "Standard sequence training over rollout windows = FULL BPTT through f, g, d over T_win steps (this is exactly conventional backprop training of its own architecture); lambda annealing O(1). Registry's 'no second forward pass of the full network' is accurate but the mechanism is not cheaper than backprop — it IS backprop.",
 "backward_required": "Yes — full BPTT over the rollout window (~2x forward cost); activations stored for T_win steps. The registry's COMP field quietly concedes this ('standard sequence training').",
 "memory_traffic": "Dominant temporary: rollout activations O(T_win * latent) for BPTT; parameter traffic O(W) per step.",
 "persistent_memory": "f, g, d parameters O(W).",
 "temporary_memory": "z_t, c_t, rollout buffers O(T_win * latent).",
 "inference_cost": "Open-loop roll of f O(latent^2)/step; corrections consumed when available; decoder on demand — standard world-model inference.",
 "baseline": "Conventional encoder-based recurrent world model for the SAME function (full encoder per step + dynamics + decoder) trained by BPTT: 1 fwd + 1 bwd over (enc + f + dec) per step.",
 "total_vs_baseline": "ADVANTAGE",
 "multiplier_estimate": "0.4-0.8 (~ (f + g + d)/(enc + f + dec) with a tiny g; EXACTLY 1.0 vs plain backprop on its own architecture — an architecture swap, not an algorithmic advantage)",
 "scaling_dominant_term": "T_win x latent activation storage for BPTT; W compute; the saved term is encoder size."
})

R.append({
 "idea_id": "IDEA-0391", "name": "Error-Anisotropy Prototype Fission Tree",
 "forward": "Routing down the tree O(depth*d) distance computations; radial typicality O(depth) at the leaf.",
 "update": "Prototype move O(d); residual second-moment accumulation E_u += r r^T: O(d^2) PER INSTANCE at the assigned node — the anisotropy criterion lambda1/lambda2 requires the full covariance, this is the hidden per-step cost; split test: eigendecomposition of E_u O(d^3) per split event (amortized, an iterative linear solve, not a gradient); merge tests O(d); significance gates O(1).",
 "backward_required": "None — verified. Running means, covariance accumulation, eigenvector splits and count-gated merges are closed-form or standard linear algebra; no derivative of a learned function is required. 'No backpropagation' claim HOLDS.",
 "memory_traffic": "Dominant: leaf second-moment matrix read/write O(d^2) words per instance; path stats O(depth*d).",
 "persistent_memory": "Tree with per-node second moments O(nodes * d^2) + centers O(nodes*d) — heavy vs diagonal-statistics trees.",
 "temporary_memory": "Routing buffers O(d).",
 "inference_cost": "O(depth*d) routing + O(depth) typicality — cheap.",
 "baseline": "2-layer MLP classifier (d in, d hidden) trained by SGD/backprop: fwd ~2d^2 MACs + bwd ~4d^2 MACs per example (6d^2 total).",
 "total_vs_baseline": "ADVANTAGE",
 "multiplier_estimate": "0.3-0.5 (~ (d^2 + depth*d)/6d^2; caveat: a diagonal-statistics growing tree — the cheaper conventional cluster baseline — runs O(d)/step and would beat this mechanism ~d-fold on compute)",
 "scaling_dominant_term": "d^2 covariance accumulation per instance; nodes*d^2 persistent; d^3 eigendecomposition spikes per split event."
})

R.append({
 "idea_id": "IDEA-0130", "name": "Gist-Exception Online Splitter",
 "forward": "Gist projection r = x - L*q: O(d*k); exception check over S with LSH prefilter O(1) amortized (O(|S|*d) worst); read y = Lq + sum_j match(q,q_j)*r_j: O(d*k + hits*d).",
 "update": "Rank-1 recursive least squares L += alpha*r*q^T/(1 + alpha*q^T*q): O(d*k) per step; exception add O(d); threshold tuning compares L-only vs S-overridden readouts — a DUAL readout O(d*k + match) per tuning step the registry does not count (flagged).",
 "backward_required": "None — verified. RLS is the closed-form recursive EXACT solution of ridge regression (an algebraic solve, not gradient descent); no parametric chain requires a derivative.",
 "memory_traffic": "Dominant: L read/write O(d*k) words per step + exception scan O(|S|*d) worst (LSH-tamed); residual O(d).",
 "persistent_memory": "L factors O(d*k) + exceptions O(|S|*d).",
 "temporary_memory": "Residual vectors O(d); LSH tables.",
 "inference_cost": "O(d*k) projection + match-and-override — cheap, same order as the training read.",
 "baseline": "The SAME rank-k linear readout trained by SGD (its conventional trainer): 1 fwd O(d*k) + 1 gradient O(d*k) per step — identical per-step MACs to the RLS update.",
 "total_vs_baseline": "PARITY",
 "multiplier_estimate": "0.9-1.3 (per-step parity: RLS update = SGD update in MACs; RLS's genuine edge is one-shot CONVERGENCE vs multi-epoch SGD — sample efficiency, not step cost; exception store + dual-readout tuning add small overhead)",
 "scaling_dominant_term": "|S|*d exception matching dominates as exceptions accumulate (LSH keeps it ~amortized O(1)); d*k core."
})

R.append({
 "idea_id": "IDEA-0143", "name": "Surprise-Bounded Reconsolidation",
 "forward": "PE = ||y_obs - read(k)||: read O(d^2) (O(d*r) low-rank) EVERY step — the surprise gate needs the error; norm O(d).",
 "update": "Gated write M += eta_t*PE*v*k^T: O(d^2) ONLY when PE > tau AND window open (expected fraction phi); eta_t exponential decay O(1); rewrite-mass bookkeeping O(1)/trace; window/budget params tuned by updated-vs-frozen ablation probes (2 extra reads, amortized/periodic — finite-difference, not gradients).",
 "backward_required": "None — verified. PE-gated delta write is closed-form; ablation tuning is probing, not backprop. Claim HOLDS (unlike IDEA-0129, the gate here truly SKIPS the write: no refresh branch).",
 "memory_traffic": "Dominant: M read O(d^2) words every step; M write O(d^2) only on the surprise fraction phi — genuine write-traffic reduction vs always-write delta memory.",
 "persistent_memory": "M O(d^2) (or d*r) + per-trace window metadata (a few scalars).",
 "temporary_memory": "PE computation buffer O(d).",
 "inference_cost": "O(d^2) read; retrieval opens the correction window — no extra cost.",
 "baseline": "Plain delta-rule AM writing on EVERY presentation: 1 read O(d^2) + 1 write O(d^2) per step.",
 "total_vs_baseline": "ADVANTAGE",
 "multiplier_estimate": "0.5-0.8 (~ (1 + phi)/2 with phi = surprise-gate open rate; risk: sub-tau drift never corrected — a learning-quality risk, not a cost)",
 "scaling_dominant_term": "d^2 read dominates; phi*d^2 writes shrink on consolidated regimes; d/r low-rank reduces both equally."
})

R.append({
 "idea_id": "IDEA-0246", "name": "Meta-Predicted Error Surprise",
 "forward": "Main model forward O(W) EVERY step (errors e_t needed for both the meta-model and the gate); meta-forecast m(e_<t) per unit O(params_m) (tiny quantile mixture); surprise s_t O(params_m).",
 "update": "Meta update m += eta_m*(e_t - ehat)*grad_m EVERY step: for a linear forecaster grad_m = its input features — closed-form O(params_m), NOT backprop through W; weight update w_ij += eta*s_t*e_i*x_j on surprise events (fraction phi_s): closed-form local delta O(W_event); rate controller O(1).",
 "backward_required": "MINIMAL/CONDITIONAL. The sketch's m-update literally contains grad_m, but for a linear/quantile forecaster this is the feature vector (closed form, no chain rule). No backward through W is needed IF e_i are locally computable (single-layer/local-readout reading of the sketch); for a deep architecture, per-unit errors e_i require backprop and the claimed advantage collapses to parity + meta overhead. Missing specification: how e_i is obtained at depth.",
 "memory_traffic": "Dominant: main-model forward reads O(W) + surprise-event writes phi_s*O(W); meta params O(units*params_m) written every step (small).",
 "persistent_memory": "W + per-unit meta-forecaster m O(units * params_m).",
 "temporary_memory": "Short error-history buffers O(units * window).",
 "inference_cost": "Forward only; m idle; optional novelty report O(1).",
 "baseline": "Same W trained by full backprop every step: 1 fwd + 1 bwd ~ 3 forward-equivalent units.",
 "total_vs_baseline": "ADVANTAGE",
 "multiplier_estimate": "0.4-0.7 (~ (1 + phi_s)/3 with locally computed errors; ~1.1-1.3 DISADVANTAGE if the architecture is deep and e_i needs backprop)",
 "scaling_dominant_term": "Forward O(W) constant floor; phi_s*W updates shrink toward zero on stationary data (advantage grows); nonstationarity keeps phi_s high -> parity."
})

R.append({
 "idea_id": "IDEA-0394", "name": "Constructed-Counterexample DNF Growth",
 "forward": "DNF evaluation O(cubes * literals) per example — cheap and derivable.",
 "update": "Query synthesis x* = argmax_x sum_{H' consistent} 1[H'(x) != H(x)] under a Hamming budget, claimed 'solved as SAT': in fact the objective quantifies over the ENTIRE consistent-hypothesis ensemble — a model-counting/MaxSAT query (#P-hard worst case), NOT one SAT call (OVERTURNED). Cube growth O(literals); blocking cube O(1); termination needs disagreement entropy over the SAME ensemble.",
 "backward_required": "None (symbolic).",
 "memory_traffic": "Cubes + constraint set O(cubes * n); SAT/#SAT solver workspace — practically large, worst case unbounded.",
 "persistent_memory": "Cubes + constraint set O(cubes * n).",
 "temporary_memory": "SAT solver state — size unspecified; can dominate in practice.",
 "inference_cost": "O(cubes * literals) OR-of-cube-tests — cheap.",
 "baseline": "Conventional DNF/rule induction (greedy information-gain search, CN2/AQ-style) or a backprop MLP on the same boolean features.",
 "total_vs_baseline": "COST_NOT_DERIVABLE",
 "multiplier_estimate": "n/a",
 "scaling_dominant_term": "NOT DERIVABLE — missing specifications: (1) representation/maintenance of the consistent-hypothesis ensemble H' over which BOTH the query objective and the termination entropy are computed (version spaces are exponential in general); (2) solver budget/encoding for the quantified objective (#SAT, #P-hard); (3) constructed-query frequency policy. Registry's 'one SAT call, cheap for small n' is contradicted by its own math."
})

R.append({
 "idea_id": "IDEA-0395", "name": "Calibration-Triggered Rule Specialization",
 "forward": "Rule matching O(R * literals) per example; pooled Beta predictives O(matched rules).",
 "update": "Beta posterior count updates O(1) per matched rule (closed form); drift monitor D_r O(1) per rule per window; specialization beam O(beam * candidates * window) ONLY on drift events (fraction phi_d); held-out pooled evaluation forward-only.",
 "backward_required": "None — verified. Beta posteriors are closed-form counts; l* = argmax E[log-likelihood after split] is computed from window counts; beam search is bounded combinatorial search. No derivative anywhere.",
 "memory_traffic": "Rule counts O(R) read/write per example; drift monitor O(R) per window; beam frontier per drift event O(beam * L).",
 "persistent_memory": "Rules with 2 count parameters each: O(R) — tiny.",
 "temporary_memory": "Beam frontier per drift event.",
 "inference_cost": "O(R * literals) matching + Beta pooling with rule provenance.",
 "baseline": "Rule pool with fixed thresholds plus periodic batch re-induction (RIPPER-style grow/prune, amortized over the batch); or a linear/MLP classifier over rule-match features trained by backprop (~3 fwd-units of R*literals).",
 "total_vs_baseline": "PARITY",
 "multiplier_estimate": "0.8-1.2 (matching cost identical to the conventional rule pool; event-gated beam ~ amortized batch re-induction; drift monitoring adds small overhead)",
 "scaling_dominant_term": "R * literals matching linear in rule count; beam bounded per drift event; drift frequency scales with nonstationarity."
})

R.append({
 "idea_id": "IDEA-0405", "name": "Concept-Permanence Retention Operator",
 "forward": "Normal execution (inherited); utility-at-return telemetry O(1) per event.",
 "update": "P_hat(C,a) += eta*(u_return - P_hat): O(1) stochastic approximation per re-invocation; decay update O(1) per access; promotion/revoke tests O(1)-O(bins) (utility integral maintained incrementally); audit cycles O(N) per cycle (amortized).",
 "backward_required": "None — verified. All updates are scalar stochastic approximation on table entries; threshold recalibration replays statistics (a measurement, not a gradient).",
 "memory_traffic": "P_hat entry read/write O(1) per access; audit sweep O(N) per cycle — dominant at audit time.",
 "persistent_memory": "Permanent store + P_hat table O(N * bins).",
 "temporary_memory": "Working store with per-concept decay state O(N).",
 "inference_cost": "Normal execution; HIDDEN COST: re-acquisition of wrongly-decayed concepts (full relearning) — an episodic compute bill fed back as telemetry, not counted in steady state.",
 "baseline": "Conventional memory manager (LRU/LFU decay, fixed allocation): O(1) per access + O(1) bookkeeping.",
 "total_vs_baseline": "PARITY",
 "multiplier_estimate": "1.0-1.2 (same O(1) per-access machinery + amortized audits; revocation mistakes cause re-acquisition spikes)",
 "scaling_dominant_term": "N*bins P_hat table; audit O(N) per cycle; re-acquisition cost scales with revocation error rate."
})

R.append({
 "idea_id": "IDEA-0446", "name": "Anticipatory Apoptosis Viability Auction",
 "forward": "Standard network forward O(W_t) per training step; viability net N_phi over per-unit stats O(N*h) per auction; hindsight labels y_i = F(model) - F(model - {i}): 2 probe FORWARDS per probed unit on the probe batch.",
 "update": "Weights train BY GRADIENT (TRAIN field: 'alternate gradient epochs') — full backprop O(2x fwd) every step, which the registry's computational_hypothesis omits ENTIRELY (OVERTURNED: it lists only viability eval + probes + shrinking inference); phi trained by grad of (N_phi(stats) - y)^2: tiny backward O(h); auction argmin O(N log N); probe ablations = probe_rate x extra forwards per epoch.",
 "backward_required": "Yes — main-model backprop (mandatory, omitted by registry) + small grad phi.",
 "memory_traffic": "Dominant: standard training traffic O(W_t) + per-unit stats buffers O(N*h) + probe batch/labels O(batch).",
 "persistent_memory": "Weights O(N_t) shrinking over time + viability params O(h).",
 "temporary_memory": "Stats buffers, probe outcome labels O(batch).",
 "inference_cost": "Standard forward on the SURVIVING network — genuine structural speedup ~ (1 - deleted fraction). This part of the claim is REAL (structural deletion, not masking).",
 "baseline": "Same network trained by plain SGD/backprop at fixed width W: 1 fwd + 1 bwd per step, forever.",
 "total_vs_baseline": "DISADVANTAGE",
 "multiplier_estimate": "1.2-2.0 per training step (baseline backprop + auction + probes; drops below baseline only late in training as W_t falls); inference ~0.6-0.9 after deletions",
 "scaling_dominant_term": "W_t shrinking; probe_rate x forward per epoch dominates the added cost; auction O(N*h) per step."
})

R.append({
 "idea_id": "IDEA-0447", "name": "Effector Class Switching Memory",
 "forward": "Switch choice pi(c | ctx, s): O(C*h); specificity lookup O(log N); effector execution class-dependent (recall O(1)-O(log N), recompute O(task), escalate O(k*task)).",
 "update": "Policy-GRADIENT theta += eta*r*grad log pi: backward through the switch policy O(2 x C*h) per step — omitted by the registry's computational_hypothesis (OVERTURNED: it lists only choice + effector + lookup costs, no training costs at all); effector modules trained on class-specific objectives: backward through each effector (inherited standard cost, also unlisted); successor-constraint masking O(1); specificity records untouched (no gradient) — verified.",
 "backward_required": "Yes — policy gradient through pi + effector training backward; the registry's cost hypothesis covers inference only.",
 "memory_traffic": "Dominant: specificity store reads O(log N) (indexed); policy params O(C*h) r/w per step; effector params per class use.",
 "persistent_memory": "Specificity records O(N*d) + effector modules + switch params O(C*h) — total machinery exceeds a single fixed module.",
 "temporary_memory": "Context buffers, class scores O(C).",
 "inference_cost": "O(C*h) switch + one effector — genuinely cheap for the recall class; the cost-ADAPTIVE inference claim vs always-recompute is real.",
 "baseline": "Single fixed module trained on all data by standard backprop: 1 fwd + 1 bwd per step.",
 "total_vs_baseline": "DISADVANTAGE",
 "multiplier_estimate": "1.2-1.5 (same data partitioned across effectors ~ one module's training + policy-gradient overhead + switch bookkeeping)",
 "scaling_dominant_term": "C*h switch cost; class-dependent effector cost at inference; N*d specificity store."
})

R.append({
 "idea_id": "IDEA-0469", "name": "Entropy-Budget Thermodynamic Learner",
 "forward": "Loss/KL evaluation per subsystem O(n) per step; information gain I_i = KL(q_i(theta_t+1) || q_i(theta_t)) O(n) (diagonal-Gaussian q assumed — q's parametrization unspecified); noise draw O(n).",
 "update": "theta_i += sqrt(2*T_i*gamma)*xi — AS WRITTEN this is zero-mean noise: E[delta theta] = 0, so the update CANNOT reduce loss; the learning claim contradicts the update equation (registry's 'no backward pass if gains are estimated forward-only' OVERTURNED: gain estimation feeds the TEMPERATURE allocation, not a drift direction — without a gradient or finite-difference drift the system is a random walk with reallocated covariance). Budget renormalization O(n) per step. Repairs: standard SGLD gradient (1 bwd ~ 2 fwd-units) or SPSA 2-forward probes — each restores learning at >= baseline cost.",
 "backward_required": "REQUIRED BUT OMITTED — any repair that makes the update learn needs a drift term: a gradient (backward) or 2-forward finite-difference probes per step.",
 "memory_traffic": "Params + temperature vector r/w O(n) x 3 passes (measure, renormalize, update); gain estimates O(n).",
 "persistent_memory": "Parameters n + temperature vector n (8-bit quantizable).",
 "temporary_memory": "Gain estimates O(n) per step.",
 "inference_cost": "Deterministic forward O(n) with temperatures frozen; temperature map exposed as uncertainty — fine.",
 "baseline": "Plain SGD on the same n parameters: 1 fwd + 1 bwd per step.",
 "total_vs_baseline": "DISADVANTAGE",
 "multiplier_estimate": "1.2-2.0 per step after repair (+ effectively 2-5x steps-to-target: Langevin noise mixes slower than SGD); AS WRITTEN: no learning at any cost",
 "scaling_dominant_term": "n x (KL + renormalization + noise) per step; gain-probe forwards; the convergence gap vs SGD dominates as parameters/data grow."
})

R.append({
 "idea_id": "IDEA-0197", "name": "Error-Driven Quotient Partition States",
 "forward": "Signature match (interval containment) O(depth * attributes) per example; outcome distribution read O(outcomes); abstention O(1).",
 "update": "Count-table increments O(1) per example; split test per touched class: purity + impurity-drop argmax O(attributes * outcomes) with exact stored counts; merge test KL(N(C1,.)||N(C2,.)) O(outcomes) + signature overlap O(attributes).",
 "backward_required": "None — verified. Counts, argmax impurity and closed-form KL on count vectors; genuinely gradient-free and matrix-free (an online Hoeffding-tree/CHAID counterpart).",
 "memory_traffic": "Dominant: count-table rows O(attributes * outcomes) read/write per touched class per step (needed to score every split candidate).",
 "persistent_memory": "Class signatures + count tables O(#classes * attributes * outcomes) integers.",
 "temporary_memory": "None beyond the current example (claim verified).",
 "inference_cost": "O(depth * attributes) match + distribution + abstention — cheap.",
 "baseline": "Streaming decision tree (Hoeffding-tree style) — the conventional gradient-free counterpart with identical per-example cost and amortized split tests.",
 "total_vs_baseline": "PARITY",
 "multiplier_estimate": "1.0-1.3 (same order as VFDT; exact-count per-split scoring slightly heavier than Hoeffding bounds; beats a backprop MLP ~3-5x on raw MACs, but that is the representation class, not the mechanism)",
 "scaling_dominant_term": "#classes * attributes * outcomes persistent tables; per-step attributes*outcomes scoring on touched classes."
})

R.append({
 "idea_id": "IDEA-0222", "name": "Contract-Widening Predictive Coding",
 "forward": "Predictive forward per layer O(d * fan_in) EVERY step (errors e_i are needed to evaluate the gate); band bookkeeping |e_i| vs tau_i O(d) per layer; violation-rate estimation O(d).",
 "update": "Gated delta w_ij += eta*e_i*x_j*1[|e_i| > tau_i]: O(d * fan_in) on the theta-fraction of steps ONLY; tau adaptation O(d) per step. Registry's 'expected update cost ~ theta x full update' is accurate for the WRITE, but the forward/error pass still runs every step — the saving is on updates only, not the forward.",
 "backward_required": "None under the sketch's single-pass local-error reading (closed-form local delta) — CONDITIONAL: full predictive coding conventionally requires an iterative inference (relaxation) loop to settle e_i; if that loop is needed, multiply by the iteration count and the advantage disappears. Assumption flagged.",
 "memory_traffic": "Dominant: forward reads O(W) every step + gated writes theta*O(W) — genuine write-traffic reduction; tau/counters O(d).",
 "persistent_memory": "W + tau ~ 2d floats per layer.",
 "temporary_memory": "Violation counters O(d) + rate history.",
 "inference_cost": "Feedforward only; bands idle (optional confidence flag) — verified.",
 "baseline": "Uncontracted trainer on the same W: 1 fwd + full delta update every step (~2 fwd-units local-delta; 3 with backprop).",
 "total_vs_baseline": "ADVANTAGE",
 "multiplier_estimate": "0.5-0.8 (~ (1 + theta)/2 with theta = violation rate 5-50%; theta shrinks as bands tighten, advantage grows on consolidated regimes)",
 "scaling_dominant_term": "Forward O(W) constant floor; theta(t)*W updates decay as contracts widen; nonstationarity re-inflates theta."
})

R.append({
 "idea_id": "IDEA-0449", "name": "Lineage-Committed Memory Lifetimes",
 "forward": "Normal solve (inherited) + plasma secretion h_down += g(m_p) EVERY STEP at cost c_p x |M_p| — the expensive lineage pays per-step forever; dormant probe O(log N) on key match; commitment evaluation O(h) per solved problem.",
 "update": "Commitment network phi += eta*(realized - predicted)^2: REQUIRES grad phi — a backward through the commitment net per outcome (omitted by the registry's computational_hypothesis — OVERTURNED); effector decay O(1); migration argmax O(#lineages); plasma cost-utility review periodic.",
 "backward_required": "Yes — grad phi (small); plasma/decay writes closed-form.",
 "memory_traffic": "Dominant: plasma writes O(|M_p| * d) words EVERY step (continues at inference too); dormant store O(log N) lookups; effector traces O(|E|).",
 "persistent_memory": "Dormant O(N*d) (cheap) + plasma O(|M_p|*d) + phi — the plasma set is persistent state with an ONGOING compute bill.",
 "temporary_memory": "Effector traces O(|E|).",
 "inference_cost": "Three stores consulted in parallel + plasma secretion CONTINUES — inference permanently carries the plasma overhead; the registry's 'three cheap lookups' framing hides this.",
 "baseline": "Plain model + single-store memory: 1 fwd + 1 bwd per step, no per-step secretion.",
 "total_vs_baseline": "DISADVANTAGE",
 "multiplier_estimate": "1.3-2.0 (plasma per-step writes + commitment-net backward + lifecycle bookkeeping on top of the unchanged trainer)",
 "scaling_dominant_term": "|M_p|*d per-step plasma writes grow with plasma demand; N*d dormant store cheap; migration churn."
})

R.append({
 "idea_id": "IDEA-0450", "name": "Regulatory T-Cell Interference Suppression",
 "forward": "Unchanged model forward O(W); suppressor evaluation prod(1 - sigmoid(T_wk(g, ctx))) O(K*h) per update step; old-task probe loss O(old batch) per interval; gated-vs-ungated precision tests: 2 gradient applications + 2 loss evals on the old batch, periodic.",
 "update": "Main-task training BY GRADIENT unchanged (full backprop — the baseline cost, correctly absent from the registry's delta claim); suppressor scalar weights w_k += eta*delta_L_old: O(1) per interference event; suppressor merge O(K*d) periodic; prototype update O(d) per event. Suppressor FUNCTIONS T_wk: their own training is unspecified (scalar-weight reading assumed — if they are trained nets, add backward). Missing specification: T_wk fitting.",
 "backward_required": "Yes — the main task trains by standard backprop (unchanged); probes apply gradients to the old batch periodically; suppressor gating itself is forward-only.",
 "memory_traffic": "Dominant: standard training traffic O(W) + suppressor reads O(K*h) per step + probe batches per interval.",
 "persistent_memory": "W + suppressor bank O(K*(h + d)) — grows with interference events.",
 "temporary_memory": "Probe batches, damage buffers.",
 "inference_cost": "Unchanged forward — verified.",
 "baseline": "Naive SGD fine-tuning on the new task: 1 fwd + 1 bwd per step, no interference machinery (conventional no-protection baseline); replay-based protection conventionally costs ~2x per step.",
 "total_vs_baseline": "DISADVANTAGE",
 "multiplier_estimate": "1.1-1.3 vs naive SGD (gating + probes are pure additions); ~0.8-1.0 vs a replay baseline of comparable protection",
 "scaling_dominant_term": "K*h suppressor evaluation grows with accumulated interference events; probe cost scales with probe interval and old-batch size."
})

R.append({
 "idea_id": "IDEA-0125", "name": "Conflict-Controlled Replay Dosage",
 "forward": "Batch forward O(W); conflict c_t needs g_new (backward on the batch) AND g_mem (forward+backward on the anchor set) EVERY step; cosine O(W); controller O(1).",
 "update": "Dosage n_t update O(1); training step applies n_t replay samples: forward+backward on the replay batch (the anti-forgetting machinery itself); anchor refit every N steps O(anchor).",
 "backward_required": "Yes — TWO backward passes per step minimum (new batch + anchor set) plus the replay-batch backward when dosed. The registry's 'one extra gradient on a small anchor set' is honest, but the per-step total is strictly above baseline.",
 "memory_traffic": "Dominant: two gradient buffers O(2W) per step + anchor-set reads O(W_anchor) + replay reads.",
 "persistent_memory": "Weights O(W) + anchor set O(W_anchor).",
 "temporary_memory": "Two gradient buffers O(2W); conflict scalars.",
 "inference_cost": "Forward only; controller inactive — verified.",
 "baseline": "Plain SGD: 1 fwd + 1 bwd per step (no anchors, no replay); a fixed-size replay baseline adds 1 fwd + 1 bwd on the replay batch.",
 "total_vs_baseline": "DISADVANTAGE",
 "multiplier_estimate": "1.3-2.0 vs plain SGD (anchor gradient + controller + dosed replay); ~1.1-1.3 vs fixed-replay (the added anchor gradient is the marginal cost)",
 "scaling_dominant_term": "W_anchor gradient per step; replay dosage n_t; anchor refits every N steps."
})

R.append({
 "idea_id": "IDEA-0404", "name": "Transfer-Criterion Schema Grammar Composition",
 "forward": "Option RL training inherited (environment steps + policy fwd/bwd — the dominant baseline cost); candidate mining from logs O(1) counting; guard matching O(|G|) at decision time.",
 "update": "Validation: O(C) candidate productions per batch, EACH costing a full rollout of horizon H on held-out contexts — REAL environment rollouts, the hidden per-step cost; admission test = composed-vs-best-single comparison (2 rollouts x H); guard learning = minimal-conjunction cover, greedy O(|K| * features); usage-prior update O(1).",
 "backward_required": "None through the grammar layer (verified — admission is a measured rollout comparison); the base options inherit standard RL backprop (baseline cost).",
 "memory_traffic": "Dominant: validation rollout buffers O(H) per candidate; experience logs; guards O(|G|).",
 "persistent_memory": "Productions + guards + success ledgers O(#schemas) + option params (inherited).",
 "temporary_memory": "Validation rollout buffers O(H).",
 "inference_cost": "O(|G|) guard match + composed schema executed as one unit — genuine inference saving vs executing o1 then o2 separately (modest).",
 "baseline": "Base options trained by standard RL with NO grammar machinery: same environment interaction, no validation rollouts, no mining.",
 "total_vs_baseline": "DISADVANTAGE",
 "multiplier_estimate": "1.3-2.0 (RL baseline + C x H validation rollouts per batch + mining; the purchased good is compositional generalization, not per-step compute)",
 "scaling_dominant_term": "C x H validation rollouts per batch dominate; #schemas growth; guard matching |G| at inference."
})

R.append({
 "idea_id": "IDEA-0457", "name": "Cell-Lineage Differentiation Tree",
 "forward": "Routing O(depth) via cluster statistics; leaf program forward O(W_leaf); optional parent blend.",
 "update": "Children refine the masked slice: theta_uL -= eta*masked_grad — leaf-LOCAL BACKPROP through the leaf program O(2 x W_leaf) on routed data only (the sketch's own masked_grad; registry's 'no global backward pass' is literally true but a local backward is NOT zero — PARTIALLY OVERTURNED); residual monitors O(d) along the routed path per step (if maintained at ALL nodes: O(nodes*d) — flagged, unspecified); silhouette check O(cluster^2 * d) per division test (periodic); division = masked copies O(W_slice).",
 "backward_required": "Yes — leaf-local masked backprop (per trained leaf); no global backward.",
 "memory_traffic": "Dominant: routed leaf params read/write O(W_leaf) per step — a shrinking fraction of W_total as the tree grows; routing stats O(depth); division copies O(W_slice).",
 "persistent_memory": "Nodes with masks + stats: worst case O(N*d) with mask overlap >= 1 — overlapping commitments can inflate storage ABOVE a flat model (flagged).",
 "temporary_memory": "Per-node residual monitors O(depth*d) along the path (O(nodes*d) if global — unspecified).",
 "inference_cost": "Descend O(depth) + leaf forward O(W_leaf) — genuine sparse inference.",
 "baseline": "Flat network of the same total parameters trained by SGD/backprop: 1 fwd + 1 bwd over W_total per step.",
 "total_vs_baseline": "ADVANTAGE",
 "multiplier_estimate": "0.3-0.6 (~ W_leaf/W_total + routing + monitors; contingent on masked-only training actually converging — a quality risk)",
 "scaling_dominant_term": "Per-step cost tracks the routed leaf; tree depth grows log-wise; mask overlap inflates persistent memory; division events O(W_slice) bursty."
})

R.append({
 "idea_id": "SUR-0021", "name": "Interference Pre-Compensation Writes",
 "forward": "Per write: interference footprint on k entangled entries via learned coupling rows C_j: O(k*d); compensation deltas delta_j = -alpha*C_j*x_new O(k*d); drift verification needs readout_j BEFORE and AFTER: 2 x k readouts O(k*d) — omitted by the registry's footprint figure (flagged).",
 "update": "Bundle write: new trace O(d*r) + k compensation deltas O(k*d); coupling/compensator trained from logged (footprint, delta, realized-drift) tuples — closed-form/RLS ASSUMED (if a fitted neural compensator: small backward, conditional); tolerance eps annealed O(1). Missing specification: compensator fitter.",
 "backward_required": "None under the closed-form compensator reading — CONDITIONAL: 'train C, alpha from logged tuples' is unspecified; least-squares/RLS keeps it gradient-free, a neural compensator would need a (small) backward.",
 "memory_traffic": "Dominant: coupling-row reads O(k*d) + delta writes O(k*d) + drift re-reads O(k*d) per write — ~3k*d words/write.",
 "persistent_memory": "Entries O(N*d) + sparse coupling sketch O(k*N) + compensator params.",
 "temporary_memory": "Drift measurement buffers O(k*d).",
 "inference_cost": "Unchanged readout O(d) — verified; stability lives entirely in the write path.",
 "baseline": "Conventional interference control for AMs = interleaved rehearsal: k old entries re-read and re-written per new write, O(k*d*r) per write (still leaves residual drift); the no-protection baseline is a plain write O(d*r).",
 "total_vs_baseline": "ADVANTAGE",
 "multiplier_estimate": "0.2-0.5 vs rehearsal baseline (~ (d*r + 3k*d)/(k*d*r)); 1.1-1.3 vs the unprotected plain write",
 "scaling_dominant_term": "k*d per write with entanglement width k; coupling sketch k*N persistent; compensator accuracy degrades as k grows."
})

R.append({
 "idea_id": "IDEA-0181", "name": "Learned-Period Residue Embeddings",
 "forward": "Residue reduction x -> (x mod p_1, ..., x mod p_k) O(k); table aggregation + normalization O(k).",
 "update": "Per-event table increments O(k) (closed-form counts); period tests: delta-NLL(bins mod p) per candidate O(candidates * window) per test event (periodic, event-gated); retirement O(1) when gain vanishes.",
 "backward_required": "None — verified. Count tables and NLL-threshold adoption tests are closed-form; period discovery is histogram comparison, not gradient descent.",
 "memory_traffic": "O(k) table rows per event; period-test sweeps O(candidates * bins) periodic — dominant at test time.",
 "persistent_memory": "Per-(modulus, residue) tables O(sum_p p * outcomes) for adopted periods; retirement prunes.",
 "temporary_memory": "Test statistics per candidate period O(candidates * bins).",
 "inference_cost": "O(k) residues + aggregation; modular next-occurrence queries O(1) — genuinely tiny.",
 "baseline": "Fourier-feature (preset harmonics over the candidate period set) + linear softmax trained by SGD: fwd + bwd over P features ~ 3 forward-units of P per step, plus the period-selection hyperparameter search the candidate performs online.",
 "total_vs_baseline": "ADVANTAGE",
 "multiplier_estimate": "0.1-0.3 (closed-form counts vs iterative SGD descent on P features; period tests amortize; limited to integer-period structure — a coverage restriction, not a cost)",
 "scaling_dominant_term": "sum_p p*outcomes persistent tables; periodic test sweeps candidates x window; k stays small."
})

R.append({
 "idea_id": "IDEA-0194", "name": "p-Adic Carry Abstraction Events",
 "forward": "Longest-prefix code match O(depth * b); per-example matching-code count updates O(L * b).",
 "update": "Sibling carry tests: corr(N(v1,.), N(v2,.)) over outcome tables — O(outcomes) per pair x O(b) pairs x L positions per step = O(L * b * outcomes) — the hidden per-step cost (~outcomes x a plain count update); carry event: parent creation + count merge O(outcomes); cascading carries O(depth * outcomes) event-based.",
 "backward_required": "None — verified. Counts and correlation thresholds; carry creation is table merging.",
 "memory_traffic": "Dominant: sibling correlation sweeps O(L * b * outcomes) reads per step + count writes O(L*b); correlation windows O(b^2 * outcomes) per position temporary.",
 "persistent_memory": "Per-code count tables O(#codes * outcomes); codes grow at carry events.",
 "temporary_memory": "Sibling correlation windows O(b^2 * outcomes) per position.",
 "inference_cost": "O(depth * b) wildcard match + distribution — cheap.",
 "baseline": "Context-tree weighting / hierarchical count models over the same digit contexts — the conventional adaptive-abstraction count baseline, O(tree size) per symbol, which achieves soft context-length adaptation without explicit carry events.",
 "total_vs_baseline": "PARITY",
 "multiplier_estimate": "1.0-1.5 (correlation sweeps ~ CTW-style mixture overhead; the carry machinery is real added work vs a plain count model, offset by CTW's own weighting costs)",
 "scaling_dominant_term": "#codes * outcomes persistent; L*b*outcomes correlation sweeps per step; b^2 windows per position."
})

R.append({
 "idea_id": "IDEA-0274", "name": "Interface-Front Rule Learning",
 "forward": "Run the CA itself: O(N) cell updates per step (inherited predictor cost); front detection m_i = neighborhood-variance flag: O(N) sweep per step (reusing forward neighborhood aggregates) — registry's 'learning overhead only at fronts, O(F)' OVERTURNED: detection is O(N), not O(F).",
 "update": "Front-local delta r_c += eta*m_i*(y_i - sigma(r_c))*xbar_c: O(F * neighborhood) — closed-form logistic delta on independent rule entries (no chain rule needed); confidence counts O(1); freeze O(1); threshold anneal O(1).",
 "backward_required": "None — verified. Each rule entry is a logistic readout on neighborhood features; the (y - sigma(r))*xbar form is the exact local gradient computed in closed form.",
 "memory_traffic": "Dominant: rule-table reads O(N) for the CA run (inherited) + O(F) entry writes; variance sweep O(N).",
 "persistent_memory": "Rule table O(|C|) + confidence counts O(|C|).",
 "temporary_memory": "Predictor states O(N).",
 "inference_cost": "Run the learned CA O(N) — inherited.",
 "baseline": "CA rule table fitted by delta updates at EVERY cell every step: O(N) error+update ops (~2N fwd-equivalents) — the 'grind everything' baseline the mechanism critiques.",
 "total_vs_baseline": "PARITY",
 "multiplier_estimate": "0.8-1.0 (the O(N) detection sweep consumes most of the claimed O(F) saving; residual saving only on update writes, fraction F/N)",
 "scaling_dominant_term": "O(N) per-step sweeps (run + detect); F/N update fraction; |C| rule table."
})

R.append({
 "idea_id": "IDEA-0454", "name": "Wound Closure Self-Repair",
 "forward": "Normal coverage learning (inherited) + continuous coverage-field monitoring: probes via spatial hashing O(N) per probe (probe schedule unspecified — if per-step, a real per-step tax); wound detection threshold O(1).",
 "update": "Repair episode: migration dynamics v_i = chi*grad(rho_gap) - mu*v_i per unit O(neighbors * d) per repair step x N units; proliferation spawns O(1) each; closure test max_x rho_gap < delta: global field scan O(grid) per repair step — an ITERATIVE DYNAMICAL SOLVE with UNSPECIFIED episode length (the missing cost term; flagged, not rewarded).",
 "backward_required": "None — verified (kernel-field gradients are closed-form analytic; proliferation is structural). But gradient-free is not cheap: repair is an iterative solve of unspecified length.",
 "memory_traffic": "Dominant during repair: unit positions O(N) reads + coverage-grid writes O(grid) per repair step; monitoring reads O(N) per probe during normal operation.",
 "persistent_memory": "Unit positions, radii, summary stats O(N) — light.",
 "temporary_memory": "Coverage-field grid during repair — representation over d-dim space UNSPECIFIED (a dense grid is exponential in d; hashed/local is assumed) — flagged.",
 "inference_cost": "Aggregate over units whose coverage contains the input O(neighbors) — cheap.",
 "baseline": "Conventional capacity repair: insert unit(s) at the gap and fit locally by SGD on resampled region data (1 fwd + 1 bwd per new-unit example); no continuous monitoring.",
 "total_vs_baseline": "DISADVANTAGE",
 "multiplier_estimate": "1.2-2.0 (continuous monitoring tax + iterative repair episodes of unspecified length; episode length is the un-derivable term)",
 "scaling_dominant_term": "repair_steps x N x neighbors*d per episode; monitoring O(N)/probe; closure scan O(grid)."
})

R.append({
 "idea_id": "IDEA-0402", "name": "Learned Commutation License Algebra",
 "forward": "Normal module predictions (inherited); per composition: license rewrite checks O(|L|) — negligible.",
 "update": "Per license test: TWO composed evaluations x n >= m samples = 4n module forwards (the registry's 'two composed predictions' undercounts by the factor n — OVERTURNED as stated; its own math requires n paired samples) + O(n*d) outcome distances; scheduling order-swap experiments inside the stream; license table update O(1).",
 "backward_required": "None for the license layer — verified (equivalence tests are measurements); the modules themselves train conventionally (inherited backprop, baseline cost).",
 "memory_traffic": "Sample buffers O(n*d) per test; license table O(|L|) checks per composition.",
 "persistent_memory": "License table with context guards O(|L| * guard size).",
 "temporary_memory": "Equivalence-test sample buffers O(n*d).",
 "inference_cost": "O(|L|) rewrite checks + canonical execution — near-zero overhead; canonical form enables caching (potential saving, unrealized in the sketch).",
 "baseline": "Same modules trained conventionally with design-fixed composition order: no order-swap probes, no license machinery.",
 "total_vs_baseline": "DISADVANTAGE",
 "multiplier_estimate": "1.1-1.5 (scheduled 4n-forward probes on top of unchanged training; the purchased good is algebraic transfer, not compute)",
 "scaling_dominant_term": "4n module forwards per license test x test schedule; |L| rewrite checks per composition; license-set growth."
})

R.append({
 "idea_id": "IDEA-0399", "name": "Probe-Then-Merge Behavior Grammar",
 "forward": "Parse each episode O(len * G) (chart/stack); response prediction via grammar O(G).",
 "update": "On failure: candidate enumeration O(k); probe selection argmax separation O(k * |A|); the probe itself is a REAL environment interaction (registry counts this honestly: 'probe costs are real environment steps'); posterior update pi_j ~ pi_j * P_j(r | a*) O(k) closed-form; merge apply + reparse O(len * G); reinforcement of productions on successes: count/weight increments O(1) (closed-form Bayesian reading; a policy-gradient reading would add backward — flagged as underspecified).",
 "backward_required": "None under the Bayesian count reading — verified; 'reinforce productions' is underspecified: any gradient-based reinforcement would add backward through production parameters.",
 "memory_traffic": "Grammar O(G) reads per parse; chart O(len * G); probe value tables O(states).",
 "persistent_memory": "Grammar productions O(G) + probe values O(states).",
 "temporary_memory": "Parse stacks/chart O(len * G); candidate lists O(k).",
 "inference_cost": "Parse O(len * G) per episode; the grammar also compresses logs (storage saving).",
 "baseline": "Batch grammar induction (EM / inside-outside over the logged corpus, multiple full passes) — the conventional counterpart, amortized ~ passes x corpus x G; or a sequence model trained by backprop.",
 "total_vs_baseline": "PARITY",
 "multiplier_estimate": "1.0-1.3 (online parse + event-gated probes ~ amortized EM re-passes; probes add environment cost that batch induction defers into data collection)",
 "scaling_dominant_term": "len * G parse cost; G growth at merges; probe count scales with grammar failure rate."
})

# order as in input file
order = ["IDEA-0129","IDEA-0183","IDEA-0435","IDEA-0453","IDEA-0479","IDEA-0224","IDEA-0391","IDEA-0130",
         "IDEA-0143","IDEA-0246","IDEA-0394","IDEA-0395","IDEA-0405","IDEA-0446","IDEA-0447","IDEA-0469",
         "IDEA-0197","IDEA-0222","IDEA-0449","IDEA-0450","IDEA-0125","IDEA-0404","IDEA-0457","SUR-0021",
         "IDEA-0181","IDEA-0194","IDEA-0274","IDEA-0454","IDEA-0402","IDEA-0399"]
byid = {r["idea_id"]: r for r in R}
assert set(byid) == set(order), (set(byid) ^ set(order))
out = []
for oid in order:
    rec = byid[oid]
    rec["reviewer"] = "TEAM-H"
    out.append(rec)

dst = os.path.join(BASE, "data", "cost_analysis.json")
with open(dst, "w") as f:
    json.dump(out, f, indent=1)
print("wrote", dst, len(out), "records")

from collections import Counter
print(Counter(r["total_vs_baseline"] for r in out))
