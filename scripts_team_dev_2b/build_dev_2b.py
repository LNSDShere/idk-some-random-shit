#!/usr/bin/env python3
"""TEAM-DEV-2B: build 5 developed Top-30 candidates (last 5 of dev_2 input) in the
12-section schema of TOP30_DEV_SPEC.md. G-patches marked [G-PATCH APPLIED],
development gap-fills marked [DEVELOPED]."""
import json, os, sys

OUT_JSONL = "data/top30_dev_2b.jsonl"
OUT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(OUT_DIR)

REC = []

# =====================================================================
# 1) IDEA-0469  Entropy-Budget Thermodynamic Learner
# =====================================================================
REC.append({
 "idea_id": "IDEA-0469",
 "name": "Entropy-Budget Thermodynamic Learner",
 "developer": "TEAM-DEV-2B",
 "s1_formal_definition": {
  "state": "Parameters theta in R^n (parameter units), partitioned into S subsystems theta_i in R^(n_i), sum_i n_i = n; temperature vector T in R^S_{>=0} (dimensionless, temperature-budget units); smoothed gains I~ in R^S (loss units). [DEVELOPED] the registry never defined 'subsystem': subsystem = one layer/block of the network.",
  "inputs": "Minibatch B_t of (x, y) pairs; minibatch loss L_B(theta) in R_{>=0} (loss units).",
  "outputs": "Predictions f_theta(x); the Langevin trajectory acts as a posterior sampler over theta; per-subsystem temperature T_i exposed as an uncertainty flag (dimensionless).",
  "parameters": "gamma > 0 (parameter^2/loss units; converts loss-gradients to parameter steps and calibrates noise under the standard SGLD convention); B_tot > 0 (dimensionless total temperature budget, fixed for the run); T_min > 0 dimensionless temperature floor; epsilon > 0 (loss units, gain denominator); rho in (0,1] gain EWMA rate (dimensionless); s(t) = t mod S: round-robin probe index [DEVELOPED].",
  "memory": "Persistent: theta (n values), T (S values), I~ (S values) — O(n) total; temporary: probe snapshot of one subsystem theta_{s(t-1)} in R^(n_s), minibatch gradient grad U~ in R^n, gain estimates O(S).",
  "learning_variables": "T_i (per-subsystem temperature, dimensionless) and I~_i (smoothed measured gain, loss units) — the entropy allocation is the learned quantity.",
  "update_variables": "theta (drift + Langevin noise), I~ (EWMA of measured per-subsystem loss drop), T (budgeted reallocation).",
  "domains": "Continuous-parameter supervised/self-supervised training; subsystems = layers or blocks; no discrete structure; requires differentiable loss."
 },
 "s2_learning_rule": {
  "update_equations": [
   "theta_i(t+1) = theta_i(t) - gamma * grad_{theta_i} U~(theta_t) + sqrt(2 * gamma * T_i(t)) * xi_i,  xi_i ~ N(0, I_{n_i})   [G-PATCH APPLIED: drift term written into the sketch; the registered update theta_i += sqrt(2*T_i*gamma)*xi was a ZERO-DRIFT random walk, learning force existed only in prose]",
   "I^_{s(t)}(t) = max(0, L_B(theta with subsystem s(t) reverted to its t-1 value) - L_B(theta_t))   [DEVELOPED: budgeted loss-drop gain estimator, 1 extra forward per step; replaces the registered KL-displacement gain, which (a) needs per-step posterior density estimation and (b) rewards MOVEMENT not progress (hot-stay-hot), per TEAM-G finding 2]",
   "I~_i(t) = I~_i(t-1) + rho * (I^_i(t) - I~_i(t-1)) for the probed subsystem s(t); unchanged for i != s(t)",
   "T_i(t+1) = T_min + (B_tot - S*T_min) * I~_i(t) / (epsilon + sum_{j=1..S} I~_j(t))   [G-PATCH APPLIED: floor T_min breaks the registered cold-start lockout T->0 -> no movement -> no gain -> stays 0]"
  ],
  "term_by_term_explanation": [
   "eq1: gamma*grad U~ is the directed learning force (drift toward lower loss, parameter units); sqrt(2*gamma*T_i)*xi is Langevin noise whose increment variance 2*gamma*T_i is read in parameter^2 units (standard SGLD calibration); hot subsystems random-walk more, cold ones follow the drift almost deterministically.",
   "eq2: reverting subsystem s(t) one step and re-evaluating the SAME minibatch isolates the loss drop attributable to that subsystem's last update (loss units); max(0,.) keeps gains nonnegative; L_B(theta_t) is reused from the training forward.",
   "eq3: EWMA smooths noisy per-minibatch gains; unprobed subsystems keep their last smoothed value; the probe cycles through all S subsystems in S steps.",
   "eq4: budget-reallocation: every subsystem is guaranteed T_min; the residual budget B_tot - S*T_min is split proportionally to smoothed gains; epsilon > 0 avoids 0/0 when all gains vanish (then every subsystem sits at the floor)."
  ],
  "observable_quantities": [
   "L_B(theta_t) (loss units; reused from the training forward)",
   "L_B on the reverted-probe forward (loss units; 1 extra forward/step)",
   "grad_{theta_i} U~ (loss/parameter units; from the training backward)"
  ],
  "learned_quantities": [
   "T_i allocation (dimensionless) — the registered learned quantity",
   "I~_i (loss units)",
   "theta itself, via drift + noise (parameter units)"
  ]
 },
 "s3_algorithm": {
  "pseudocode": [
   "step 0: initialize theta ~ N(0, sigma_0^2); T_i = B_tot/S; I~_i = 0 for all i.",
   "step 1: draw minibatch B_t; compute L_B(theta_t) and grad U~ (1 forward + 1 backward).",
   "step 2: probe: revert subsystem s(t) = t mod S to its stored t-1 value; 1 extra forward gives I^; restore snapshot.",
   "step 3: update I~ (eq3), then reallocate T (eq4) — O(S) bookkeeping.",
   "step 4: apply the SGLD step (eq1) to every subsystem (O(n) writes)."
  ],
  "on_each_training_example": "One minibatch: 2 forwards + 1 backward + O(S) bookkeeping + O(n) parameter writes; probe snapshot store/restore O(n_s).",
  "changes": "theta, I~, T, and the probe snapshot change every step.",
  "unchanged": "Subsystems never merge or split; architecture, S, and the budget B_tot are fixed for the run; gamma fixed (no annealing registered)."
 },
 "s4_knowledge_acquisition": "Each step the learner measures which subsystem's latest update actually reduced minibatch loss, by a revert-probe that re-evaluates the same batch without that subsystem's last change. The measured drop becomes that subsystem's smoothed information gain. A fixed total temperature budget is then re-allocated: subsystems still producing loss drops keep or gain temperature; plateaued subsystems cool toward the floor T_min. Temperature scales the Langevin noise, so hot subsystems take larger exploratory parameter steps while cold ones follow the drift term almost deterministically. Examples change internal state twice: the drift writes directed learning, and the gain probe writes the allocation. Over a run, the temperature map records where the learner is still acquiring information.",
 "s5_retention": "Parameters persist together with the S-dimensional temperature vector and smoothed gains. Cooled subsystems have near-zero noise variance, so their parameters move only through the drift term — consolidated knowledge is legible as cold entries in the map. The floor T_min guarantees every subsystem keeps minimal revisability, so no knowledge is permanently frozen. Hot subsystems are explicitly marked untrusted: their recent updates are noise-dominated. Memory cost is n parameter values plus S temperatures plus S gains — O(n) total, temperatures quantizable to 8 bits after smoothing. Nothing else persists; gain estimates and probe snapshots are per-step temporaries.",
 "s6_generalization": {
  "mechanism": "Generalization rides on the shared drift term: every subsystem follows the loss gradient, so knowledge is function approximation as in ordinary descent; the allocation only modulates noise. Kept-warm subsystems (moderate T) continue adapting to related inputs, while fully cold subsystems behave like fixed features; a new task perturbs mainly the warm subset, giving reduced-interference transfer. The temperature map also exposes per-subsystem uncertainty on unseen inputs: high T_i flags subsystem i as still exploratory.",
  "synthetic_example": "Two-phase regression stream: train phase-A targets, then phase-B sharing one hidden block. Observable: the shared block stays warm and adapts while task-specific blocks cool — read from the per-subsystem temperature trace against per-block loss."
 },
 "s7_stability": {
  "convergence": "Argued, not proven: with fixed gamma the drift is standard SGLD, whose stationary distribution concentrates near loss minima as gamma -> 0; the budget-constrained T_i makes noise nonuniform but bounded below by 2*gamma*T_min, so no subsystem's chain degenerates. No formal proof under the reallocation feedback.",
  "oscillation_divergence": "EWMA smoothing (rho) plus the T_min floor bounds T within [T_min, B_tot - (S-1)*T_min]; a self-reinforcing loop (noise creating its own measured gains) is damped because gains are measured against the drifted parameter value, not displacement. 8-bit quantization flicker is damped by smoothing (bin hysteresis as fallback [DEVELOPED]).",
  "catastrophic_interference": "No worse than any SGD/Langevin trainer on shared parameters; the warm/cold map reduces, but does not prevent, interference, since cold parameters still move via the drift term.",
  "initialization_sensitivity": "Moderate: allocation re-adapts within ~1/rho steps; the registered cold start (all T equal) is the intended design; requires S*T_min < B_tot.",
  "numerical_stability": "Guards: S*T_min < B_tot (else infeasible budget); epsilon > 0 avoids 0/0 when all gains vanish; noise variance bounded by 2*gamma*B_tot.",
  "noise_sensitivity": "Per-minibatch gains are noisy (registered failure mode); EWMA plus round-robin probing trades latency (~S steps to refresh a subsystem) for stability. Post-patch, wrong allocation slows but cannot invert learning, because the drift term is gain-independent [G-PATCH APPLIED]."
 },
 "s8_computational_analysis": {
  "per_step_cost": "2 forwards + 1 backward + O(n) writes + O(S) bookkeeping. The registered 'O(n) gain evaluations, no backward pass' claim is OVERTURNED: the drift needs grad U (1 backward/step), and gain estimation costs 1 extra forward (revert probe), not a per-step KL over estimated posterior densities.",
  "hidden_operations": "(1) the SGLD backward pass, omitted from the registered cost story; (2) the revert-probe forward per step; (3) probe-snapshot store/restore of one subsystem.",
  "baseline_comparison": "vs conventional SGD on the same n-parameter MLP (1 fwd + 1 bwd/step): this is 2 fwd + 1 bwd = 1.5-2.0x per step, and Langevin noise mixes slower — TEAM-H estimates 2-5x steps-to-target. Verdict DISADVANTAGE as a learner; AS REGISTERED (zero drift) it was no learning at any cost.",
  "fairness_caveat": "The honest comparison axis is uniform-temperature SGLD at equal total entropy (sampling quality per step), not raw speed vs SGD: the noise floor is a design feature (posterior exploration), not overhead. Pitching it against SGD as a learning accelerator would be an unfair framing the registry itself invited."
 },
 "s9_scaling": {
  "sequence_length": "Standard minibatch streams; no temporal dependence in the mechanism.",
  "representation_dimension": "n parameters in S subsystems; S in [10, 100] (layers/blocks), so allocation state O(S) is negligible next to n.",
  "concept_count": "One loss surface per run; multi-task transfer handled by keeping shared subsystems warm, not by extra structure.",
  "dataset_size": "Any stream size; gains are re-estimated continuously from minibatches.",
  "memory_capacity": "O(n) parameters + O(S) allocation state; no episodic store; 8-bit quantizable T."
 },
 "s10_falsification": {
  "task": "Small MLP (~50k params, S = 3 subsystems) on a two-phase stream; test loss at matched step counts vs uniform-temperature SGLD at equal entropy (registered test).",
  "dataset_generation": "MNIST-style fixed split; phase B built by permuting output heads to force a regime shift mid-run.",
  "model_size": "~50k parameters, S = 3.",
  "baselines": "Uniform-temperature SGLD (equal entropy) and plain SGD (speed reference).",
  "seeds": "10 seeds.",
  "compute_measurement": "fwd/bwd counts and wall-clock per step; steps-to-target loss; posterior ESS.",
  "quality_measurement": "Test loss trajectory; posterior effective sample size; correlation of final T map with per-block true usefulness.",
  "failure_threshold": "Registered: if gain-guided allocation does not beat uniform SGLD within 2x steps, the allocation mechanism is not earning its cost — reject.",
  "null_expectation": "If the allocation is worthless, loss curves coincide with uniform SGLD within seed noise and the temperature map tracks parameter magnitude, not usefulness."
 },
 "s11_prior_art": {
  "closest_equation_or_algorithm": "Preconditioned SGLD (Li et al., 2016) [medium-high]: per-parameter preconditioners for Langevin sampling; SGLD (Welling & Teh, 2011) [high]; simulated annealing (Kirkpatrick et al., 1983) [high].",
  "side_by_side": "SGLD: theta <- theta - gamma*grad U + sqrt(2*gamma*T)*xi with one global or pre-scheduled T. Preconditioned SGLD: per-parameter preconditioner, free-running, unconstrained. This: per-subsystem T_i under a conserved budget sum_i T_i = B_tot, reallocated from measured loss drops.",
  "exact_new_interaction": "The conservation constraint: temperatures cannot all rise, so exploration is a reallocated resource rather than an independent schedule — preconditioner rows in preconditioned SGLD carry no such coupling. The interaction is new but thin; confirm no budget-constrained gain-driven temperature schedule exists."
 },
 "s12_verdict": "MATHEMATICAL_REVISION_REQUIRED",
 "s12_justification": "As registered the update was a zero-drift random walk that cannot learn at any cost; the three G patches (drift term, loss-drop gains, temperature floor) restore a learnable budgeted-SGLD mechanism with identity preserved [G-PATCH APPLIED]. Remaining revisions before prototyping: the allocation's selling point must be reframed from learning acceleration to uncertainty-aware sampling, since the audited cost is 1.5-2.0x per step and 2-5x steps-to-target vs SGD; and the round-robin probe estimator [DEVELOPED] must be shown not to starve late subsystems at S-step refresh latency."
})

# =====================================================================
# 2) IDEA-0197  Error-Driven Quotient Partition States
# =====================================================================
REC.append({
 "idea_id": "IDEA-0197",
 "name": "Error-Driven Quotient Partition States",
 "developer": "TEAM-DEV-2B",
 "s1_formal_definition": {
  "state": "A partition P of situation space into K classes C. Per class: attribute signature (one accepted bin-set per attribute a in A, |A| = m), outcome count table N(C,o) in N for o in O, three-way count table N(C,a,v,o) in N over attributes and value bins [G-PATCH APPLIED: the split rule is computable only from this table; the registry implied but did not register it], hit count N(C) = sum_o N(C,o), parent pointer, dwell-age counter (steps since split).",
  "inputs": "Streamed examples (x, y): x yields per-attribute bin indices v_a(x) in {1..V_a} (dimensionless categorical codes from fixed binning); y in O (outcome label).",
  "outputs": "Predicted outcome distribution N(C,.)/N(C) for the matched class; abstention flag when N(C) < n_min.",
  "parameters": "tau in (0,1): split purity threshold (dimensionless); eps_merge in (0,1): merge JS threshold [G-PATCH APPLIED: asymmetric hysteresis, eps_merge stricter than the split-side purity margin]; D_min: minimum dwell in steps before a freshly split class may merge [G-PATCH APPLIED]; alpha > 0: add-alpha smoothing pseudo-count (dimensionless) [G-PATCH APPLIED]; n_min (count): abstention floor; K_max: class cap; U: merge-test period (steps).",
  "memory": "Persistent: signatures + count tables + parent pointers, O(K*m*max_a V_a + K*|O|) integers; temporary: the current example only.",
  "learning_variables": "The partition itself (class set + signatures) is the learned structure; the count tables are its statistics.",
  "update_variables": "Class counts (incremented per example); class set (split/merge events); signatures (spawn/refine).",
  "domains": "Categorical or quantile-binned attributes; finite outcome set O; single-pass streaming; no gradients, no embeddings."
 },
 "s2_learning_rule": {
  "update_equations": [
   "Match/spawn: find class C whose signature contains (v_1(x),...,v_m(x)); if none contains x, spawn a class with singleton signature {v_a(x)}_a.",
   "Count increment: N(C,o) += 1; N(C,a,v_a(x),o) += 1 for all a (O(m) writes).",
   "Split test: if purity P(C) = max_o N(C,o)/N(C) < tau: split on a* = argmax_a [ P(C) - sum_v (N(C,a,v,.)/N(C)) * max_o N(C,a,v,o)/N(C,a,v,.) ]; children C_v take exact outcome and a* tables from N(C,a*,v,.) [G-PATCH APPLIED: registered three-way table makes the split computable].",
   "Merge test [G-PATCH APPLIED: symmetric smoothed JS + dwell hysteresis replaces registered asymmetric zero-fragile KL]: merge classes C1, C2 if age(C1), age(C2) >= D_min and JS_alpha(N(C1,.), N(C2,.)) < eps_merge and overlap(sig(C1), sig(C2)) > 1 - eps_merge; merged class inherits summed counts and union signature.",
   "Abstain/fallback: if N(C) < n_min, output the pre-split ancestor's table (parent pointer) and flag abstention."
  ],
  "term_by_term_explanation": [
   "Purity P(C) = max_o N(C,o)/N(C) in [1/|O|, 1]: the dominant-outcome fraction; below tau the class is evidence-mixed and too coarse.",
   "impurity_drop(C,a): the purity gained by conditioning on attribute a's bins; argmax picks the most informative split attribute; bins with zero counts contribute 0.",
   "JS_alpha(P,Q) = 0.5*KL(P||M) + 0.5*KL(Q||M), M = (P+Q)/2, with add-alpha smoothing: symmetric and finite on streaming zero counts, unlike the registered KL.",
   "overlap(sig1, sig2) = (#attributes whose bin-sets intersect)/m [DEVELOPED]: signature compatibility for merging.",
   "Split initialization [DEVELOPED]: children get EXACT counts on the splitting attribute (from the three-way table) and proportionally inherited counts on other attributes, N^(C_v,a,o) proportional to N(C,a,o)*N(C,a*,v,o); this approximation is then corrected by the ongoing stream."
  ],
  "observable_quantities": [
   "(x, y) bin codes and label per example",
   "All count tables (exact running integer statistics)",
   "Dwell ages and the split/merge event log"
  ],
  "learned_quantities": [
   "The class set and signatures (discrete quotient structure)",
   "Outcome tables N(C,.) and three-way tables N(C,.,.,.) (counts)"
  ]
 },
 "s3_algorithm": {
  "pseudocode": [
   "step 1: bin incoming x; scan classes for signature containment (O(K*m), or O(m) via anchor-attribute index [DEVELOPED]); spawn if unmatched.",
   "step 2: increment outcome and three-way tables of the matched class (O(m)).",
   "step 3: run the split test on the touched class (O(m * max_a V_a * |O|)).",
   "step 4: on violation, split; initialize children (exact for a*, proportional inheritance elsewhere [DEVELOPED]); set dwell ages to 0.",
   "step 5: every U steps, run the merge test on candidate pairs; merge if JS + overlap + dwell criteria hold; age all classes."
  ],
  "on_each_training_example": "O(K*m) match worst case + O(m) increments + occasional O(m*V*|O|) split/merge tests on touched classes; no gradients, no matrix products (audit-verified).",
  "changes": "Counts on every example; structure only on split/merge events; dwell ages every step.",
  "unchanged": "Attribute set, binning, thresholds (tau, eps_merge, D_min, alpha) within a run."
 },
 "s4_knowledge_acquisition": "A new example is matched by interval-containment against stored signatures; on a miss, a class is spawned with a singleton signature. The match increments exact outcome and three-way counts. If the class's purity falls below tau, the split rule picks the attribute whose value-bins best separate outcomes and partitions the class; children receive exact counts on the splitting attribute and proportionally inherited counts elsewhere [DEVELOPED], corrected as the stream continues. When two classes' outcome distributions become indistinguishable (smoothed JS below eps_merge) after the dwell time D_min, they re-merge, undoing bad splits. Every example either sharpens statistics or restructures the quotient; nothing is stored per example.",
 "s5_retention": "The partition persists: signatures, outcome tables, three-way tables, parent pointers, dwell counters. Count tables are exact integers, so retention is lossless for what was seen. The split/merge history is explicit inspectable state: parent pointers let the system fall back to a coarser ancestor when a fine class has too few hits, and merges reverse bad splits rather than leaving scar tissue. Memory is O(K*m*V + K*|O|) integers with no per-example store. Dwell counters age each class so freshly split children cannot be instantly re-merged.",
 "s6_generalization": {
  "mechanism": "A novel situation matches a class by signature containment — an invariant test, not similarity in a vector space — and inherits that class's outcome distribution. Because signatures are intersections of attribute bin-sets, any example inside the covered region generalizes the class statistics immediately. Granularity-aware fallback consults the pre-split ancestor when hits are low, so early coarse knowledge still covers novel fine classes. Merges re-generalize by pooling children's counts upward into a coarser, better-supported class.",
  "synthetic_example": "Stream generated by 5 latent classes over 10 binned attributes with 3 outcomes; mid-stream, two latents recombine. Observable: adjusted Rand index vs truth rising past 0.8, with a merge event recovering a bad split within 10k samples."
 },
 "s7_stability": {
  "convergence": "Argued, not proven: with hysteresis (D_min dwell + asymmetric eps_merge) the split/merge dynamics admit no two-cycle on the same pair, since a merge is barred until dwell expires and re-splitting requires purity to collapse again; each event strictly changes JS or purity margins in its direction. Adversarial orderings are not covered.",
  "oscillation_divergence": "The registered churn failure mode is closed in practice by dwell + asymmetric thresholds [G-PATCH APPLIED]; residual risk is slow churn with period > D_min on borderline statistics — observable in the event log, tunable via U and eps_merge.",
  "catastrophic_interference": "Counts are additive; nothing is overwritten. Concept drift appears as purity collapse followed by splits — graceful, but stale counts damp adaptation (no decay registered; windowed counts are a possible future revision, not applied here to preserve identity).",
  "initialization_sensitivity": "Order-sensitive (registered): early examples fix the first signatures. Mitigation is the merge path itself; verified by the ARI test's mid-stream recombination phase.",
  "numerical_stability": "Add-alpha smoothing removes zero-count KL explosions [G-PATCH APPLIED]; all decision quantities are bounded ratios of integer counts; no floating-point drift.",
  "noise_sensitivity": "Low: exact integer counts; split/merge decisions are thresholded ratios whose variance shrinks as N(C) grows; single noisy examples cannot trigger events once N(C) >> 1."
 },
 "s8_computational_analysis": {
  "per_step_cost": "Per example: O(K*m) signature containment (O(m) with anchor index [DEVELOPED]) + O(m) count increments; split test O(m*max_a V_a*|O|) on the touched class; merge test O(|O| + m) per candidate pair. Genuinely gradient-free and matrix-free (audit-verified).",
  "hidden_operations": "None material. The only registered omission was the three-way table's memory footprint (now registered [G-PATCH APPLIED]), raising persistent memory from O(K*|O|) to O(K*m*V) integers.",
  "baseline_comparison": "vs streaming Hoeffding tree (VFDT, Domingos & Hulten 2000) with identical per-example cost: PARITY, multiplier 1.0-1.3 (exact per-split scoring is slightly heavier than Hoeffding bounds). Beats a backprop MLP 3-5x on raw MACs, but that reflects the representation class, not the mechanism.",
  "fairness_caveat": "The MLP comparison is representation-driven and should not be used to claim efficiency; the fair baseline is the streaming-tree family, where this candidate is at parity and must earn its slot on merge-undo quality, not speed."
 },
 "s9_scaling": {
  "sequence_length": "Pure stream; no temporal model; unbounded length.",
  "representation_dimension": "m attributes x V_a bins each; K classes; signatures are bin-sets, not vectors.",
  "concept_count": "K <= K_max classes (cap enforced by evicting the lowest-hit class [DEVELOPED]); recovers ~#latent concepts when separable.",
  "dataset_size": "Unbounded streaming; persistent tables stay O(K*m*V) regardless of stream length.",
  "memory_capacity": "O(K*m*V + K*|O|) integers — e.g. ~2k counts at K = 50, m = 10, V = 4; no per-example storage."
 },
 "s10_falsification": {
  "task": "Synthetic stream with known latent partition; measure adjusted Rand index (ARI) of learned classes vs truth plus prediction accuracy.",
  "dataset_generation": "5 latent classes, 10 attributes (V_a = 4 bins), 3 outcomes with class-conditional distributions; 100k samples; mid-stream recombination of two latents to force a merge.",
  "model_size": "K <= 50 classes; O(50*10*4) counts.",
  "baselines": "Streaming Hoeffding tree (VFDT); ablation: same matcher without merge events.",
  "seeds": "10 stream orderings.",
  "compute_measurement": "Samples to ARI >= 0.8; counts of split/merge events and their outcomes.",
  "quality_measurement": "ARI trajectory; accuracy on a held-out shifted stream; number of bad splits recovered by merges.",
  "failure_threshold": "Registered: ARI plateaus below 0.5, or merge events never undo a bad split.",
  "null_expectation": "If the merge-undo loop adds nothing, ARI matches the no-merge ablation and merges are rare or harmful."
 },
 "s11_prior_art": {
  "closest_equation_or_algorithm": "Hoeffding/VFDT streaming trees (Domingos & Hulten, 2000) [high]: split leaves on impurity gain from streaming counts. Adjacent: BIRCH stream statistics (Zhang et al., 1996) [medium]; bisimulation aggregation (registered) [high].",
  "side_by_side": "VFDT: leaf splits on information gain with a Hoeffding bound; never merges; per-leaf counts; attribute tests along a root path. This: split AND merge on outcome purity / smoothed JS with dwell hysteresis; interval-set signatures instead of path tests; abstention by hit count; strictly class-level storage.",
  "exact_new_interaction": "The merge-undo loop with ancestor fallback: bad early splits reversed by pooling children's counts — bidirectional plasticity VFDT lacks — with hit-count-gated abstention on a quotient representation."
 },
 "s12_verdict": "READY_FOR_PROTOTYPE",
 "s12_justification": "The audit verified a genuinely gradient-free, matrix-free core at cost parity with the streaming-tree baseline (TEAM-H: PARITY, backward_required: none), and the three G patches — registered three-way tables, symmetric smoothed JS, dwell-time hysteresis — close the registered churn and zero-count fragility without changing mechanism identity [G-PATCH APPLIED]. The merge-undo interaction is the testable distinction from VFDT, and the registered falsification test (ARI vs known latent classes) is cheap and decisive. Residual order sensitivity is mitigated, not eliminated, by the merge path and is instrumented in the falsification log."
})

# =====================================================================
# 3) IDEA-0222  Contract-Widening Predictive Coding
# =====================================================================
REC.append({
 "idea_id": "IDEA-0222",
 "name": "Contract-Widening Predictive Coding",
 "developer": "TEAM-DEV-2B",
 "s1_formal_definition": {
  "state": "Fixed random feature map U_l in R^(d_l x d_{l-1}) per layer (dimensionless entries; activities normalized dimensionless) producing actual activities x_l = f_l(U_l * x_{l-1}), x_0 = input; LEARNED predictive weights W_l in R^(d_l x d_{l-1}) per layer (the registered 'predictive weights W_l'), predicting x_l from x_{l-1}; linear head V in R^(|Y| x d_L); per-unit tolerance half-widths tau_i (activation units); slow noise scales sigma^_i (activation units); violation counters O(d). [DEVELOPED] architecture condition: features fixed and head linear/one-pass, so every residual is available in a single forward pass — the condition under which the audited cost advantage holds.",
  "inputs": "Streamed (x, y); x in R^(d_0); labels y in Y (one-hot indicator).",
  "outputs": "Per-layer predictions p_l = W_l * x_{l-1} in R^(d_l); head output y^ = V * x_L in R^|Y| (score units); optional band-edge confidence flag.",
  "parameters": "kappa (activation units — carries error units, declared per TEAM-G axis-1); theta_t in (0,1): violation-rate target (dimensionless; optionally annealed down per registered training_process); eta > 0 (1/activation^2, delta step size); rho_sigma in (0,1): noise-scale EWMA rate; c_tau in (0,1), c_max > 1: floor/ceiling constants (dimensionless); A: audit period in steps [DEVELOPED, optional].",
  "memory": "Persistent: W, V, tau, sigma^ ~= 2*(sum_l d_l*d_{l-1} + |Y|*d_L) floats + O(d) band state; temporary: violation counters O(d), rate history O(d).",
  "learning_variables": "tau_i and sigma^_i — the tolerances are learned, first-class variables; per-unit violation rates.",
  "update_variables": "W, V (gated delta rows on violations); tau (rate control); sigma^ (EWMA).",
  "domains": "Supervised streams; stacked fixed-feature local predictive layers with a linear head; no iterative inference, no backward pass."
 },
 "s2_learning_rule": {
  "update_equations": [
   "Residuals (one pass): e_l = x_l - W_l * x_{l-1} in R^(d_l) (activation units); head residual e^y = y_onehot - y^ (score units).",
   "tau_i(t+1) = clamp( tau_i(t) + kappa*( 1[|e_i(t)| > tau_i(t)] - theta_t ), c_tau*sigma^_i(t), c_max*sigma^_i(t) )   [G-PATCH APPLIED: floor tied to the unit's noise scale prevents the registered tau -> 0 (then negative) gate self-destruction at convergence; ceiling added DEVELOPED]",
   "sigma^_i(t+1) = (1 - rho_sigma)*sigma^_i(t) + rho_sigma*|e_i(t)|   (activation units)",
   "On violation |e_i| > tau_i: W_l[i,:] <- W_l[i,:] + eta * e_i * x_{l-1}   (registered delta rule, O(d_{l-1}) writes); head: on |e^y_c| > tau^y_c: V[c,:] <- V[c,:] + eta * e^y_c * x_L",
   "Layer implication [G-PATCH APPLIED: registered] a violation at unit i of layer l updates ONLY row W_l[i,:]; a head violation updates ONLY V[c,:]; no cross-layer propagation."
  ],
  "term_by_term_explanation": [
   "eq1: each layer's predictor is compared against the actual next-layer activity computed by the fixed feature map in the same forward pass; e_i is a derived target-vs-prediction error, not an activity product (exclusion-clean).",
   "eq2: rate control — violations push tau up at expected rate kappa*(1-theta_t), calm stretches pull it down at kappa*theta_t; the clamp keeps tau in [c_tau, c_max]*sigma^_i so a converged unit RETAINS a positive, noise-scaled band (structural protection survives success).",
   "eq3: slow EWMA tracks each unit's error scale so floors follow regime changes.",
   "eq4: gated delta — update magnitude proportional to the residual, standard delta direction, written only when the contract is violated (the theta_t-fraction of steps).",
   "clamp(a, lo, hi) = min(max(a, lo), hi)."
  ],
  "observable_quantities": [
   "e_i per unit (activation units), e^y per class (score units)",
   "Violation indicators and realized per-unit rates",
   "sigma^_i (activation units)"
  ],
  "learned_quantities": [
   "W, V (weights)",
   "tau_i tolerances (activation units) — the registered learned variable",
   "sigma^_i noise scales (activation units)"
  ]
 },
 "s3_algorithm": {
  "pseudocode": [
   "step 1: forward pass — compute activities x_l via the fixed feature map and predictions p_l = W_l*x_{l-1}; form residuals e_l, e^y (1 forward total).",
   "step 2: band bookkeeping — compare |e_i| to tau_i; update sigma^_i; rate-control update tau_i (O(d)).",
   "step 3: on violations only, gated delta row updates (eq4) — expected cost theta_t * O(W_pred).",
   "step 4: every A steps (optional), force one audit-batch update regardless of gates [DEVELOPED: bounds silent in-band errors]."
  ],
  "on_each_training_example": "1 forward + O(d) band bookkeeping + gated writes on the violated fraction of units; no backward pass.",
  "changes": "W/V rows on violations; tau and sigma^ every step; theta_t only if annealed.",
  "unchanged": "Fixed feature map U_l; architecture; theta_t target within a regime."
 },
 "s4_knowledge_acquisition": "An example passes through the network once; every unit's prediction residual is compared with its learned tolerance band. In-band units write nothing: under the current contract their sample carries no write-worthy information. A violation event triggers a local delta update confined to the violated unit's incoming weights. Independently, every band is rate-controlled: violations push it wider, calm stretches pull it narrower, so each band tracks the (1 - theta_t) quantile of its error distribution. Because bands are trained by their own loop, a regime change automatically re-engages learning: errors spike, bands widen, violations resume. Acquisition is event-driven, and the event rate itself is a controlled, observable quantity.",
 "s5_retention": "Weights and bands both persist. In-tolerance silence is structural protection: established rows are not overwritten by samples the current model already predicts within band. The band state is a compact per-unit memory of past reliability — narrow bands mark well-modeled directions, wide bands unstable ones. sigma^ tracks the error scale so protection adapts to regime changes rather than freezing. After the floor patch, a converged unit keeps a positive noise-scaled band, so protection survives convergence instead of self-destructing. Nothing per-example is stored; retention lives entirely in W, V, tau, sigma^.",
 "s6_generalization": {
  "mechanism": "Tight bands on well-modeled regions mean similar future inputs also fall in-band, so the learned predictors apply to novel data without writes. When a new regime arrives, violations spike, bands widen, and the gated delta retrains only implicated rows — adaptation re-emerges from the rate loop with no scheduler. The band-edge flag exposes confidence on unfamiliar inputs. Generalization is the ordinary delta-rule kind plus a plasticity allocation: the learning budget flows to wherever contracts are violated.",
  "synthetic_example": "Piecewise-stationary regression through a fixed random 3-layer feature map, with an abrupt target shift at step 20k. Observable: per-unit violation rates stay near theta_t across the shift, and post-shift error drops faster than a fixed-tau trainer while pre-shift rows stay intact."
 },
 "s7_stability": {
  "convergence": "Argued: for stationary residuals, the rate-control fixed point P(|e| > tau) = theta_t is a Robbins-Monro quantile tracker — convergent with decreasing kappa_t (sum kappa_t = inf, sum kappa_t^2 < inf [DEVELOPED]); constant kappa gives bounded jitter of order kappa around the quantile. The gated delta is the standard contraction for eta*||x||^2 < 1. Joint dynamics not formally proven.",
  "oscillation_divergence": "kappa too large oscillates the bands (registered); the clamp bounds tau within [c_tau, c_max]*sigma^_i, so oscillation is bounded, never divergent, and cannot cross zero.",
  "catastrophic_interference": "Reduced by design — in-band silence prevents overwriting on already-modeled inputs; out-of-band spikes still write and can interfere. No stronger guarantee than the gate affords; the audit batch trades a little protection for coverage of silent errors.",
  "initialization_sensitivity": "Wide bands slow cold-start learning (registered); mitigated [DEVELOPED] by a short calibration pass setting tau_i = sigma^_i and starting at theta_0 = 0.5 so early violations are frequent enough to learn.",
  "numerical_stability": "All band quantities bounded by the clamp; kappa carries error units (declared); c_tau > 0 prevents zero-width bands; no exponentials or divisions in the loops.",
  "noise_sensitivity": "Per-step violation indicators are Bernoulli-noisy; rate control averages them over ~1/theta_t steps — robust. Adversarial in-band errors pass uncorrected (registered residual risk; forced audit batch [DEVELOPED] bounds the damage window at A steps)."
 },
 "s8_computational_analysis": {
  "per_step_cost": "Forward O(W_ff + W_pred) EVERY step (residuals are needed to evaluate the gates — audit-verified); band bookkeeping O(d); gated writes theta_t * O(W_pred) expected; optional audit amortized 1/A per step.",
  "hidden_operations": "None beyond registered bookkeeping under the fixed-feature/one-pass architecture. A fully-trainable stacked predictive-coding network would need iterative relaxation (or a backward pass) to settle residuals — that would multiply cost by the iteration count and VOID the advantage (declared condition, flagged by TEAM-H).",
  "baseline_comparison": "vs uncontracted trainer on the SAME predictive weights (1 fwd + full delta every step, ~2 fwd-units): this runs ~ (1 + theta_t)/2 ~= 0.5-0.8x — TEAM-H's ADVANTAGE (~0.65x at typical theta). vs a fully-trainable backprop MLP of equal size (~3 fwd-units/step): cheaper per step, but the fixed-feature map caps achievable quality — stated, not hidden.",
  "fairness_caveat": "The advantage is conditional on the fixed/linear-head one-pass architecture; comparing against backprop on hard tasks understates backprop's fewer-steps advantage, and comparing only per-step costs hides the representation restriction. The honest like-for-like baseline is the fixed-tau gated trainer on the same weights."
 },
 "s9_scaling": {
  "sequence_length": "No temporal state; pure per-example stream.",
  "representation_dimension": "d_l per layer; band state O(d); feature map width free (fixed, so trainable state is W_pred + |Y|*d_L).",
  "concept_count": "One prediction task; regime count unbounded — each new regime re-opens bands automatically via rate control.",
  "dataset_size": "Unbounded streaming; expected writes theta_t * O(W_pred) shrink as contracts tighten on consolidated regimes.",
  "memory_capacity": "2*(W_pred + |Y|*d_L) floats (weights + bands); no episodic memory."
 },
 "s10_falsification": {
  "task": "Stream with abrupt regime changes; verify (i) per-unit violation rates track theta_t, (ii) per-regime error drops faster than a fixed-tau baseline (registered test).",
  "dataset_generation": "Piecewise-stationary synthetic map, 3 regimes x 20k samples, targets through a fixed random feature map.",
  "model_size": "3 layers, d = 64, ~13k predictive weights.",
  "baselines": "Fixed-tau gated trainer (same eta); uncontracted delta trainer; backprop MLP (reference only).",
  "seeds": "10.",
  "compute_measurement": "fwd-units per sample; total fwd-units to target error per regime.",
  "quality_measurement": "Realized violation rate vs theta_t per unit; post-shift steps-to-error-target; band trajectories.",
  "failure_threshold": "Registered: rate control diverges, or no speedup vs fixed-tau.",
  "null_expectation": "On a stationary stream the gated trainer matches the fixed-tau baseline (no advantage); bands sit at the (1-theta_t) quantile and writes converge to the theta_t-fraction."
 },
 "s11_prior_art": {
  "closest_equation_or_algorithm": "Predictive coding with local delta errors (Rao & Ballard, 1999) [high]; Robbins-Monro stochastic quantile estimation for the band loop (Robbins & Monro, 1951) [high]; surprise-gated memory writes in Titans (Behrouz et al., 2024) [medium].",
  "side_by_side": "Rao-Ballard: every sample writes; precision fixed by hand. Titans: surprise-MAGNITUDE gate, hand-set threshold. This: a band whose WIDTH is trained by a violation-rate loop to target theta_t — gate and rate controller are one learned variable.",
  "exact_new_interaction": "Rate-controlled tolerance doubling as the plasticity gate: the learned band simultaneously calibrates sensitivity and allocates the write budget, closing a loop absent from predictive coding and from magnitude-gated memory methods."
 },
 "s12_verdict": "READY_FOR_PROTOTYPE",
 "s12_justification": "The registered fatal flaw — tau drifting to zero (then negative) at convergence, making the gate self-destruct into an always-on noise updater — is repaired by the noise-scale floor with identity preserved [G-PATCH APPLIED]; the layer-implication rule and kappa's units are now registered, and the audited cost is a genuine 0.5-0.8x advantage under the declared one-pass/linear-head condition (TEAM-H: ADVANTAGE ~0.65x). The central claim — event-driven learning with a self-calibrating write gate — is sharply falsifiable on a regime-shift stream at trivial cost. Accepted residual risks (in-band adversarial errors, cold-start slowness) are mitigated and stated."
})

# =====================================================================
# 4) IDEA-0449  Lineage-Committed Memory Lifetimes
# =====================================================================
REC.append({
 "idea_id": "IDEA-0449",
 "name": "Lineage-Committed Memory Lifetimes",
 "developer": "TEAM-DEV-2B",
 "s1_formal_definition": {
  "state": "Base module (parameters theta, trainer inherited UNCHANGED) plus three lineage stores: effector traces E = {(key_k in R^d, strength e_k in [0,1])}; dormant memory M = {(k_m in R^d, v_m in R^d, stats_m)}; plasma set P = {(k_p in R^d, v_p in R^d)}. Commitment heads phi = {(w_L in R^h, b_L in R)} for L in {eff, mem, pla} (w dimensionless, b in cost units).",
  "inputs": "Solved-problem tuples (features z in R^h dimensionless [DEVELOPED: domain id bins, delay-since-last-use stats, stakes, re-derivation cost estimate], solution record (key, value)); downstream state h_down(t) in R^d; demand events (key matches, re-derivation requests, downstream loss readings).",
  "outputs": "Lineage assignment per solved problem; plasma secretion h_down(t) += v_p each step; three-store parallel lookup at inference (effector boost, dormant key probe, plasma already injected).",
  "parameters": "gamma_e in [0,1): effector decay (dimensionless); epsilon in (0,1]: exploration probability [G-PATCH APPLIED]; eta > 0 (1/cost units); delta_m >= 0 migration margin (cost units); D_mig (consecutive stable evaluations, count) [G-PATCH APPLIED]; W_r review window (steps); P_probe (toggle-probe length, steps) [DEVELOPED]; c_p, c_s, c_r >= 0: per-step plasma compute, per-step dormant storage, per-re-derivation costs (cost units; 1 unit = one base-module forward pass).",
  "memory": "Persistent: dormant O(N*d), plasma O(|M_p|*d) with ONGOING per-step compute, effector O(|E|), phi O(3*(h+1)); temporary: probe buffers, outcome logs.",
  "learning_variables": "phi (commitment heads); lineage membership of each record; plasma set composition.",
  "update_variables": "w_L, b_L (descent on realized outcomes [G-PATCH APPLIED]); assignments L*; migrations (dwell-gated); effector decay; plasma retirement.",
  "domains": "Problem/task streams with re-demand; base module any architecture; lifecycle machinery is trainer-external and gradient-free except the tiny head regression."
 },
 "s2_learning_rule": {
  "update_equations": [
   "Assignment: L* = argmax_L (w_L^T z + b_L); with probability epsilon, replace L* by a uniformly drawn lineage   [G-PATCH APPLIED: epsilon-exploration corrects bandit censoring — TEAM-G axis 4: predictors for rarely-chosen lineages were never corrected]",
   "Commitment training on outcome (u_real, L taken, z): w_L <- w_L - eta*(u_real - (w_L^T z + b_L))*z ;  b_L <- b_L - eta*(u_real - (w_L^T z + b_L))   [G-PATCH APPLIED: registered phi <- phi + eta*(realized - predicted)^2 is NOT a descent rule — no grad factor, always-positive magnitude; this is the proper squared-loss gradient step]",
   "Effector decay: e_k(t+1) = gamma_e * e_k(t)   (strength units; dimensionless multiplicative decay)",
   "Plasma secretion: h_down(t) <- h_down(t) + v_p for each plasma record, EVERY step (inference included), at cost c_p*|M_p|   [DEVELOPED: identity secretion g(m_p) = v_p — cheapest faithful reading of the registered h_down += g(m_p)]",
   "Migration: record m migrates to L' = argmax_L (w_L^T z_m + b_L) only if the predicted advantage >= delta_m for D_mig consecutive evaluations   [G-PATCH APPLIED: dwell stops lineage churn — TEAM-G axis 5]",
   "Retirement: plasma record p reverts to dormant if measured downstream benefit over window W_r < c_p * W_r   [DEVELOPED: concrete rule for the registered 'periodic cost-utility review']"
  ],
  "term_by_term_explanation": [
   "u_real per lineage, in cost units [DEVELOPED]: effector = compute saved when the trace is used within its lifetime - decay cost; dormant = re-derivation cost c_r avoided + latency saved on re-activation - c_s * dormant time; plasma = downstream loss reduction ATTRIBUTABLE to secretion (measured by toggle-off A/B probe: disable secretion for P_probe steps, take the loss delta) - c_p * elapsed.",
   "eq1: heads predict NET utility (utility - cost) per lineage; argmax picks the cheapest adequate cost/latency profile; exploration purchases off-policy outcomes so every head gets corrected.",
   "eq2: gradient of the squared regression loss (u_real - u^_L)^2 w.r.t. the linear head is (u_real - u^_L)*(z, 1) — hence the descent form.",
   "eq4: plasma pays per step forever — the expensive lineage; retirement (eq6) is its only brake, now with a measured benefit threshold.",
   "eq5: both the margin delta_m and dwell D_mig must hold, so fluctuating statistics cannot flip a lineage back and forth, paying repeated recompression/secretion costs."
  ],
  "observable_quantities": [
   "z features per solved problem (dimensionless)",
   "Demand events: re-activations, re-derivations (counts)",
   "Downstream loss with/without secretion via toggle probes (loss units)",
   "Elapsed costs c_p, c_s, c_r (cost units)"
  ],
  "learned_quantities": [
   "phi heads (w_L, b_L) — predicted net utility per lineage",
   "Per-record lineage memberships and migrations",
   "Plasma set composition"
  ]
 },
 "s3_algorithm": {
  "pseudocode": [
   "step 1: solve the problem with the base module (unchanged training); log z and the solution record.",
   "step 2: predict u^_L for all three lineages; assign L* with epsilon-exploration; file the record in that store.",
   "step 3 (every step): decay effector strengths; secrete plasma values into h_down; probe dormant keys on demand (hash index, O(1) amortized [DEVELOPED]).",
   "step 4 (on outcome events): compute u_real in cost units; update the taken lineage's head by eq2.",
   "step 5 (periodically): run dwell-gated migration tests; run the W_r retirement review with the toggle-off A/B probe."
  ],
  "on_each_training_example": "Solve (inherited cost) + O(h) head evaluation + O(d) filing; per-step store maintenance O(|E| + |M_p|*d).",
  "changes": "phi on outcomes; memberships on migrations/retirements; effector strengths every step; h_down every step.",
  "unchanged": "Base module theta and its training; dormant records untouched while dormant."
 },
 "s4_knowledge_acquisition": "After the base module solves a problem, the record's feature vector z is scored by three linear heads predicting each lineage's net utility: effector (fast, decaying), dormant memory (cheap, key-indexed), plasma (continuously secreted, paying per step). The best-predicted lineage receives the record; with probability epsilon a different lineage is forced so its outcome is observed, correcting bandit censoring [G-PATCH APPLIED]. As demand events arrive — key matches, re-derivations, downstream loss deltas measured by periodic toggle-off probes — realized net utility is computed in common cost units and regressed into the heads by a proper gradient step [G-PATCH APPLIED]. Dwell-gated migration moves records whose statistics have durably changed [G-PATCH APPLIED]. Each solved problem both stores knowledge and trains the lifecycle predictor.",
 "s5_retention": "All three stores persist with distinct semantics: effectors decay by design toward zero strength; dormant records persist indefinitely at storage cost c_s ~ 0 until a key match reactivates them; plasma records persist only while their measured downstream benefit covers c_p, else retire to dormant. The commitment heads persist and improve with every logged outcome. Migration history is logged per record, so lifecycle state is inspectable and reversible. Nothing decays silently: every transition is an explicit, auditable event with a cost rationale.",
 "s6_generalization": {
  "mechanism": "Key-indexed reactivation generalizes to similar demands: partial key matches reactivate dormant knowledge for related problems. Plasma secretion generalizes continuously: injected values influence downstream computation on novel inputs without any lookup. Effector traces boost responses on recent related problems. The heads generalize the POLICY: features z that predicted re-demand for past problems route new problems to the right cost/latency profile, so the lifecycle policy itself transfers across problems.",
  "synthetic_example": "200-problem stream where 30% of problems re-occur after delays predictable from z. Observable: learned commitments cut total lifecycle cost (storage + compute + re-derivation) by >= 10% versus a single-dormant-store policy, with the plasma set concentrated on high-frequency records."
 },
 "s7_stability": {
  "convergence": "Argued: head regression is online least squares (convergent under decreasing eta_t on stationary demand); the assignment policy converges to the argmax of converged heads. The full loop is a bandit process: convergence requires epsilon-exploration to keep covering all lineages — argued, not proven.",
  "oscillation_divergence": "Lineage churn near decision boundaries is damped by the delta_m margin + D_mig dwell [G-PATCH APPLIED]; secretion addiction is braked by the W_r retirement rule with a measured benefit threshold.",
  "catastrophic_interference": "Records do not overwrite each other; interference appears only as mis-commitment (a record stranded in the wrong lineage), which dwell-gated migration corrects once fresh demand evidence accumulates.",
  "initialization_sensitivity": "Uninformed heads give near-uniform assignments; epsilon-exploration bootstraps all three heads; early mistakes are recoverable through migration.",
  "numerical_stability": "All utilities and costs in one declared unit (one base forward pass); eta small; no products of unbounded signals; toggle probes bounded in length.",
  "noise_sensitivity": "Toggle-off probes and demand events are noisy; retirement decisions use EWMA over the W_r window [DEVELOPED]; epsilon-exploration adds variance by design (its cost is accounted in the falsification test)."
 },
 "s8_computational_analysis": {
  "per_step_cost": "Per solved problem: O(h) head evaluation + O(d) filing. Per step: effector decay O(|E|); plasma secretion O(|M_p|*d) — the expensive lineage pays EVERY step, inference included; dormant probe O(log N) on demand. Commitment training: O(h) per outcome (linear heads: the registry's omitted backward is now registered and is trivial — TEAM-H OVERTURNED the omitted-gradient claim).",
  "hidden_operations": "(1) the commitment-head gradient step per outcome, omitted by the registry; (2) toggle-off A/B probes: P_probe steps of deliberately degraded downstream performance every W_r; (3) epsilon-exploration outcomes on lineages predicted worse — paid by design; (4) migration/retirement bookkeeping.",
  "baseline_comparison": "vs plain model + single dormant store (1 fwd + 1 bwd per step, no per-step secretion): 1.3-2.0x overhead (TEAM-H: DISADVANTAGE). The registered claim is TOTAL LIFECYCLE cost (storage + compute + re-derivation), which wins only if demand is predictable enough that effector/plasma savings exceed their bills including exploration and probes.",
  "fairness_caveat": "Step-cost vs SGD is the wrong axis for the registered claim, but the >= 10% lifecycle-savings bar must be met INCLUDING exploration and probe costs — both easy to understate; the 'three cheap lookups' inference framing hides the permanent plasma bill (flagged by TEAM-H)."
 },
 "s9_scaling": {
  "sequence_length": "Stream of problems with interleaved demand events; no sequence model.",
  "representation_dimension": "Records d-dimensional; features h = 16; heads O(3h).",
  "concept_count": "Three lineage profiles; per-record statistics unbounded; lifecycle policy shared across all records.",
  "dataset_size": "200-100k problem streams; stores grow with N; plasma compute grows with |M_p| demand.",
  "memory_capacity": "Dormant O(N*d) cheap; plasma O(|M_p|*d) storage PLUS O(|M_p|*d) compute per step — plasma capacity is bought with ongoing compute; effector O(|E|)."
 },
 "s10_falsification": {
  "task": "Simulated 200-problem stream with known re-demand statistics; compare total lifecycle cost of learned commitment vs fixed single-store policies (registered test).",
  "dataset_generation": "Re-exposure delays drawn per domain and predictable from z; re-derivation cost c_r varied over 1-20 cost units.",
  "model_size": "Linear heads, h = 16; <= 200 records.",
  "baselines": "All-dormant single store; all-plasma; oracle commitment with true demand probabilities (upper bound).",
  "seeds": "20 demand-stream draws.",
  "compute_measurement": "Total cost units: storage + compute + re-derivations + exploration + probes.",
  "quality_measurement": "Cost ratio vs baselines; fraction of records placed in the oracle-correct lineage; migration/churn counts.",
  "failure_threshold": "Registered: learned commitment must reduce total cost >= 10% vs the single-store policy, else lifecycle learning is not earning its complexity.",
  "null_expectation": "If demand is unpredictable from z, heads converge to lineage-agnostic averages, assignment approaches random, and cost matches the all-dormant baseline minus exploration/probe overhead."
 },
 "s11_prior_art": {
  "closest_equation_or_algorithm": "Prioritized experience replay (Schaul et al., 2016) [high]: one store, one learned sampling priority (TD error). Complementary Learning Systems (McClelland et al., 1995) [high]: fixed fast/slow store roles. Generative replay (Shin et al., 2017) [high].",
  "side_by_side": "PER: sampling priority only, store mechanics fixed. CLS: store roles assigned globally by hand. This: three stores with different COST/LATENCY mechanics; each record's placement is predicted per-record from features, revised by dwell-gated migration, with the placement policy trained on realized cost outcomes.",
  "exact_new_interaction": "Cost-profiled lifecycle commitment: the learned variable is a record's compute-vs-latency contract — including an always-paying secretion lineage; migration between contracts is learned from measured costs."
 },
 "s12_verdict": "MATHEMATICAL_REVISION_REQUIRED",
 "s12_justification": "The three G patches — a proper gradient rule for phi, epsilon-exploration against bandit censoring, and migration dwell — restore a learnable, churn-resistant lifecycle mechanism with identity intact, and the commitment-head backward is now honestly costed [G-PATCH APPLIED]. Remaining revisions before prototyping: realized utility requires the toggle-off attribution probe [DEVELOPED], which adds budgeted but previously unbudgeted degraded-performance windows; and the audited 1.3-2.0x step overhead (TEAM-H: DISADVANTAGE) leaves the registered >= 10% lifecycle-savings claim unresolved until the 200-problem simulation passes. The mechanism's value hinges exactly on what the falsification test measures: re-demand predictability from z."
})

# =====================================================================
# 5) IDEA-0450  Regulatory T-Cell Interference Suppression
# =====================================================================
REC.append({
 "idea_id": "IDEA-0450",
 "name": "Regulatory T-Cell Interference Suppression",
 "developer": "TEAM-DEV-2B",
 "s1_formal_definition": {
  "state": "Learner parameters theta in R^n (parameter units; standard trainer, unchanged); suppressor bank {(w_k >= 0 [log-odds per unit cosine], p_k in R^r unit-norm projected prototype)}_{k=1..K}; shared FIXED random projection R in R^(r x n), r << n (dimensionless; Johnson-Lindenstrauss compression [DEVELOPED]); running old-task reference loss on probe batch B_old (loss units).",
  "inputs": "New-task training batches B_new; old-task probe batch B_old (512 samples per interval, 128-sample per-step variant); task context.",
  "outputs": "Gated update g' applied to theta; suppressor diagnostics (which suppressors fired, at what alignment); old-task accuracy traces.",
  "parameters": "eta_w > 0 (log-odds per loss unit); lambda in (0,1): per-interval decay of false-blocking suppressors (dimensionless) [G-PATCH APPLIED]; Delta_min >= 0: interference threshold (loss units); beta in (0,1): prototype refresh rate; b_0 >= 0: gate offset (dimensionless); w_min > 0: removal floor; I_probe: probe interval (steps); merge threshold 0.95 (dimensionless cosine).",
  "memory": "Persistent: theta (n values) + bank O(K*(r+1)); temporary: per-step probe losses, damage buffers O(|B_old|).",
  "learning_variables": "The suppressor bank (w_k, p_k, K) — the suppression repertoire is the learned variable, grown from interference events.",
  "update_variables": "w_k (event growth + interval precision decay), p_k (creation/expansion/merge), K (birth/death).",
  "domains": "Supervised continual learning; suppression acts on training-time gradient updates only; inference forward pass untouched."
 },
 "s2_learning_rule": {
  "update_equations": [
   "Base gradient: g = grad_theta L_new(B_new) (parameter-update units; standard backprop, unchanged).",
   "Gate: g' = g * prod_{k=1..K} (1 - sigma_k),  sigma_k = sigmoid(w_k * max(0, cos(R g, p_k)) - b_0) in (0,1)   [G-PATCH APPLIED: PRODUCT aggregation replaces the registered sum g' = g*(1 - sum_k sigma), which goes NEGATIVE under overlapping suppressors (sum sigma_k > 1) and REVERSES the update — worse than blocking]",
   "Interference event [DEVELOPED: counterfactual detection so prevention precedes damage]: Delta_L_old = L_{B_old}(theta + g) - L_{B_old}(theta), evaluated WITHOUT committing g (1 extra probe forward per step; L_{B_old}(theta) cached from the previous step); event fires if Delta_L_old > Delta_min.",
   "Create/expand: on event, damage direction g^_proj = ( <g, g^_old> / ||g^_old||^2 ) * g^_old, with g^_old = grad_theta L_old(theta) from one probe backward   [G-PATCH APPLIED: the registered prototype credited the FULL update direction, which self-blocks legitimate new-task learning (TEAM-G axis 6); only the old-task-damage component is stored]. If cos(R g^_proj, p_k) > 0.95 for some k: p_k <- normalize((1-beta)*p_k + beta*R g^_proj), w_k <- w_k + eta_w * Delta_L_old; else spawn suppressor (p = normalize(R g^_proj), w = eta_w * Delta_L_old).",
   "Precision decay per interval: if suppressor k fired (sigma_k > 0.5) but the gated-vs-ungated comparison on B_old shows no damage reduction, w_k <- (1 - lambda)*w_k   [G-PATCH APPLIED: prevents the registered immunodeficiency absorbing state — all plasticity blocked]; delete if w_k < w_min.",
   "Consolidation: if cos(p_k, p_l) > 0.95: p_k <- normalize(p_k + p_l), w_k <- w_k + w_l, delete l."
  ],
  "term_by_term_explanation": [
   "eq2: product of independent attenuations keeps the gate in (0,1) — g' is never reversed, only scaled down; max(0, cos) makes the gate respond ONLY to damage-aligned directions, so orthogonal new-task learning passes with gate ~ 1.",
   "eq3: the event measures the damage the RAW update would cause on the old task; gating then prevents it, matching the registered prose 'attenuating self-reactive updates before they do damage'.",
   "eq4: the projection coefficient <g, g^_old>/||g^_old||^2 is dimensionless (param * loss/param over loss^2/param^2), so g^_proj has parameter-update units like g — a rank-1 shield along the actual old-task damage direction.",
   "eq5: suppressors that block without benefit decay and die; suppressors that prove useful persist — a precision loop over the repertoire.",
   "eq6: near-duplicate prototypes consolidate (clonal shrinkage), bounding K growth."
  ],
  "observable_quantities": [
   "g, g' (parameter-update units)",
   "Delta_L_old per step (loss units)",
   "g^_old from probe backward (loss/parameter units)",
   "sigma_k responses and firing counts"
  ],
  "learned_quantities": [
   "Suppressor bank: weights w_k, prototypes p_k, population size K — learned from interference events"
  ]
 },
 "s3_algorithm": {
  "pseudocode": [
   "step 1: compute g on the new batch (standard backprop; unchanged).",
   "step 2: project g via R; evaluate all K suppressor responses (O(K*r)); form g' by the product gate.",
   "step 3: counterfactual probe: evaluate L_{B_old}(theta + g) without committing (1 extra forward); compare to cached L_{B_old}(theta).",
   "step 4: if event: one probe backward gives g^_old; create/expand the suppressor with the projected damage direction; then apply g' to theta.",
   "step 5: every I_probe steps: precision test (gated vs ungated gradient applied on B_old — 2 gradient applications + 2 loss evals); decay false blockers; merge near-duplicate prototypes."
  ],
  "on_each_training_example": "1 fwd + 1 bwd on the new batch (unchanged) + O(K*r) gate + 1 probe forward per step + occasional probe backward (events) and bank updates.",
  "changes": "The bank only on events and interval reviews; theta via gated updates.",
  "unchanged": "Base architecture, forward pass, inference; the new-task gradient direction (only its magnitude along damage directions is attenuated)."
 },
 "s4_knowledge_acquisition": "While the learner trains normally by backprop, every update is counterfactually evaluated on a fixed old-task probe batch. A projected rise in old-task loss beyond Delta_min is an interference event: the update's component parallel to the old-task gradient — the actual damage direction — is projected out and stored as a new suppressor prototype, or expands an existing prototype aligned above 0.95. From then on, any incoming update aligned with that damage direction is multiplicatively attenuated before it reaches theta, while orthogonal components — including legitimate new-task learning — pass with gate near one. Repeated events strengthen a suppressor; precision tests decay suppressors that block without benefit. The repertoire grows from damage history itself, not from a preset penalty.",
 "s5_retention": "What persists is the suppressor bank: unit-norm projected prototypes with nonnegative weights, plus the shared projection R. Each mastered competency accrues shields that persist across tasks at O(K*r) memory. Redundant shields merge; false-blocking shields decay and die, so the bank tracks currently threatening directions rather than accumulating scar tissue. The base learner's weights persist exactly as in ordinary training. Suppression affects only training-time updates; at inference the forward pass is untouched.",
 "s6_generalization": {
  "mechanism": "Suppressors operate in update-space, so a shield built around one competency's damage direction attenuates ANY gradient with similar alignment — including damage to old skills induced while learning new, overlapping material. Because only the old-task-damage component is stored, shields are specific: new-task directions orthogonal to old-task gradients are untouched, which is what prevents self-blocking. As the bank grows, overlapping shields consolidate into broader region coverage; cross-task shield transfer is the observable generalization signal.",
  "synthetic_example": "Permuted-MNIST pairs: task A mastered, then task B trained with gating active. Observable: old-task accuracy drop reduced >= 20% relative to EWC at equal probe budget, gate activity concentrated on damage-aligned steps, and new-task accuracy within 1% of ungated training."
 },
 "s7_stability": {
  "convergence": "Argued for the bank: w_k growth is bounded by event frequency x Delta_L_old, precision decay bounds the lifetime of useless suppressors, and merges cap K; the base learner is standard SGD with a gate in (0,1), so every gated update remains a descent direction — the gate cannot invert learning [G-PATCH APPLIED]. Joint convergence not proven.",
  "oscillation_divergence": "The gate cannot exceed 1, so no reversal; blocking/learning oscillation is damped by lambda-decay; a too-low Delta_min would spawn noise suppressors, which the precision decay then removes (false blockers die).",
  "catastrophic_interference": "The mechanism's purpose: interference events are converted into persistent shields. Residual interference occurs for damage directions that drift away from stored prototypes (covered only within cosine width); rank-1 shields may need several events to tile a damage region.",
  "initialization_sensitivity": "Empty bank = naive SGD at start; the bank builds from the first events; no initialization sensitivity beyond ordinary SGD.",
  "numerical_stability": "sigma_k in (0,1) bounded; prototypes unit-norm; R fixed at start; cosines well-defined via normalization; Delta_L_old bounded by the probe batch; no unbounded products.",
  "noise_sensitivity": "Per-step Delta_L_old on 128 probes is noisy; events are thresholded at Delta_min with margin; interval precision tests use the full 512 batch to avoid decaying on noise [DEVELOPED]."
 },
 "s8_computational_analysis": {
  "per_step_cost": "New-task training unchanged: 1 fwd + 1 bwd, O(W); gate O(K*r); per-step counterfactual probe forward O(|B_old| * W); per-event probe backward for g^_old; per-interval precision test: 2 gradient applications + 2 loss evals on B_old, amortized 1/I_probe.",
  "hidden_operations": "(1) the per-step probe forward (the registry budgeted probes per INTERVAL only; per-step counterfactual attribution is tighter and now costed); (2) the probe backward per event — REQUIRED by the projection repair [G-PATCH APPLIED] to obtain g^_old; (3) bank bookkeeping (create/merge/decay); (4) the R projection's one-time O(r*n) storage.",
  "baseline_comparison": "vs naive SGD fine-tuning (1 fwd + 1 bwd, no protection): 1.1-1.3x, pure overhead (TEAM-H: DISADVANTAGE). vs EWC: similar magnitude plus probes, but no Fisher estimation pass. vs a replay baseline of comparable protection (~2x per step): 0.8-1.0x. The registered 'O(K*h) + probes, otherwise unchanged' story omitted the per-event backward and the per-step probe.",
  "fairness_caveat": "Protection value must be compared at EQUAL probe budget against EWC/GEM (registered test); a replay baseline carries its own memory traffic — raw step-cost comparison flatters the bank, accuracy-only comparison flatters replay."
 },
 "s9_scaling": {
  "sequence_length": "Task stream; suppression is per-step, no temporal model.",
  "representation_dimension": "Prototypes r = 256 via random projection (exact O(K*n) prototypes feasible only for small n in the falsification test) [DEVELOPED].",
  "concept_count": "K suppressors grows with distinct damage directions; merges consolidate, precision decay prunes — K stays bounded in practice.",
  "dataset_size": "Task-stream length unbounded; bank O(K*r) bounded by decay + merge.",
  "memory_capacity": "theta (n) + bank O(K*r) + one-time O(r*n) projection; probe batches temporary."
 },
 "s10_falsification": {
  "task": "Permuted-MNIST pairs (registered): master task A, train task B with suppression; measure retention and new-task learning.",
  "dataset_generation": "Standard MNIST with fixed random pixel permutations per task.",
  "model_size": "2-layer MLP, 100 units, ~100k params; bank K <= 50, r = 256.",
  "baselines": "EWC (tuned lambda) and naive SGD at equal probe budget; GEM if implementable in-budget [medium confidence].",
  "seeds": "10 task-pair draws.",
  "compute_measurement": "fwd/bwd units per step including probes; probe budget matched across methods.",
  "quality_measurement": "Old-task accuracy drop after B; new-task accuracy; gate coverage; bank growth/decay trace.",
  "failure_threshold": "Registered: suppressors must cut the old-task accuracy drop by >= 20% RELATIVE to EWC, else learned suppression is not better than the fixed penalty.",
  "null_expectation": "If learned suppression is worthless, retention equals naive SGD, gate activity correlates with gradient NORM rather than damage, and false-positive decay empties the bank."
 },
 "s11_prior_art": {
  "closest_equation_or_algorithm": "Gradient Episodic Memory (Lopez-Paz & Ranzato, 2017) [high]: hard projection using stored old-task gradients; EWC (Kirkpatrick et al., 2017) [high]: fixed Fisher penalty. A learned POPULATION of damage detectors with birth/expansion/decay: none I can confidently name — uncertain.",
  "side_by_side": "GEM: hard projection from stored old-task gradients. EWC: fixed penalty set BEFORE interference. This: soft multiplicative gate from a detector population CREATED BY interference events, grown, consolidated, pruned by measured damage.",
  "exact_new_interaction": "Damage-event-driven repertoire dynamics — birth from projected damage directions, clonal expansion, merge consolidation, precision decay on false blocks — no named prior learns its protection structure from observed damage."
 },
 "s12_verdict": "MATHEMATICAL_REVISION_REQUIRED",
 "s12_justification": "The two registered math defects are repaired with identity intact — product gate (no gradient inversion under overlapping suppressors) and projected damage prototypes (no self-blocking of legitimate new-task learning) — plus precision decay against the registered over-suppression absorbing state [G-PATCH APPLIED]. Remaining revisions before prototyping: the per-step probe forward and per-event probe backward are now mandatory costs the registered claim ignored; rank-1 shields' coverage of multi-directional damage regions is unvalidated; and the registered >= 20%-relative-to-EWC bar is aggressive. Prototype only after the falsification test passes at equal probe budget."
})

# ---------------------------------------------------------------------
# Validation and write
# ---------------------------------------------------------------------
ALLOWED = {"READY_FOR_PROTOTYPE", "MATHEMATICAL_REVISION_REQUIRED", "PRIOR_ART_COLLISION", "EXCLUSION_CONFLICT", "REJECTED"}
SECTIONS = ["s1_formal_definition","s2_learning_rule","s3_algorithm","s4_knowledge_acquisition","s5_retention","s6_generalization","s7_stability","s8_computational_analysis","s9_scaling","s10_falsification","s11_prior_art","s12_verdict"]

def wc(s): return len(s.split())

errors, warnings = [], []
os.makedirs("data", exist_ok=True)
os.makedirs("AGENT_REPORTS", exist_ok=True)
with open(OUT_JSONL, "w", encoding="utf-8") as f:
    for r in REC:
        missing = [s for s in SECTIONS if s not in r]
        if missing: errors.append(f"{r['idea_id']}: missing sections {missing}")
        if r["s12_verdict"] not in ALLOWED: errors.append(f"{r['idea_id']}: bad verdict")
        f.write(json.dumps(r, ensure_ascii=False) + "\n")

# word-budget checks
BUDGETS = [("s4", 120), ("s5", 120), ("s6", 120), ("s10", 130), ("s11", 110)]
for r in REC:
    counts = {
      "s4": wc(r["s4_knowledge_acquisition"]),
      "s5": wc(r["s5_retention"]),
      "s6": wc(r["s6_generalization"]["mechanism"]) + wc(r["s6_generalization"]["synthetic_example"]),
      "s10": sum(wc(v) for v in r["s10_falsification"].values()),
      "s11": sum(wc(v) for v in r["s11_prior_art"].values()),
      "s12": wc(r["s12_justification"]),
    }
    print(f"{r['idea_id']}: word counts {counts} | verdict {r['s12_verdict']}")
    for k, lim in BUDGETS:
        if counts[k] > lim: warnings.append(f"{r['idea_id']} s{k} = {counts[k]} > {lim}")
    if counts["s12"] > 130: warnings.append(f"{r['idea_id']} s12 too long")

# reload validation
with open(OUT_JSONL, encoding="utf-8") as f:
    lines = [json.loads(l) for l in f]
assert len(lines) == 5, f"expected 5 records, got {len(lines)}"
for l in lines:
    assert all(s in l for s in SECTIONS), f"{l['idea_id']} incomplete"
    assert l["s12_verdict"] in ALLOWED

print()
if errors:
    print("ERRORS:"); [print(" -", e) for e in errors]; sys.exit(1)
if warnings:
    print("WARNINGS:"); [print(" -", w) for w in warnings]
else:
    print("All word budgets OK.")
print(f"Wrote {len(lines)} records -> {OUT_JSONL}")
