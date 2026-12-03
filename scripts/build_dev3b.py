#!/usr/bin/env python3
# TEAM-DEV-3B builder + validator for data/top30_dev_3b.jsonl (candidates 26-30: last 5 of dev_3_input)
import json, re, sys, os

ROOT = "/home/z/my-project/download/500idea_program/ckpt_20261202_213658_ist_wu3_full_audit_screening"
OUT = os.path.join(ROOT, "data", "top30_dev_3b.jsonl")
REPORT = os.path.join(ROOT, "AGENT_REPORTS", "TEAM_DEV_3B_REPORT.md")
DEV = "TEAM-DEV-3B"

R = []

# ---------------------------------------------------------------- IDEA-0194
R.append({
 "idea_id": "IDEA-0194",
 "name": "p-Adic Carry Abstraction Events",
 "developer": DEV,
 "s1_formal_definition": {
  "state": "Code set C; a code c = (d_L,...,d_1) with digits d_j in Z_p union {*} (wildcard); invariant: wildcards form the prefix {1..k(c)}, w(c) = #wildcards, level k(c) = w(c). ball(c) = {n in Z_{p^L} : d_j(n) = d_j for all fixed j} = residue class mod p^{w(c)}; balls of equal w are disjoint, balls of unequal w nest along lineages (laminar family). Per code: windowed outcome table N^W(c,o) in {0..w} for o in O (M outcomes) + ring buffer of its last w outcomes. Global base-rate vector q_bar in simplex Delta^{M-1}.",
  "inputs": "Streaming pairs (n_t, o_t): n_t in Z_{p^L} (integers 0..p^L-1) encoded by the FIXED external digit map d_j(n) = floor(n/p^{j-1}) mod p; o_t in O the observed outcome.",
  "outputs": "P_hat(o|n) = N^W(c_hat,o)/N^W(c_hat,.) for the matched code c_hat; granularity g = L - w(c_hat) (number of fixed digits of the match) [DEVELOPED: registered 'depth reported as granularity' made exact].",
  "parameters": "p base, integer in {2..16}, default 4; L digit positions, integer, default 8; M = |O|, default 4; w window length, integer examples, default 500; tau carry threshold, dimensionless in (0,1], default 0.7; n_min minimum windowed count per sibling, integer, default 20; gamma inheritance truncation handled by buffer merge (see s2 eq5); D_max cascade depth cap, integer <= L; Delta_h hysteresis sweeps, integer, default 2 [DEVELOPED defaults].",
  "memory": "persistent: per-code window table O(M) integers + ring buffer O(w) entries -> O(#codes*(M+w)) [DEVELOPED amendment: registry's O(#codes*M) omitted window storage]; temporary: per-position sibling grouping hashes O(#codes) per sweep.",
  "learning_variables": "Code set structure C (grows only at carry events) and windowed count tables N^W(.,.).",
  "update_variables": "N^W(c,o) via window insert/evict (evictions are the registered 'decays'); at carry: parent buffer seeded by recency-merged union of children buffers truncated to w entries.",
  "domains": "n in Z_{p^L}; o in O; c in (Z_p union {*})^L with prefix-wildcard invariant; Pearson correlation rho12 in [-1,1]; w(c) in {0..L-1}; counts in {0..w}."
 },
 "s2_learning_rule": {
  "update_equations": [
   "Match: S(n) = {c in C : n in ball(c)}; score(c) = p^{-w(c)}; c_hat = argmax_{c in S(n)} score(c), ties broken toward larger N^W(c,.). [G-PATCH APPLIED: registered match(x) = max_c [ball contains x]*p^{-depth(c)} selects the MOST ABSTRACT containing code under abstraction-depth semantics, contradicting the registered most-specific-first inference; scoring on wildcard count w(c) restores the registered intent.]",
   "Count update for every c in S(n): N^W(c, o_t) += 1; push o_t on c's ring buffer; evict oldest o_old: N^W(c, o_old) -= 1. Parents update automatically because n lies in their balls (registered: abstract codes updated whenever any concrete descendant is matched).",
   "Base-rate centering: x_i(o) = N^W(c_i,o)/N^W(c_i,.) - q_bar(o), with q_bar(o) = global windowed outcome frequency. [G-PATCH APPLIED: centers the carry criterion against shared-dominance base-rate similarity per TEAM-G.]",
   "Carry condition for concrete siblings c1, c2 sharing all digits above position k: rho12 = sum_o x1(o)x2(o) / sqrt(sum_o x1(o)^2 * sum_o x2(o)^2) > tau, with N^W(c_i,.) >= n_min for both, confirmed on Delta_h consecutive sweeps.",
   "Carry event: create parent c_p = shared digits at positions > k, wildcard on {1..k}; seed N^W(c_p,.) and its buffer from the recency-ordered union of the children buffers truncated to the w most recent entries (implements registered 'minus decays'); children keep their tables (registered retention). Cascade: re-test c_p against each sibling at level k+1; recursion depth <= D_max."
  ],
  "term_by_term_explanation": [
   "Every code whose residue ball contains n competes; p^{-w} ranks specificity so concrete (w=0) beats shallow wildcards; the tie-break prefers statistically heavier codes.",
   "Each containing code - leaf and ancestors - accumulates the observed outcome inside a sliding window; eviction implements the registered decay so tables stay bounded and recent.",
   "Subtracting the global base rate removes shared-dominance mass: two leaves both firing a common default outcome no longer correlate spuriously (TEAM-G's axis-4 finding).",
   "Pearson over the M outcome cells measures co-variation above baseline in [-1,1]; n_min and the two-sweep confirmation gate noise-driven carries.",
   "The parent inherits the decayed union of sibling mass (registered 'N(parent,o) = N(child1,o)+N(child2,o) minus decays'); children persist; cascades let parents merge upward, bounded by D_max against code explosion (registered failure mode 3)."
  ],
  "observable_quantities": "n_t, o_t per step; all windowed tables and q_bar are internal aggregates of these observables; no labels, no future data, no mechanism-external ground truth.",
  "learned_quantities": "Windowed count tables N^W(.,.); the code set C (new wildcarded parents created only at confirmed carries). Nothing else."
 },
 "s3_algorithm": {
  "pseudocode": [
   "step 1: encode n_t into digits d_j(n_t), O(L); compute S(n_t) by residue-class lookups, O(L).",
   "step 2: c_hat = argmax_{S(n_t)} p^{-w(c)} (tie: larger mass); emit prediction P_hat(o|n_t) and granularity L - w(c_hat).",
   "step 3: for every c in S(n_t): push o_t, update N^W(c,.) with eviction, O(L).",
   "step 4: sibling sweep: for each position k, group concrete codes by residue mod p^k (hash, O(#codes)); for pairs with N^W >= n_min compute centered Pearson rho12, O(M) per pair.",
   "step 5: for candidates that passed tau on Delta_h consecutive sweeps: fire carry (create parent, seed buffer from merged children buffers); attempt cascades up to D_max.",
   "step 6: update global q_bar, O(M)."
  ],
  "on_each_training_example": "One streaming pair (n_t, o_t): match, predict, window-update all containing codes, then one sibling-correlation sweep; carries are rare discrete events inside step 5. Single pass, never revisits past data (registered).",
  "changes": "Windowed count tables (every example); code set C (only at confirmed carry events); global base rate q_bar.",
  "unchanged": "The digit encoding (declared fixed prerequisite, see s4); parameters p, L, tau, w, n_min, Delta_h; children's tables at carry time (transfer is additive, not destructive)."
 },
 "s4_knowledge_acquisition": "A new pair (n_t, o_t) becomes knowledge as windowed count increments in every code whose ball contains n_t - leaves and ancestors (registered descendant-update). Knowledge crosses levels only through carry events: when two concrete siblings sharing all digits above k co-vary above base rate (centered Pearson > tau, >= n_min samples, confirmed twice), a wildcarded parent is created whose table is the recency-merged, truncated union of the siblings' windows. The parent immediately predicts, so one confirmed co-variation event converts leaf statistics into reusable superordinate knowledge with no replay. Declared prerequisite [DEVELOPED]: the encoding is fixed and external - the mechanism learns the abstraction hierarchy over a given code space, not the code space itself; s10's shuffled-encoding control tests this scope.",
 "s5_retention": "Everything persists: per-code window tables, ring buffers, and the code set survive the stream indefinitely; no replay and no checkpoints exist. Abstract codes keep their own tables independently of their children (registered), so leaf churn or pruning never erases a carried abstraction. Window eviction ('decays') caps statistical memory at the last w matches per code - a deliberate recency bias, the only non-permanent state. Carry events are irreversible: no demotion or pruning is registered, so a created parent persists even if later evidence weakens (registered failure mode 1, mitigated by gating but not eliminated). The global base-rate vector persists and adapts.",
 "s6_generalization": {
  "mechanism": "Generalization is ball membership: a novel integer n matches every code whose residue class contains it, and the most specific match supplies the prediction. A parent learned from two leaves therefore answers any novel integer sharing the parent prefix - abstraction rather than memorization, because the parent's table came from sibling co-variation, not from the novel input. Specificity ranking (post-patch) guarantees the finest applicable knowledge wins; coarser ancestors back off automatically.",
  "synthetic_example": "p=4, L=8: leaves (P,1,0) and (P,0,1) both fire outcome 1 with prob 0.8 (base 0.25); the carry fires; novel n=(P,3,3), matching no leaf, is answered by the parent at about 0.8."
 },
 "s7_stability": {
  "convergence": "Argued, not proven: tables are bounded windowed counts, the code set is bounded by p^L, and carries stop once no sibling pair clears tau. A fixed point exists (stable carry set); no proof it equals the true abstraction set.",
  "oscillation_divergence": "No gradient dynamics: counts are monotone inside windows and structure is monotone (no pruning), so no divergence mechanism exists. Near-threshold pairs can toggle candidate status across sweeps; hysteresis (Delta_h = 2 double confirmation) suppresses churn.",
  "catastrophic_interference": "None across codes (independent tables) and none at carry (children keep tables). Residual: a false parent, once created, persists forever and harms prediction only when it is the most specific match of some input - possible, unpruned (registered failure mode 1).",
  "initialization_sensitivity": "Counts start at zero; no random initialization. The real sensitivity is the fixed encoding: semantic siblings must be digit-adjacent for carries to reach them (TEAM-G circularity finding, registered as declared prerequisite; shuffled-encoding control in s10).",
  "numerical_stability": "Integer counts and Pearson on M-vectors with n_min >= 20: no overflow or saturation paths; all thresholds finite; correlation well-defined whenever n_min holds.",
  "noise_sensitivity": "Windowing smooths noise; base-rate centering removes drift of shared dominance; n_min plus two-sweep confirmation bound the false-carry rate. Residual false carries from genuine noise co-variation remain possible (bounded, not zero)."
 },
 "s8_computational_analysis": {
  "per_step_cost": "Match O(L) residue lookups; count updates O(L) plus O(1) buffer ops; sibling sweep O(#codes) hashing plus O(M) Pearson per candidate pair - TEAM-H's dominant hidden cost O(L*b*M) per step (the registry claimed O(b) pair checks, omitting the per-pair O(M) correlation and the grouping); carry event O(w + M) plus cascades O(depth*(M+w)) at rare event rates.",
  "hidden_operations": "Per-pair correlation computation and per-step grouping/hashing (registry's 'O(b) sibling-pair checks'); window buffer memory O(#codes*w) (registry's O(#codes*M) omitted it); cascade management; q_bar maintenance O(M). All now budgeted.",
  "baseline_comparison": "vs context-tree weighting (CTW) over the same digit contexts (TEAM-H baseline): PARITY, multiplier 1.0-1.5 - correlation sweeps cost about what CTW's mixture weighting costs. vs conventional GD on a 2x256 MLP over the one-hot digit vector (about 2*(L*p)*256 + 256*256 + 256*M weights): O(weights) MACs per example plus backward (about 3x forward), multi-epoch; the carry model is single-pass with no backward but is capped by the fixed encoding.",
  "fairness_caveat": "The MLP can discover sibling structure that is not digit-adjacent - structure the carry rule can never reach; accuracy comparisons would confound mechanism with representation. CTW achieves soft context-length adaptation without discrete carry events; comparing abstraction events rather than raw perplexity changes the verdict, so both metrics are reported."
 },
 "s9_scaling": {
  "sequence_length": "Unbounded streaming; per-code statistical memory is capped at the last w matches (recency), and carries depend only on recent windows.",
  "representation_dimension": "L*log2(p) bits per code; the hard code cap p^L squares with L, so encodings must keep L modest (<= 12) for memory sanity.",
  "concept_count": "Codes <= p^L (hard cap); practical growth equals carries fired; cascades bounded by D_max.",
  "dataset_size": "Any size, single pass; a sibling pair needs >= n_min windowed matches each before any carry is even testable.",
  "memory_capacity": "O(#codes*(M+w)) integers [DEVELOPED amendment]; no other persistent state."
 },
 "s10_falsification": {
  "task": "Registered test: does a carry event fire and improve parent-level prediction on leaf-XOR/parent-OR data versus a no-carry ablation?",
  "dataset_generation": "p=4, L=8, M=4: sibling leaves (P,1,0),(P,0,1) fire outcome 1 with prob 0.8 (base 0.25); 50k stream; held-out: novel suffixes under the same parents; control: shuffled digit encoding.",
  "model_size": "At most p^L codes; w=500; about #codes*(M+w) integers, far under 1M parameters.",
  "baselines": "No-carry ablation; context-tree weighting; logistic regression on one-hot digits (SGD).",
  "seeds": "10.",
  "compute_measurement": "Wall-clock plus op counts; single CPU; no GPU.",
  "quality_measurement": "Carry-event log; parent-level held-out accuracy.",
  "failure_threshold": "Fail if the carry never fires; fires without >= +5 points parent accuracy over the ablation; or the shuffled-encoding control performs equally.",
  "null_expectation": "The ablation matches the full model (carries decorative), or carries fire equally under shuffled encoding (merging is encoding-blind)."
 },
 "s11_prior_art": {
  "closest_equation_or_algorithm": "Adaptive Resonance Theory category recruitment (Grossberg 1976; high confidence); agglomerative merging by linkage (Ward 1963; high confidence).",
  "side_by_side": "ART: top-down prototype matching; novelty above vigilance recruits or splits categories - the signal is input-vs-prototype mismatch. Ward: merges clusters by linkage distance over the full dataset in passes. Here: merge gate = base-rate-centered cross-sibling outcome correlation over a sliding window; the merged object is a wildcarded p-adic parent whose residue ball defines prediction; single streaming pass on local counts only.",
  "exact_new_interaction": "A merge-driven abstraction event writing a metric-defined wildcard ancestor that immediately participates in specificity-ranked prediction. No named method combines these; POTENTIALLY_DISTINCT; confirm via search: online hierarchical count merging."
 },
 "s12_verdict": "READY_FOR_PROTOTYPE",
 "s12_justification": "TEAM-G's two decisive bugs are repaired within identity: the match score is redefined on wildcard count and the carry gate is base-rate centered, both as G prescribed. The encoding prerequisite is registered honestly as a declared fixed input with a shuffled-encoding control, because learning the code space would change the mechanism's identity. Every update symbol is dimensioned, the cost story includes TEAM-H's hidden sweep, and the falsification test is decisive."
})

# ---------------------------------------------------------------- IDEA-0274
R.append({
 "idea_id": "IDEA-0274",
 "name": "Interface-Front Rule Learning",
 "developer": DEV,
 "s1_formal_definition": {
  "state": "Lattice of N cells with binary states s_i(t) in {0,1}; neighborhood x_i = (s_{i-r},...,s_{i+r}) in {0,1}^{2r+1}, coded x_tilde_i in {+1,-1}^{2r+1}; class index c = sum_j s_{i+j-r} * 2^{2r-j} in C, |C| = 2^{2r+1}.",
  "inputs": "Sequences of configuration pairs (s(t), s(t+1)) from a target CA (data containing regime boundaries); self-supervised: s(t+1) supplies the next-state label y_i for every cell.",
  "outputs": "Per-cell next-state probability y_hat_i = sigma(<r_c, x_tilde_i>) in (0,1), c = class(x_i); a learned CA run predicts state 1 where y_hat_i > 0.5.",
  "parameters": "radius r, integer, default 1; eta = 0.1 learning rate, dimensionless (per-entry contraction needs eta*(2r+1) < 2 since ||x_tilde||^2 = 2r+1) [DEVELOPED]; N* = 50 freeze count, integer; a_min = 0.9 freeze accuracy, dimensionless; rho_a = 0.05 accuracy EMA rate, dimensionless; a_bar init 0.5 [DEVELOPED]; tau_front = 0 in binary scope [DEVELOPED: the variance of binary values takes a single positive value k(2r+1-k)/(2r+1)^2, so threshold annealing is vacuous here; the anneal schedule is retained for the analog-state extension].",
  "memory": "persistent: rule table {r_c} O(|C|*(2r+1)) reals; confidence counts n_c O(|C|) integers; accuracy EMAs a_bar_c O(|C|). temporary: predictor states y_hat_i O(N).",
  "learning_variables": "Per-class rule entries r_c in R^{2r+1}; frozen trust set F subset of C.",
  "update_variables": "r_c (front-gated delta), n_c (+= m_i), a_bar_c (EMA of correctness at front visits), F (freeze events).",
  "domains": "s in {0,1}; x_tilde in {+1,-1}^{2r+1}; sigma: R -> (0,1); m_i in {0,1}; n_c in N; a_bar_c in [0,1]; r_c reals."
 },
 "s2_learning_rule": {
  "update_equations": [
   "[G-PATCH APPLIED - repairs TEAM-G's dimensional finding] y_hat_i = sigma(<r_c, x_tilde_i>): the rule entry r_c in R^{2r+1} multiplies the +/-1 neighborhood vector; the registered sigma(r_c) omitted the inner product (scalar-entry-times-vector type error).",
   "Front gate: m_i = 1[Var(x_i) > tau_front]; in binary scope Var(x_i) > 0 exactly on mixed (heterogeneous) neighborhoods, so learning fires only at fronts (registered: interior agreement carries no signal).",
   "Update, applied only at front cells: r_c <- r_c + eta * m_i * (y_i - y_hat_i) * x_tilde_i - the exact per-entry logistic gradient in closed form; credit lands on exactly the visited entry (TEAM-G axis 6: clean).",
   "Confidence and accuracy: n_c <- n_c + m_i; a_bar_c <- (1 - rho_a) * a_bar_c + rho_a * 1[(y_hat_i > 0.5) = y_i], accumulated at front visits of class c.",
   "[G-PATCH APPLIED - TEAM-G freeze finding] Freeze entry c into the trust region F iff n_c > N* AND a_bar_c >= a_min: accuracy-gated, not raw count, so a confidently-wrong entry cannot freeze; frozen entries receive no further updates."
  ],
  "term_by_term_explanation": [
   "A per-class logistic readout on the neighborhood vector; within a class x_tilde is constant, so the entry acts as one effective per-class logit <r_c, x_bar_c> - the registered per-class 'front-propagation law'.",
   "The variance gate disables learning in homogeneous bulk: where the neighborhood carries no regime conflict, no update fires.",
   "(y_i - y_hat_i) is the exact negative-gradient factor of the logistic loss; eta bounded for per-entry contraction toward the class-conditional label mean.",
   "n_c counts front visits; a_bar_c tracks realized thresholded correctness, giving the freeze rule an accuracy basis.",
   "The freeze protects stable front laws from later drift (registered trust region), now gated on accuracy per TEAM-G so unstable classes never freeze."
  ],
  "observable_quantities": "Configurations s(t) and s(t+1) (next states observed, self-supervised); neighborhoods and their variance; nothing beyond the data stream.",
  "learned_quantities": "r_c, n_c, a_bar_c, and the frozen set F. Nothing else."
 },
 "s3_algorithm": {
  "pseudocode": [
   "step 1: for each cell i: c = class(x_i); y_hat_i = sigma(<r_c, x_tilde_i>) - O(N*r).",
   "step 2: observe y_i from s(t+1).",
   "step 3: front sweep m_i = 1[Var(x_i) > tau_front], reusing the neighborhood reads - O(N*r) per step (TEAM-H: detection is O(N), NOT O(F); the registry's claim is overturned).",
   "step 4: for front cells only: update r_c, n_c, a_bar_c - O(F*r) writes.",
   "step 5: freeze check on visited entries (count + accuracy); anneal tau_front (vacuous in binary scope, kept for the analog extension)."
  ],
  "on_each_training_example": "One CA step: predict all cells, observe all next states, update only front-visited class entries; bulk classes never train (registered).",
  "changes": "Entries r_c for front-visited classes; confidence counts and accuracy EMAs; the freeze set F.",
  "unchanged": "Entries of classes never seen at fronts (defaults r_c = 0, y_hat = 0.5, predict 0 on ties [DEVELOPED]); frozen entries; the lattice machinery itself."
 },
 "s4_knowledge_acquisition": "Each configuration pair is a self-supervised training set of N labeled cells: the neighborhood is the feature, the observed next state the label. Knowledge enters only through fronts - cells whose neighborhoods mix regimes - because there the current entry's prediction is actually tested against the rule's consequence. At such cells the per-class logistic delta writes the observed transition into exactly the visited entry; homogeneous interior cells are silently skipped. Repeated front visits accumulate evidence per neighborhood class; entries that keep predicting correctly gain confidence and, once count and accuracy clear their bars, freeze into a trust region later learning cannot drift. Rare classes never seen at fronts stay default - honestly blind, by design.",
 "s5_retention": "The rule table, confidence counts, accuracy EMAs, and the frozen set persist across the whole run; there is no decay and no forgetting mechanism. Freezing is the retention safeguard: stable front laws become immune to later data drift, protecting established bulk regimes during continued learning (registered). Unfrozen entries keep adapting whenever their class appears at a front, so late evidence can revise early laws - bounded interference, since each class owns exactly one entry. Classes that never appear at a front keep their initialization defaults indefinitely. No other state exists: no replay buffer, no optimizer moments.",
 "s6_generalization": {
  "mechanism": "Learned front laws apply wherever the same local configuration recurs, regardless of global position or history: the entry is indexed by neighborhood class alone, so novel configurations that generate familiar fronts are predicted by familiar entries - locality-based compositional generalization (registered). Bulk classes default; predictions there are initialization behavior, not learned knowledge.",
  "synthetic_example": "1-D binary CA, r=1, front law '01 boundaries translate one cell per step' (rule-184-like): trained on configurations with boundaries at some positions, it predicts boundary motion at novel positions and densities because classes 001, 100 recur."
 },
 "s7_stability": {
  "convergence": "Argued: independent per-class logistic deltas with eta*(2r+1) < 2 contract toward the class-conditional label mean; frozen entries stop updating. No global proof, since entries interact only through which fronts occur.",
  "oscillation_divergence": "Within a class receiving conflicting labels, r_c oscillates boundedly around the class mean logit (no divergence for eta in range); the accuracy gate prevents freezing such unstable classes, so they stay plastic rather than freezing wrong.",
  "catastrophic_interference": "Across classes: none (disjoint entries). Within a class: late examples overwrite early ones (running delta) until freeze; the freeze threshold bounds the window of plasticity.",
  "initialization_sensitivity": "All entries start at r_c = 0 - a deterministic start; residual sensitivity is only data-order (which fronts occur early determines freeze order), not random seeds.",
  "numerical_stability": "Sigma saturation makes updates vanish for confidently-wrong entries - a stuck-wrong entry receives no gradient until visits stop; bounded harm because its low accuracy a_bar_c blocks freezing. No overflow paths.",
  "noise_sensitivity": "Label noise eps: entries converge to noisy posteriors; a_min = 0.9 is unreachable for genuinely stochastic classes, so they correctly never freeze. Front rarity slows learning (registered failure mode)."
 },
 "s8_computational_analysis": {
  "per_step_cost": "Predictor O(N*r) table lookups and inner products (inherited CA-scale cost); front detection O(N*r) reusing neighborhood aggregates - TEAM-H OVERTURNED the registry's 'learning overhead only at fronts, O(F)': detection is O(N) per step; updates O(F*r) writes; freeze and anneal O(1).",
  "hidden_operations": "The O(N) detection sweep and class-index computation (registry omitted both); accuracy-EMA updates; the registry's O(F) overhead claim is corrected per TEAM-H to PARITY, multiplier 0.8-1.0 versus the all-cells delta baseline.",
  "baseline_comparison": "vs the 'grind everything' baseline (delta updates at every cell every step): about 2N forward-equivalents versus N predict + N detect + F writes - PARITY (0.8-1.0, TEAM-H). vs a Neural Cellular Automaton (16-channel perception, 2x64 MLP, about 8k params) trained by backprop through 8 unrolled steps: NCA pays about 2-3x forward per step for backward; this method pays zero backward.",
  "fairness_caveat": "NCA learns continuous shared rules with cross-class structure; the per-class table (|C| = 2^{2r+1}) cannot share structure and is exponential in r - expressivity, not just cost, differs. Metrics must split front vs bulk accuracy or the comparison is confounded."
 },
 "s9_scaling": {
  "sequence_length": "Unbounded online CA steps; persistent state O(|C|*r) is independent of stream length.",
  "representation_dimension": "|C| = 2^{2r+1} classes times (2r+1) reals: exponential in radius; r <= 2 is practical (32,768 entries at r=2).",
  "concept_count": "|C| classes; only front-visited classes ever learn (registered failure mode: rare classes stay default).",
  "dataset_size": "Front-limited: effective learning rate is set by front frequency F/N in the data, not by raw data volume.",
  "memory_capacity": "O(|C|*(2r+1)) reals plus O(|C|) counts/accuracies; no growth dynamics."
 },
 "s10_falsification": {
  "task": "Registered test: front-local learning must succeed on a front-defined ground-truth CA and honestly fail on a bulk-defined one; any other pattern falsifies the locality claim.",
  "dataset_generation": "1-D binary, N=100, r=1, 5k steps each: (A) rule-184-like boundary translation; (B) bulk transform (homogeneous blocks flip on a global counter); random initial configs.",
  "model_size": "|C| = 8 entries x 3 reals: under 100 parameters.",
  "baselines": "All-cells delta rule; NCA 16-channel/2x64 with backprop through 8 unrolled steps.",
  "seeds": "10.",
  "compute_measurement": "Wall-clock plus MAC/op counts; CPU-only.",
  "quality_measurement": "Per-cell next-state accuracy split front vs bulk; frozen-entry stability under continued training.",
  "failure_threshold": "Fail if (A) front accuracy < 90%; (B) reaches >= 90% (locality claim falsified); or all-cells strictly dominates both.",
  "null_expectation": "Front-only equals all-cells everywhere (gate decorative), or the bulk task succeeds (gate not selective)."
 },
 "s11_prior_art": {
  "closest_equation_or_algorithm": "Neural Cellular Automata (Mordvintsev et al. 2020; high confidence); GA-evolved CA rules (Mitchell, Hraber, Crutchfield 1993; medium confidence); Toom interface rules (family; low confidence).",
  "side_by_side": "NCA: one shared per-cell MLP; global-loss gradients reach every cell. Here: a per-class table entry; the update is gated to variance-flagged front cells; a closed-form per-entry logistic delta; no global loss; freeze by count plus accuracy. GA evolution: population fitness, offline; here online per-class accumulation. Toom: hand-fixed interface laws; here they are learned.",
  "exact_new_interaction": "A front-gate (neighborhood-variance indicator) meeting a per-class logistic delta with accuracy-gated freeze - no named method combines these; POTENTIALLY_DISTINCT; nearest NCA (different plastic object and signal routing)."
 },
 "s12_verdict": "READY_FOR_PROTOTYPE",
 "s12_justification": "TEAM-G's dimensional incoherence is repaired exactly as prescribed (per-class logistic form) and the freeze rule is accuracy-gated; both are identity-preserving three-line patches. TEAM-H's cost correction (front detection is O(N) per step, parity overall) is incorporated rather than argued away. The remaining limitations - bulk blindness and rare-class defaults - are registered design points that the two-CA falsification test targets directly."
})

# ---------------------------------------------------------------- IDEA-0454
R.append({
 "idea_id": "IDEA-0454",
 "name": "Wound Closure Self-Repair",
 "developer": DEV,
 "s1_formal_definition": {
  "state": "N units: positions x_i in R^d, radii R_i > 0, summary statistics (covered-input count n_i in N; mean mu_i in R^d; covariance sketch C_i in R^{d x d}, stored diagonal for d > 64 [DEVELOPED]); velocities v_i in R^d. Coverage field rho(x) = sum_j K(x - x_j), K(z) = exp(-||z||^2/(2h^2)), h = mean radius [DEVELOPED]; target density rho_target(x) = rho_bar_H, frozen at wound detection = mean rho over healthy-region probes [DEVELOPED - the registered sketch used rho_target undefined]; gap field rho_gap(x) = max(0, rho_bar_H - rho(x)).",
  "inputs": "Normal phase: the input stream x_t (inference inputs double as free coverage probes); wound trigger: a detected coverage gap. No replay data, no checkpoints (registered design point).",
  "outputs": "Responses from units whose coverage contains the input, aggregated by inverse-distance weights over their statistics-based responses (registered inference).",
  "parameters": "chi = 1.0 gradient gain; mu = 0.5 damping; delta_source = 0.3*rho_bar_H redundancy-gate slack; delta = 0.2*rho_bar_H closure/gap threshold; delta_rim = delta/2 rim level; sigma_xi = h/2 offspring divergence sd; lambda_r = 0.3 re-integration blend; T_repair = 200 repair-episode cap; T_probe = 5000 active-probe period; S = 512 active probes; Q = 32 wound consensus probes; k_NN = 5 slough neighbors; theta_s = 0.1 slough threshold; N_max = 4x initial unit count [DEVELOPED defaults].",
  "memory": "persistent: O(N*(d + d^2)) floats for positions, radii, statistics (diagonal covariances beyond d=64) [DEVELOPED]; temporary during repair: wound-region hashed field grid O(grid_w) points - never a dense d-dimensional grid (exponential in d; TEAM-H flag honored) [DEVELOPED].",
  "learning_variables": "The unit set (positions, statistics) and a wound state machine (normal -> repair -> normal).",
  "update_variables": "v_i (migration velocity), x_i (positions), unit count (duplication at rim crossings, sloughing), summary statistics (re-integration blending).",
  "domains": "x, mu, v, xi in R^d; rho, rho_bar_H, rho_gap in R_+; K: R^d -> (0,1]; gates and scores in [0,1]; thresholds delta*, dimensionless multiples of rho_bar_H."
 },
 "s2_learning_rule": {
  "update_equations": [
   "Gap gradient (closed form, no backward pass - TEAM-H verified): grad rho_gap(x_i) = -grad rho(x_i) while rho_gap > 0, with grad rho(x) = -sum_j (x - x_j)/h^2 * K(x - x_j); the damped term -mu*v_i in the registered velocity law is the wave damping TEAM-G required alongside the new gate.",
   "[G-PATCH APPLIED - TEAM-G whack-a-mole finding] Source-redundancy gate: m_i = 1[rho_target(x_i) - (rho(x_i) - K(0)) < delta_source]; v_i <- m_i * (chi*grad rho_gap(x_i) - mu*v_i). rho(x_i) - K(0) is coverage at the unit's site excluding its own contribution: a load-bearing unit is anchored, so migration cannot open new gaps behind movers.",
   "Sequential position update in random order, each gate evaluated against the latest positions: x_i <- x_i + v_i * dt, dt = 1 [DEVELOPED - prevents simultaneous correlated departures from jointly opening marginal gaps].",
   "[DEVELOPED - TEAM-G hidden-op fill] Rim crossing (rho_gap(x_i) crosses delta_rim outward): duplicate x_i -> {x_i, x_i + xi}, xi ~ N(0, sigma_xi^2 * I_d); offspring and parent split the statistics (n_i/2 each; C_i/2 each; means at the two positions); proliferation capped at 1.5x the pre-wound unit count (bounds registered failure mode 2, blind tiling).",
   "[DEVELOPED - TEAM-G hidden-op fill] Re-integration: for repaired unit u and its nearest healthy survivor s: w = lambda_r * n_s; mu_u <- (n_u*mu_u + w*mu_s)/(n_u + w); C_u <- same count-weighted blend; repaired function is rebuilt from surviving distributional knowledge (registered).",
   "Closure: max over the wound-region probe grid of rho_gap < delta ends the episode; hard cap T_repair steps, else abort and resume normal learning [DEVELOPED - bounds TEAM-H's 'unspecified episode length'; scoping the registered global max_x to the wound region plus margin h].",
   "[DEVELOPED] Sloughing: score(u) = exp(-||mu_u - mu_NN(u)||^2/(2h^2)) with mu_NN the k_NN-neighbor weighted mean; remove unit u iff score < theta_s AND n_u < 0.05 * n_init (statistically inconsistent AND effectively dead)."
  ],
  "term_by_term_explanation": [
   "Kernel-field gradients are analytic; chi scales the pull toward deficit; mu damps velocity so the flow cannot overshoot.",
   "The gate makes 'move only if source-redundant' explicit: if removing self opens a gap above delta_source, the unit is load-bearing and its velocity is zeroed; together with damping this is TEAM-G's required wave control.",
   "Sequential gated updates stop waves: a unit's gate is checked against the field its predecessors have already changed.",
   "The registered 'duplicate with divergent offspring' now has an initialization: offspring inherit half the parent's count mass and covariance sketch, diverging in position only.",
   "The registered 'averaging with survivors' local input statistics' now has an equation: a count-weighted blend with the nearest healthy survivor.",
   "The closure test is evaluated on the wound region each repair step, with a hard episode cap so the cost term is derivable.",
   "The registered 'survival threshold' is concrete: a unit is sloughed only when both statistically inconsistent and dead."
  ],
  "observable_quantities": "Unit positions and statistics; rho_gap at probe points; wound trigger events; closure test values. All internal to the unit set - no data replay.",
  "learned_quantities": "Positions, statistics, and the unit set - the coverage/repair state. Normal-phase coverage learning (online competitive/statistics updates) is inherited unchanged."
 },
 "s3_algorithm": {
  "pseudocode": [
   "step 1 (normal): serve inputs; passive probes: rho_gap(x_t) at every incoming input via spatial hash, O(neighbors); every T_probe steps: S active probes over the running input bounding box.",
   "step 2 (wound trigger): if >= Q probes in one locality have rho_gap > delta: freeze normal learning; estimate and freeze rho_bar_H from healthy-region probes; delimit wound region (bounding box of triggering probes + margin h).",
   "step 3 (repair loop, <= T_repair steps): compute gates m_i (source redundancy); velocities; sequential gated moves; duplicate at rim crossings (cap); slough checks; closure scan over the wound grid.",
   "step 4 (end): on closure or abort: re-integration blending of repaired units with nearest healthy survivors; resume normal learning."
  ],
  "on_each_training_example": "Normal phase: each input is served and doubles as a free probe. Wound repair is event-driven, not per-example; normal learning is frozen during an episode (registered).",
  "changes": "During repair: unit positions, unit count, statistics blending. Nothing else.",
  "unchanged": "During repair: the normal learning rule (frozen) and healthy units outside the gate. Outside wounds: everything."
 },
 "s4_knowledge_acquisition": "New inputs normally update unit statistics through ordinary coverage learning; the wound path turns degradation itself into the learning event. When probes reveal a region where rho_gap exceeds threshold, the system freezes rho_bar_H and ordinary learning, then treats the gap as the target: healthy units compute the gap gradient and migrate, but only after the source-redundancy gate confirms their departure opens no new wound. Units crossing the rim duplicate with divergent offspring that inherit split statistics; repaired units blend their statistics with the nearest healthy survivor's, so the closed wound inherits distributional knowledge from survivors rather than exact parameters. Zero replay data is consumed: the only repair signal is the system's own coverage field.",
 "s5_retention": "What persists is the unit set with positions, radii, and summary statistics - the entire memory substrate (registered). Repaired units keep their blended statistics permanently; offspring keep their split inheritance; nothing decays after closure. The frozen rho_bar_H is discarded at episode end (temporary). Sloughing is the only deletion path, gated by joint inconsistency and dead coverage. Because repair edits the same substrate normal learning writes, repaired function persists under the same dynamics as originally learned function - no separate repair memory, no checkpoint. Wound state-machine state does not persist; episodes are self-contained.",
 "s6_generalization": {
  "mechanism": "Generalization is metric proximity to surviving statistics: novel inputs falling in repaired coverage are answered by nearest migrated units whose statistics were blended from healthy survivors (registered). Repair therefore generalizes the survivors' distributional knowledge into the gap - and cannot exceed what survivors retained (registered cap).",
  "synthetic_example": "2-D vector quantizer, 256 units over a bimodal blob; delete one lobe (30%); zero-replay repair: migrated, re-integrated units answer held-out lobe inputs at quantization error <= 1.5x pre-wound."
 },
 "s7_stability": {
  "convergence": "Argued, not proven: damped gradient flow with anchored (non-redundant) sources moves coverage mass strictly from redundant to deficient locations; with sequential updates and finitely many units, wound-region gap mass decreases up to kernel rearrangement effects; closure is tested every step and the episode is capped. No formal proof.",
  "oscillation_divergence": "TEAM-G's whack-a-mole waves are suppressed by the redundancy gate: a mover must leave coverage >= rho_target - delta_source behind. Damping -mu*v_i prevents overshoot oscillation; sequential gated updates handle correlated departures. Residual: if no surrounding unit is redundant, migration starves - closure then never triggers and the episode aborts at the cap (honest failure, not waves).",
  "catastrophic_interference": "Normal learning is frozen during repair (registered), so no interference with healthy function; the gate prevents sacrificing healthy coverage; sloughing is bounded by the dead-coverage condition.",
  "initialization_sensitivity": "Repair start depends on rho_bar_H estimated from survivors: wounds covering most of the support degrade the estimate - the honest cap registered as 'repair quality capped by survivors' statistics'. The dynamics themselves have no random init except offspring noise xi.",
  "numerical_stability": "Kernel values bounded in (0,1]; sums via spatial hashing; gradient magnitude bounded by 1/h; blend denominators positive by construction (n_u + w > 0). No overflow paths.",
  "noise_sensitivity": "Wound triggering needs Q = 32 consensus probes; offspring noise xi aids exploration; survivor-mean noise blends out through count weighting. Failure regime: distinctive-region damage - survivors hold no statistics of the wound's cluster, so repair tiles blind (registered, honest)."
 },
 "s8_computational_analysis": {
  "per_step_cost": "Normal: inference O(neighbors) via spatial hash; passive probes free (attached to inputs); active monitoring O(S * N_hash) every T_probe steps (amortized). Repair episode - TEAM-H's iterative solve of unspecified length, bounded here by T_repair = 200: per step, gates O(N_hash), velocities O(N * neighbors * d), duplication O(1) each, closure scan O(grid_w) over the local wound grid (never dense in d) [DEVELOPED].",
  "hidden_operations": "Registered omissions per TEAM-G/H, all now specified: offspring-statistics initialization (eq 4), re-integration averaging (eq 5), rho_target definition (s1), probe schedule (passive + active, s3), episode-length bound (T_repair), wound-grid representation (hashed local).",
  "baseline_comparison": "vs conventional capacity repair (insert units at gap centroids + local SGD refit on resampled region data; TEAM-H baseline) and fresh retraining: TEAM-H scores DISADVANTAGE, multiplier about 1.2-2.0x (task brief cites 1.1-2.5x): the continuous monitoring tax plus iterative episodes buy zero-replay, zero-checkpoint repair. Reference conventional trainer: online VQ (one competitive update per example, O(k*d)); repair cost is strictly additional.",
  "fairness_caveat": "Data-replaying baselines should win repair quality by construction; equal-wall-clock comparisons flatter neither side - the mechanism's claim must be tested at zero replay budget, with both budgets reported. The monitoring tax depends on T_probe; a hostile schedule makes it arbitrary."
 },
 "s9_scaling": {
  "sequence_length": "Unbounded input stream; repair episodes bounded by T_repair; monitoring amortized over the stream.",
  "representation_dimension": "d arbitrary; covariances go diagonal for d > 64 [DEVELOPED]; hashed coverage queries degrade in very high d (curse of dimensionality) - prototype scope d <= 64.",
  "concept_count": "N units, capped at 1.5x per episode and N_max = 4x initial overall [DEVELOPED] against accumulation across repeated wounds.",
  "dataset_size": "No stored dataset at all (registered design point); only per-unit counts and statistics accumulate.",
  "memory_capacity": "O(N*(d + d^2)) floats (diagonal beyond d = 64); the coverage grid is temporary only."
 },
 "s10_falsification": {
  "task": "Registered test: delete 30% of units from a trained vector quantizer; rim-migration repair with zero replay; held-out quantization error versus twice a fresh-retraining baseline.",
  "dataset_generation": "2-D bimodal and 32-d Gaussian-mixture toys; 100k training samples; deletion regimes: random 30% and clustered-lobe 30%.",
  "model_size": "256 units; d=2 and d=32; about 256*(d+d^2) floats (diagonal at 32).",
  "baselines": "Fresh retraining from scratch (SGD, matched wall-clock); no-repair ablation; insert-at-gap + local SGD on replayed region data.",
  "seeds": "10.",
  "compute_measurement": "Wall-clock plus op counts; repair-episode lengths logged.",
  "quality_measurement": "Held-out quantization error post-repair; closure events; healthy-region error drift during repair.",
  "failure_threshold": "Fail if repaired error > 2x fresh retraining (registered) or healthy-region error degrades > 10%.",
  "null_expectation": "Repair equals no-repair (gate starves migration) or closure never triggers within the cap (waves persist despite the gate)."
 },
 "s11_prior_art": {
  "closest_equation_or_algorithm": "Growing Neural Gas (Fritzke 1995; high confidence); Neural Gas (Martinetz and Schulten 1991; medium confidence); NCA regrowth (Mordvintsev et al. 2020; medium confidence).",
  "side_by_side": "GNG inserts nodes at maximum global quantization error as data streams in; no damage concept, no source constraint. Here: repair triggered by detected coverage loss with zero data; migration gated by source redundancy; rim duplication inherits split statistics; survivors' statistics blended into repaired units. NCA regrowth: a fixed-size network regenerates channels by gradients; here a variable-size metric cover moves and duplicates units.",
  "exact_new_interaction": "Damage-triggered, data-free rim migration with move-only-if-source-redundant gating plus statistics-inheriting duplication - no named method combines these; POTENTIALLY_DISTINCT; confirm via search: coverage repair without data replay."
 },
 "s12_verdict": "READY_FOR_PROTOTYPE",
 "s12_justification": "TEAM-G's whack-a-mole objection is met by the source-redundancy gate plus the registered damping term, and its two required fills (offspring statistics, re-integration) are now equations; rho_target, the probe schedule, and episode length are defined and bounded. The cost position is honest: TEAM-H scores a 1.2-2.0x disadvantage, the price of zero-replay repair. The mechanism can genuinely repair partial damage; distinctive-region damage remains an admitted, registered ceiling."
})

# ---------------------------------------------------------------- IDEA-0402
R.append({
 "idea_id": "IDEA-0402",
 "name": "Learned Commutation License Algebra",
 "developer": DEV,
 "s1_formal_definition": {
  "state": "Concept/operator set V (|V| = K_c); each concept C owns a module f_C: R^{d_C} -> simplex Delta^{M_b - 1} (MLP 2x32, trained conventionally - inherited backprop, baseline cost); composition terms over V; context x in X subset R^{d_x}; context guard codebook: k-means, |K_max| = 64 cells, frozen at start [DEVELOPED]; license table L_set: entries (A, B, K, orientation, confidence e_L >= 0, evidence count n_L in N).",
  "inputs": "Stream of compositions (term, x, observed outcome o in O_b) from tasks or a simulator; self-supervised order-swap experiments when simulator queries exist (registered); otherwise passive logs, used only as candidates [DEVELOPED].",
  "outputs": "Prediction for a composition = module execution on the canonical (license-normalized) term order within the context's guard; the canonical form also enables execution caching (registered, unrealized saving).",
  "parameters": "eps = 0.05 nats mean-distance threshold; eps2 = 0.10 nats max-distance threshold; n = m = 30 paired samples per test (registered n >= m made exact); alpha_0 = 0.05 total acceptance level (sequential spending); s_min = 10 co-occurrences to nominate a candidate; test budget: 1 test per T_sched = 100 compositions; re-acceptance sample size n' = 60 [DEVELOPED defaults].",
  "memory": "persistent: license table O(|L| * guard size) + module weights (conventional); temporary: equivalence-test sample buffers O(n * M_b).",
  "learning_variables": "The license set (structural: accept, promote, demote) and per-license confidences e_L, counts n_L (parametric).",
  "update_variables": "License table insertions (acceptance), promotions to type-class rules, demotions on counterexamples; the spent-alpha counter t.",
  "domains": "D_JS: Delta^{M_b-1} x Delta^{M_b-1} -> [0, ln 2] nats (Jensen-Shannon [DEVELOPED]); eps, eps2 in nats; guards K are subsets of the 64-cell index set; orientation: a total order on V (lexicographic concept IDs); e_L >= 0; t in N."
 },
 "s2_learning_rule": {
  "update_equations": [
   "Equivalence test for candidate (A, B, K): draw n = m = 30 contexts x_i in K; d_i = D_JS(out(A*B, x_i), out(B*A, x_i)); accept iff mean_i d_i < eps AND max_i d_i < eps2 AND two one-sided tests (TOST) at spent level alpha_t = alpha_0/(t+1), t = tests so far [G-PATCH APPLIED - TEAM-G multiple-testing finding: sequential spending bounds cumulative false licenses at alpha_0]. Cost per test: 4n module forwards (2 orders x n samples x 2 modules - TEAM-H OVERTURNED the registry's 'two composed predictions'; the registered n >= m requirement forces this) plus O(n*M_b) distances.",
   "[G-PATCH APPLIED - TEAM-G non-confluence finding, using G's own scope-disjointness alternative] Confluence policy: reject candidate (A, B, K) if any existing license (C, D, K') satisfies K intersect K' != empty AND {A,B} intersect {C,D} != empty (two rules could rewrite one term-context). Orientation: store each rule oriented toward the lexicographically smaller concept; every rewrite decreases the index-inversion count, so the system terminates; disjoint guards give no critical pairs, hence local confluence; Newman's lemma gives global confluence - canonicalization is path-independent by construction and the registered arbitration worry disappears (at most one license applies per term-context).",
   "Demotion (registered): any later executed ordered pair inside K with d > eps2 deletes the license; re-acceptance requires a fresh full test with n' = 60 [DEVELOPED hysteresis against accept/demote churn].",
   "[DEVELOPED - makes the registered transfer claim operational] Type-class promotion: with declared concept types tau(C), a class license (tau_A, tau_B, K) is created once >= 3 distinct pair licenses of the same type pair have passed in K; it rewrites any type-matching pair in K; the same disjointness check applies at type level; a counterexample to a class license demotes only the class license (surviving pair licenses stand).",
   "Scheduling [DEVELOPED - TEAM-G hidden-op fill]: candidates = concept pairs co-occurring >= s_min times inside one guard; at most 1 test per 100 compositions, priority by co-occurrence; passive-log mode requires context-matched pairs (context distance < delta_m) and yields candidates only, never direct acceptances (order in logs is policy-confounded)."
  ],
  "term_by_term_explanation": [
   "Paired same-context executions of both orders; JS distance is bounded in nats; the mean and max clauses implement the registered two-threshold test; TOST at the spent level is TEAM-G's control on false-license accumulation.",
   "TEAM-G's confluence requirement is met by its scope-disjointness alternative: no two licenses can compete on one term-context; orientation plus inversion-decrease gives termination; disjoint guards plus Newman give confluence - so the registered canonicalization is well-defined and arbitration logic is unnecessary.",
   "The registered demotion on counterexample, hardened by a doubled re-acceptance sample so noisy thresholds cannot oscillate a license.",
   "The registered generalization (licenses transfer across same-type pairs) operationalized: pair-level evidence promotes to type-class rules; counterexamples demote class rules alone.",
   "TEAM-G's scheduling gap closed: a co-occurrence-driven queue under a hard budget; passive logs are confounded because observed order tracks policy, so they only nominate candidates."
  ],
  "observable_quantities": "Executed compositions, contexts, outcomes (simulator or logs); order-swap experiment outcomes; all signals are behavioral - no true-loss access needed.",
  "learned_quantities": "The license table (structure, orientation, guards, confidences). Module weights train by their own conventional SGD outside this mechanism (registered: concept internals unchanged by licensing)."
 },
 "s3_algorithm": {
  "pseudocode": [
   "step 1: on a composition request: determine guard K(x); normalize the term via oriented licenses applicable in K (unique normal form - confluent by policy); execute the modules once on the canonical order.",
   "step 2: log (term, x, o); update co-occurrence counts, O(1).",
   "step 3: every T_sched compositions: pick the top co-occurrence candidate with no conflicting license; run the equivalence test (4n module forwards, TOST at spent level alpha_t).",
   "step 4: on pass: orient, disjointness-check, insert license; on fail: record spent level, no insert.",
   "step 5: on any executed pair in a licensed guard with d > eps2: demote (class licenses demote alone).",
   "step 6: when a third pair license of one type pair passes in K: create the type-class license (same disjointness check)."
  ],
  "on_each_training_example": "Each composition is one inference-plus-log event; license-layer work is event-gated (tests amortized at 1 per 100 compositions); modules train by their own conventional gradient descent in parallel (inherited, unchanged).",
  "changes": "The license table (insertions, orientations, promotions, demotions) and the spent-alpha counter.",
  "unchanged": "Module weights (licensing never touches them - registered); the frozen context codebook; the execution semantics of single modules."
 },
 "s4_knowledge_acquisition": "Knowledge acquisition is behavioral: the system runs both orders of a candidate composition on the same guard contexts and compares outcome distributions. If 30 paired executions show mean and max JS-distance under threshold with sequential-spending significance, the pair is licensed - order-freedom becomes a stored, oriented rewrite rule with a context guard, not a weight change. Further order-invariant executions accumulate confidence; one counterexample beyond eps2 deletes the license; three independently licensed pairs of the same type pair promote to a type-class license that transfers to never-tested pairs (registered transfer). Acceptance is confluence-guarded: a candidate that would overlap an existing license's scope is refused, so the learned algebra stays a conflict-free set of oriented swaps.",
 "s5_retention": "Licensed rules persist indefinitely with their confidence counts; nothing decays. Demotion is the only deletion path - evidence-based, not time-based - so a license that survives its guard's data outlives task changes (registered: order-freedom survives task changes better than task-specific weights). Modules persist by their own conventional training; licenses are orthogonal to weights and survive fine-tuning unless outcomes shift enough to trigger counterexample demotion. Rejected candidates leave a spent-alpha record, preventing silent re-testing loops. Type-class licenses persist like pair licenses but demote alone. The only ephemeral license state is the in-test sample buffer.",
 "s6_generalization": {
  "mechanism": "A license learned for (A, B) in guard K rewrites any composition containing A*B inside K; promotion extends this to type-matched pairs (A', B') never tested (registered generalization, operationalized). Canonicalization composes: A*B*C normalizes through each applicable license; the confluence policy guarantees a unique final order regardless of rewrite path.",
  "synthetic_example": "12 operators, planted truth: 5 pairs commute in guard K1, 7 do not. After licensing, a novel term C*A*B (C never co-tested with A) canonicalizes correctly because (A,B)'s license applies by type and guard, not by co-history."
 },
 "s7_stability": {
  "convergence": "Argued for the license set: the pair-x-guard space is finite; sequential spending bounds false accepts (cumulative <= alpha_0); counterexample demotion removes true non-commuters; churn is damped by the n' = 60 re-acceptance rule. No proof the accepted set converges to the true commutation relation.",
  "oscillation_divergence": "License churn is possible at threshold noise - damped by stricter re-acceptance and by spending (each retest consumes budget). The rewrite system itself cannot oscillate: termination holds because every rewrite strictly decreases the inversion count.",
  "catastrophic_interference": "None within the license layer: demotion is targeted at a single license; modules are untouched by licensing (registered). Retained registry risk: a false license that never meets a counterexample persists silently - spending bounds its creation rate, not its lifetime.",
  "initialization_sensitivity": "The frozen k-means codebook determines guard granularity - a breadth/false-accept tradeoff made before learning; module training order affects outcome noise but paired same-context designs cancel module drift within a test.",
  "numerical_stability": "JS divergence is bounded in [0, ln 2]; TOST on a bounded statistic with n = 30 is stable; zero-probability outcomes are smoothed (+1e-9) before JS [DEVELOPED].",
  "noise_sensitivity": "The registered failure mode (false licenses from weak tests) is addressed by spending plus the max-distance clause eps2, so one wild sample blocks acceptance; passive-log confounding is contained by context matching (candidates only)."
 },
 "s8_computational_analysis": {
  "per_step_cost": "Per composition: O(|L|) rewrite checks plus one canonical execution - negligible against predictor cost (TEAM-H verified). Per license test: 4n = 120 module forwards plus O(n*M_b) distances, amortized at <= 1 test per 100 compositions, i.e., about 1.2 extra module forwards per composition at n = 30 [TEAM-H OVERTURNED the registry's 'two composed predictions': its own sketch requires n >= m paired samples]. Scheduling bookkeeping O(1) amortized.",
  "hidden_operations": "Registered omissions per TEAM-G/H, now specified: test scheduling over the combinatorial candidate space (bounded by s_min and the budget), the per-sample composed executions (the 4n), arbitration among conflicting licenses (now unnecessary by the confluence policy), passive-mode confounding control (context matching).",
  "baseline_comparison": "vs the same modules trained conventionally with design-fixed composition order (TEAM-H baseline): DISADVANTAGE 1.1-1.5x - scheduled 4n-forward probes on top of unchanged module training (inherited backprop stays the dominant cost). Reference architecture: modules are 2x32 MLPs; a comparable monolithic composition net (2x64) trained by GD pays about 2x forward in backward per example and cannot factorize order-freedom at all.",
  "fairness_caveat": "The purchase is algebraic transfer (order-freedom reusable across pairs), not compute: equal-accuracy comparisons must include order-swap generalization tasks or the license layer reads as pure overhead. Simulator availability changes both cost and evidence quality (passive mode is weaker)."
 },
 "s9_scaling": {
  "sequence_length": "Composition terms up to about 12 operators are practical (rewrite checks O(|L| * len)); the guard is determined per composition.",
  "representation_dimension": "d_x context dims (8 in the falsifier); 64 guard cells; module dimensions inherited and unchanged.",
  "concept_count": "K_c concepts give K_c(K_c - 1)/2 pairs x 64 guards of candidate space; acceptances are bounded by alpha_0 spending; the confluence policy caps coexisting licenses around any concept.",
  "dataset_size": "Any stream; each license needs s_min co-occurrences plus n = 30 paired executions.",
  "memory_capacity": "O(|L| * guard) persistent plus O(n * M_b) buffers; |L| stays small in practice because scopes are disjoint."
 },
 "s10_falsification": {
  "task": "Registered test: precision/recall of learned licenses on held-out order swaps with planted true and false commutation.",
  "dataset_generation": "K_c=12 operators, d_x=8; 5 pairs truly commute in guard K1, 7 do not; outcomes = fixed response maps + noise; 200k compositions; 500 held-out swaps.",
  "model_size": "12 modules x 2x32 MLPs (about 26k params) plus the license table.",
  "baselines": "Never-swap (recall 0); random-swap (precision = 5/12); fixed-threshold no-spending ablation; monolithic 2x64 net.",
  "seeds": "20 (tests are noisy).",
  "compute_measurement": "Module-forward counts per accepted license; wall-clock.",
  "quality_measurement": "License precision/recall on held-out swaps; composed accuracy with vs without canonicalization.",
  "failure_threshold": "Fail if precision <= base rate + 0.05 or recall < 0.3; no-spending ablation must be worse.",
  "null_expectation": "Licenses uncorrelated with planted truth (precision about 0.42): the equivalence test cannot separate true commutation from noise."
 },
 "s11_prior_art": {
  "closest_equation_or_algorithm": "Knuth-Bendix completion (Knuth and Bendix 1970; high confidence); fixed VSA binding algebra (Plate 1995; Kanerva 2009; high confidence); Angluin L* active DFA learning (high confidence; nearest active relative).",
  "side_by_side": "KB derives rewrite rules exactly from given axioms via critical pairs, guaranteeing confluence, offline. Here rules are induced statistically from noisy paired behavioral outcomes, context-guarded, confidence-counted, demotable, online; confluence maintained by scope-disjoint acceptance plus canonical orientation instead of critical pairs. VSA assumes the binding algebra by design; here commutation is the learned object.",
  "exact_new_interaction": "Spending-controlled statistical equivalence acceptance meeting an online rewrite system kept confluent by construction - no named method combines these; POTENTIALLY_DISTINCT; confirm via search: statistically induced rewrite rules."
 },
 "s12_verdict": "READY_FOR_PROTOTYPE",
 "s12_justification": "TEAM-G's decisive non-confluence gap is closed by its own scope-disjointness alternative plus canonical orientation, giving a terminating, confluent-by-construction rewrite system, and false-license accumulation is bounded by sequential alpha-spending. TEAM-H's corrected cost (4n module forwards per test) is registered and budgeted at one test per hundred compositions. The learned algebra is honestly scoped to conflict-free oriented swaps, and the planted-domain test decides precision and recall."
})

# ---------------------------------------------------------------- IDEA-0399
R.append({
 "idea_id": "IDEA-0399",
 "name": "Probe-Then-Merge Behavior Grammar",
 "developer": DEV,
 "s1_formal_definition": {
  "state": "Grammar G: productions P -> alpha over the terminal alphabet Sigma (action and observation tokens), each with count n(P -> alpha) in N; smoothed probabilities p(P -> alpha) = (n + 0.5)/(sum_alpha'(n + 0.5)) [DEVELOPED]; per-episode parse state; probe bandit values V(state, a) in R keyed by parse-state signature and action.",
  "inputs": "Interactive environment episodes: alternating actions a in A (|A| = 4 in the gridworld falsifier) and observations o in Sigma_obs; episodes of at most len_max = 200 tokens.",
  "outputs": "Response prediction P_hat(o | action sequence) by grammar parse; compressed episode logs (registered: the grammar doubles as log compression); probe action choices.",
  "parameters": "k <= 20 merge candidates; l = 4 probe-horizon tokens; theta_c = 0.7 commit posterior threshold, dimensionless; kappa_min = 0.1 nats minimum expected separation; R_max = 3 probes per failure; lambda_risk = 0.5 (dimensionless weight on normalized cost); rho_v = 0.1 probe-value rate; alpha_s = 0.5 smoothing constant; G_max = 5000 production cap [DEVELOPED defaults].",
  "memory": "persistent: grammar counts O(G) + probe values O(states x |A|); temporary: parse chart O(len * G), candidate lists O(k), candidate-evaluation buffers O(k * |A| * l).",
  "learning_variables": "Grammar structure (merges, new productions) and production counts; probe-policy values V.",
  "update_variables": "Candidate posteriors pi_j (proper Bayes per probe), production counts (success reinforcement), V(state, a) (realized discriminative power), grammar size.",
  "domains": "pi in simplex Delta^{k-1}; KL in nats >= 0; counts in N; V in R; c_hat(a) in [0,1] normalized action cost; l, k, R_max integers."
 },
 "s2_learning_rule": {
  "update_equations": [
   "Parse each episode O(len * G) (chart parser over action-observation tokens); on parse failure at position t: enumerate k <= 20 candidate merges that would repair the parse [DEVELOPED: (i) digram merges of existing nonterminals whose span covers the failure context, (ii) a new production over the failing token span of length <= 3]; priors pi_j = 1/k.",
   "[DEVELOPED - registers TEAM-G's hidden cost] Candidate response models: P_j(. | a) = predictive distribution over the next l observation tokens obtained by parsing/simulating action a's continuation under the grammar modified by candidate merge j - cost O(k * |A| * l * G) per selection (the registry's O(k*|A|) hid the per-candidate grammar evaluation; TEAM-G axis 2).",
   "[G-PATCH APPLIED - TEAM-G risk finding] Probe selection: a* = argmax_a [ sum_j pi_j * KL(P_j(. | a) || P_pool(. | a)) - lambda_risk * c_hat(a) ], with P_pool the candidate-pool mixture and c_hat(a) the empirical normalized cost of a (environment cost signal when present, else the probe-bandit average) [DEVELOPED]; the registered information-only argmax is recovered at lambda_risk = 0.",
   "Bayes update after response r: pi_j <- pi_j * P_j(r | a*) / sum_j' pi_j' * P_j(r | a*) - proper, closed form (TEAM-G axis 1 verified).",
   "[G-PATCH APPLIED - TEAM-G premature-commitment finding] Commitment gate: apply the merge argmax_j pi_j only if pi_(1) >= theta_c; otherwise re-probe (eq 3) while the expected separation >= kappa_min and probes used < R_max; otherwise abort the merge (log an uninformative failure; grammar unchanged).",
   "[DEVELOPED - closes TEAM-H's underspecified 'reinforce productions on successes'] Count-based reinforcement, no backward pass: productions used in correctly parsed and rewarded episodes get n(P -> alpha) += 1; probabilities re-smoothed per s1.",
   "Probe values: V(state, a) <- (1 - rho_v) * V(state, a) + rho_v * (pi_(1) - pi_(2)) realized after the probe [DEVELOPED: registered 'probe-policy values update from realized discriminative power' made concrete]."
  ],
  "term_by_term_explanation": [
   "A parse failure localizes exactly where the grammar's model of the environment breaks; candidates are repair-shaped edits (digram merges or short new productions), as registered.",
   "Each candidate's prediction requires evaluating the grammar modified by that merge; the horizon cap l bounds the cost the registry hid inside O(k*|A|).",
   "TEAM-G's risk repair: expected information minus estimated action cost; setting lambda_risk = 0 recovers the registered objective verbatim.",
   "The registered proper-Bayes posterior over candidates; likelihoods come from the modified grammars of eq 2.",
   "TEAM-G's premature-commitment repair: commit only on a concentrated posterior; re-probe while information remains; abort rather than merge blindly.",
   "TEAM-H's underspecified reinforcement made count-based: successes increment production counts and probabilities are re-smoothed; zero gradients, preserving the verified Bayesian reading.",
   "The probe bandit accumulates realized discriminative power per state-action, so future probe choices reuse probing experience."
  ],
  "observable_quantities": "Episodes (actions, observations); parse successes and failures; probe responses; environment cost signal when the environment provides one.",
  "learned_quantities": "Grammar structure and counts; probe values V. Nothing else."
 },
 "s3_algorithm": {
  "pseudocode": [
   "step 1: act in the environment; append (a, o) tokens; parse incrementally, O(len * G).",
   "step 2: on parse failure: enumerate at most k candidate merges; set pi uniform.",
   "step 3: loop at most R_max times: score actions by expected separation minus lambda_risk * cost; execute a* (a REAL environment step, registered); observe r; Bayes-update pi; break if pi_(1) >= theta_c.",
   "step 4: if committed: apply the surviving merge (grammar edit, count transfer, re-parse O(len * G)); else abort and log.",
   "step 5: on successful episodes: reinforce used productions (+1 counts); periodically evaluate held-out response prediction to tune merge thresholds (registered)."
  ],
  "on_each_training_example": "Each episode is parsed; failures trigger probe-then-merge (1-3 real environment steps); successes reinforce counts. Zero gradients anywhere (Bayesian-count reading, verified by TEAM-H).",
  "changes": "Grammar structure and counts; probe values; transient candidate posteriors during a failure episode.",
  "unchanged": "The environment; already-committed grammar parts except count increments; production probabilities outside merges and reinforcement."
 },
 "s4_knowledge_acquisition": "Knowledge enters by interaction: each episode is parsed by the current grammar, and a parse failure marks exactly where the grammar's model of the environment breaks. Candidate repairs are enumerated, each carrying a predicted response distribution; the agent then buys information with real actions - the probe chosen to maximize expected separation between candidates' predictions minus its estimated cost. The observed response acts as a likelihood: Bayes shifts the candidate posteriors, and only a sufficiently concentrated posterior applies the merge, so grammar growth is experimentally validated rather than frequency-guessed. Successful parses reinforce the productions that produced them by count increments. Every new production therefore enters with a parse-failure reason, probe-validated support, and count-based probability.",
 "s5_retention": "The grammar (structure and counts) and the probe values persist across episodes indefinitely; probabilities are count-derived, so nothing decays except through the periodic held-out evaluation retuning merge thresholds (registered). Merges are additive: no rule deletion is registered, so retention is monotone; the registered overfitting risk is held down by probe validation before insertion and held-out tuning after. Probe values persist per parse-state signature, letting the agent reuse probing experience in similar states. Aborted merges leave no grammar residue, only logs. No replay buffer exists: the compressed grammar is itself the retention substrate (registered).",
 "s6_generalization": {
  "mechanism": "Generalization is compositional: the grammar predicts responses for unseen action sequences by parsing them - productions validated by probes carry their response statistics to any string that reuses them (registered). Because merges were chosen by experimental separation, predictions hold where passive counts alone could not decide.",
  "synthetic_example": "Gridworld with a planted 8-mode response policy: after probing, the grammar merges the 'key-a then X' modes; it then predicts responses for novel action strings composing those modes without visiting them."
 },
 "s7_stability": {
  "convergence": "Argued: against a planted regular-language environment, posteriors concentrate under informative probes and the grammar's predictive distribution converges (measured as steps-to-accuracy in s10); no formal proof; the grammar cap G_max keeps parse cost bounded.",
  "oscillation_divergence": "Structure is monotone (merges only; aborted merges leave no residue) - no structural oscillation; posterior churn on borderline candidates is bounded by the theta_c / kappa_min / R_max gate; all updates are bounded-ratio Bayes and count increments, so no divergence mechanism exists.",
  "catastrophic_interference": "A merge can make previously parseable episodes fail (structure change) - mitigated by probe validation and held-out threshold tuning (registered training process); counts have no forgetting path.",
  "initialization_sensitivity": "The start grammar is trivial productions over tokens [DEVELOPED]; the growth path depends on early failure order (data-order sensitivity), not random seeds; probe values start at 0.",
  "numerical_stability": "Counts are smoothed (+0.5) so no probability is zero; KL and Bayes ratios stay finite by smoothing; posterior renormalization is exact in closed form.",
  "noise_sensitivity": "Registered failure mode 2 - similar response distributions give uninformative probes - is handled by the kappa_min gate, which aborts instead of forcing a merge (10% observation noise in the falsifier); probe cost/risk is handled by lambda_risk; environment-quirk overfitting is held by held-out evaluation."
 },
 "s8_computational_analysis": {
  "per_step_cost": "Parse O(len * G) per episode; failure path: enumeration O(k), selection O(k * |A| * l * G) [DEVELOPED registration of TEAM-G's hidden grammar-evaluation cost], 1-3 real environment steps (registered honestly), Bayes O(k), re-parse O(len * G); reinforcement O(1) per production used.",
  "hidden_operations": "Per-candidate grammar evaluation for P_j(. | a) (TEAM-G axis 2 - now registered and horizon-capped); the probe as a real environment step (registered); the merge re-parse; periodic held-out evaluation passes for threshold tuning.",
  "baseline_comparison": "TEAM-H: vs batch grammar induction (EM / inside-outside over the logged corpus, passes x corpus x G) or an online sequence model: PARITY, 1.0-1.3x. Reference conventional trainer: a 2-layer LSTM (128 hidden, about 200k params) on response prediction with SGD + backprop (about 3x forward per token, multi-epoch over logs); this method pays zero backward but spends real environment steps for probes the batch baseline assumes were already collected.",
  "fairness_caveat": "Per-wallclock comparisons flatter the probe method (batch baselines get their data for free); the honest currency is environment steps - which is exactly the registered falsification metric. Grammar classes also differ (merge-induced context-free-style vs LSTM): accuracy parity does not imply representational parity."
 },
 "s9_scaling": {
  "sequence_length": "Episodes up to 200 tokens (chart O(len * G)); the interaction stream is unbounded.",
  "representation_dimension": "Terminal alphabet size Sigma; grammar O(G) productions; probe values on discretized parse-state signatures (O(states)).",
  "concept_count": "Nonterminals at most G_max = 5000; merge growth stops at the cap (graceful).",
  "dataset_size": "Unbounded interaction stream; learning is gated by failure events, not by passes over data.",
  "memory_capacity": "O(G + states x |A|); the grammar doubles as log compression (registered)."
 },
 "s10_falsification": {
  "task": "Registered test: grammar convergence in response-prediction accuracy per environment step, with versus without probe-then-merge.",
  "dataset_generation": "10x10 gridworld; planted regular-language response policy: 8 hidden modes switched by key-actions; observations are mode-indexed tokens with 10% noise; 50,000 interaction steps.",
  "model_size": "Grammar at most 5000 productions (far under the LSTM's 200k params).",
  "baselines": "No-probe ablation (merge by frequency on failure); periodic batch inside-outside EM (every 5k steps); 2x128 LSTM trained online by SGD.",
  "seeds": "10.",
  "compute_measurement": "Environment steps consumed (primary currency); wall-clock; probe-count log.",
  "quality_measurement": "Held-out response-prediction accuracy versus environment steps; steps-to-90% accuracy.",
  "failure_threshold": "Fail if probe-then-merge needs >= 0.9x the ablation's steps to reach 90% (no experimental value) or exceeds LSTM wall-clock by > 5x at equal accuracy.",
  "null_expectation": "When candidates' response distributions are nearly identical (planted uninformative case), probe-then-merge matches the ablation - probes buy nothing."
 },
 "s11_prior_art": {
  "closest_equation_or_algorithm": "Sequitur (Nevill-Manning and Witten 1997; high confidence); grammatical inference (de la Higuera 2010; medium confidence); Angluin L* active DFA learning (high confidence; nearest active relative).",
  "side_by_side": "Sequitur merges by digram frequency on passive streams. L* queries a perfect membership/equivalence oracle. Here the stochastic environment is the oracle: queries are costly actions scored by expected KL separation minus risk, candidate posteriors update by proper Bayes, and merges commit only past a concentration gate.",
  "exact_new_interaction": "Risk-weighted information probes gating merge commitment in an online behavior grammar - no named method combines these; label POTENTIALLY_DISTINCT; confirm via search: active grammar induction through environment probes."
 },
 "s12_verdict": "READY_FOR_PROTOTYPE",
 "s12_justification": "All three TEAM-G repairs are in: a risk-weighted probe objective, a minimum-separation re-probe and commitment gate, and explicit registration of the per-candidate grammar-evaluation cost. The Bayesian-count reading with no backward pass is verified by TEAM-H, and reinforcement is concretely count-based. Probe cost is carried honestly as real environment steps, and the falsification metric (steps-to-convergence) measures exactly the claimed benefit."
})

# ---------------------------------------------------------------- validation
KEYS12 = ["s1_formal_definition","s2_learning_rule","s3_algorithm","s4_knowledge_acquisition",
 "s5_retention","s6_generalization","s7_stability","s8_computational_analysis",
 "s9_scaling","s10_falsification","s11_prior_art","s12_verdict","s12_justification"]
VERDICTS = {"READY_FOR_PROTOTYPE","MATHEMATICAL_REVISION_REQUIRED","PRIOR_ART_COLLISION","EXCLUSION_CONFLICT","REJECTED"}

def wc(s): return len(s.split())
def obj_words(o):
    if isinstance(o, str): return wc(o)
    if isinstance(o, dict): return sum(obj_words(v) for v in o.values())
    if isinstance(o, list): return sum(obj_words(v) for v in o)
    return 0
def sentences(s): return len(re.findall(r'\.(?=\s|$)', s)) or (1 if s.strip() else 0)

errors, warns = [], []
ids_expected = ["IDEA-0194","IDEA-0274","IDEA-0454","IDEA-0402","IDEA-0399"]
assert [r["idea_id"] for r in R] == ids_expected, "idea order mismatch"

for r in R:
    rid = r["idea_id"]
    for k in KEYS12:
        if k not in r: errors.append(f"{rid}: missing section {k}")
    if r["s12_verdict"] not in VERDICTS: errors.append(f"{rid}: bad verdict")
    n = sentences(r["s12_justification"])
    if not (2 <= n <= 3): errors.append(f"{rid}: s12 sentences = {n}")
    b4, b5 = obj_words(r["s4_knowledge_acquisition"]), obj_words(r["s5_retention"])
    b6m = obj_words(r["s6_generalization"]["mechanism"]); b6e = obj_words(r["s6_generalization"]["synthetic_example"]); b6 = b6m + b6e
    b10, b11 = obj_words(r["s10_falsification"]), obj_words(r["s11_prior_art"])
    if b4 > 120: errors.append(f"{rid}: s4 = {b4}w")
    if b5 > 120: errors.append(f"{rid}: s5 = {b5}w")
    if b6 > 120: errors.append(f"{rid}: s6 total = {b6}w")
    if b10 > 130: errors.append(f"{rid}: s10 = {b10}w")
    if b11 > 110: errors.append(f"{rid}: s11 = {b11}w")
    if not (len(r["s2_learning_rule"]["update_equations"]) == len(r["s2_learning_rule"]["term_by_term_explanation"])):
        errors.append(f"{rid}: eq/explanation count mismatch")
    print(f"{rid}: s4={b4} s5={b5} s6={b6}(m{b6m}+e{b6e}) s10={b10} s11={b11} s12sent={n} verdict={r['s12_verdict']}")

if errors:
    print("\nERRORS:"); [print(" -", e) for e in errors]; sys.exit(1)

with open(OUT, "w", encoding="utf-8") as f:
    for r in R: f.write(json.dumps(r, ensure_ascii=False) + "\n")
print(f"\nWrote {len(R)} records -> {OUT}")
