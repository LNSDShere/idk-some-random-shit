#!/usr/bin/env python3
# TEAM-DEV-1a: develop 5 Top-30 candidates per TOP30_DEV_SPEC.md 12-section schema.
# Inputs used directly: data/top30_dev_1_input.jsonl (records 1-5),
# data/math_adversary.json (TEAM-G), data/cost_analysis.json (TEAM-H).
import json, os

OUT = os.path.join(os.path.dirname(__file__), "..", "data", "top30_dev_1a.jsonl")

R1 = {
  "idea_id": "IDEA-0129",
  "name": "Known-Item Suppressed Delta Writes",
  "developer": "TEAM-DEV-1a",
  "s1_formal_definition": {
    "state": "M_t in R^{dv x dk} association matrix (dv = value dim, dk = key dim); theta_t in [theta_min, theta_max] = [0.05, 0.60] adaptive write threshold, dimensionless (acts on relative error); window counters (n_open, n_tot) in N^2 for gate-open statistics.",
    "inputs": "Online stream of key-value pairs (k_t, v_t), k_t in R^{dk}, v_t in R^{dv}, ||k_t||_2 > 0; no labels beyond the values themselves.",
    "outputs": "Readout vhat_t = M_t k_t in R^{dv}; per-step write-branch decision b_t in {full, refresh}.",
    "parameters": "eta in (0,1) full-write rate (dimensionless); gamma in (0,1) refresh rate, gamma << eta (dimensionless, [DEVELOPED] declared so the branch gain is dimensionless, closing G's dimensional note); rho* in (0,1) target gate-open fraction (write budget); W = 256 window length in steps; theta_min, theta_max clamp bounds; eps_v = 1e-6 value-norm floor; eps_k = 1e-8 key-norm-squared floor.",
    "memory": "Persistent: M (dv*dk floats, or dv*r + r*dk at rank r) + theta (1 float). Temporary: readout/error buffer e_t in R^{dv}; two integer counters.",
    "learning_variables": "theta_t (the learned scalar write-budget policy); M_t (learned by delta rule).",
    "update_variables": "M_{t+1} = M_t + branch-scaled outer product (eqs. 3-4); theta_{t+1} = clamped scalar SA step (eq. 6).",
    "domains": "Relative error rho_t = ||e_t||_2 / max(||v_t||_2, eps_v) in [0, inf); k_t, v_t bounded real vectors."
  },
  "s2_learning_rule": {
    "update_equations": [
      "e_t = v_t - M_t k_t   [read; e_t in R^{dv}]",
      "[G-PATCH APPLIED] rho_t = ||e_t||_2 / max(||v_t||_2, eps_v)   [relative readout error, dimensionless; replaces the registered raw gate ||e|| > theta that conflated novelty with value magnitude]",
      "if rho_t > theta_t:  M_{t+1} = M_t + eta * (e_t k_t^T) / max(||k_t||_2^2, eps_k)   [full write; [DEVELOPED] ||k||^2 normalization makes eta dimensionless and the step scale-invariant]",
      "else:  M_{t+1} = M_t + gamma * (1 - rho_t/theta_t) * (e_t k_t^T) / max(||k_t||_2^2, eps_k)   [refresh write; gain in [0,1) vanishes as rho -> 0 (G axis 6 mitigated); TEAM-H: still a full O(dv*dk) rank-1 write EVERY step]",
      "[DEVELOPED] load_t = n_open / W, n_open = #{s in [t-W+1, t]: rho_s > theta_s}   [defines the registry's undefined 'load' as trailing-window gate-open fraction, maintained by O(1) counters]",
      "[G-PATCH APPLIED] theta_{t+1} = clamp(theta_t + eta_theta,t * (load_t - rho*), theta_min, theta_max), eta_theta,t = eta_theta,0 / (1 + t/tau)   [clamps stop the proven random-walk drift; [DEVELOPED] eta_theta,0 = 0.05, tau = 10^4]"
    ],
    "term_by_term_explanation": [
      "eq1: readout error from the current pair only - G axis 3: signal accessibility clean, no future data or true loss needed.",
      "eq2: scale-normalized gate separates item novelty from value magnitude; theta becomes dimensionless and transferable across regimes (G decisive item 3 patched).",
      "eq3: full write for unknown/drifted items; contraction factor (1 - eta) along k_t for fixed theta (G axis 4).",
      "eq4: refresh write for known items; gain (1 - rho/theta) in [0,1) vanishes as rho -> 0, so perfectly known items receive zero pressure. TEAM-H override: this is still a full O(dv*dk) write every step - the registered write-sparing claim does not exist; the surviving claim is interference reduction only.",
      "eq5: load = realized gate-open fraction; rho* is the learned write-budget target. O(1) counters replace G's unbudgeted error-histogram telemetry.",
      "eq6: theta is scalar stochastic approximation driving open-rate to rho*; clamps + decaying step give bounded, non-divergent adaptation (kills G's decisive random-walk drift)."
    ],
    "observable_quantities": ["e_t, rho_t, b_t (own gate decision), window counters - all computable from the current pair; no future data, no mechanism-internal ground truth (G axis 3 clean)."],
    "learned_quantities": ["M_t (association content, delta rule)", "theta_t (write-budget policy, scalar SA on gate statistics)"]
  },
  "s3_algorithm": {
    "pseudocode": [
      "step 1: Read e <- v - M k (O(dv*dk)); compute rho = ||e||/max(||v||, eps_v).",
      "step 2: Gate: b <- (rho > theta).",
      "step 3: Write: M <- M + [eta if b else gamma*(1 - rho/theta)] * e k^T / max(||k||^2, eps_k)  (O(dv*dk) on BOTH branches).",
      "step 4: Bookkeeping: n_open += b; n_tot += 1; if n_tot = W: load <- n_open/W, reset counters.",
      "step 5: Threshold: theta <- clamp(theta + eta_theta,t*(load - rho*), theta_min, theta_max)."
    ],
    "on_each_training_example": "one read O(dv*dk) + one write O(dv*dk) (either branch) + O(dv) norms + O(1) bookkeeping; no backward pass (H verified: the delta rule IS the closed-form gradient of the linear readout loss; theta adapts by scalar SA on counters).",
    "changes": "M every step (eta- or gamma-scaled); theta at window boundaries; nothing else.",
    "unchanged": "eta, gamma, rho*, W, clamps, floors - fixed hyperparameters."
  },
  "s4_knowledge_acquisition": "A new pair becomes knowledge via read-gate-write: the readout error against M is the novelty signal. Unknown items yield large error rho, open the gate, and take the full eta-scaled write storing it. Known items yield small rho and take only the gamma-scaled refresh, whose gain (1 - rho/theta) decays to zero as the item becomes exactly known - repeated presentations stop grinding stored columns, cutting delta memories' interference source at its origin. The threshold theta is learned: it rises when the realized open fraction load exceeds the write budget rho*, falls below it otherwise, so capacity pressure tightens the notion of 'known'. No backward pass: the delta rule is the exact readout-loss gradient; theta adapts by scalar stochastic approximation.",
  "s5_retention": "What persists: the full association matrix M, the threshold theta, and nothing else. After a sequence ends, every stored pair stays addressable by its key with one matrix-vector read; known items have stopped receiving overwrite pressure, so their columns are not ground down by repetition - the retention gain the mechanism claims. Imperfectly-known items still receive gamma-scaled refresh writes (G axis-6 caveat: pressure is reduced, not removed), so drift is corrected slowly rather than blocked. The learned threshold persists as a capacity policy: a later stream with different repetition structure reuses it instead of re-learning write discipline. No replay, no secondary store, no retraining at inference.",
  "s6_generalization": {
    "mechanism": "Two layers generalize. Error-based novelty: inputs predictable from stored associations produce small relative error and skip the full write, so the policy treats predictable composites as known. The threshold transfers across capacity regimes because the gate acts on relative error rho = ||e||/||v||, scale-invariant - G's required normalization is what makes the registered transfer claim coherent. The refresh branch re-converges drifted items with vanishing gain. What never generalizes: unstored associations stay absent.",
    "synthetic_example": "dk = dv = 256; 5,000 repeated background pairs plus 500 novelties, half composites (k_new = (k_1+k_2)/2, v_new analogous). Observable generalization: composite novelties take refresh writes while orthogonal novelties open the gate - a measurable write-rate separation."
  },
  "s7_stability": {
    "convergence": "Argued, not proven jointly. For fixed theta, both branches contract the error component along k_t: the full write multiplies it by (1 - eta), the refresh by (1 - gamma*(1 - rho/theta)); with eta < 1, gamma < 1 the M-loop is a contraction (G axis 4: conditions satisfiable). The theta loop is projected scalar SA with decaying step (Robbins-Siegmund conditions): bounded, asymptotically stagnant; no joint M-theta proof.",
    "oscillation_divergence": "G's decisive random-walk drift of the unclamped integrator is removed by clamps + decaying step; residual behavior is bounded hunting of theta around the rho* indifference point. Under nonstationary load, known/unknown classifications can flip (registered failure mode) - bounded oscillation, not divergence.",
    "catastrophic_interference": "Reduced, not removed (G axis 6): refresh writes still perturb other keys' stored columns by gamma-scaled amounts; bounded by gamma << eta and vanishing as rho -> 0.",
    "initialization_sensitivity": "M0 = 0, theta0 = 0.30 (mid-clamp); rho* is the sensitive choice: too small degenerates toward ungated DeltaNet, too large freezes corrections - clamps bound both extremes.",
    "numerical_stability": "Norm floors eps_v, eps_k prevent division blowups; inputs pre-normalized to bounded norms.",
    "noise_sensitivity": "Value noise inflates rho -> more full writes; the budget loop then raises theta - a stabilizing negative feedback. O(1) counters (replacing G's unbudgeted histogram) keep telemetry cost fixed."
  },
  "s8_computational_analysis": {
    "per_step_cost": "Read e = v - M k: O(dv*dk) MACs every step (O(dv*r + r*dk) low-rank) - unconditional, since the gate signal IS the read error (TEAM-H). Gate check O(dv). Write: O(dv*dk) on BOTH branches (H's override). Counters + theta O(1). [DEVELOPED] ||k||^2 normalization adds O(dk). Memory traffic: M read + M write, O(dv*dk) words/step.",
    "hidden_operations": "G: 'load' was undefined and the error-histogram telemetry unbudgeted -> defined as O(1) window counters (eq. 5). H: the else-branch is a full rank-1 write -> the registered claim 'write the same order only when the gate opens' is OVERTURNED; parity with plain delta memory. [DEVELOPED] ||k||^2 write normalization was missing.",
    "baseline_comparison": "vs plain delta-rule associative memory of the same size trained online (its conventional trainer IS the delta rule; backprop does not apply to opaque-address stores - H): 1 read + 1 write O(dv*dk) per presentation. Multiplier 1.0-1.1x (H: PARITY). Reference GD architecture: 2-layer MLP with ~dv*dk parameters, Adam - its backprop costs ~3x a forward pass per step, a different regime reported only for reference.",
    "fairness_caveat": "The mechanism's claimed benefit is retention/interference, not compute: at parity MACs the comparison is fair only at equal steps and equal wall-clock. Low-rank r reduces candidate and baseline identically, so no asymptotic edge may be claimed from r."
  },
  "s9_scaling": {
    "sequence_length": "Unbounded online stream; theta telemetry uses trailing window W = 256 steps; M quality degrades as distinct stored items accumulate.",
    "representation_dimension": "dk, dv up to ~4096 dense (M: 64 MB fp32 at 4096^2); rank-r factorization scales as 2*d*r.",
    "concept_count": "Linear associative capacity ~ dk near-orthogonal keys (classical outer-product result, argued not re-proven); the gate reallocates writes toward acquisition, it does not raise capacity.",
    "dataset_size": "Streaming; effective full-write count ~ rho* * T by budget.",
    "memory_capacity": "Persistent M (dv*dk floats, or 2*d*r low-rank) + theta; transient O(dv)."
  },
  "s10_falsification": {
    "task": "Streaming paired-associate recall: 90% repeated pairs, 10% novel, 200k steps.",
    "dataset_generation": "k, v ~ N(0, I_256); the first 5k pairs form the retention set.",
    "model_size": "M in R^{256x256}: 65,536 params.",
    "baselines": "Ungated delta memory; DeltaNet-style learned magnitude gate; 2-layer MLP 256-256-256 (~131k params, Adam) as conventional-GD reference.",
    "seeds": "10.",
    "compute_measurement": "MACs + wall-clock per step; equal steps for all arms.",
    "quality_measurement": "MSE on the 5k early retention pairs at 100k and 200k steps.",
    "failure_threshold": "Gated version must cut early-pair MSE by >=10% vs ungated delta at equal MACs; else gating adds nothing.",
    "null_expectation": "Both branches write and long-run fixed points coincide, so expect <=3% MSE difference; a win must come from reduced refresh interference - the null says it is absent."
  },
  "s11_prior_art": {
    "closest_equation_or_algorithm": "DeltaNet (Schlag, Irie & Schmidhuber, 2021; high confidence): delta rule with learned per-step magnitude gate beta_t in [0,1]: M <- M + beta_t * e k^T. Delta rule: Widrow-Hoff 1960; Kohonen associative memories (high confidence).",
    "side_by_side": "DeltaNet: continuous trained magnitude gate every step. Ours: binary branch on relative error rho vs learned theta; refresh gain (1 - rho/theta) is a fixed error function, not trained; theta is trained on the gate's own opening statistics toward budget rho*.",
    "exact_new_interaction": "The gate adapts to its own firing frequency (gate stats -> threshold -> gate): a closed self-regulating write budget; DeltaNet's gates see only task gradient. No other named method with this interaction found."
  },
  "s12_verdict": "READY_FOR_PROTOTYPE",
  "s12_justification": "All three TEAM-G required repairs (clamp the theta integrator, define 'load', scale-normalize the gate) are <=3-line identity-preserving patches, applied above with mechanism identity intact. TEAM-H's parity finding overturns the write-sparing efficiency claim but not the mechanism: the acquisition-policy hypothesis (gated writes improve retention at equal compute) stands, and the registered falsification test already compares at equal compute. Prototype, with the efficiency claim re-scoped to interference reduction."
}

R2 = {
  "idea_id": "IDEA-0183",
  "name": "Prototype-Plus-Error-Archetype Codes",
  "developer": "TEAM-DEV-1a",
  "s1_formal_definition": {
    "state": "Classes c in {1..C}; per class: prototype p_c in R^d; archetype list {(a_{c,k} in R^d, n_{c,k} in N count, s_{c,k} in N successes), k = 1..A_c}; lifecycle state in {candidate, active, archived}. Fixed embedding phi: R^{din} -> R^d ([DEVELOPED] declared random projection, fixed seed - no pretrained weights, keeping exclusion (f) clean).",
    "inputs": "Supervised stream (x_t, y_t), x_t in R^{din}, y_t in {1..C}.",
    "outputs": "Predicted label chat_t; per-event correction decision (which archetype applied, or none).",
    "parameters": "Promotion threshold tau = 0.7; confidence delta = 0.05; min count n_min = 5; demotion threshold tau_low = tau/2; budget A_max = 16 per class; merge similarity sigma_m = 0.5 (multiples of theta_c); validation window W_v = 64 per class; rollback margin eps_v = 0.02; prototype rate eta_p = 0.001; tolerance theta_c in R_+ per class ([DEVELOPED] 75th percentile of intra-class residual norms over a trailing 512-event window, clamped).",
    "memory": "Persistent: prototypes C*d, archetypes <= C*A_max*d sparse, Beta counts 2*C*A_max. Temporary: residual buffer e_t in R^d; per-class validation ring buffers of last W_v (phi(x), y) pairs, C*W_v*(d+1) floats ([DEVELOPED], costed).",
    "learning_variables": "p_c (running mean); a_{c,k}; Beta counts (s_{c,k}, n_{c,k}).",
    "update_variables": "Prototype mean update (eq. 8); archetype creation / merge / promotion / demotion (eqs. 5-7).",
    "domains": "Matching AND correction act in the same embedding space R^d (resolves G requirement 3): e_t = phi(x_t) - p_{c_t}; corrections add to phi(x) before decoding."
  },
  "s2_learning_rule": {
    "update_equations": [
      "c_t = argmin_{j<=C} ||phi(x_t) - p_j||_2   [prototype match, O(C*d)]",
      "e_t = phi(x_t) - p_{c_t} in R^d   [class-conditioned residual at the PREDICTED class]",
      "khat = argmin_{k <= A_{c_t}, active} ||e_t - a_{c_t,k}||_2; if ||e_t - a_{c_t,khat}||_2 <= theta_{c_t}: xtilde = phi(x_t) + a_{c_t,khat}, applied = khat; else xtilde = phi(x_t), applied = none   [tolerance-gated archetype match]",
      "chat_t = argmin_{j<=C} ||xtilde - p_j||_2   [DEVELOPED: f = nearest-prototype decoder parameterized by the prototypes themselves - gradient-free; H: a trained parametric head would require a backward pass, avoided by construction]",
      "if applied = khat: n_{c_t,khat} += 1, s_{c_t,khat} += 1[chat_t = y_t]; if applied = none and chat_t != y_t: create in TRUE class y_t: a_new = phi(x_t) - p_{y_t}, (n, s) = (1, 0), if A_{y_t} < A_max, else trigger eq. 7   [DEVELOPED: creation from error residuals of the true class only - the registered 'error archetypes']",
      "[G-PATCH APPLIED] promote k iff n_k >= n_min AND LCB_k = Q_delta[Beta(s_k + 1, n_k - s_k + 1)] >= tau; demote to archived iff n_k >= n_min AND LCB_k < tau_low   [replaces raw ratio s_k/n_k > tau: a single lucky trial can no longer promote (G axis 5)]",
      "[DEVELOPED merge operator, asserted but absent from the registry] when A_c > A_max: pick (j, k) = argmin ||a_j - a_k||_2 over active pairs; if ||a_j - a_k||_2 <= sigma_m * theta_c: a_new = (n_j*a_j + n_k*a_k)/(n_j + n_k), n_new = n_j + n_k, s_new = s_j + s_k; validate on the class ring buffer: if accuracy(merged) < accuracy(unmerged) - eps_v, roll back and archive the lower-LCB member instead",
      "[DEVELOPED] p_{y_t} <- (1 - eta_p) * p_{y_t} + eta_p * phi(x_t)   [slow running mean on the TRUE class, eta_p = 0.001]"
    ],
    "term_by_term_explanation": [
      "eq1: nearest-prototype match decides which class's residual space is used (G requirement 3: matching and correction both in embedding space).",
      "eq2: residual is the input's deviation from the predicted class prototype - the raw material of error archetypes.",
      "eq3: an archetype fires only within tolerance theta_c, limiting harmful corrections (registered failure mode).",
      "eq4: f is the prototypes themselves (nearest-prototype decoder): keeps the registry's gradient-free claim true (H's missing specification named and fixed).",
      "eq5: success = correction produced or preserved the true label; creation only from true-class error residuals, so archetype growth tracks recurring failure modes, not all residuals.",
      "eq6: Bayesian lower confidence bound with min-count gate: promotion needs repeated demonstrated success (G's required fix).",
      "eq7: count-weighted merge of near-parallel archetypes under budget pressure, with empirical rollback so a merge that drops accuracy below the unmerged set is undone (G axis 5's unvalidated-merge risk).",
      "eq8: slow true-class mean update keeps prototypes stable; trailing theta_c quantiles absorb slow residual-geometry drift."
    ],
    "observable_quantities": ["x_t, y_t, phi(x_t), e_t, chat_t, applied flag - all from the supervised stream; no future data, no unlabeled acquisition."],
    "learned_quantities": ["prototypes p_c", "archetype vectors a_{c,k}", "Beta counts (s_{c,k}, n_{c,k})"]
  },
  "s3_algorithm": {
    "pseudocode": [
      "step 1: Embed u = phi(x) (fixed projection, O(din*d)).",
      "step 2: Match class c = argmin_j ||u - p_j|| (O(C*d)).",
      "step 3: Residual e = u - p_c; match archetypes within theta_c; apply correction if matched (O(A_c*d)).",
      "step 4: Decode chat = argmin_j ||xtilde - p_j|| (O(C*d)).",
      "step 5: Bookkeep success/failure; create archetype on unmatched true-class error; merge under budget (O(d)).",
      "step 6: Promote/demote by Beta-LCB; update true-class prototype by slow mean."
    ],
    "on_each_training_example": "1 embed + 2 prototype sweeps O(C*d) + 1 archetype sweep O(A_c*d) + O(d) updates; merge events burst O(A_c^2*d + W_v*(C*d + A_c*d)) including rollback validation.",
    "changes": "Prototype (slow mean), archetype counts (every applied event), archetype set (create/merge/promote/demote events).",
    "unchanged": "phi (fixed projection), f (fixed decoder), tau, delta, n_min, A_max, sigma_m, W_v, eps_v."
  },
  "s4_knowledge_acquisition": "Acquisition is two-level. Level 1: the input embeds (fixed projection phi), matches its nearest prototype, and the true-class prototype takes a slow running-mean step. Level 2: the class-conditioned residual e = phi(x) - p_c matches the class's archetype list within tolerance theta_c; a matched archetype's correction is applied before decoding and the event updates its Beta counts (success = correction produced or preserved the true label). An unmatched error residual becomes a new archetype with count 1 - recurring exceptions become candidate concepts; one-off noise stays a candidate that cannot reach the promotion LCB. Under budget pressure, near-parallel archetypes merge by count-weighted mean with rollback validation. Every update is a mean, count, or comparison - no backward pass.",
  "s5_retention": "What persists: prototypes (C*d), active and archived archetypes with their Beta counts (<= C*A_max*d sparse), and per-class tolerances. Archived archetypes stay addressable - the class's error history is inspectable, not deleted. The validation ring buffers are transient (last W_v events per class). After a sequence ends, every learned correction re-applies on the next matching residual with no retraining; demoted archetypes re-enter only through re-promotion, which requires fresh success evidence. Nothing else persists: phi is fixed and the decoder is the prototypes themselves.",
  "s6_generalization": {
    "mechanism": "Corrections generalize because they are directions in embedding space, not stored items. A novel instance exhibiting a known failure mode matches an archetype by residual similarity and receives its correction: new item, old error pattern, corrected prediction. Genuinely new residual patterns create candidate archetypes judged by their own success statistics. Inputs no archetype matches fall back to the bare prototype. Cross-class transfer is absent by design: archetypes are per-class taxonomies.",
    "synthetic_example": "Digits with recurring +-15 deg rotations: class '1' collects an archetype along the rotation direction in phi-space; a held-out '1' rotated 8 deg still matches within tolerance, gets corrected, and beats the bare prototype - observable as the accuracy gap on held-out rotated digits plus archetype-to-transform cosine >= 0.8."
  },
  "s7_stability": {
    "convergence": "Prototype running means: standard stochastic averaging, stable for eta_p << 1. Growth: bounded by A_max + merges; promotion requires n_k >= n_min AND Beta-LCB >= tau, so single-trial promotion is impossible (G patched). Merges: count-weighted mean of near-parallel residuals distorts each by <= sigma_m*theta_c; rollback validation catches regressions empirically. No proof of global accuracy monotonicity.",
    "oscillation_divergence": "Create/merge churn possible in noisy classes - bounded by budget; promotion/demotion hysteresis (tau_low = tau/2, n_min) prevents flip-flopping.",
    "catastrophic_interference": "Within-class only: prototype drift shifts residual geometry and can stale-match archetypes (registered failure mode); slow eta_p and trailing theta_c quantiles absorb slow shift; cross-class interference none (per-class lists).",
    "initialization_sensitivity": "theta_c from early residual quantiles: a mis-set tolerance starves or floods archetypes; clamped and re-estimated on a trailing window. phi is a fixed declared projection, so embedding luck affects all classes equally.",
    "numerical_stability": "Norm floors on residuals; Beta quantiles via the regularized incomplete beta function computed in log space, stable to n = 10^6.",
    "noise_sensitivity": "Beta-LCB at delta = 0.05 promotes only repeatedly-successful archetypes; noisy classes fill the budget with low-LCB candidates that never promote - memory cost bounded, accuracy unaffected (G axis 5 addressed). Rarely-fired-but-critical archetypes accumulate evidence slowly (G axis 6, acknowledged limitation)."
  },
  "s8_computational_analysis": {
    "per_step_cost": "phi(x) O(din*d); prototype match O(C*d); archetype match O(A_c*d); decode sweep O(C*d); updates O(d); merge events burst O(A_c^2*d + W_v*(C*d + A_c*d)) with rollback validation ([DEVELOPED]: the validation sweep is new cost H did not see).",
    "hidden_operations": "G: merge operator had no equation -> registered with rollback (eq. 7); promotion had no sample guard -> Beta-LCB (eq. 6). H: f's training procedure unspecified -> fixed gradient-free nearest-prototype decoder (a parametric head would add a backward pass O(params) - avoided to preserve the no-backward claim); per-class validation ring buffers add transient memory C*W_v*(d+1).",
    "baseline_comparison": "vs nearest-prototype classifier with running means (same substrate minus the archetype layer - its conventional trainer; H): candidate pays +O(A_c*d) matching + merge bursts -> 1.5-3.0x per event (H: DISADVANTAGE). vs conventional GD on a 2-layer MLP (~101k params, Adam): 1 fwd + 1 bwd ~ 3x fwd cost per step; the candidate is cheaper per step but must buy its accuracy lift.",
    "fairness_caveat": "The MLP learns nonlinear class boundaries prototypes cannot; the honest accuracy baseline includes the MLP - comparing only against nearest-prototype flatters the candidate."
  },
  "s9_scaling": {
    "sequence_length": "Streaming; trailing windows 512 (theta_c) and 64 (validation).",
    "representation_dimension": "d = 128 embedding; din <= 784.",
    "concept_count": "C classes; <= C*A_max = 160 archetypes at defaults.",
    "dataset_size": "10^5-10^6 events before count saturation; counts are integers, no overflow risk.",
    "memory_capacity": "Persistent C*d + C*A_max*d floats + 2*C*A_max counts; transient C*W_v*(d+1)."
  },
  "s10_falsification": {
    "task": "Classification with injected recurring confusions: 3 fixed nuisance transforms per class (rotations +-15 deg, shifts +-3 px) applied to 30% of stream events.",
    "dataset_generation": "MNIST-style digits: 50k train stream, 10k clean test.",
    "model_size": "phi 784->128 fixed; C = 10, A_max = 16: <= ~22k params.",
    "baselines": "(a) nearest-prototype running means; (b) prototype + 16-slot per-class residual cache without promotion/merge logic; (c) 2-layer MLP 784-128-10 (~101k params, Adam).",
    "seeds": "10.",
    "compute_measurement": "MACs/event + wall-clock at 50k events, all arms.",
    "quality_measurement": "Test accuracy; recovered archetypes must align with injected transforms (cosine >= 0.8, count within +-1 of 3 per class).",
    "failure_threshold": "Beat (a) by >=2% and (b) by >=1% accuracy; alignment must hold.",
    "null_expectation": "Clean-only stream: lift over (a) ~ 0 +- 0.5% and archetypes align with nothing - a taxonomy with no recurring exceptions is pure overhead."
  },
  "s11_prior_art": {
    "closest_equation_or_algorithm": "Prototypical networks (Snell, Swersky & Zemel, 2017; high confidence): class = embedding prototype, nearest-prototype readout. Residual vector quantization (various; medium confidence). Program-internal TEAM03A-10 gist-exception splitter (high confidence).",
    "side_by_side": "ProtoNet: p_c = class mean; predict argmin_j ||phi(x) - p_j|| - one level. Ours: identical level-1 plus level-2 residual corrections a_k applied before decoding, each carrying Beta(s, n) statistics that drive promotion, demotion, budgeted merging. VQ clusters residuals for reconstruction with no success statistics; TEAM03A-10 stores per-ITEM exceptions, not recurring prototypes.",
    "exact_new_interaction": "Corrections are learning objects managed by their own correction track record (create -> LCB-validate -> merge -> archive); no named method found where second-level prototypes carry success statistics."
  },
  "s12_verdict": "READY_FOR_PROTOTYPE",
  "s12_justification": "Every TEAM-G required item is closed inside development without changing identity: Beta-LCB promotion with min-count gate ([G-PATCH APPLIED]), the merge operator registered with rollback validation ([DEVELOPED]), and matching/correction declared in one embedding space with f fixed gradient-free (H's missing specification). H's 1.5-3.0x cost disadvantage is honest but does not block a prototype: the registered falsification test measures the accuracy lift that would justify the cost."
}

R3 = {
  "idea_id": "IDEA-0435",
  "name": "Dormancy-Consolidation Memory States",
  "developer": "TEAM-DEV-1a",
  "s1_formal_definition": {
    "state": "N memory items; item i: content x_i in R^D (active), dormancy level d_i in {0, 0.5, 1} (0 = active, 0.5 = dormant, 1 = deep), cue profile cue_i in R^q (q << D, unit norm), utility EMA u_i in [0,1], age_i in N steps since last use, physical state in {active, dormant, deep}.",
    "inputs": "Query stream: cue-space queries x_t in R^q each step; content-space service requests on hits; usage feedback (which item served); write observations for re-acquisition.",
    "outputs": "Wake/reactivation decisions; served content; modeled memory footprint B_t in R_+ bytes.",
    "parameters": "Policy (a, b, c) in R^3; wake margin theta in [0.1, 5]; explore rate epsilon_x = 0.01; probe rate p_probe = 0.05; cue decay lambda_c = 0.05; utility rate alpha_u = 0.01; age scale T_ref = 10^4 steps; critical utility u_crit = 0.2; footprint target B*; SA rate eta_r,0 = 0.02, tau_r = 10^4.",
    "memory": "Persistent: active 4D bytes/item (fp32), dormant D/2 bytes (4-bit sketch), deep D/8 + 8 bytes (1-bit sign signature + handle). Temporary: reactivation buffer O(D); probe buffer O(D).",
    "learning_variables": "d_i, cue_i, u_i, age_i per item; policy scalars (a, b, c, theta).",
    "update_variables": "Dormancy transitions (eqs. 3, 6); cue updates (eq. 6); policy SA (eq. 7); compression on entry (eq. 8).",
    "domains": "Cosine on unit-norm cues; [G-PATCH APPLIED] modeled cost bytes_i(d_i) = (1 - d_i)^2 * 4D + d_i * D/2 (corrects the registered inverted form d^2*bytes_active + (1-d)*bytes_dormant, which priced deep sleep at full active cost); realized 3-state footprint table is <= the model (conservative)."
  },
  "s2_learning_rule": {
    "update_equations": [
      "[DEVELOPED] u_{i,t+1} = (1 - alpha_u) * u_{i,t} + alpha_u * 1[i serves query t]   [utility EMA normalized to [0,1]]",
      "age_{i,t+1} = age_{i,t} + 1 - age_{i,t} * 1[i serves t]",
      "deepen logit: z_i = a*u_i + b*(age_i/T_ref) - c; deepen event if sigmoid(z_i) > 0.5 AND u_i < u_crit   [DEVELOPED guard: critical items never deepen; each event raises d_i by 0.5: 0 -> 0.5 -> 1]",
      "[G-PATCH APPLIED] bytes_i(d_i) = (1 - d_i)^2 * 4D + d_i * D/2   [corrected cost model: d = 1 now minimizes footprint, consistent with the wake score's -d_i*theta making deep items hardest to wake]",
      "wake score: s_i(t) = cos(x_t, cue_i) - d_i*theta; wake argmax_i s_i(t) if s_i > 0. [G-PATCH APPLIED exploration] with prob epsilon_x per query, wake the dormant item with highest entry-utility prior regardless of score; with prob epsilon_x/2, wake a uniformly random dormant item   [breaks G's decisive cue cold-start loop: no wake -> no cue gradient -> no wake]",
      "on wake: state_i <- active, d_i <- 0, x_i <- decompress(sketch_i) (deep: content restored only on next write observation, item marked pending re-acquisition); cue update: if hit, cue_i <- normalize((1 - lambda_c)*cue_i + lambda_c*x_t); if false wake, cue_i <- normalize((1 - lambda_c)*cue_i + lambda_c*cue_i_0)   [DEVELOPED: false wakes decay the cue toward its entry-context prior cue_i_0, stored at O(q)]",
      "[DEVELOPED regret attribution, absent from the registry] miss event (no candidate above margin): with prob p_probe, decompress the top-scoring dormant item and test; confirmed -> r_late = 1; false wake -> r_false = 1; footprint excess r_B = (B_t - B*)/B*. Projected SA onto Theta = [-2,2]^3 x [0.1,5], eta_r,t = eta_r,0/(1 + t/tau_r): theta <- clamp(theta + eta_r,t*(r_false - r_late)); c <- clamp(c + eta_r,t*(0.1*r_late*(1 - u_entry) - r_B)); a <- clamp(a + eta_r,t*0.1*r_late*(1 - u_entry) - eta_r,t*0.1*r_false*u_entry)   [charges each regret type to the wake-margin / deepening / utility-sensitivity knob; probe cost p_probe*O(D) per miss is now in the budget]",
      "[DEVELOPED] compression on transition: sketch_i = stochastic-rounding 4-bit quantization of x_i (unbiased, per-element error variance <= Delta^2/12); deep demotion keeps only the 1-bit sign signature   [states the irreversibility honestly; the u_crit guard bounds exposure]"
    ],
    "term_by_term_explanation": [
      "eq1: utility is demand frequency, smoothed; the only per-item signal the policy reads.",
      "eq2: age rewards staying idle only while unused.",
      "eq3: the registered sigmoid policy, now with a critical-utility guard so only never-critically-needed items may sleep deeply.",
      "eq4: G's semantic fix - the cost model must price active bytes at LOW dormancy; the registered form was inverted and contradicted its own wake-score semantics.",
      "eq5: registered wake rule plus exploration wakes: every dormant item gets a probabilistic repair path, so the dormant set no longer accumulates unreachable items monotonically (G's degenerate case).",
      "eq6: wakes reset dormancy (d_i <- 0) and refresh cues from observed usage; false wakes decay cues toward the entry prior instead of reinforcing errors.",
      "eq7: regret attribution: a miss is observable (no candidate above margin); a probe confirms which dormant item was needed, charging the specific dormancy decision; scalar SA moves margin/deepening knobs accordingly (G required: register the procedure and cost it).",
      "eq8: unbiased compression bounds damage from dormancy entry; deep dormancy is honestly lossy and marked for re-acquisition."
    ],
    "observable_quantities": ["x_t, serve/hit flags, footprint counters, probe outcomes, entry utilities - all system-internal; no future data, no true utility."],
    "learned_quantities": ["policy (a, b, c, theta)", "cue profiles cue_i", "dormancy levels d_i - state placement of knowledge is the learned object"]
  },
  "s3_algorithm": {
    "pseudocode": [
      "step 1: Query: cue scan over all items s_i = cos(x_t, cue_i) - d_i*theta (O(N*q)); serve best active candidate above margin.",
      "step 2: Exploration: with prob epsilon_x wake highest-entry-utility dormant item; with prob epsilon_x/2 wake a uniform random dormant item.",
      "step 3: On miss: with prob p_probe decompress the top-scoring dormant item and test; attribute r_late / r_false / r_B.",
      "step 4: Policy SA: theta, a, c updates (eq. 7), projected onto the Theta-box.",
      "step 5: Bookkeeping: utility/age EMAs; deepen events under the u_crit guard; compress on entry (eq. 8)."
    ],
    "on_each_training_example": "cue scan O(N*q) + serve O(D) + policy/logging O(1); transitions O(D) rare; probes p_probe*O(D) on misses.",
    "changes": "d_i, cue_i, u_i, age_i, policy scalars; compressed forms on transitions.",
    "unchanged": "Active item content (stores, never gradient steps - H verified: the policy is evaluated, not differentiated); hyperparameters."
  },
  "s4_knowledge_acquisition": "Content never takes gradients; acquisition is demand-driven. Each item logs usage; utilities smooth into EMAs in [0,1]; the 4-scalar policy watches (utility, age) and deepens cold items: active (4D bytes, updatable) -> dormant (D/2, 4-bit sketch, frozen, cue-armed) -> deep (D/8 + 8, 1-bit signature). What makes an example useful is its demand pattern, not its content: query bursts re-activate items and re-arm cue profiles from observed query contexts. Reactivation restores the 4-bit sketch to service without retraining because the sketch retains structure; deep dormancy honestly does not - it marks the item for re-acquisition, guarded by the critical-utility rule. The policy learns from probe-attributed regret: confirmed misses (too-late), false wakes (too-early), footprint excess - three scalar SA channels.",
  "s5_retention": "Persistent state: active items at 4D bytes, dormant sketches at D/2 bytes, deep items at D/8 + 8 bytes, plus per-item cues (q floats), utilities, ages, and the 4 policy scalars. For N = 100k, D = 512 at a 20/60/20 split: ~56 MB vs 200 MB all-active - a 3.6x footprint cut that survives the sequence end. Cues and utilities persist per item, so wake decisions stay informed across idle gaps. Reactivation buffers are transient. Nothing is re-derived at inference; the policy is looked up and applied.",
  "s6_generalization": {
    "mechanism": "Cue profiles are the generalization interface: a dormant item wakes for contexts similar to those that historically preceded its use - the score fires on novel queries sharing the cue direction, not identical queries. Policy wisdom transfers across items, reading only (utility, age, footprint): thresholds learned on one population apply to new items. Mistakes close the loop: false wakes narrow cues, confirmed misses widen margins - the wake boundary generalizes from its mistake history.",
    "synthetic_example": "Rotating-popularity KV workload: a dormant item's cue is armed from its last active period; when its cycle returns, queries hit the cue and wake it - observable as near-zero wake latency (queries from surge onset to service) vs LRU, which evicted the item and must miss."
  },
  "s7_stability": {
    "convergence": "Argued, not proven: the policy is 4-scalar projected SA with decaying step on probe-sampled (biased) regrets - bounded, no optimum proof; item dynamics (deepen/wake) are threshold events with hysteresis from age and margin terms.",
    "oscillation_divergence": "theta/c hunting between wake margin and footprint pressure is bounded by the projection box; no divergence path (all updates clamped).",
    "catastrophic_interference": "None between items (no overwrites; frozen content). The failure mode is silent unreachability (G): exploration wakes plus wake-resets (d_i <- 0 on any wake) give every dormant item a repair path, so the dormant set no longer accumulates unreachable items monotonically (G's degenerate case repaired). Deep-dormant content loss remains irreversible for items that slip past the u_crit guard.",
    "initialization_sensitivity": "Cues come from entry contexts; unrepresentative entry contexts slow discovery until exploration and prior-decay repair them (G-patch). Policy starts neutral (a = -1, b = 1, c = 0, theta = 1).",
    "numerical_stability": "Cosines on unit-norm cues; stochastic rounding keeps quantization unbiased; EMAs bounded in [0,1].",
    "noise_sensitivity": "alpha_u smooths bursty usage; probe attribution samples a biased subset (only probed misses counted) - acknowledged bias, bounded regret estimates; epsilon-explore adds controlled noise to wake decisions."
  },
  "s8_computational_analysis": {
    "per_step_cost": "H: cue scan O(N*q) touches ALL N items per query - the registry's 'steady-state cost scales with the active fraction only' is PARTIALLY OVERTURNED (true for serves, false for the scan; LSH makes it sublinear at extra build cost). Serve O(D); policy/logging O(1); transitions O(D) rare; probes p_probe*O(D) per miss ([DEVELOPED], now budgeted).",
    "hidden_operations": "G: regret attribution had no procedure -> probe mechanism registered (eq. 7) with its cost; cue cold-start circularity -> epsilon-explore + prior decay (eqs. 5-6). H: cue-scan cost scales with total N, not the active fraction.",
    "baseline_comparison": "vs hashed O(1) full-precision store with LRU/LFU: O(D) per access, footprint N*4D; content-based reactivation conventionally = exhaustive O(N*D) scan or ANN index O(log N * D) (H). Compute: PARITY, 1.0-1.3x (H). Persistent footprint: N*4D -> N_a*4D + N_d*D/2 + N_deep*(D/8 + 8) - the genuine advantage; e.g. N = 100k, D = 512, 20/60/20 split: ~200 MB -> ~56 MB (3.6x).",
    "fairness_caveat": "Under uniform access, dormancy saves nothing and probe/explore overhead makes the candidate strictly worse; the comparison is meaningful only on bursty/cyclic workloads at equal footprint caps, and LRU must receive the same B* cap."
  },
  "s9_scaling": {
    "sequence_length": "Unbounded stream; policy window T_ref = 10^4 steps.",
    "representation_dimension": "D content <= 1024; q = 32 cue dims.",
    "concept_count": "N items (10^5-10^6); the footprint cap B* fixes the active fraction.",
    "dataset_size": "Streaming.",
    "memory_capacity": "B* bytes; concrete: 100k items x D = 512: all-active 200 MB vs ~56 MB at a 20/60/20 split."
  },
  "s10_falsification": {
    "task": "Synthetic KV memory with cyclic bursty access: popularity rotates every 50k steps; 20% of items re-surge after >=100k idle steps.",
    "dataset_generation": "N = 100k items, D = 512, 2M queries, Zipf popularity + rotation.",
    "model_size": "Items only; policy = 4 scalars + N*q cue floats.",
    "baselines": "LRU, LFU, random eviction, all-active uncapped, oracle-dormancy upper bound - all at footprint cap B* = 25% of all-active.",
    "seeds": "10 workload seeds.",
    "compute_measurement": "Bytes touched + wall-clock per query.",
    "quality_measurement": "Hit rate per byte; wake latency = steps from surge onset to service.",
    "failure_threshold": "Beat LRU hit-rate-per-byte by >=5% absolute at equal B*, else the policy adds nothing over LRU.",
    "null_expectation": "Under stationary Zipf (no cycles), expect dormancy ~ LFU within 1% - the claimed advantage requires cyclic structure; if the null also holds on cyclic workloads, cue-based reactivation is worthless."
  },
  "s11_prior_art": {
    "closest_equation_or_algorithm": "Complementary learning systems (McClelland, McNaughton & O'Reilly, 1995; high confidence): fast store consolidates into neocortex via replay training. Learned indexes (Kraska et al., 2018; medium confidence) learn routing structures. Continual-learning consolidation (low confidence, per registry).",
    "side_by_side": "CLS: knowledge MOVES between systems via replay gradient training. Ours: items change physical STATE (4D -> D/2 -> D/8 bytes, frozen, cue-armed) under a 4-scalar policy trained on probe-attributed regret - no replay, no gradients. Learned indexes route queries; they do not re-grade stored items' state.",
    "exact_new_interaction": "The learned object is knowledge's state placement (d_i, cues) trained by counterfactual probes on its own dormancy decisions; no named method trains an item-state policy from probe-attributed wake regret."
  },
  "s12_verdict": "READY_FOR_PROTOTYPE",
  "s12_justification": "G's two one-line repairs (inverted cost model, exploration against cue cold-start) are applied as patches, and the third required item - regret attribution - is developed as a budgeted probe procedure rather than left as prose. H's parity verdict is accepted and the efficiency claim re-scoped to the persistent-footprint win, which the mechanism's own math supports. The falsification test (policy vs LRU at equal footprint on cyclic workloads) is sharp, with an honest null."
}

R4 = {
  "idea_id": "IDEA-0453",
  "name": "Combinatorial Patterning Code Growth",
  "developer": "TEAM-DEV-1a",
  "s1_formal_definition": {
    "state": "N units; unit i: position r_i = e(w_i^{in}) in R^A over A patterning axes (e: R^{din} -> R^A fixed random projection, declared seed; w_i^{in} = unit's incoming weight vector) ([DEVELOPED]); address vector c_i = (z_{i,1},...,z_{i,K}) in {0,1}^K with z_{i,k} = H(g_k^T r_i - b_k); zone table: address -> (program theta_Z in R^{n_Z}, frozen flag, unit set, creation order).",
    "inputs": "Batches X_t in R^{batch x din} with labels; per-batch input statistics for factor updates.",
    "outputs": "Predictions per input; zone-mass distribution (routing health).",
    "parameters": "Factor gains g_k in R^A and boundaries b_k in R, k = 1..K (K(A+1) scalars); per-zone programs, total W = sum_Z n_Z params; growth threshold nu_thresh = 0.3; blend sharpness lambda_h = 2; consolidation window W_c = 5000 routed updates; factor rate eta_g = 0.001; zone step eta.",
    "memory": "Persistent: zone table + pinned addresses of frozen units ([G-PATCH REQUIRED] frozen zones must be exempt from re-addressing); transient: factor-level integrators O(K), novelty state O(K).",
    "learning_variables": "Active zone program; factor gains/boundaries (slow); the zone set itself (growth).",
    "update_variables": "theta_Z <- theta_Z - eta * grad L_routed for the ACTIVE zone only (eq. 4); boundary quantiles over UNFROZEN units (eq. 5); zone opening (eq. 3).",
    "domains": "z_{i,k} in {0,1}; realizable distinct addresses <= min(2^K, number of hyperplane-arrangement cells); with A >= K axes in general position all 2^K cells are realizable ([DEVELOPED] realizability bound the registered single-axis algebra violated)."
  },
  "s2_learning_rule": {
    "update_equations": [
      "[G-PATCH REQUIRED] c_i = (H(g_k^T r_i - b_k))_{k=1..K} in {0,1}^K for units, and c(x) = (H(g_k^T e(x) - b_k))_k for inputs   [replaces the registered zone_i = prod_k H(g_k*r_i - b_k), which collapses the K-factor combination into ONE bit and cannot express the registered representation 'which factors are above threshold' (G axis 1)]",
      "realizable zones <= min(2^K, sum_{j<=min(K,A)} C(K,j)); A >= K in general position gives 2^K   [G decisive: the registered single monotone axis realizes <= K+1 addresses, so the registered 2^K growth claim did not exist in its math]",
      "[DEVELOPED] novelty and growth: batch code histogram h_t over c(x); unmatched mass nu_t = 1 - max_Z mass(Z); if nu_t > nu_thresh: open a new zone at c* = mode of the unmatched codes, fresh program theta_{Z*} in R^{n_Z*} initialized small-random   [replaces the registered 'next unused combination along the collinear axis']",
      "active-zone training: theta_{Z(x)} <- theta_{Z(x)} - eta * grad_{theta_Z} L(x; theta_Z) on routed examples only; hard indicator routing is piecewise-constant, so NO gradient through routing exists or is needed; the router (g_k, b_k) learns from input statistics only: g_{k,a} <- (1 - eta_g)*g_{k,a} + eta_g*EMA_a(x)   [G axis 2 required: routing treatment registered; H: the zone-local backward (~2x zone forward) is real and required]",
      "[G-PATCH REQUIRED] boundary update with frozen exemption: b_k <- quantile_0.9({g_k^T e(x)}) over incoming batches, APPLIED ONLY TO UNFROZEN units; frozen units keep pinned addresses (write-protected)   [removes G axis 4's re-addressing of frozen knowledge]",
      "[DEVELOPED] inference blend over the top-2 zones by Hamming similarity: w_m ~ exp(-lambda_h * Hamming(c(x), c_m)), renormalized; freeze a zone after W_c routed updates"
    ],
    "term_by_term_explanation": [
      "eq1: the vector-valued address the registry's representation text describes but its sketch could not express (G axis 1).",
      "eq2: the honest capacity bound: exponential in K only with independent axes; one monotone axis gives a linear chain of nested prefixes (G's decisive finding).",
      "eq3: acquisition opens the dominant unmatched address; growth is unsupervised (no task label needed to open a zone).",
      "eq4: routed training with zone-local backprop; the router never sees task loss, closing G's unregistered-routing-gradient attack by construction.",
      "eq5: quantile boundaries move with input statistics but frozen units are pinned, so old skills cannot be re-addressed (G axis 4).",
      "eq6: inference blends the two nearest zones by code similarity; freezing after the consolidation window enforces the registered retention discipline."
    ],
    "observable_quantities": ["Batch code histograms, routed losses, factor statistics - all observed; task labels only for the routed zone's own loss."],
    "learned_quantities": ["per-zone programs theta_Z", "factor fields (g_k, b_k)", "the zone set (structure growth)"]
  },
  "s3_algorithm": {
    "pseudocode": [
      "step 1: Compute input addresses c(x) for the batch (O(batch*K*A)).",
      "step 2: Route to matched zones; if unmatched mass nu_t > nu_thresh, open c* (eq. 3).",
      "step 3: Train matched unfrozen zones on routed data (eq. 4): zone-local forward + backward (~2x zone forward).",
      "step 4: Update factor statistics slowly (eq. 4); recompute boundaries on unfrozen units only (eq. 5); pinned frozen addresses untouched.",
      "step 5: Freeze zones after W_c updates; inference: top-2 Hamming blend (eq. 6)."
    ],
    "on_each_training_example": "address computation O(K*A) + 1 zone forward O(n_Z*din) + zone-local backward ~2x (H) + O(K) statistics; frozen zones: zero compute, zero write traffic.",
    "changes": "Active zone program, factor stats, zone set (growth), unfrozen unit addresses.",
    "unchanged": "Frozen zone programs and pinned addresses (write-protected); e(x); all hyperparameters."
  },
  "s4_knowledge_acquisition": "Acquisition is structural. Each batch's inputs map to factor-indicator addresses c(x) in {0,1}^K; the batch's dominant unmatched code is measured as novelty nu_t. When nu_t exceeds 0.3, the unmatched code opens a new zone: units whose pinned addresses equal it receive a fresh role program, trained ONLY on routed examples by zone-local backprop (no gradient through the hard router - the router learns from input statistics alone, not task loss). After a consolidation window (5000 routed updates) the zone freezes: program write-protected, member addresses pinned against boundary drift. Earlier zones never re-open; each new regime extends the code space rather than overwriting old skills.",
  "s5_retention": "What persists: the zone table (address -> program, frozen flag), pinned addresses of frozen units, factor fields (g_k, b_k), and the creation-order ledger (the honest remnant of the registered collinear axis). Frozen zones cost zero write traffic and zero backward compute; they serve reads through the address function. Retention is bounded interference: new skills can only open fresh addresses, so old programs cannot be overwritten - and G's capacity finding is the price: growth halts once 2^K addresses are opened. Nothing is replayed; retention is structural.",
  "s6_generalization": {
    "mechanism": "Routing generalizes by address similarity: an unseen input's code c(x) matches an existing zone exactly when its factor indicators agree, and the top-2 Hamming blend serves inputs near zone boundaries. Inputs sharing a factor combination with training inputs are served by the same learned program - transfer runs along the code structure, not per-item memory. New factor combinations route to fresh zones; familiar combinations reuse frozen knowledge instantly.",
    "synthetic_example": "Permuted-MNIST: each permutation induces a distinct signature on the fixed projection axes; each task's batch mass concentrates on a distinct code, one zone opens per task; when two permutations share structure, their codes share bits and the blend serves both - measurable as accuracy on task pairs with overlapping codes."
  },
  "s7_stability": {
    "convergence": "Per-zone descent with frozen others: stable for eta < 1/L_Z. Global: no proof; growth is finite (<= 2^K zones), after which the mechanism is a fixed hard-routing ensemble.",
    "oscillation_divergence": "Boundary thrash under nonstationary statistics (registered failure mode) is contained by address pinning (frozen immune), slow eta_g, and nu-threshold hysteresis; unfrozen boundary drift can still churn active-zone membership - bounded but real.",
    "catastrophic_interference": "Frozen zones cannot be overwritten (pinning + write protection); residual interference only through the active zone and the top-2 inference blend. Routing errors can poison the active zone (registered) - nu-threshold plus the consolidation window reduce, not eliminate.",
    "initialization_sensitivity": "Factor fields must be in general position (random init; degenerate alignment collapses cells - checked at init by counting distinct codes over a probe batch); zone programs fresh on open.",
    "numerical_stability": "H implemented as sigmoid at temperature 20 for tie robustness; streaming P^2 quantile estimator; blend weights renormalized.",
    "noise_sensitivity": "Batch code histograms need batch >= 64 for stable nu_t; small batches cause spurious zone opens - hysteresis mitigates."
  },
  "s8_computational_analysis": {
    "per_step_cost": "H: routing O(K) rank comparisons (O(K*A) with axes here) + ONE active-zone forward O(n_Z*din) per step; top-2 blend at inference = 2 zone forwards. Update: H OVERTURNS the 'no backward' reading - an explicit zone-local backward (~2x zone forward) IS required; only the active zone pays it; frozen zones: zero compute, zero traffic.",
    "hidden_operations": "G: the registered algebra could not express the representation (vector address required); routing-gradient treatment unregistered (resolved: no gradient through hard routing; statistics-only router); frozen-zone re-addressing exemption required (pinning). [DEVELOPED] input coordinate map e(x), novelty statistic nu_t, growth rule over unmatched codes, Hamming blend. The registry's 'no full-network backward pass' is literally true but hides a real zone-local backward.",
    "baseline_comparison": "vs the same total budget W = sum n_Z trained by conventional SGD/backprop on every example (single MLP, W ~ 100k params): 1 fwd + 1 bwd over ALL W per step. H: candidate 0.2-0.5x per-step (~1/#zones + routing overhead), contingent on routing correctness and freeze discipline - drift-induced re-thawing would erase the advantage.",
    "fairness_caveat": "The SGD baseline sees all tasks jointly every step and typically reaches higher multi-task accuracy; per-step advantage must be weighed against the accuracy gap. Zone growth consumes parameters the baseline could spend on width - equal-parameter (not equal-zone) comparison required."
  },
  "s9_scaling": {
    "sequence_length": "Batch stream; consolidation window W_c = 5000 routed updates per zone.",
    "representation_dimension": "A = K axes (6 for the prototype); e: din -> A fixed projection.",
    "concept_count": "Zones <= 2^K = 64 at K = 6: growth halts when addresses are exhausted - the honest finite-capacity correction G forced.",
    "dataset_size": "5-10 task streams before exhaustion at K = 6; more tasks need more factors.",
    "memory_capacity": "Zone table O(2^K) entries + W total program params + pinned addresses O(N)."
  },
  "s10_falsification": {
    "task": "5-task permuted-MNIST stream, one zone per task.",
    "dataset_generation": "Standard 5-permutation MNIST, 50k events per task.",
    "model_size": "5 zones of 784-24-10 (~19k each) ~ 95k total vs single MLP 784-128-10 (~102k): equal-parameter comparison.",
    "baselines": "Joint SGD on the shared MLP; sequential SGD (forgetting reference); Progressive Networks (Rusu et al., 2016); hard-routing MoE without freeze.",
    "seeds": "10.",
    "compute_measurement": "MACs/step, wall-clock, frozen-zone traffic logged.",
    "quality_measurement": "Final average accuracy across all 5 tasks; zone-mass distribution as routing health.",
    "failure_threshold": "Registered test: zone-growth accuracy at equal parameters must reach the joint single-network baseline within 3%, else address-based growth fails.",
    "null_expectation": "If factor signatures do not separate tasks, routing collapses to 1-2 zones and accuracy ~ sequential SGD (catastrophic forgetting); under healthy routing expect joint - 5% given frozen zones."
  },
  "s11_prior_art": {
    "closest_equation_or_algorithm": "Mixture of Experts (Jacobs et al., 1991; high): learned continuous gate mixes co-trained experts. Progressive Networks (Rusu et al., 2016; medium): per-task columns with lateral connections. Hypernetworks (Ha et al., 2016; medium): weights from a conditioning input.",
    "side_by_side": "MoE: gate w(x) rebalances EXISTING experts. Ours (repaired): binary indicator address c(x) in {0,1}^K selects one zone; zones train on routed data only, then freeze with pinned addresses; growth OPENS addresses from unsupervised batch-code novelty. Progressive Nets: all columns forward-active with laterals; ours blends top-2 zones by Hamming similarity, no laterals.",
    "exact_new_interaction": "Acquisition opens discrete addresses from unsupervised novelty, freeze enforced by address pinning - neither MoE's gate rebalancing nor column addition does this."
  },
  "s12_verdict": "MATHEMATICAL_REVISION_REQUIRED",
  "s12_justification": "G's decisive finding stands: the registered algebra prod_k H(g_k*r_i - b_k) realizes <= K+1 zones, not 2^K, so the central combinatorial-growth claim does not exist in the registered math. The required repair (vector multi-axis address code, registered routing treatment, frozen-zone pinning, statistics-only router) exceeds a <=3-line identity-preserving patch and re-specifies the representation, so it is marked [G-PATCH REQUIRED] rather than applied as a patch; the repaired specification above is prototype-ready only after that revision. Post-repair it sits close to the progressive-expert family, so the falsification test must separate it from Progressive Networks."
}

R5 = {
  "idea_id": "IDEA-0479",
  "name": "Log-Ratio Gear Skill Composition",
  "developer": "TEAM-DEV-1a",
  "s1_formal_definition": {
    "state": "Catalog G = {g_1..g_m} of positive scalar ratios (dimensionless, g in R_+); decomposition cache C_cov: covered ratio -> term set; recurrence density tracker over log-ratios ([DEVELOPED, redesign]).",
    "inputs": "Task stream; per task the demanded transformation magnitude r_t in R_+, extracted as rhat_t = ||y_t||_2 / ||x_t||_2 from the task's input-output pair ([DEVELOPED: registers the r-extraction G flagged as a hidden computation; magnitude-only scope per the registered 1-D failure mode]).",
    "outputs": "Decomposition S in G, |S| <= k; composite transformation prod_{g in S} g.",
    "parameters": "Term budget k = 3; tolerance floor phi = 0.05 (log units); recurrence gate n_min = 2 within bandwidth h_bw = 0.1; catalog cap m_max = 64.",
    "memory": "Persistent: catalog O(m_max) scalars + cache O(covered). Temporary: meet-in-the-middle workspace O(m^{k/2}) for k = 3.",
    "learning_variables": "The catalog G (grown / evicted) - the only learned object.",
    "update_variables": "Insertion and eviction events (eqs. 2-4).",
    "domains": "Log-ratios L_t = log r_t in R; coverage error |L_t - sum_{g in S} log g| in R_+."
  },
  "s2_learning_rule": {
    "update_equations": [
      "REGISTERED: L_t = log rhat_t; S*_t = argmin_{S in G, |S| <= k} |L_t - sum_{g in S} log g|; rho_t = L_t - sum_{S*_t} log g; if rho_t > phi: G <- G union {exp(rho_t)}   [the registered insertion rule as filed]",
      "[G-PATCH APPLIED, necessary but insufficient] symmetric trigger: if |rho_t| > phi: corrective gear h = exp(rho_t) (h > 1 boosts undershoots, h < 1 damps overshoots); cover = S* union {h}   [the registered rule fired only on positive residuals, so overshooting targets were never corrected (G required fix 1)]",
      "[DEVELOPED, identity-changing - see s12] recurrence-conditioned gate: insert h only if additionally nhat(L_t) >= n_min, where nhat(L) = #{prior log-ratios within bandwidth h_bw of L}; isolated novelties stay uncovered (logged); catalog capped at m_max, eviction = least-reused gear with zero cache references   [the registered insert-on-ANY-failure rule provably degenerates to one gear per novel target (G decisive)]",
      "[G axis 2 required] exact search consistent with the argmin premise: meet-in-the-middle, O(m^{k/2}) = O(m^{1.5}) for k = 3, replacing the registered greedy O(m*k) whose residual differs from argmin and fires spurious insertions",
      "honest coverage statement: a ratio is covered within max(|rho|, phi) after its insertion event; NEW ratios are unbounded until they trigger the recurrence-gated rule   [the registered 'max residual <= floor after insertion' overreached (G axis 4)]"
    ],
    "term_by_term_explanation": [
      "eq1: the registered mechanism verbatim, kept for identity - G showed it degenerates on generic inputs (measure-one insertion, catalog ~ #targets, composition share -> 0).",
      "eq2: symmetric residual handling; without it, half the error events are invisible to the catalog.",
      "eq3: the redesign's gate: only RECURRING coverage failures justify growth, so the catalog is a census of the world's compositional structure rather than a transcript of targets seen.",
      "eq4: the search must certify the same residual the insertion premise assumes, else coverage claims are unsound (G required fix 2).",
      "eq5: scope of the guarantee, stated honestly per G axis 4."
    ],
    "observable_quantities": ["Task pairs (x_t, y_t) -> rhat_t; own decompositions, residuals, density counts - all system-internal."],
    "learned_quantities": ["The catalog G: discrete assets grown only at recurring coverage failures (redesign)."]
  },
  "s3_algorithm": {
    "pseudocode": [
      "step 1: Extract magnitude rhat = ||y||_2 / ||x||_2 from the task's input-output pair.",
      "step 2: L = log rhat; exact <=k-term decomposition via meet-in-the-middle (k = 3: O(m^{1.5})).",
      "step 3: rho = L - sum_{S*} log g; if |rho| <= phi: serve composite prod_{S*} g; log cache entry.",
      "step 4: If |rho| > phi: check recurrence density nhat(L); if nhat >= n_min: insert corrective gear h = exp(rho) (undershoot h > 1, overshoot h < 1); else log uncovered.",
      "step 5: At cap m_max: evict least-reused gear with no cache references; else defer insertion.",
      "step 6: Periodically re-verify cache coverage after evictions."
    ],
    "on_each_training_example": "O(1) magnitude extraction + O(m^{1.5}) exact search (k = 3) + O(1) insertion/eviction; inference is O(k) log-space multiplies.",
    "changes": "Catalog (insert/evict), coverage cache, density tracker.",
    "unchanged": "k, phi, h_bw, n_min, m_max - fixed hyperparameters; no backward pass anywhere (H verified)."
  },
  "s4_knowledge_acquisition": "Knowledge acquisition is evidence-gated. Each task yields a magnitude rhat = ||y||/||x||; the catalog attempts an exact <=k-term cover in log space. Coverage success costs nothing - composition is lookup. A coverage failure beyond floor phi inserts a corrective gear exp(rho) ONLY if the log-ratio is recurring (density nhat >= 2 within bandwidth 0.1): the redesign's gate, since the registered insert-on-any-failure rule provably degenerates to one gear per novel target. Recurring failures become primitive skills; isolated novelties stay uncovered by design. The catalog is therefore a census of the world's actual compositional structure, not a transcript of every target seen.",
  "s5_retention": "What persists: the catalog (<= 64 scalars), the coverage cache (ratio -> term set), and the density tracker. Catalog entries are discrete assets - no gradients, no decay; coverage of past ratios persists by construction until eviction, and eviction requires zero cache references, so serving history protects entries. The cache makes repeated targets O(1) lookups. Nothing else persists: no network, no embeddings - the entire memory is a set of positive reals and a map.",
  "s6_generalization": {
    "mechanism": "Generalization is algebraic: m learned gears generate up to C(m, <=k) composite ratios with zero new parameters - 12 primitives in a J <= 4 world cover thousands of targets exactly. Unseen ratios factor exactly when their log-ratio sums learned log-gears; otherwise they stay uncovered until a first recurrence triggers insertion. The recurrence gate is what makes this real rather than wishful: composition share stays high only in genuinely compositional worlds.",
    "synthetic_example": "World r = prod_{j<=4} pi_j over 12 ground-truth primitives with +-2% noise: after 10k tasks the catalog should hold ~12-30 gears and cover >=80% of held-out novel ratios within phi at <=3 terms; the non-compositional control (log-uniform targets) must show <=30% coverage with a small catalog."
  },
  "s7_stability": {
    "convergence": "Insertion is monotone; no oscillation. Eviction can break cache coverage - checked against the cache before evicting (deferred if referenced). The KDE bandwidth h_bw is the key sensitivity: too small detects no recurrence, too large merges distinct regimes; no backward pass anywhere (H verified).",
    "oscillation_divergence": "None: the catalog only grows (or evicts unused gears); the recurrence gate can flip an insertion decision as density estimates drift - bounded churn.",
    "catastrophic_interference": "Eviction is the only destructive event and is cache-guarded; decompositions never overwrite each other.",
    "initialization_sensitivity": "Empty catalog: the first recurring ratio inserts the first gear; bandwidth and n_min determine early growth - declared hyperparameters, tested in s10.",
    "numerical_stability": "Log-space sums are stable; meet-in-the-middle over sorted log-gears; ratio products can overflow - compute composites in log space.",
    "noise_sensitivity": "+-2% multiplicative noise stays well inside phi = 0.05 log units; noisier worlds raise the effective floor and coverage degrades gracefully."
  },
  "s8_computational_analysis": {
    "per_step_cost": "H: decomposition search per task - greedy O(m*k) as registered vs exact O(m^{1.5}) meet-in-the-middle for k = 3 ([DEVELOPED] upgrade): a genuine inner SEARCH loop the direct-fitting baseline does not pay; insertion O(1); inference O(k) multiplies; memory traffic O(m) scalar reads per search.",
    "hidden_operations": "G: r-extraction was a hidden computation -> registered as rhat = ||y||/||x|| (magnitude-only scope); greedy-vs-argmin inconsistency -> exact search; positive-only residuals -> symmetric trigger. [DEVELOPED] recurrence density estimator O(1) amortized; cache verification O(|cache|) periodic.",
    "baseline_comparison": "H verdict: DISADVANTAGE 1.5-2.5x vs direct per-gear delta-rule scalar fitting on log-residuals (O(m) per task, no search - the conventional trainer when skills are directly parameterizable); flips to an advantage ONLY if the conventional alternative is forced to be a backprop composer (2-layer MLP over log-features), which solves a broader class.",
    "fairness_caveat": "The baseline choice determines the verdict: against direct scalar fitting the mechanism loses on cost; against a backprop composer it wins on cost but the composer also handles directions, which the magnitude-only scope does not - the composer must be given the same scalar-only task for fairness."
  },
  "s9_scaling": {
    "sequence_length": "Task stream; density tracker over a trailing 10k log-ratios window.",
    "representation_dimension": "1 (scalar ratios) - the registered scope; directions are out of scope (registered failure mode).",
    "concept_count": "Catalog <= 64 gears; composites up to sum_{j<=3} C(64, j) ~ 45k distinct products.",
    "dataset_size": "10k-100k tasks; cache grows with covered targets.",
    "memory_capacity": "O(m_max) scalars + cache - minimal."
  },
  "s10_falsification": {
    "task": "Coverage-reuse world test: compositional vs non-compositional ratio streams.",
    "dataset_generation": "Compositional: r = prod_{j<=4} pi_j over 12 primitives, +-2% multiplicative noise, 10k train + 2k held-out; control: log-uniform r.",
    "model_size": "Catalog <= 64 scalars; k = 3; phi = 0.05.",
    "baselines": "Direct per-gear delta-rule fitting on log-residuals (conventional, H's baseline); fixed geometric lattice 2^{j/8} (non-learning reference).",
    "seeds": "10.",
    "compute_measurement": "MACs/task including search; catalog-size curve.",
    "quality_measurement": "Held-out coverage within phi at <= k terms; catalog size vs #distinct targets.",
    "failure_threshold": "Compositional world: catalog <= 30 after 10k tasks AND >=80% held-out coverage; else fail. The unmodified registered rule fails both (G's prediction: catalog ~ #targets).",
    "null_expectation": "Control world: the recurrence gate withholds insertion, coverage <= 30%, catalog small - correct refusal to memorize; >=80% coverage there would mean the gate is broken."
  },
  "s11_prior_art": {
    "closest_equation_or_algorithm": "Product quantization (Jegou, Douze & Schmid, 2011; high): additive vector decomposition into codebooks for ANN search. Hierarchical-RL skill libraries (general; medium): discrete subroutine composition. Planetary gear synthesis (Levai ~1968; low, as registered): mechanical design tables.",
    "side_by_side": "PQ: x ~ sum of fixed-size, pretrained codebook entries for search. Ours: log r ~ sum of <= k catalog log-gears, catalog grown only at RECURRING coverage failures with symmetric trigger. Skill libraries: symbolic invocation; ours: numeric composition with bounded log error.",
    "exact_new_interaction": "Insertion gated by measured recurrence of coverage failure - catalog growth is evidence-driven; no named method found with this interaction. The registered insert-on-any-failure interaction is generic corrective memorization and degenerates (G decisive)."
  },
  "s12_verdict": "REJECTED",
  "s12_justification": "REQUIRES_NEW_ID per ground rules. Development confirms G's decisive degeneracy: on generic real ratios the registered rule (insert exp(residual) on any positive-residual coverage failure) fires on measure-one of novel targets, so the catalog approaches #targets, composition share -> 0, and the mechanism's own falsification test registers failure - the registered acquisition interaction cannot demonstrate the composition claim it exists for. The minimal redesign that restores it (symmetric |rho| trigger, recurrence-conditioned insertion gate, catalog cap, exact k <= 3 search, registered r-extraction) changes the acquisition trigger from 'any coverage failure' to 'recurring coverage failure' - a different signal-to-state gate on the same catalog object, hence a new mechanism identity; the original is not renamed and the redesign is specified above for fresh registration."
}

RECORDS = [R1, R2, R3, R4, R5]

def validate():
    required_top = ["idea_id", "name", "developer", "s1_formal_definition", "s2_learning_rule",
                    "s3_algorithm", "s4_knowledge_acquisition", "s5_retention", "s6_generalization",
                    "s7_stability", "s8_computational_analysis", "s9_scaling", "s10_falsification",
                    "s11_prior_art", "s12_verdict", "s12_justification"]
    allowed_verdicts = {"READY_FOR_PROTOTYPE", "MATHEMATICAL_REVISION_REQUIRED", "PRIOR_ART_COLLISION", "EXCLUSION_CONFLICT", "REJECTED"}
    wc = lambda s: len(s.split())
    ok = True
    for r in RECORDS:
        missing = [k for k in required_top if k not in r]
        extra = [k for k in r if k not in required_top]
        if missing or extra:
            ok = False
            print(f"{r['idea_id']}: MISSING={missing} EXTRA={extra}")
        if r["s12_verdict"] not in allowed_verdicts:
            ok = False
            print(f"{r['idea_id']}: BAD VERDICT {r['s12_verdict']}")
        counts = {"s4": wc(r["s4_knowledge_acquisition"]), "s5": wc(r["s5_retention"]),
                  "s6": wc(r["s6_generalization"]["mechanism"]) + wc(r["s6_generalization"]["synthetic_example"]),
                  "s10": sum(wc(v) for v in r["s10_falsification"].values()),
                  "s11": sum(wc(v) for v in r["s11_prior_art"].values()),
                  "s12j": wc(r["s12_justification"])}
        flag = "" if (counts["s4"] <= 120 and counts["s5"] <= 120 and counts["s6"] <= 120 and counts["s10"] <= 130 and counts["s11"] <= 110) else "  ^^ OVER BUDGET"
        if flag:
            ok = False
        print(f"{r['idea_id']} verdict={r['s12_verdict']:32s} words: s4={counts['s4']} s5={counts['s5']} s6={counts['s6']} s10={counts['s10']} s11={counts['s11']} s12j={counts['s12j']}{flag}")
    print("VALID" if ok else "INVALID")
    return ok

if __name__ == "__main__":
    out_path = os.path.abspath(OUT)
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        for r in RECORDS:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"wrote {len(RECORDS)} records -> {out_path}")
    validate()
