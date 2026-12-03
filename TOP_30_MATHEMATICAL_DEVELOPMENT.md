# TOP 30 — MATHEMATICAL DEVELOPMENT (WU3: ckpt_20261202_213658_ist_wu3_full_audit_screening)

Directive §8. Each of the 30 candidates received a complete 12-section development by six independent developer teams (DEV-1a/1b/2a/2b/3a/3b), was attacked by TEAM-G (mathematical adversary), costed by TEAM-H (computational economist), searched for prior art by TEAM-F2 (a/b), and received final dispositions from TEAM-L (adversarial reviewer) under the stated NEW-INTERACTION RULE.

**Team-L final verdict distribution: READY_FOR_PROTOTYPE 17 · MATHEMATICAL_REVISION_REQUIRED 9 · PRIOR_ART_COLLISION 3 · REJECTED 1 · EXCLUSION_CONFLICT 0.**

**Team-L collision rule (applied uniformly):** a claimed difference survives only if it changes *what signal meets what learned state under what gate* in a way no parameter/schedule/scope/bookkeeping setting of the published mechanism can produce. Equation-form changes, annealing schedules, controller-set thresholds, hypothesis-class/query-budget choices = parameterization → CONFIRM_COLLISION. New signal/state/gate combinations atop published components → DISTINCT_ENOUGH (mandatory credit).

**Patch conventions:** `[DEVELOPED]` = gap filled during development (mechanism identity unchanged); `[G-PATCH APPLIED]` = identity-preserving ≤3-line repair of a TEAM-G finding; `REQUIRES_NEW_ID` = identity-changing redesign (none applied silently — Directive §5.C). Where TEAM-G's patches invert a registered behavioral claim, the claim is voided and the patched economy is what would be tested (IDEA-0143, IDEA-0246).

Order = lead weighted-score rank (TOP-100 screen). Baselines: conventional SGD/backprop training of the architecture stated per candidate.


---

## 1. IDEA-0129 — Known-Item Suppressed Delta Writes

*Domain: Memory and knowledge acquisition · Source: registry · prov_id: TEAM03A-09 · Lead weighted score: 3.7*

| Reviewer | Outcome |
|---|---|
| DEV verdict | PRIOR_ART_COLLISION |
| **TEAM-L final** | **PRIOR_ART_COLLISION** — Error-gated delta writes published (RAN 1991/Gated DeltaNet 2024); adaptive-theta remainder is a knob-controller on the same gate; write-sparing refuted; falsifier sweeps its own knob. |
| TEAM-G adversary | NEEDS_REVISION — NEEDS_REVISION. (1) theta <- theta + eta_t*(load - capacity_target) is an unclamped integrator of a noisy signal: a random walk that provably drifts out of range and locks the gate |
| TEAM-H cost | PARITY (1.0-1.1 (gate check O(d) + theta O(1) are the only additions; both branches write, so the claimed write-sparing does not exist)) |
| TEAM-F2 prior art | KNOWN_VARIANT — Error/novelty-thresholded plasticity in delta-rule families. (a) Resource-Allocating Networks (Platt 1991): commit new c |

### 1. Formal definition
- **state**: M_t in R^{dv x dk} association matrix (dv = value dimension, dk = key dimension); theta_t in [theta_min, theta_max] = [0.02, 0.90] adaptive write threshold, dimensionless (acts on relative error); load_t in [0,1] EMA of the gate-open indicator, dimensionless.
- **inputs**: Online stream of pairs (k_t, v_t), k_t in R^{dk}, v_t in R^{dv}; no labels beyond the values themselves.
- **outputs**: Readout vhat_t = M_t k_t in R^{dv}; per-step gate decision g_t in {open, refresh}.
- **parameters**: eta in (0,1) full-write rate, dimensionless (stability needs eta*||k||^2 < 1); gamma in (0,1) refresh-to-write rate ratio, dimensionless, gamma << eta [G-PATCH APPLIED: registered gamma carried undeclared inverse-norm units; reparameterized onto relative error]; eta_t in (0,1] threshold step size; c_target in (0,1) target fraction of full writes; rho in (0,1] load-EMA window rate; eps0 = 1e-8 norm floor (value units).
- **memory**: Persistent: M_t (dv*dk), theta_t, load_t. Temporary: error buffer e_t in R^{dv} (one vector, overwritten each step).
- **learning_variables**: theta_t is the only adaptive control variable (scalar stochastic approximation on gate telemetry); M_t is the written store.
- **update_variables**: M_t -> M_{t+1} by one of two write branches each step; theta_t -> theta_{t+1} (clipped integrator); load_t -> load_{t+1}.
- **domains**: Linear associative memory; real vector keys/values; single-pass online operation; scale-normalized readout error.

### 2. Mathematical learning rule
**Update equations:**
- `e_t = v_t - M_t k_t (readout error, R^{dv}); eps_rel = ||e_t||_2 / (||v_t||_2 + eps0) (relative error, dimensionless) [G-PATCH APPLIED: registered gate acted on raw ||e||, mixing value scale into a threshold meant to be scale-free]`
- `if eps_rel > theta_t:  M_{t+1} = M_t + eta * e_t k_t^T   (full acquisition write)`
- `else:  M_{t+1} = M_t + gamma * (theta_t - eps_rel) * e_t k_t^T   (refresh write; magnitude gamma*(theta_t-eps_rel)*||e_t||)`
- `load_{t+1} = (1 - rho) * load_t + rho * 1[eps_rel > theta_t]   [G-PATCH APPLIED: registered 'load' was undefined; defined as EMA of the gate-open indicator, O(1) state]`
- `theta_{t+1} = clip(theta_t + eta_t * (load_{t+1} - c_target), theta_min, theta_max)   [G-PATCH APPLIED: registered pure integrator random-walks under telemetry noise; clamp bounds it]`

**Term-by-term:**
- eq1: e_t is the prediction residual for the presented pair only (no future data, no ground truth); dividing by ||v_t||+eps0 makes the gate dimensionless, so theta_t and gamma are scale-free and the refresh gain needs no inverse-norm unit.
- eq2: above threshold the item is treated as unknown: full delta write eta*e_t*k_t^T, which is the closed-form gradient step of the linear readout loss - no backward pass exists or is needed.
- eq3: below threshold the item is known: the SAME rank-1 outer product is written at reduced speed gamma*(theta_t - eps_rel) < eta. TEAM-H overturn: this is still an O(dv*dk) write, so the mechanism is two-speed, not write-sparing.
- eq4: load_t tracks the realized fraction of full writes; rho sets the telemetry window.
- eq5: gate opening too often (load > c_target) raises theta (tightens the gate); clipping to [theta_min, theta_max] stops the registered Brownian drift; the feedback loop is contractive for small eta_t.

**Observable:** eps_rel per step (from the presented pair only), gate-open indicator 1[eps_rel > theta_t], load_t (internal EMA of observables)

**Learned:** M_t (delta writes, both branches), theta_t (scalar SA on load telemetry toward c_target), eta, gamma, c_target, rho are fixed hyperparameters, not learned

### 3. Step-by-step learning algorithm
```text
1. Initialize M_0 = 0 (dv x dk); theta_0 = 0.30 in [theta_min, theta_max]; load_0 = c_target.
2. On each pair (k_t, v_t): read vhat = M_t k_t; e_t = v_t - vhat; eps_rel = ||e_t||/(||v_t||+eps0).
3. Gate: if eps_rel > theta_t, write M += eta*e_t*k_t^T; else write M += gamma*(theta_t-eps_rel)*e_t*k_t^T.
4. Update load EMA (eq4); update clipped theta (eq5).
5. Next pair; no replay, no second pass, no other state.
```
**On each training example:** One unconditional read O(dv*dk) MACs (the gate signal IS the read error), one rank-1 write O(dv*dk) in either branch, gate check O(dv), threshold bookkeeping O(1).

**Changes:** M every step (one of two speeds); theta every step; load every step.

**Unchanged:** Key/value spaces and hyperparameters (eta, gamma, c_target, rho); no replay buffer; optional iterative cleanup identical to standard associative recall.

### 4. Knowledge acquisition
A new pair becomes knowledge through its readout error. Unknown items (eps_rel > theta) take the full delta write eta*e*k^T, the exact closed-form gradient step for a linear readout, so one exposure moves the stored estimate closest to the target in one step. Known items take the refresh branch, whose write magnitude gamma*(theta-eps_rel)*||e|| is a fraction gamma*(theta-eps_rel)/eta of what a plain delta memory would write, so repeated presentations grind stored associations gamma-fold slower. The threshold is not hand-tuned: c_target states the desired fraction of full writes, and the clipped integrator moves theta to the operating point realizing that open-rate on the current stream. Thus the stream's own repetition statistics, not a designer, allocate write budget between acquisition and preservation.

### 5. Retention
What persists: M (all associations), theta (the learned operating point), load (telemetry state). Known items still receive writes, scaled by gamma*(theta-eps_rel)/eta relative to plain delta, so the dominant interference channel of delta memories - repeated overwrites of already-learned rows - is attenuated, not eliminated (TEAM-G overturn of the registered 'stop receiving overwrite pressure' claim). Because both branches write O(dv*dk), compute and traffic equal a plain delta memory (TEAM-H parity); any retention gain must come purely from smaller write magnitudes. Sub-threshold drift is a real failure mode: a drifted item with eps_rel just under theta never triggers a full write and its error persists. theta re-adapts under nonstationary repetition within the clamp range.

### 6. Generalization
Generalization operates through novelty detection and policy transfer. Any pair already predictable from stored rows - including novel keys aligned with learned key directions - scores eps_rel below theta and skips the full write, so acquisition effort concentrates on structure the memory cannot yet produce; error-based novelty detection generalizes across item identity. The operating point transfers across capacity regimes because c_target expresses a policy (an open-rate), not a tuned constant: the same c_target re-derives a suitable theta under changed repetition statistics. In the low-rank variant (M = U V^T, U in R^{dv x r}, V in R^{dk x r}) the identical gate drives the factor updates, so the policy transfers across memory sizes.

**Synthetic example:** 1,000 items, keys/values in R^64 unit-norm; 200k-pair Zipf stream (90% of presentations on 10% of items); then probe recall of all items. Gated memory should show lower tail-item recall error than ungated delta at equal steps; the fixed-theta control arm tests whether adaptivity specifically matters.

### 7. Learning stability
- **convergence**: Argued, not proven. For fixed theta both branches are delta-rule contractions with fixed point e = 0 under eta*||k||^2 < 1 and gamma*theta*||k||^2 < 1 (TEAM-G axis 4); the joint (M, theta) feedback loop has no proof, only boundedness from the clamp.
- **oscillation_divergence**: As registered, theta was a pure integrator: even with E[load] = c_target, telemetry noise random-walks theta out of any operating range (TEAM-G axis 5, decisive). The clamp + EMA patch bounds theta to [theta_min, theta_max] and smooths telemetry; residual risk is a limit cycle between clamp ends under strongly nonstationary streams.
- **catastrophic_interference**: Reduced, not removed: the refresh branch still writes, so known-but-imperfect items keep grinding at relative rate gamma*(theta-eps_rel)/eta (TEAM-G axis 6). Sub-threshold drift accumulates by design: drift keeping eps_rel < theta never triggers correction.
- **initialization_sensitivity**: Low for M (zero init standard). theta_0 above the typical eps_rel stalls acquisition until the load deficit drives theta toward theta_min; the clamp bounds the transient.
- **numerical_stability**: eps0 >= 1e-8 prevents division blowup; EMA and clip are unconditionally stable; no exponentials; write norms bounded by ||e||*||k||.
- **noise_sensitivity**: Value noise inflates eps_rel, opening the gate more often; load rises and theta tightens with lag ~1/eta_t steps (self-correcting in the mean). Sustained noise drives theta to theta_max and freezes acquisition - an honest failure mode; no drift detector exists within the registered identity.

### 8. Computational analysis
- **per_step_cost**: Read vhat = M k: O(dv*dk) MACs every step (unconditional; the gate signal is the read error). Gate check O(dv). Write O(dv*dk) EVERY step in both branches (TEAM-H overturn: the else-branch is a full rank-1 outer product; gamma << eta changes magnitude, not cost). Threshold bookkeeping O(1). Memory traffic: M read + M write, O(dv*dk) words each; no write-traffic saving.
- **hidden_operations**: None backward (delta rule IS the closed-form gradient of the linear readout loss; theta adapts by scalar SA - TEAM-H verified). Registry omissions now budgeted: load telemetry definition (O(1) EMA), norm floor eps0, clamp bounds. No inner loops, no probes, no hidden forward passes.
- **baseline_comparison**: vs a plain delta-rule associative memory of identical size (dv x dk, e.g. 64 x 64 = 4,096 params) trained online by the same delta write - its conventional trainer IS the delta rule; backprop does not apply to an opaque-address outer-product store. Baseline: 1 read + 1 write O(dv*dk) per presentation. Candidate: identical + O(dv) gate + O(1) theta => multiplier 1.0-1.1 (TEAM-H: PARITY). The registered write-sparing claim does not exist.
- **fairness_caveat**: Fair only against the delta memory, not against backprop-trained nets of matched size (different regime: single-pass online association vs multi-epoch supervised fitting). A true skip-below-threshold variant would gain real compute advantage but is a different mechanism (identity-changing) and accumulates uncorrected sub-threshold drift.

**TEAM-H independent derivation:** forward=Read e = v - M*k: O(d^2) MACs (O(d*r) low-rank) EVERY step — the gate signal is the read error, so the read is unconditional; gate check ||e|| O(d).; update=OVERRIDDEN CLAIM: registry says 'write the same order only when the gate opens', but the sketch's ELSE branch is also a full rank-1 outer product M += gamma*(theta-||e||)*e*k^T (gamma<<eta changes magnitude, not cost) — so the write is O(d^2) EVERY step; theta update O(1) from error histogram (closed-form scalar SA).; backward_required=None — verified. Delta rule IS the closed-form gradient of the linear readout loss; theta adapts by scalar stochastic approximation on histogram telemetry; no derivative of any parametric function is needed.; memory traffic=Dominant: M read O(d^2) words + M write O(d^2) words per step (BOTH branches); error histogram O(d). No write-traffic saving vs plain delta memory — the mechanism's own math negates it.; persistent=M: O(d^2) (or O(d*r) low-rank) + theta + histogram O(d).; temporary=Readout/error buffer O(d).; inference=O(d^2) matrix-vector read (O(d*r) low-rank); optional iterative cleanup identical to standard associative recall — no savings.; scaling dominant term=d^2 read/write dominates candidate and baseline identically; linear in T; low-rank r reduces both equally — no asymptotic edge..

### 9. Scaling hypothesis
- **sequence_length**: Linear in stream length T; no recurrence; theta tracks nonstationarity with lag ~1/eta_t steps.
- **representation_dimension**: Full M: dv*dk; low-rank variant U (dv x r) + V (dk x r), r << min(dv, dk); gate cost O(dv) unchanged in both.
- **concept_count**: Associations bounded by classical linear-association capacity (~dk near-orthogonal items at dv precision); gating reallocates the write budget, it does not raise capacity.
- **dataset_size**: Single-pass streaming of any T; load EMA adapts theta to repetition statistics online.
- **memory_capacity**: Same storage as a plain delta memory; the claim is better retention at equal capacity, not larger capacity.

### 10. Minimal falsification experiment
- **task**: Skewed-repetition associative recall: does two-speed gating improve tail retention at equal compute?
- **dataset_generation**: 1,000 items, keys/values in R^64, unit norm; 200k-pair Zipf stream (90% of draws on 10% of items); probe all items after.
- **model_size**: M in R^{64 x 64} = 4,096 params all arms; low-rank arm r = 16.
- **baselines**: (a) plain delta memory; (b) fixed-theta gated delta, grid-swept (critical control); (c) low-rank delta.
- **seeds**: 20 stream seeds.
- **compute_measurement**: MACs per stream; arms matched by stream length (identical op counts - parity is under test).
- **quality_measurement**: Mean squared recall error over all items; tail decile reported separately.
- **failure_threshold**: Adaptive-theta must beat the best fixed-theta arm by >= 10% relative tail MSE, else the adaptive threshold adds nothing.
- **null_expectation**: Adaptive = best fixed theta; both = plain delta within noise: collapse to published gated-delta scaling.

### 11. Prior-art differentiation
**Closest existing equation/algorithm:** Platt's Resource-Allocating Network novelty criterion (1991): commit capacity only when error exceeds a threshold; Gated Delta Networks (Yang, Kautz & Hatamizadeh 2024): delta update scaled by a learned gate; SAGE-style novelty gates for memory writes (TEAM-F2a: KNOWN_VARIANT).

**Side-by-side:** RAN: if ||e|| > delta, allocate; else gradient step. Gated DeltaNet: DeltaM = beta_t*(e k^T), learned magnitude gate. This: the same write at two speeds (eta vs gamma*(theta-eps_rel)) plus theta driven by capacity telemetry. Gate-on = published delta/RAN update; gate-off = magnitude-scaled delta write; only theta's load-feedback is absent from both.

**Exact new interaction:** Only the capacity-load-adaptive threshold - a scalar telemetry controller on the gate - is unclaimed; the novelty-gated write skeleton itself is published.

**TEAM-F2 label:** KNOWN_VARIANT (5 retrieved sources — see PRIOR_ART_VERIFICATION_EXPANSION.md)

### 12. Verdict
**DEV: PRIOR_ART_COLLISION → TEAM-L FINAL: PRIOR_ART_COLLISION**

The core interaction - readout-error-thresholded gating of delta writes - is published (Platt 1991; Gated DeltaNet 2024), and the TEAM-H/G overturns (both branches are full O(d^2) writes, so compute parity; interference reduced, not removed) leave the unclaimed remainder as a magnitude-scaled gated delta plus one scalar feedback controller. That remainder is not load-bearing: the falsification test must show adaptive-theta beating a fixed-theta sweep merely to justify existence. All TEAM-G repairs (load definition, clamp, relative-error normalization) are applied and documented, but they patch the published skeleton rather than distinguish it.


---

## 2. IDEA-0183 — Prototype-Plus-Error-Archetype Codes

*Domain: Representation learning · Source: registry · prov_id: TEAM04A-17 · Lead weighted score: 3.7*

| Reviewer | Outcome |
|---|---|
| DEV verdict | READY_FOR_PROTOTYPE |
| **TEAM-L final** | **READY_FOR_PROTOTYPE** — All G blockers closed identity-preservingly; decisive 2%-lift and 3x-count thresholds price the 1.5-3.0x cost; promotion lifecycle unclaimed (COMBINATION credit due to residual-VQ lineage). |
| TEAM-G adversary | NEEDS_REVISION — NEEDS_REVISION. Required: (1) replace successes_k/n_k > tau with a Beta-posterior lower-confidence bound (min n_k gate) - the registered raw ratio promotes on a single trial; (2) r |
| TEAM-H cost | DISADVANTAGE (1.5-3.0 (matching cost = prototype baseline + A_c*d archetype layer + promotion/merge machinery; worse still if f needs a backward)) |
| TEAM-F2 prior art | COMBINATION — Predictive/residual vector quantization (Rizvi & Pearlman 1995): a first codebook approximates the signal and a second c |

### 1. Formal definition
- **state**: Per class c = 1..C: prototype p_c in R^d (running mean; d = feature dimension); archetype list {(a_{c,j} in R^d residual direction, n_{c,j} in N applications, s_{c,j} in N successes, armed_{c,j} in {0,1})}, j = 1..A_c, A_c <= A_max.
- **inputs**: Labeled stream (x_t in R^d, y_t in {1..C}); features fixed (no representation learning inside the mechanism).
- **outputs**: Class prediction yhat_t in {1..C}; per-class corrected representations q_c = p_c + a_{c,j*(c)} in R^d.
- **parameters**: theta_tol > 0 archetype-match tolerance (residual distance, value units); tau_prom = 0.6 promotion success-rate floor (dimensionless); n_min = 8 minimum applications before promotion (count); tau_dem = 0.3 demotion floor; W_dem = 20 demotion window (count); alpha_p in (0,1] prototype EMA rate; A_max = 16 archetype budget per class (count); tau_m = 0.9 merge cosine threshold; R = 64 merge-validation ring size (count).
- **memory**: Persistent: prototypes C*d, archetypes <= C*A_max*d (sparse), statistics O(C*A_max). Temporary: residual buffer O(d); merge workspace O(A_c*d); per-class validation rings O(R*d).
- **learning_variables**: Archetype lifecycle state - counts n, successes s, armed flags - the statistics-gated promotion/demotion/merge machinery is the learning core.
- **update_variables**: p_c (slow running means); archetype vectors (set at creation, changed only by merges); n, s, armed flags (every application / periodic tests).
- **domains**: Online classification over fixed features; gradient-free; exceptions modeled as recurring residual patterns.

### 2. Mathematical learning rule
**Update equations:**
- `Residual: e_c = x - p_c in R^d; match: j*(c) = argmin_j ||e_c - a_{c,j}||_2 if min_j < theta_tol, else none.`
- `Prediction: yhat = argmin_c ||x - p_c - a_{c,j*(c)}||_2, with a_{c,j*(c)} = 0 when no armed match exists [DEVELOPED: registry left the readout f unspecified; f is fixed as this nearest-corrected-prototype readout, keeping the mechanism gradient-free - a trained parametric f would require a backward pass and void the registered no-backward claim (TEAM-H)]`
- `Statistics: on application of archetype j in class c: n_{c,j} += 1; s_{c,j} += 1[yhat = y].`
- `Creation: if j*(c) undefined: a_{c,new} = e_c; n = 1; s = 0; armed = 0.`
- `Promotion [G-PATCH APPLIED]: armed_{c,j} = 1 iff n_{c,j} >= n_min AND LB_j > tau_prom, where LB_j = BetaCDF^{-1}_{0.05}(s_{c,j}+1, n_{c,j}-s_{c,j}+1) is the 5% quantile of Beta(1+s, 1+n-s); posterior shrinkage penalizes small n (no single-lucky-shot promotion) and the 0.05 quantile is the multiplicity guard across the C*A_max concurrently tested archetypes.`
- `Demotion: an armed archetype whose last-W_dem applications have success rate < tau_dem returns to armed = 0 and is archived (addressable, not applied).`
- `Merge [DEVELOPED]: if A_c > A_max, pick the most-similar pair cos(a_i, a_j) > tau_m; merged vector = the higher-count parent (dominant parent, NOT the mean - TEAM-G axis 5: a mean residual is no observed example's residual and can drop accuracy); counts and successes sum; validation: class-c accuracy on its R-residual ring compared pre/post merge, revert on any drop.`
- `Prototype: p_c <- (1 - alpha_p) p_c + alpha_p * x on each class-c example.`

**Term-by-term:**
- eq1: residuals live in input space; the archetype list is a per-class secondary codebook matched by Euclidean distance under tolerance.
- eq2: armed archetypes correct the prototype before the nearest-prototype readout; unarmed or unmatched classes fall back to the bare prototype - a harmful correction beyond tolerance is structurally impossible.
- eq3: successes are counted only when the archetype actually fires (credit is exact, TEAM-G axis 6); n counts applications.
- eq4: creation is unguarded by design; budget pressure and merges bound the list size.
- eq5: the Beta lower bound rises with both s and n, so a noisy archetype needs repeated confirmation before it can affect predictions - closing the registered winner's-curse hole.
- eq6: hysteresis tau_dem << tau_prom prevents promote/demote chattering at the boundary.
- eq7: merges keep the taxonomy within budget while preserving 'residuals actually observed'; rollback validation catches the post-merge accuracy drop TEAM-G warned about.
- eq8: slow prototype means bound drift; archetype vectors are frozen except at merges.

**Observable:** x_t, y_t (labels at training only), residuals e_c (computed from observables), per-application outcomes 1[yhat = y]

**Learned:** p_c (running means), archetype vectors a_{c,j} (stored residuals, mutated only by merges), lifecycle statistics n, s, armed (drive promotion/demotion/merge)

### 3. Step-by-step learning algorithm
```text
1. Initialize p_c with the first example of class c; archetype lists empty.
2. On (x, y): compute e_c and matches j*(c) for all classes with archetype lists (eq1).
3. Predict yhat (eq2); update n, s of applied archetypes (eq3).
4. If the class-c residual matched nothing within theta_tol: create a candidate archetype (eq4).
5. Every 32 examples: re-evaluate promotions (eq5), demotions (eq6), and merges under budget (eq7) with rollback validation.
6. Update prototype means (eq8); continue the stream.
```
**On each training example:** Prototype match O(C*d); archetype matches O(sum_c A_c * d); updates O(d) + O(1) statistics; merges amortized burst O(A_c^2 * d) under budget pressure.

**Changes:** Prototype means (every example); archetype set (creation/merge events); statistics (every application); armed flags (periodic tests).

**Unchanged:** Feature extractor (frozen); no backward pass anywhere; archived archetypes never deleted.

### 4. Knowledge acquisition
A labeled example tests the prototype path: e_c = x - p_c is matched against the class's armed archetypes within theta_tol; a hit applies the archetype's correction before the nearest-prototype readout, so a recurring exception is served by a reusable second-level prototype rather than an individual memory. A residual no archetype covers creates a candidate archetype: the exception is recorded as a potential concept with count 1. Statistics accumulate; the Beta-LCB promotion gate (n_min applications, 5% lower bound above tau_prom) promotes only corrections statistically distinguishable from noise, closing the winner's curse under the C*A_max multiplicity of concurrent tests. Merges keep the taxonomy within budget via dominant parents with rollback validation. Knowledge accumulates as an inspectable per-class error taxonomy.

### 5. Retention
What persists: prototypes (slow means), all archetype vectors with counts and successes, armed flags, and archived demoted archetypes - the class's error history stays addressable, never deleted. Transient: the residual buffer, merge workspace, and per-class validation rings (last R residuals). No raw data is stored; the taxonomy is the retained knowledge. Prototype drift is bounded by alpha_p; archetype vectors are frozen at creation except for merges, so accumulated corrections do not silently move. Demoted archetypes persist in the archive and can re-arm if renewed evidence passes the promotion gate.

### 6. Generalization
Generalization has three channels. First, corrections are shared within a class: any input whose residual lands within theta_tol of an armed archetype receives that correction, so an exception observed on a few examples transfers to all similarly deformed inputs. Second, the prototype baseline generalizes as usual (class mean), and archetypes refine it only where evidence accumulated - novel inputs get prototype-plus-closest-archetype or bare prototype, never a harmful correction beyond tolerance. Third, genuinely new residual patterns create new archetypes, refining the concept instead of being absorbed into a bigger monolithic model. The taxonomy is inspectable: archetype count and directions can be checked against known confusion modes.

**Synthetic example:** Rotated MNIST: latent rotation angle in {-15, 0, +15} degrees plus pixel noise. Prototype = class mean over mixed angles; archetypes should discover the tilt residual modes; a held-out digit sharing a tilt mode gets corrected. Observable: accuracy lift over bare prototype and archetype count/directions matching the 2 known modes per confusable class.

### 7. Learning stability
- **convergence**: Prototype means: stable (EMA of bounded features). Growth process: as registered it provably over-grows (no promotion guard; at n = 1 one lucky correction promotes); with the Beta-LCB + n_min patch, the chance a pure-noise archetype (true success rate p0) promotes is bounded by a Chernoff-type term exp(-n_min * KL(tau_prom || p0)) - argued, not formally proven. No global convergence claim for the joint (prototypes, archetypes) process.
- **oscillation_divergence**: Promote/demote chattering when a success rate sits near tau_prom is blocked by hysteresis (tau_dem = 0.3 << tau_prom = 0.6) [DEVELOPED]; merge/revert can oscillate if the ring is unrepresentative - bounded by revert-on-any-drop.
- **catastrophic_interference**: Cross-class: none (per-class lists). Within-class: prototype drift under distribution shift corrupts residuals relative to frozen archetypes (registered failure mode); mitigation is slow alpha_p; honest residual risk remains.
- **initialization_sensitivity**: First-seen residuals seed archetypes; early noise creates throwaway archetypes that waste budget until merged or demoted - creation is unguarded by design (only promotion is), so budget pressure is the binding constraint.
- **numerical_stability**: Cosines and norms on bounded features; Beta quantiles evaluated by standard incomplete-beta routines (stable for n <= a few hundred); no exponentials in updates.
- **noise_sensitivity**: Per-example noise inflates ||e_c||, causing spurious creations (budget absorbs) and occasional wrong-archetype applications guarded by theta_tol; rarely-fired-but-critical archetypes accumulate evidence slowly (TEAM-G axis 6) - their promotion is delayed, an honest cost of the significance guard.

### 8. Computational analysis
- **per_step_cost**: Forward: prototype scores O(C*d); archetype matches O(sum_c A_c * d) for classes with lists; readout O(1) per class. Update: prototype EMA O(d); statistics O(1); creation O(d); merges burst O(A_c^2 * d) amortized; NO backward pass (f is a fixed readout, resolving TEAM-H's conditional backward flag by construction).
- **hidden_operations**: Registry omissions now budgeted: the merge operator with dominant-parent rule and rollback validation (rings cost O(R*d) memory); promotion Beta-quantile evaluations (O(1) per test, periodic); demotion windows; hysteresis margins.
- **baseline_comparison**: vs a nearest-prototype classifier with running-mean updates - the same substrate minus the archetype layer, whose conventional trainer IS the running mean (no backprop applies): match O(C*d) + update O(d) per example. Candidate adds O(A_c*d) matching plus lifecycle machinery: multiplier 1.5-3.0 (TEAM-H: DISADVANTAGE); the archetype layer is pure overhead unless its accuracy lift materializes.
- **fairness_caveat**: Fair only against the prototype baseline on identical features; a backprop-trained net (e.g. a 2-layer MLP on the same features) may obtain the same lift - if so, the taxonomy's value is interpretability, not accuracy. Realized A_c is task-noise dependent, so cost comparisons must report it.

**TEAM-H independent derivation:** forward=Prototype prediction f(proto_c) + residual e = x - proto: O(d); archetype nearest-search argmin_k ||e - a_k||: O(A_c*d) per event; f evaluation O(cost(f)).; update=Prototype running mean O(d); archetype creation O(d); promotion test O(1) on success counts; budget merges O(A_c^2 * d) amortized (bursty); demotion/archival O(1).; backward_required=CONDITIONAL. Prototype/count/promotion machinery is closed-form (no gradient), BUT the head f in yhat = f(proto + a_khat) is a learned function whose fitting procedure the sketch never specifies: if f is a trained parametric head, a backward pass through f is REQUIRED and the registry's 'no backward pass' claim fails; only a fixed or linear-delta-rule f is gradient-free. Missing specification named: f's training procedure.; memory traffic=Dominant: archetype-match reads O(A_c*d) words/event + prototype row O(d); update writes O(d); merge events burst O(A_c*d).; persistent=Prototypes C*d + archetypes ~A*d (sparse) + success statistics O(C*A).; temporary=Residual buffer O(d); merge workspace O(A_c*d).; inference=O(C*d) prototype match + O(A_c*d) archetype match + f eval — strictly more than prototype-only readout.; scaling dominant term=A_c*d grows with recurring exceptions; merge events O(A_c^2) burst under budget pressure; C*d matching dominates inference as classes grow..

### 9. Scaling hypothesis
- **sequence_length**: Single-pass streaming; no sequence state; statistics windows bounded (W_dem, R).
- **representation_dimension**: d fixed by the feature map; prototypes C*d; archetypes <= C*A_max*d stored sparse.
- **concept_count**: C classes; <= A_max armed-plus-candidate archetypes each (budget 16); the taxonomy is bounded by construction.
- **dataset_size**: Unbounded stream; promotion quality scales with applications per archetype, so rare exceptions need long streams (honest limitation).
- **memory_capacity**: Persistent O(C*d + C*A_max*d + C*A_max) scalars; strictly larger than the prototype baseline by the archetype layer.

### 10. Minimal falsification experiment
- **task**: Classification with known recurring confusions: do archetypes recover the known error modes and lift accuracy?
- **dataset_generation**: MNIST, 50-dim PCA features (fixed); rotation from {-15, 0, +15} degrees + Gaussian noise (sigma = 0.1); test on fresh draws.
- **model_size**: Prototypes 10*50 = 500 params; archetypes <= 160*50 = 8,000 params (sparse).
- **baselines**: (a) nearest-prototype running mean (substrate); (b) k-NN (k = 15); (c) logistic regression on same features (backprop control).
- **seeds**: 20 (PCA draw, stream order, noise).
- **compute_measurement**: MACs per example and totals; merge/promotion event counts; realized A_c.
- **quality_measurement**: Accuracy; taxonomy fidelity (count/directions vs 2 known modes per confusable class); post-merge delta.
- **failure_threshold**: Lift over prototype baseline < 2% accuracy at any budget, or archetype count > 3x known modes => fail.
- **null_expectation**: Archetypes grow to budget without lift; noise churn; performance = prototype baseline at 1.5-3.0x cost.

### 11. Prior-art differentiation
**Closest existing equation/algorithm:** Predictive Residual Vector Quantization (Rizvi & Pearlman 1995): a first codebook approximates the signal, a second encodes the residual by argmin - the registered match-and-correct step verbatim; prototype concept learning (de la Maza 1991; Snell et al. 2017).

**Side-by-side:** RVQ: decode(c1(x) + c2(x - xhat1)) with static, frequency-blind codebooks. This: yhat = argmin_c ||x - p_c - a_{c,j*}|| with per-class archetypes carrying (n, s) statistics and the promotion gate LB(s, n) > tau_prom with n_min - the statistics-gated lifecycle is the only absent term; the rest is residual quantization.

**Exact new interaction:** Winner's-curse-guarded promotion/demotion of recurring residual patterns into class-level concepts - not found in retrieved sources; residual quantization itself is published.

**TEAM-F2 label:** COMBINATION (3 retrieved sources — see PRIOR_ART_VERIFICATION_EXPANSION.md)

### 12. Verdict
**DEV: READY_FOR_PROTOTYPE → TEAM-L FINAL: READY_FOR_PROTOTYPE**

Every TEAM-G blocker closes within identity: Beta-LCB promotion with an n_min gate [G-PATCH APPLIED], dominant-parent merge with rollback validation [DEVELOPED], and a fixed gradient-free readout resolving TEAM-H's conditional backward-pass flag [DEVELOPED]. The mechanism learns, is falsifiable, and the prior-art label is COMBINATION with the promotion lifecycle unclaimed. READY is priced against TEAM-H's 1.5-3.0x cost disadvantage, which the falsification test must justify.


---

## 3. IDEA-0435 — Dormancy-Consolidation Memory States

*Domain: Unconventional directions · Source: registry · prov_id: TEAM10A-16 · Lead weighted score: 3.65*

| Reviewer | Outcome |
|---|---|
| DEV verdict | READY_FOR_PROTOTYPE |
| **TEAM-L final** | **READY_FOR_PROTOTYPE** — Dormancy-state interaction unclaimed; decisive >= 10% hit-rate/byte vs LRU + static compression at equal P95 latency; gradient-free at parity; inverted cost model and cold-start loop fixed. |
| TEAM-G adversary | NEEDS_REVISION — NEEDS_REVISION. (1) Fix the inverted cost model cost_i(d) = d^2*bytes_active + (1-d)*bytes_dormant (should price active bytes at low dormancy). (2) Break the cue cold-start loop: a |
| TEAM-H cost | PARITY (1.0-1.3 compute parity (scan cost comparable to ANN-index baseline); the real win is persistent-memory reduction N*d -> N_a*d + N_d*s, not compute) |
| TEAM-F2 prior art | COMBINATION — (a) Complementary Learning Systems (McClelland, McNaughton & O'Reilly 1996): hippocampal traces become effectively dorma |

### 1. Formal definition
- **state**: N memory items; item i carries content in three tiers: active vector c_i in R^d (full precision, updatable), dormant sketch s_i in R^{d_s} (compressed, frozen, decodable; d_s << d), deep-dormant signature sigma_i in R^q plus off-index pointer to s_i (q << d_s); dormancy level d_i in [0,1] (0 = active, 1 = deep); cue profile cue_i in R^q (unit norm); utility EMA u_i in [0,1]; staleness counter stal_i in N (queries since last use).
- **inputs**: Query stream x_t in R^q (cue-space context); usage outcomes 1[item used] after each serve.
- **outputs**: Served item content (decoded from the item's current tier); wake decisions; dormancy transitions.
- **parameters**: theta_w > 0 wake strictness (dimensionless, on cosine score); policy w = (a, b, c) in R_{>=0}^3; eta_r in (0,1] policy step; alpha_u, alpha_c in (0,1] usage/cue EMA rates; W_q = 100 probe budget (force one wake per W_q queries); eps_w in [0,1) exploration probability; xi_max > 0 exploration score bonus; W_scale = 10^4 fixed time-scale constant (queries); W_d = 100 re-deepen hysteresis window (queries); delta_f in (0,1] deep-demotion fidelity threshold; kappa > 0 latency penalty weight.
- **memory**: Persistent: active items N_a*d, dormant sketches N_d*d_s, deep-dormant signatures+pointers N_dd*(q+1) - total strictly below the flat N*d store (the genuine advantage); policy w (3 scalars); dormant-utility baseline u_dorm (1 scalar). Temporary: wake/decode buffers O(d).
- **learning_variables**: d_i (placement), cue_i (reactivation interface), w (policy) - content NEVER receives gradients (stores, not gradient steps; TEAM-H verified).
- **update_variables**: u_i, stal_i (every query touching i); d_i (transition events); cue_i (after wake-and-use); w (at wake events).
- **domains**: Memory management for bursty workloads; content-preserving state transitions; no replay, no retraining.

### 2. Mathematical learning rule
**Update equations:**
- `Usage: u_i <- (1 - alpha_u) u_i + alpha_u * 1[item i used]; stal_i <- stal_i + 1 each query, reset to 0 on use.`
- `Deepen: P(deepen i) = sigmoid(a*(1 - u_i) + b*(stal_i/W_scale) - c) [DEVELOPED sign normalization: the registered +a*u_i form deepens HIGH-utility items for a > 0; reparameterized so a, b, c >= 0 all push useless stale items toward dormancy - equivalent to the registered free-sign a]; executes only after W_d queries of disuse (hysteresis, anti-thrash).`
- `Cost model [G-PATCH APPLIED]: cost_i(d_i) = (1 - d_i)^2 * B_a + d_i * B_s, with B_a = d words (active), B_s = d_s words (sketch); the registered d^2*B_a + (1-d)*B_s was inverted (d = 1 is deep-dormant and must price sketch bytes).`
- `Wake score: score_i = cos(x_t, cue_i) - d_i*theta_w + xi_i over dormant and deep-dormant items, xi_i ~ U(0, xi_max) drawn with probability eps_w [G-PATCH APPLIED exploration]; wake the argmax if score > 0. Second clause [G-PATCH APPLIED]: every W_q queries, force-wake the dormant/deep item with maximal stal_i (budgeted probe) - without it, cue cold-start is circular (no wake -> no cue update -> no wake; TEAM-G axes 3/7, decisive).`
- `Cue update [DEVELOPED]: after any wake (cued, forced, or explored) followed by use: cue_i <- normalize((1 - alpha_c) cue_i + alpha_c * x_t) - anchors cues to contexts that actually precede use; never-woken items keep insertion-time cues until a probe reaches them.`
- `Regret attribution [DEVELOPED]: at each wake-and-use of item i: reg_i = u_i^{post} - u_dorm - kappa*(stal_i^{at wake}/W_q), where u_i^{post} is u_i after this wake's usage update and u_dorm is a single running scalar (mean utility of items that stayed dormant over the same window - a counterfactual-free baseline); policy SA: (a, b) <- (a, b) + eta_r * reg_i * (1 - u_i, stal_i/W_scale); c <- c - eta_r * reg_i; clipped to [0, 10]. Attribution is item-local and budgeted; confounding by concurrent causes is acknowledged (TEAM-G axis 6).`
- `Fidelity guard [DEVELOPED]: deep-demotion allowed iff ||decode(s_i) - c_i||_2 / ||c_i||_2 <= delta_f at dormancy entry; failing sketches stay dormant (reversible), never deep-frozen.`
- `Reactivation: dormant -> active restores c_i = decode(s_i) (content-preserving, no retraining); deep -> dormant reloads s_i from the off-index pointer (cost O(d_s)).`

**Term-by-term:**
- eq1: utility and staleness are the only per-item features; both are O(1) to maintain.
- eq2: dormancy is a learned policy over (uselessness, age), not a fixed cache rule; the hysteresis clause prevents wake/deepen thrash.
- eq3: the patched cost is monotone in the right direction: active bytes dominate at d = 0, sketch bytes at d = 1.
- eq4: cosine matching over tiny signatures is the cheap reactivation interface; the d_i*theta_w offset makes deep items harder to wake (wake hysteresis); exploration and forced probes supply the cue-learning signal that breaks the registered circularity.
- eq5: cues learn only from contexts that actually preceded use; insertion-time seeding reduces the cold-start blind period.
- eq6: a worthwhile wake (reg_i > 0) raises the deepen propensity for similar (1 - u, age) profiles; the u_dorm baseline makes the counterfactual explicit and O(1).
- eq7: nothing deep-frozen can be structurally damaged: bad sketches never lose their active form.
- eq8: revival is decode-and-serve; no gradient touches content at any tier.

**Observable:** query contexts x_t, usage outcomes 1[item used], staleness counters (internal clocks), wake events and their causes (cued / forced / explored)

**Learned:** d_i placements (policy-driven transitions), cue_i profiles (EMA over wake-time contexts), w = (a, b, c) policy scalars (SA on item-local regret reg_i), u_dorm baseline scalar

### 3. Step-by-step learning algorithm
```text
1. Init: all items active (d_i = 0); cue_i = insertion-time context; u_i = 1; w = (1, 0.1, 1).
2. Each query x_t: cue-scan all non-active signatures, score_i = cos(x_t, cue_i) - d_i*theta_w (+ exploration bonus w.p. eps_w); wake argmax if positive; every W_q queries, force-wake the most-stale dormant item.
3. Serve the woken or matching active item; log usage; update u_i, stal_i; if used, update cue_i (eq5) and policy w (eq6).
4. Items disused past W_d: draw deepen from eq2; on deepen, compress c_i -> s_i and run the fidelity check (eq7) before any deep demotion.
5. Woken items return to active; hysteresis prevents immediate re-deepening.
```
**On each training example:** Cue scan O(N*q) tiny dot products (q << d_s << d); active serve O(d); logging O(1); transitions O(item size), rare; policy/cue updates O(1)/O(q) at wake events.

**Changes:** u_i, stal_i, tier d_i, cue_i, w, u_dorm - the management layer only.

**Unchanged:** Content semantics (frozen in dormant tiers, stored as-is when active); no replay; serving interface identical to a flat store.

### 4. Knowledge acquisition
Dormancy knowledge accumulates in three learned quantities, none of them content gradients. Usage logging turns queries into utility and staleness; the 3-scalar policy converts (1 - u_i, age) into a deepen probability, so items that stop paying for themselves migrate to cheaper tiers by learned policy rather than a fixed cache rule. Compression executes at the transition (fidelity-checked sketch), so byte cost drops while structure survives. Cue profiles learn contexts that historically precede use: after every wake-and-use the profile EMA-updates toward the query context, making the item findable by contexts predicting its need. Forced probes (one per W_q) guarantee every dormant item periodic cue-learning signal, breaking the registered cold-start circularity. Mistimed decisions return regret; the policy updates by scalar SA.

### 5. Retention
What persists: every item in its current tier (active full precision, dormant compressed sketch, deep-dormant signature plus off-index sketch pointer), all cue profiles, the policy w, and the u_dorm baseline. Nothing is deleted; a deep-dormant item costs O(q) in-index plus one off-index sketch. The footprint N_a*d + N_d*d_s + N_dd*(q+1) is strictly below the flat N*d store - the mechanism's genuine, TEAM-H-confirmed advantage. Dormant content is frozen, so it neither drifts nor interferes; reactivation restores service from the sketch without retraining. Silent damage is bounded by the fidelity guard: an item whose sketch fails the check never loses its active form.

### 6. Generalization
Generalization runs through the cue interface and the shared policy. Cue profiles are unit vectors matched by cosine, so a future context similar (not identical) to learned ones wakes the same item - reactivation generalizes across context variation. The policy w is shared by all items: dormancy wisdom learned on high-traffic items applies immediately to new items through the same (1 - u, age) features. Compression is structure-preserving and fidelity-checked, so revived items serve semantically, not just byte-exactly. Failure history feeds back: mistimed dormancy produces regret that reshapes w for all items.

**Synthetic example:** Bursty key-value workload: 10,000 items in bursts every T_i ~ Pareto(1.5) queries, announced by one of 50 context tokens; between bursts, no queries. After the first burst, dormancy deepens; the cue profile locks onto the context token; the next burst's first query wakes it in one query. LRU evicts it; all-active pays the full footprint.

### 7. Learning stability
- **convergence**: Policy SA on bounded features ((1 - u, stal/W_scale) in [0,1]^2, clipped steps, bounded reg_i): standard stochastic-approximation arguments give local stability of w - argued, not proven. The joint closed loop (policy -> tier distribution -> usage statistics -> policy) has no convergence proof - honest unknown.
- **oscillation_divergence**: Wake/re-deepen thrash is guarded by the W_d hysteresis window and the d_i*theta_w wake offset; the exploration bonus injects bounded score noise and cannot diverge; two items with identical cues compete for one wake - argmax tie-breaking is stable by index order.
- **catastrophic_interference**: None within content (frozen tiers; active items are stores, not overlapping representations). Interference appears as decision interference: a wrong cue match wakes the wrong item (cost: one decode, logged as a false wake); no cross-item gradient contamination exists.
- **initialization_sensitivity**: Cue cold-start is the registered decisive weakness: until first contact, a dormant item is reachable only by forced probe (worst-case delay ~N/W_q queries). Insertion-time cue seeding [DEVELOPED] shortens the blind period; w init (1, 0.1, 1) starts conservatively active.
- **numerical_stability**: Cosines bounded in [-1, 1]; scores in [-1 - theta_w, 1 + xi_max]; sigmoids saturate safely; the fidelity ratio is floored by a ||c_i|| > 0 check.
- **noise_sensitivity**: Noisy contexts dilute cue cosines -> missed wakes (silent, the registered failure mode); exploration keeps a repair path alive; accidental uses bias u_i upward, delaying dormancy - a cost, not a failure.

### 8. Computational analysis
- **per_step_cost**: Query: cue scan over ALL non-active signatures O(N*q) dot products (TEAM-H overturn of the active-fraction-only claim: the scan touches total N; sublinear only with an LSH index on signatures [DEVELOPED option]); active serve O(d); logging O(1); policy/cue updates O(1)/O(q) at wake events; transitions O(item size), rare by W_d.
- **hidden_operations**: Registry omissions now budgeted: forced-probe bookkeeping (staleness counters), fidelity checks at demotion (one decode, O(d_s + d)), re-deepen hysteresis counters, the regret baseline u_dorm, optional LSH build/maintenance on signatures.
- **baseline_comparison**: vs a full-precision flat store (N*d) with hashed O(1) access + LRU; content-based reactivation conventionally = exhaustive scan O(N*d) or an ANN index O(log N * d). Candidate scan O(N*q): compute multiplier 1.0-1.3 (TEAM-H: PARITY); persistent memory N*d -> N_a*d + N_d*d_s + N_dd*(q+1) - the genuine reduction.
- **fairness_caveat**: An ANN baseline (e.g. HNSW) also scans sublinearly at O(N*d) storage, shrinking the compute edge to ~q/d; the honest fight is equal-memory: LRU + static compression vs learned dormancy - wake latency (decode + fidelity check) must be counted; workloads without bursty structure favor plain LRU.

**TEAM-H independent derivation:** forward=Cue match: query vs stored cue signatures of ALL states (dormant + deep-dormant + active): O(N*q) tiny dot products per query (q << d), sublinear only with LSH; active item serve O(d).; update=Usage/EMA logging O(1) per touched item; dormancy policy (a,b,c,d scalars) updated by incremental regret rules O(1) — closed-form; recompression O(item size) on dormancy transitions (rare); cue-profile update O(q) after reactivations.; backward_required=None — verified. Content never receives gradients (writes are stores, not gradient steps); the sigmoid policy is EVALUATED, never differentiated; adaptation is 4-scalar stochastic approximation on measured regret.; memory traffic=Dominant: cue-signature scan O(N*q) reads per query — touches ALL N items regardless of dormancy (registry's 'steady-state cost scales with the active fraction only' PARTIALLY OVERTURNED: true for serves/reads, false for the scan, which scales with total items); transitions O(item size) rare.; persistent=Active items N_a*d full precision + dormant sketches N_d*s + deep-dormant O(1) pointers — strictly LESS than the flat N*d store: the genuine advantage of this mechanism.; temporary=Reactivation buffers O(d).; inference=O(N*q) cue scan + O(d) active serve (LSH → sublinear); same machinery at inference.; scaling dominant term=N*q cue scan grows with TOTAL items; persistent footprint shrinks with dormancy fraction; recompression amortized over transitions..

### 9. Scaling hypothesis
- **sequence_length**: Query stream, unbounded; staleness counters O(1) per item.
- **representation_dimension**: d active, d_s dormant (target d/8), q signature (target 16); footprint scales as N_a*d + N_d*d_s + N_dd*q.
- **concept_count**: Items unbounded; the policy is 3 scalars + 1 baseline, independent of N.
- **dataset_size**: Steady-state compute scales with total N (scan) unless LSH-indexed; footprint scales with the active fraction.
- **memory_capacity**: At 90% dormancy with d_s = d/8: footprint ~ (0.1 + 0.9/8) ~ 0.21x the flat store (>= 4x reduction); the deep tier pushes further.

### 10. Minimal falsification experiment
- **task**: Bursty-access memory: hit-rate per byte and wake latency: learned dormancy vs conventional management at equal memory.
- **dataset_generation**: N = 10,000 items (d = 128); Zipf popularity x burst periods T_i ~ Pareto(1.5); bursts announce via one of 50 context tokens; 2M-query stream.
- **model_size**: Items 10k*128; sketches d_s = 16; signatures q = 16; policy 3 scalars.
- **baselines**: (a) all-active store; (b) LRU at equal bytes; (c) LRU + static compression (critical control).
- **seeds**: 20 workload seeds.
- **compute_measurement**: MACs + bytes per 1k queries; wake-latency histogram (decode + fidelity).
- **quality_measurement**: Hit-rate per MB; silent-miss count; wake precision (wakes leading to use / wakes).
- **failure_threshold**: Must beat LRU + static compression by >= 10% hit-rate per byte at equal P95 latency, else the policy adds nothing.
- **null_expectation**: Policy = static compression on hit-rate, with more silent misses: only compression matters.

### 11. Prior-art differentiation
**Closest existing equation/algorithm:** CLS (McClelland et al. 1996): traces freeze across systems; exemplar compression (Luo 2023): store compressed exemplars; learned memory management (Jiang 2026): utility-driven policies (TEAM-F2a: COMBINATION).

**Side-by-side:** CLS: consolidation = replay into cross-system weights; no per-item state, no revival. Exemplar compression: static, no revival. Learned management: evicts/selects, items never change state. This: per-item dormancy d_i, policy sigmoid(a(1-u) + b*age - c), cost (1-d)^2*B_a + d*B_s, revival cos(x, cue_i) - d_i*theta_w > 0 restoring the SAME content - the only new interaction.

**Exact new interaction:** Dormancy as a learned per-item state with content-preserving cue-armed revival, policy penalized by task regret - not retrieved combined; ingredients published separately.

**TEAM-F2 label:** COMBINATION (7 retrieved sources — see PRIOR_ART_VERIFICATION_EXPANSION.md)

### 12. Verdict
**DEV: READY_FOR_PROTOTYPE → TEAM-L FINAL: READY_FOR_PROTOTYPE**

TEAM-G's decisive items close as short patches: the inverted cost model is fixed and forced-probe exploration breaks the cue cold-start circularity [G-PATCH APPLIED], while regret attribution, fidelity guarding, and hysteresis are developed within identity [DEVELOPED]. The mechanism is gradient-free (TEAM-H verified), compute-parity with a genuine persistent-memory reduction, and prior-art label COMBINATION with the dormancy-state interaction unclaimed. READY is priced on the falsification test against static compression.


---

## 4. IDEA-0453 — Combinatorial Patterning Code Growth

*Domain: Unconventional directions · Source: registry · prov_id: TEAM10C-02 · Lead weighted score: 3.65*

| Reviewer | Outcome |
|---|---|
| DEV verdict | MATHEMATICAL_REVISION_REQUIRED |
| **TEAM-L final** | **MATHEMATICAL_REVISION_REQUIRED** — Registered zone algebra caps at K+1 zones - the growth claim does not exist in registered math; hierarchical path-conjunction repair must be registered first; ~0.35x contingent on freeze discipline. |
| TEAM-G adversary | NEEDS_REVISION — NEEDS_REVISION (severe). The registered zone algebra prod_k H(g_k*r_i - b_k) realizes at most K+1 zones on a single monotone axis (each factor's indicator flips once), so the centr |
| TEAM-H cost | ADVANTAGE (0.2-0.5 (approx 1/#zones + routing overhead; contingent on routing correctness and freeze discipline — drift-induced re-thawing would erase it)) |
| TEAM-F2 prior art | COMBINATION — (a) Adaptive mixtures of local experts (Jacobs, Jordan et al. 1991): gate partitions inputs among expert modules. (b) Dy |

### 1. Formal definition
- **state**: A zone tree over W = sum_Z n_Z parameters: leaf zone Z holds role program theta_Z in R^{n_Z}; leaf address = ordered conjunction of path tests {(k_j, sign_j, b_j)}, factors k_j drawn from a probe bank {w_k in R^d, k = 1..K} (fixed unit vectors), sign_j in {+1, -1}, thresholds b_j in R; per-leaf consolidation state (age, frozen flag, birth index); factor level g_k in R_+ (EMA of |w_k^T x|, dimensionless); unit rank r_i in R_+ (EMA of |activation| of unit i, dimensionless); D in N current split depth.
- **inputs**: Task-streamed examples (x in R^d, y); batch factor statistics.
- **outputs**: Zone routing decision (which leaf serves x); prediction f_{theta_Z}(x); growth decisions (split or not).
- **parameters**: K = 8 probe directions (fixed random unit vectors); q_split = 0.9 split quantile; tau_nov > 0 novelty margin threshold; B = 8 novelty window (batches); W_cons consolidation window (steps); eta > 0 zone SGD rate; eta_f in (0,1] factor-level rate; tau_blend > 0 top-2 blend temperature.
- **memory**: Persistent: per-leaf programs (sum n_Z = W), path thresholds O(D) per leaf, consolidation flags, birth indexes; factor levels O(K). Temporary: routing margins O(#leaves); novelty detector state O(K) integrators.
- **learning_variables**: The active leaf's program theta_Z (the only plastic parameters); the leaf set (growth); factor levels g_k (slow statistics).
- **update_variables**: theta_Z of the routed leaf (SGD, backward through that leaf only); path thresholds of the active leaf (only before freezing); the leaf set (split events).
- **domains**: Task-incremental learning with frozen predecessors; hard addressing; gradient flow confined to one leaf.

### 2. Mathematical learning rule
**Update equations:**
- `Leaf address [G-PATCH APPLIED - the registered code zone_i = prod_k H(g_k*r_i - b_k) collapses K factors into ONE bit and, along one collinear axis, realizes at most K+1 distinct addresses as r varies, NOT 2^K (TEAM-G axis 5, decisive); the hierarchical path-conjunction form below restores exponential-in-depth addressing while preserving the registered principle 'new zone = unused factor-threshold conjunction; predecessors freeze']: leaf Z accepts x iff prod_{(k_j, sign_j, b_j) in path(Z)} H(sign_j*(w_{k_j}^T x - b_j)) = 1, with H the Heaviside step.`
- `Routing: rank leaves by path margin m(x, Z) = min_j sign_j*(w_{k_j}^T x - b_j); training routes to the top leaf; inference blends the top-2 leaves with softmax(m/tau_blend) weights; if no leaf accepts (all margins < 0), route to the argmax-margin leaf and log the batch as low-margin.`
- `Novelty [DEVELOPED]: a batch is novel iff its mean routing margin < tau_nov for B consecutive batches; the best-matching leaf is selected for split.`
- `Split [G-PATCH APPLIED]: k* = argmax_k Var_{x in batch}(w_k^T x); b_new = quantile_{q_split}(w_{k*}^T x | batch); new leaf Z+ = parent tests AND (k*, +1, b_new) with a fresh program; sibling Z- = parent tests AND (k*, -1, b_new) inherits the parent's program; the parent retires frozen. Factor reuse across nodes gives <= 2^D leaves at depth D regardless of K.`
- `Zone training: theta_{Z(x)} <- theta_{Z(x)} - eta * grad_{theta_Z} L(x, y; theta_Z) - a REAL backward pass through the active leaf only (~2x leaf forward; TEAM-H overturns the zero-backward claim). Frozen leaves: delta_theta = 0 AND path thresholds clamped [G-PATCH APPLIED: TEAM-G axis 4 - quantile drift must not re-address frozen zones].`
- `Unit assignment [DEVELOPED]: at leaf opening, unit i joins Z iff its rank r_i falls in the leaf's rank interval; the leaf's birth index records acquisition order (preserves the registered collinear-axis bookkeeping).`
- `Factor levels: g_k <- (1 - eta_f) g_k + eta_f * |w_k^T x| (slow statistics; g_k and thresholds freeze alongside consolidated leaves).`

**Term-by-term:**
- eq1: an address is now a conjunction of factor-threshold tests along a root-to-leaf path - the product of Heavisides the registry intended, made expressive by per-node thresholds and factor reuse.
- eq2: margins are the routing confidence; the top-2 blend covers boundary inputs per the registered inference rule.
- eq3: novelty is observable (margins only), budgeted (one window statistic), and gated by B to prevent split chattering.
- eq4: growth opens the unused conjunction on the sparse tail (0.9 quantile) of the highest-variance factor; sibling-inherits/fresh-init preserves the parent regime.
- eq5: learning is confined to the routed leaf; freezing protects BOTH parameters and boundaries, closing the re-addressing leak TEAM-G found in the registered freeze rule.
- eq6: units are assigned by rank intervals at opening time, so membership is static once set - quantile drift cannot move frozen units.
- eq7: factor levels are running input statistics, the registered 'update factor levels slowly'; they freeze with their leaf.

**Observable:** (x, y) per example, factor responses w_k^T x (K scalars per example), routing margins (computed from observables), batch novelty flags

**Learned:** theta_Z per leaf (SGD on routed data), the leaf set and path thresholds (growth events), factor levels g_k (slow EMAs), consolidation/freeze states

### 3. Step-by-step learning algorithm
```text
1. Init: single root leaf (empty path), program theta_root in R^{n_root}, not frozen.
2. Each batch: compute factor responses; route examples to leaves (eq1-2); update ONLY routed leaves' programs by SGD with backward (eq5); all other leaves untouched.
3. Update factor levels (eq7); maintain the B-batch novelty window (eq3).
4. On novelty: split the best-matching leaf (eq4): new conjunction opens with a fresh program, the sibling inherits, the parent retires frozen; record birth index.
5. After W_cons steps without novelty in a leaf: freeze its program and clamp its path thresholds (write-protect).
6. Inference: route (top-2 blend) and serve; no parameter changes.
```
**On each training example:** Routing O(K) dot products + O(#leaves) margin minima; ONE leaf forward O(n_Z*d) + ONE leaf backward (~2x forward) - a full-network backward never runs; frozen leaves cost zero update traffic.

**Changes:** The active leaf's program (every routed batch); the leaf set and thresholds (split events); factor levels (every batch, slow).

**Unchanged:** Frozen leaves (programs AND thresholds); the probe bank w_k (fixed); the parameter budget W only grows by splits, never shrinks.

### 4. Knowledge acquisition
Growth is addressing, not rebalancing. Input statistics reveal a regime the current leaf set cannot separate: the novelty detector fires after B consecutive low-margin batches, and the best-matching leaf splits on its highest-variance factor at the 0.9 quantile. The new conjunction address opens with a fresh role program trained only on routed data; the sibling keeps the parent's program; the parent retires frozen. Earlier leaves - including their path thresholds - are clamped, so acquired skills cannot be re-addressed by later statistics (the registered retention principle, extended to boundaries per TEAM-G). Consolidation windows freeze each leaf after its traffic subsides. Unit ranks and birth indexes preserve the registered collinear acquisition-order bookkeeping; factor reuse across nodes is what restores combinatorial growth.

### 5. Retention
What persists: every leaf's program and path thresholds (frozen after consolidation), the leaf set with birth order, and factor levels. Frozen leaves are write-protected in BOTH parameters and boundaries, so old skills keep their addresses forever; interference is bounded to the currently active leaf. Memory grows monotonically with splits (sum n_Z = W); nothing deletes or overwrites prior zones. The collinear acquisition order survives as leaf birth indexes, preserving the registered 'addresses encode when skills were learned' property.

### 6. Generalization
Transfer runs through the addressing structure. An unfamiliar input is routed by its factor signature to the accepting leaf with the largest margin; inputs sharing a factor conjunction are served by the same learned program, so within-regime generalization is automatic, and top-2 blending covers boundary inputs. New regimes do not touch old programs: growth opens a fresh conjunction and freezes predecessors, making backward interference structurally zero. The probe bank is shared across leaves, so signature geometry - and therefore routing behavior - transfers as tasks accumulate.

**Synthetic example:** Split-CIFAR-10, 2 classes per task, 5 tasks streamed disjointly with frozen random-projection features (100-d). Each task should open exactly one new conjunction leaf; old-task accuracy must hold at freeze. Observable: zone-growth accuracy >= shared-net baseline at equal parameters, old-task routing accuracy >= 90%, and per-step compute ~0.35x full-network backprop.

### 7. Learning stability
- **convergence**: Per-leaf SGD on routed data is standard and stable for small eta. The joint loop (growth -> routing -> data partition -> growth) has NO convergence proof; growth terminates only if novelty stops firing - honest unknown.
- **oscillation_divergence**: Boundary thrash (registered failure mode): quantile thresholds moving with input statistics can re-address frozen units - closed by threshold clamping at freeze [G-PATCH]; split/no-split chattering is guarded by the B-batch window and the 0.9 quantile (splits open on the sparse tail, not the median).
- **catastrophic_interference**: Structurally zero across frozen leaves (no gradients, no threshold movement). Residual risk: routing errors send foreign data into the ACTIVE leaf and poison its program; a margin-gated update rule (skip examples with margin < tau_nov) mitigates at slower-fit cost [DEVELOPED option].
- **initialization_sensitivity**: The probe-bank draw changes which conjunctions are expressible - results must average over probe draws (seeded); root program init is standard.
- **numerical_stability**: Heaviside routing is piecewise-constant - no gradients through routing (by design; per-leaf gradients only); quantiles on finite batches are well-defined; the only exponential is the bounded top-2 softmax.
- **noise_sensitivity**: Label noise poisons the active leaf like any SGD net; input noise shifts signatures and can misroute boundary examples (top-2 blend absorbs); factor-level noise is smoothed by eta_f << 1.

### 8. Computational analysis
- **per_step_cost**: Routing O(K) dot products + O(#leaves) margin minima; ONE active-leaf forward O(n_Z*d); ONE active-leaf backward ~2x forward (TEAM-H overturn: a real backward pass IS required, confined to one leaf); frozen leaves: zero read/write traffic; factor levels O(K).
- **hidden_operations**: Registry omissions now budgeted: the novelty detector (margins + B-batch window), split machinery (per-factor variance/quantile), consolidation bookkeeping, top-2 blend weights, unit-rank EMAs r_i. The registered 'no full-network backward pass' is literally true but hid a per-leaf backward (TEAM-H: OVERTURNED as misleading).
- **baseline_comparison**: vs a single shared network of the SAME total budget W = sum n_Z (e.g. 5 leaves x 100x2 heads vs one 100x10 head, ~1,000 params) trained by conventional SGD/backprop on EVERY example (forward + backward over all W per step): the candidate touches n_Z << W per step; multiplier ~0.35x (0.2-0.5, TEAM-H: ADVANTAGE), contingent on routing purity and freeze discipline.
- **fairness_caveat**: The advantage assumes routing errors stay rare; drift-induced re-thawing or misrouting would erase it. The shared net sees all data every step (more effective epochs per parameter), so accuracy parity is the open empirical question - exactly the falsification test. Equal-parameter comparison favors the candidate on compute only.

**TEAM-H independent derivation:** forward=Factor-signature routing O(K) rank comparisons; ONE active-zone forward O(n_z*d) per step (top-2 blend at inference: 2 zone forwards).; update=The sketch contains an EXPLICIT gradient: theta_zone += eta*grad_zone(L_routed) — per-zone backprop through n_z params IS required. Registry's 'no full-network backward pass' is literally true but hides a real backward (OVERTURNED as misleading). Factor-level updates O(K) from input statistics; novelty/quantile updates O(K); zone opening O(1) + fresh program.; backward_required=Yes — backward through the ACTIVE zone program only (~2x zone forward); frozen zones need none. Zero-backward claim rejected.; memory traffic=Dominant: active-zone params read/write O(n_z) per step; frozen zones write-protected (0 traffic) — genuine traffic reduction vs full-network training; factor integrators O(K).; persistent=Per-zone programs sum(n_z) ~= W total + boundaries O(K) + factor levels O(K).; temporary=Factor-level integrators O(K); novelty-detector state O(K).; inference=Routing O(K) + 1-2 zone forwards O(n_z*d) — genuine sparse inference.; scaling dominant term=Per-step cost stays at n_z as zones grow with dataset (advantage grows with #zones); routing O(#factors) linear; K factor integrators..

### 9. Scaling hypothesis
- **sequence_length**: Task stream; leaf birth order = acquisition order; no recurrence within a task.
- **representation_dimension**: Input d (features frozen); per-leaf programs n_Z; total W grows by one head per split.
- **concept_count**: Leaves <= 2^D at split depth D, with the K factors reused across nodes - the patched combinatorial capacity is exponential in DEPTH, not in the registered K alone (honest restatement).
- **dataset_size**: Per-leaf data partition; novelty requires B-batch evidence; steady-state per-step cost stays n_Z as leaves grow (the advantage grows with zone count).
- **memory_capacity**: W parameters + O(K) factor levels + O(D) thresholds per leaf; no compression claim.

### 10. Minimal falsification experiment
- **task**: 5-task split benchmark, frozen predecessors: does conjunction-addressed growth match a shared net at equal params?
- **dataset_generation**: Split-CIFAR-10 (2 classes/task, disjoint streams); frozen random projection to 100-d features.
- **model_size**: 5 x (100x2) leaf heads ~ 1,000 params + K = 8 probes; shared 100x10 head = 1,000 params.
- **baselines**: (a) shared net, SGD throughout; (b) EWC-regularized shared net; (c) progressive net (new branch per task, no conjunction addressing).
- **seeds**: 20 (probe draws, task order, init).
- **compute_measurement**: MACs per task stream: candidate (route + leaf fwd/bwd) vs baseline (full fwd/bwd).
- **quality_measurement**: Final accuracy over 5 tasks; backward transfer after each split; routing accuracy.
- **failure_threshold**: Zone-growth accuracy < shared-net at equal params (registry's own test), or old-task routing accuracy < 90% => fail.
- **null_expectation**: Leaves mis-route or thrash; accuracy ~ shared net at higher bookkeeping; the ~0.35x edge evaporates under re-thawing.

### 11. Prior-art differentiation
**Closest existing equation/algorithm:** Mixtures of local experts (Jacobs et al. 1991): gating partitions inputs among experts; Dynamically Expandable Networks (Yoon 2017): grow for new regimes, freeze old; PackNet (Mallya & Lazebnik 2017): freeze/prune (TEAM-F2a: COMBINATION).

**Side-by-side:** MoE: learned gates rebalance FIXED experts; DEN: grows by error/utility. This: leaf address = conjunction prod_j H(sign_j*(w_{k_j}^T x - b_j)); growth opens an UNUSED conjunction at a factor's 0.9 quantile; predecessors freeze INCLUDING boundaries. H(g*r - b) appears in hard MoE routing; the conjunction-address trigger and freeze-with-boundaries appear in no retrieved paper.

**Exact new interaction:** Factor-conjunction addressing deciding WHERE new capacity opens (Hox-style kernel; TEAM-F2a arXiv: NO_RESULTS) - the batch's strongest distinctness; gating, expansion, freezing each published.

**TEAM-F2 label:** COMBINATION (5 retrieved sources — see PRIOR_ART_VERIFICATION_EXPANSION.md)

### 12. Verdict
**DEV: MATHEMATICAL_REVISION_REQUIRED → TEAM-L FINAL: MATHEMATICAL_REVISION_REQUIRED**

TEAM-G's decisive finding stands: the registered code prod_k H(g_k*r_i - b_k) realizes at most K+1 zones, so the combinatorial-growth claim does not exist in the registered math. The hierarchical path-conjunction repair [G-PATCH APPLIED] restores exponential-in-depth addressing with freeze-with-boundaries discipline, but it replaces the registered equation family and adds required router/novelty equations, hence revision before prototype. If the single global collinear axis is deemed essential to identity, the candidate is REQUIRES_NEW_ID instead.


---

## 5. IDEA-0479 — Log-Ratio Gear Skill Composition

*Domain: Unconventional directions · Source: registry · prov_id: TEAM10D-15 · Lead weighted score: 3.65*

| Reviewer | Outcome |
|---|---|
| DEV verdict | REJECTED |
| **TEAM-L final** | **REJECTED** — Measure-one insertion degenerates to keyed memorization (catalog ~ #targets, composition share -> 0); only composition-preserving repair is published power-of-two quantization. |
| TEAM-G adversary | NEEDS_REVISION — NEEDS_REVISION. (1) The insertion condition 'residual rho = log r - sum_{S*} log g > floor' fires only on POSITIVE residuals: overshooting composites (rho < -floor) never trigger c |
| TEAM-H cost | DISADVANTAGE (1.5-2.5 (subset-sum search overhead vs direct fits; flips to large ADVANTAGE ONLY if the conventional alternative is forced to be a backprop composer)) |
| TEAM-F2 prior art | COMBINATION — (a) Successor features (Barreto et al. 2016): skills/behaviors composed by linear combination; adaptive successor-featur |

### 1. Formal definition
- **state**: Catalog G = {g_1, ..., g_m} subset R_+ (positive scalar gears, dimensionless ratios); term budget k in N (k <= 3); floor phi > 0 (log-space tolerance, dimensionless); decomposition cache (exact recorded covers per observed target); per-gear usage counters.
- **inputs**: Task stream with demanded ratio r_t in R_+ [DEVELOPED interface restriction: r must be directly measurable as ||y_t||/||x_t|| (scale-type transformations: rescaling, gain scheduling, zoom); TEAM-H flagged the r-extraction pipeline as an unregistered hidden computation; direction-bearing transformations are out of scope - 1-D log space].
- **outputs**: Decomposition S*(r) (mesh sequence, |S*| <= k) with residual rho; composite ratio prod_{g in S*} g * exp(rho); insertion decisions.
- **parameters**: k = 3 term budget (count); phi = 0.05 floor (log units, ~5% ratio error); m_max = 100 catalog budget (count); pruning window E_p = 10^4 episodes (count); log-ratio clip range [-20, 20].
- **memory**: Persistent: catalog O(m) scalars + cache O(#covered targets) + usage counters O(m). Temporary: greedy scan workspace O(1) (O(m^{k/2}) with meet-in-the-middle, O(m^k) naive subset search).
- **learning_variables**: The catalog itself - growth by certified-coverage-failure insertion, optional pruning; no continuous parameters, no gradients anywhere (TEAM-H verified).
- **update_variables**: G (insertions/prunes), the cache, usage counters.
- **domains**: Scalar multiplicative transformation magnitudes; composition = multiplication; learning = discrete catalog growth.

### 2. Mathematical learning rule
**Update equations:**
- `Ratio extraction: r_t = ||y_t||_2 / ||x_t||_2 in R_+ (scale-type tasks only).`
- `Greedy decomposition [G-PATCH APPLIED - TEAM-G axis 2: the registered argmin over subsets |S| <= k was computed greedily, so the registered coverage guarantee was derived for a search the system does not run; greedy is hereby canonical and all guarantees are stated for it]: rho_0 = log r_t; repeat up to k times: g* = argmin_{g in G} |rho_cur - log g|; rho_cur <- rho_cur - log g*; S* accumulates g*; stop early when |rho_cur| <= phi.`
- `Insertion: if |rho_cur| > phi: G <- G union {exp(rho_cur)} (a corrective gear, valid for either sign of rho_cur); record the exact cover for the trigger: S* union {exp(rho_cur)} (k+1 terms, residual 0); increment usage counters.`
- `Inference: given target r, run the greedy decomposition; output the mesh S* and the composite transformation prod g; if |rho| > phi, the target is out of coverage until insertion fires - coverage of UNSEEN ratios is NOT guaranteed (TEAM-G axis 4 overturns the registered 'max residual <= floor after insertion' as overreaching; it holds for the trigger ratio via the cached exact cover only).`
- `Optional pruning: if |G| > m_max, remove gears unused for E_p episodes (trades coverage for size; creates no reuse).`

**Term-by-term:**
- eq1: the only task signal; a dimensionless positive scalar; its extraction is a declared task interface, not a mechanism-internal computation.
- eq2: log converts multiplication into addition; greedy picks the gear closest to the current residual in log space, at most k terms.
- eq3: insertion fires on the system's OWN greedy failure - 'provably cannot cover' henceforth means 'uncovered by canonical <=k greedy search' (an honest narrowing); exp(rho_cur) makes the cached cover exact for the trigger.
- eq4: inference is O(k) lookup-and-multiply; the composite transformation is the product of engaged gears.
- eq5: pruning is the only pressure against growth, and it trades coverage for size - it creates no composition.

**Observable:** r_t per task (from measurable magnitudes), greedy residuals rho_cur, insertion events, per-gear usage counts

**Learned:** catalog G (discrete, certified-insertion growth), the decomposition cache (exact covers), usage statistics

### 3. Step-by-step learning algorithm
```text
1. Init: G empty (the first target always inserts) or seeded {2^j, j = -3..3} [DEVELOPED option; seeding is a hyperparameter, not learned].
2. On task t: measure r_t; greedy decompose (eq2).
3. If |rho| <= phi: serve the mesh (composition - zero new parameters); else insert the corrective gear (eq3) and cache the exact cover.
4. Update usage counters; prune if over budget (eq5).
5. Report catalog size and composition share (fraction of targets served by gears reused >= 2 times) - the health metric.
```
**On each training example:** Greedy scan O(m*k) (k <= 3) or O(m^{k/2}) meet-in-the-middle; insertion O(1); inference O(k).

**Changes:** The catalog (insertion/prune events), the cache, usage counters.

**Unchanged:** Existing gears (never modified - discrete assets); k and phi (hyperparameters); no gradient step anywhere.

### 4. Knowledge acquisition
A task contributes knowledge only through its demanded ratio r. The catalog attempts a <=k-term log-space cover; success within phi means the skill is GENERATED from existing gears - composition with zero new parameters, the mechanism's entire value proposition. Failure is an observed coverage failure: one corrective gear exp(residual) is inserted, exactly covering the trigger via the cache. Knowledge thus accumulates as permanent discrete assets with recorded exact decompositions. The reuse hypothesis lives or dies on what happens next: nothing pushes the new gear to compose with anything - TEAM-G's measure-zero argument shows generic log-ratios fail every finite catalog, so insertion fires on nearly every novel target and the catalog tracks distinct-target count. Development confirms the degenerate branch is generic.

### 5. Retention
What persists: every gear ever inserted (permanent by default), the exact-cover cache, usage counters. Coverage of OBSERVED ratios persists by construction (cached exact covers); coverage of UNSEEN ratios is unbounded until each triggers its own insertion (TEAM-G axis 4). Pruning is the only loss channel and trades coverage for size. Nothing decays and nothing interferes - discrete assets do not overlap. The retention claim is therefore trivially true and hollow: retention of a catalog that grows one-for-one with targets is memorization with extra steps.

### 6. Generalization
In principle, m gears with budget k generate up to ~m^k composite ratios for free: unseen targets that factor over the catalog are served exactly, near-factors within phi, and inference is O(k) - the multiplicative lattice is the generalization mechanism. Success case: targets that are products of a few base gears (e.g. rescales 2x3, 2x2, 3x3 from catalog {2, 3}) compose exactly and never insert. The generic case is the opposite: log-uniform targets almost surely do not factor over any finite catalog; every target inserts; the catalog becomes a keyed store of observed ratios. Generalization exists only on multiplicatively structured task families - a condition the rule neither detects nor enforces.

**Synthetic example:** Two regimes: (a) targets = products of 2 hidden base gears (2 and 3), k = 2: catalog converges to {2, 3}, composition share -> 1, insertions stop; (b) targets log-uniform in [10^-2, 10^2]: catalog -> #distinct targets, share -> 0 - the degenerate branch TEAM-G proved generic.

### 7. Learning stability
- **convergence**: Insertion is monotone (the set only grows; pruning optional) - no oscillation in G; 'convergence' means catalog stabilization, which occurs only if targets come from a finite multiplicative lattice - generically it never stabilizes (TEAM-G axis 5, decisive).
- **oscillation_divergence**: None in the set dynamics; divergence in SIZE: the catalog grows without bound on generic streams until m_max forces pruning, which then degrades coverage - a growth/coverage tension with no equilibrium mechanism inside the registered identity.
- **catastrophic_interference**: None (disjoint discrete assets); the failure mode is the absence of interference-relevant structure at all: gears that never compose just sit there.
- **initialization_sensitivity**: Empty catalog: the first target inserts immediately; a seeded geometric lattice {2^j} covers scales first and defers task-specific insertions - initialization changes the growth trajectory but not the generic degeneracy.
- **numerical_stability**: All arithmetic in log space; log r clipped to [-20, 20]; exp/log round-trips exact to double precision for <= 3-term products; no divisions by vanishing quantities.
- **noise_sensitivity**: Measurement noise on r with scale above phi causes spurious insertions (each noisy replicate inserts its own corrective gear); phi must exceed the noise floor - a task-calibration requirement registered nowhere [DEVELOPED note].

### 8. Computational analysis
- **per_step_cost**: Per task: ratio extraction O(||x|| + ||y||); greedy decomposition O(m*k) scan (k <= 3) or O(m^{k/2}) meet-in-the-middle - a genuine inner SEARCH loop the stripped baseline does not pay (TEAM-H); insertion O(1); inference O(k) lookup-and-multiply.
- **hidden_operations**: Registry omissions now budgeted: the r-extraction pipeline (declared task interface after TEAM-H flagged it), the canonical-greedy consistency fix, usage counters for pruning, and the composition-share health metric.
- **baseline_comparison**: vs direct per-gear scalar fitting by delta rule on log-residuals (O(m) mul-adds per task, NO search - the conventional trainer when skills are directly parameterizable): multiplier 1.5-2.5 (TEAM-H: DISADVANTAGE). It flips to an advantage only if the conventional alternative is forced to be a backprop composer (2-layer MLP over log-features) - a strawman for scalar ratio tasks.
- **fairness_caveat**: Fair only on scale-type tasks where r is directly measurable; on tasks requiring a learned executor to estimate r, pipeline cost dominates everything. The backprop-composer baseline is fair only if outputs must be composed from continuous skill embeddings - not the case here.

**TEAM-H independent derivation:** forward=Log demanded ratio O(1); k-term subset-sum decomposition in log space: greedy O(m*k) (meet-in-the-middle O(m^(k/2)), naive O(m^k)) — a genuine inner SEARCH loop per task that the stripped baseline does not pay.; update=Corrective-gear insertion O(1); pruning sweep O(m) periodic; coverage-cache update O(1).; backward_required=None — verified. Gears are scalars; decomposition is combinatorial search; insertion closed-form; no fitted parametric function anywhere.; memory traffic=Catalog scan O(m) scalar reads per search; write O(1); coverage cache.; persistent=Catalog O(m) scalars + coverage cache — minimal.; temporary=Decomposition search workspace O(m^k) worst case (O(m^(k/2)) meet-in-the-middle).; inference=O(k) lookup + multiplies — near-zero; genuine.; scaling dominant term=m*k greedy search per task; workspace m^k worst case; catalog growth vs pruning trade-off..

### 9. Scaling hypothesis
- **sequence_length**: Task stream; no order dependence except cache growth.
- **representation_dimension**: 1 (scalar ratios); direction-bearing transformations are out of scope by construction - extending to ratio vectors is a redesign, not a patch.
- **concept_count**: Catalog m <= m_max = 100; nominal composites <= m^k, realized composites = gears actually reused (near 1 per gear on generic streams).
- **dataset_size**: Unbounded stream; steady-state catalog size ~ number of distinct targets on generic streams (the degeneracy).
- **memory_capacity**: O(m) scalars + cache O(#targets) - the cache, not the catalog, is the honest store.

### 10. Minimal falsification experiment
- **task**: The registry's own test: catalog growth vs achievable residual on random targets - does multiplicative reuse emerge?
- **dataset_generation**: 10,000 targets; regime (a) products of 2 hidden base gears (composition possible); regime (b) log-uniform [10^-2, 10^2] (generic); k = 2, phi = 0.05.
- **model_size**: Catalog <= 100 scalars + cache.
- **baselines**: (a) direct per-gear delta fits; (b) power-of-two fixed-lattice quantization (published cousin); (c) plain per-target storage.
- **seeds**: 20 target draws.
- **compute_measurement**: MACs per task (search loop counted); catalog-size trajectory; insertion count.
- **quality_measurement**: Residual distribution; composition share (gears reused >= 2x); catalog size vs #distinct targets.
- **failure_threshold**: Composition share < 20% or catalog >= 500 (approaching #targets) => the reuse hypothesis fails (registry's own criterion).
- **null_expectation**: Regime (b): catalog ~ #targets, share -> 0 (measure-zero); regime (a) escapes only by recovering hidden gears - system identification, not composition.

### 11. Prior-art differentiation
**Closest existing equation/algorithm:** OMP lineage (Mallat & Zhang 1993; Rath & Guillermot 2009): <= k dictionary atoms, residual-driven insertion; power-of-two quantization (Przewlocka-Rus 2022): sums over a FIXED log-2 lattice; successor features (Barreto 2016): additive composition (TEAM-F2a: COMBINATION).

**Side-by-side:** OMP: vector dictionary, residual atom insertion, no coverage certification. Power-of-two: FIXED geometric lattice - exactly the reuse structure this mechanism lacks. This: scalar multiplicative catalog, insertion on certified greedy-coverage failure. The certified-coverage insertion is unclaimed - and precisely the term that degenerates to memorization.

**Exact new interaction:** Coverage-certified composition via a small multiplicative basis with floor-gated insertion - not found in retrieved sources; as an operation, standard 1-D sparse quantization with dictionary growth.

**TEAM-F2 label:** COMBINATION (5 retrieved sources — see PRIOR_ART_VERIFICATION_EXPANSION.md)

### 12. Verdict
**DEV: REJECTED → TEAM-L FINAL: REJECTED**

Development confirms TEAM-G's decisive degeneracy: on generic real ratios the certified-coverage-failure insertion rule fires on nearly every novel target (finite catalogs cover measure-zero sets), so the catalog grows one-for-one with distinct targets, composition share goes to zero, and the mechanism degenerates to keyed memorization - failing its own registered hypothesis and falsification criterion. No identity-preserving patch creates reuse pressure: the repair that restores generic composition (a fixed geometric lattice) is published power-of-two quantization, so any redesign is REQUIRES_NEW_ID into known prior art. TEAM-H additionally prices it 1.5-2.5x worse than direct scalar fits.


---

## 6. IDEA-0224 — Minimal-Correction World Models

*Domain: Prediction-based learning · Source: registry · prov_id: TEAM05-07 · Lead weighted score: 3.6*

| Reviewer | Outcome |
|---|---|
| DEV verdict | READY_FOR_PROTOTYPE |
| **TEAM-L final** | **PRIOR_ART_COLLISION** — DOWNGRADED: predict-correct-with-annealed-penalty exactly published (Kalman 1960; Dreamer 2019); L1-on-code + lambda schedule is penalty-form parameterization; exactly 1.0x vs own backprop. |
| TEAM-G adversary | SURVIVES — SURVIVES. Every equation type-checks, the learning signal is fully accessible at update time, fixed points exist, and credit flows through the correct causal path. The strongest at |
| TEAM-H cost | ADVANTAGE (0.4-0.8 (~ (f + g + d)/(enc + f + dec) with a tiny g; EXACTLY 1.0 vs plain backprop on its own architecture — an architecture swap, not an algorithmic advantage)) |
| TEAM-F2 prior art | KNOWN_VARIANT — Predict-correct state estimation: Kalman filter (Kalman 1960) - latent rolls forward by the model, the observation gener |

### 1. Formal definition
- **state**: latent z_t in R^p; prediction zhat_{t+1} = f(z_t) in R^p; correction code c_t in R^p; corrected latent z_{t+1} = zhat_{t+1} + c_t in R^p; penalty scalar lambda_t >= 0; controller scalars Pbar_t >= 0 (EMA one-step prediction loss, o-units^2), Cbar_t >= 0 (EMA ||c_t||_1, latent units).
- **inputs**: observation stream o_t in R^m; only o_t and o_{t+1} are used (no true state, no future data).
- **outputs**: predicted next observation d(z_{t+1}) in R^m; per-step correction norm ||c_t||_1 as the ignorance report.
- **parameters**: transition f: R^p -> R^p (2-layer MLP, O(p^2)); corrector g: R^m x R^p -> R^p (1-layer MLP, O((m+p)h_g), h_g ~ 32 << p); decoder d: R^p -> R^m (2-layer MLP, O(p^2)); all trained by BPTT.
- **memory**: persistent: f, g, d parameters O(W_params), lambda_t; temporary: rollout buffers {z_t, c_t} O(T_win * p) for BPTT.
- **learning_variables**: lambda_t (annealed correction price); controller state (Pbar, Cbar, stall/collapse flags).
- **update_variables**: theta_f, theta_g, theta_d by BPTT gradients; lambda_t by the developed closed-loop controller.
- **domains**: observation streams with latent dynamics; registered equations used unchanged.

### 2. Mathematical learning rule
**Update equations:**
- `zhat_{t+1} = f_thf(z_t);  z_t, zhat_{t+1} in R^p`
- `c_t = g_thg(o_t, zhat_{t+1}) in R^p;  z_{t+1} = zhat_{t+1} + c_t in R^p`
- `L_t = ||d_thd(z_{t+1}) - o_{t+1}||_2^2 + lambda_t * ||c_t||_1;  lambda_t in R_>=0 (latent units per step)`
- `{thf, thg, thd} <- {th} - lr * sum_{t in window} dL_t/d(th)   (full BPTT over the T_win-step rollout window)`
- `[DEVELOPED] lambda controller: lambda_{t+1} = clamp(lambda_t * exp(beta*(stall_t - collapse_t)), lambda_min, min(lambda_max, lambda_warm(t))); lambda_warm(t) = lambda_max*min(1,(t/T_warm)^2); stall_t = 1{Pbar_t >= (1-eps)*Pbar_{t-W_c}}; collapse_t = 1{Pbar_t >= (1+delta)*Pbar_{t-W_c}}; Pbar = EMA of ||d(z_{t+1}) - o_{t+1}||^2`
- `[DEVELOPED] telemetry: Cbar_t <- EMA of ||c_t||_1 (reported only, never optimized)`

**Term-by-term:**
- f rolls the latent forward by prediction alone; observations never enter this step.
- g compresses the observation into a correction code in latent space; the corrected latent z_{t+1} is the only state the decoder ever sees.
- the decode loss trains prediction of the NEXT observation; the L1 term prices correction information, making internalization into f the cheaper optimum as training proceeds.
- gradients reach f through both the decode path and the correction path (TEAM-G credit-assignment check); BPTT is declared, not hidden.
- the controller mechanizes the registered 'anneal while monitoring prediction loss': pressure rises while prediction stalls, drops when prediction loss rises (collapse guard); warmup prevents correction collapse before f learns.
- the correction-norm profile is the acquisition trace readout; it is diagnostic, not an objective term.

**Observable:** o_t, o_{t+1} (streaming observations), c_t (produced internally), prediction loss on the stream, ||c_t||_1 profile

**Learned:** f, g, d parameters, lambda_t schedule (the learned correction economy), the correction-norm ignorance map (persisted statistics)

### 3. Step-by-step learning algorithm
```text
1. initialize f, g, d small; g output layer near zero [DEVELOPED: favors the internalizing optimum]; lambda_0 = lambda_min; EMAs initialized
2. for each rollout window of T_win observations: roll zhat_{t+1} = f(z_t); c_t = g(o_t, zhat_{t+1}); z_{t+1} = zhat_{t+1} + c_t; store activations
3. compute L_t over the window; full BPTT; update thf, thg, thd
4. every W_c windows: evaluate stall/collapse on Pbar; update lambda_t (clamped, warmup-capped)
5. report Cbar and optionally entropy-coded correction volume as the ignorance trace
```
**On each training example:** one f-forward O(p^2) + one tiny g evaluation + decoder for the loss; the full encoder of conventional world models never runs per step.

**Changes:** thf, thg, thd every window by BPTT; lambda_t every W_c windows by the controller; nothing else changes.

**Unchanged:** architecture sizes; no replay buffer; no architecture growth; registered equations (1)-(3) untouched.

### 4. Knowledge acquisition
Each step the latent rolls forward on prediction alone; the observation enters only through the tiny corrector g as a compressed correction. The L1 pressure makes corrections carry only what f cannot yet predict. When f internalizes a regularity, the corresponding corrections shrink - the shrinking correction stream is the visible trace of acquisition. A regime change such as wind onset forces large corrections again, marking the boundary of current knowledge. The developed lambda-controller raises pressure only while one-step prediction stalls, so knowledge migrates into f rather than into g. The collapse guard lowers lambda whenever prediction loss rises, preventing hallucination from ignored observations.

### 5. Retention
f, g, d persist as parameters; z_t and c_t are transient rollout state. The correction-norm profile persists as running statistics - a durable diagnostic map of learned versus unlearned regimes. lambda_t persists as the learned correction economy. No trace of individual observations is retained; knowledge lives in f's transition structure and the ignorance map is the only data-derived memory.

### 6. Generalization
Unfamiliar regimes make f's predictions wrong, so g's corrections grow spontaneously - domain shift is flagged without labels. Because g is small, early adaptation to a new regime updates few parameters; the annealed pressure then moves the regime into f. Transferable knowledge therefore lives in the latent dynamics, and the correction stream doubles as a learning-focus signal that tells the optimizer where knowledge is missing.

**Synthetic example:** Cartpole with a wind gust switched on mid-training: correction norm is flat, spikes exactly at the switch, then decays as f re-internalizes; a frozen-f control keeps spiking, proving corrections carry shift information.

### 7. Learning stability
- **convergence**: Argued, not proven (TEAM-G): fixed points exist (c = 0 with f a perfect one-step predictor); gradients reach f through the correct causal path; the competing optimum (g as one-step encoder, f inert) is not structurally protected - an optimization-schedule hazard, not an equation defect.
- **oscillation_divergence**: lambda-annealing vs prediction loss can oscillate; guarded by the multiplicative controller with clamp [lambda_min, lambda_max] and warmup cap.
- **catastrophic_interference**: No mechanism-specific interference beyond standard BPTT drift; regime switches raise correction norm rather than abruptly corrupting f.
- **initialization_sensitivity**: Moderate; g's output layer initialized near zero [DEVELOPED] biases the landscape toward the internalizing optimum, mitigating the registered correction-collapse risk.
- **numerical_stability**: Standard; lambda_max caps the L1 term's weight; the L1 subgradient at c = 0 is handled by standard smooth surrogate in practice.
- **noise_sensitivity**: Observation noise inflates corrections; predictable noise components are absorbed into f under pressure, unpredictable ones persist as a nonzero correction floor (honest ignorance signal).

### 8. Computational analysis
- **per_step_cost**: forward (f + g + d): O(p^2 + (m+p)h_g + p^2) per step; update = full BPTT ~ 2x forward over the window; activation memory O(T_win * p); lambda controller O(1); optional entropy-coding of c amortized O(p).
- **hidden_operations**: the registry's 'standard sequence training' is full BPTT with stored activations (TEAM-H flagged); controller telemetry EMAs; the 'no second full-network forward' claim is accurate only against encoder-per-step baselines.
- **baseline_comparison**: vs a RSSM-style recurrent world model (full conv encoder -> GRU transition -> conv decoder, same latent p = 16) trained by BPTT: 0.4-0.8x compute (tiny g replaces the big per-step encoder); vs plain backprop on THIS SAME architecture: exactly 1.0x - an input-discipline/architecture swap, not an algorithmic advantage.
- **fairness_caveat**: comparing only against same-architecture backprop hides the encoder savings; comparing against an oversized baseline overstates them; gains depend on m >> p compressibility and identical T_win, p, and data across arms.

**TEAM-H independent derivation:** forward=Per step: dynamics rollout f(z_t) O(latent^2) (or MLP f); small corrector g(o_t, zhat); decoder d for the loss — one forward of the (f+g+d) stack; correction magnitude ||c||_1 O(latent); entropy-coding of corrections O(latent).; update=Standard sequence training over rollout windows = FULL BPTT through f, g, d over T_win steps (this is exactly conventional backprop training of its own architecture); lambda annealing O(1). Registry's 'no second forward pass of the full network' is accurate but the mechanism is not cheaper than backprop — it IS backprop.; backward_required=Yes — full BPTT over the rollout window (~2x forward cost); activations stored for T_win steps. The registry's COMP field quietly concedes this ('standard sequence training').; memory traffic=Dominant temporary: rollout activations O(T_win * latent) for BPTT; parameter traffic O(W) per step.; persistent=f, g, d parameters O(W).; temporary=z_t, c_t, rollout buffers O(T_win * latent).; inference=Open-loop roll of f O(latent^2)/step; corrections consumed when available; decoder on demand — standard world-model inference.; scaling dominant term=T_win x latent activation storage for BPTT; W compute; the saved term is encoder size..

### 9. Scaling hypothesis
- **sequence_length**: open-loop rolls limited by f's drift; corrections re-anchor every step when observations exist; window memory O(T_win * p) bounds T_win.
- **representation_dimension**: p up to ~10^3 with MLP f at O(p^2); larger p needs conv/attention f - cost story unchanged in structure.
- **concept_count**: regimes are tracked implicitly by the correction profile, not enumerated - unbounded but coarse (no symbolic registry).
- **dataset_size**: streaming; only rollout windows are materialized; no corpus needed.
- **memory_capacity**: knowledge capacity = f's parameters O(W_params); correction statistics O(p); capacity scales with f, not with data volume.

### 10. Minimal falsification experiment
- **task**: cartpole swing-up with wind gusts switched on at a scheduled mid-training step.
- **dataset_generation**: physics simulator; gust schedule hidden from the learner; wind-free control arm; identical seeds across arms.
- **model_size**: p = 16 latent; f: 2x128 MLP; g: 1x32 MLP; d: 2x128 MLP.
- **baselines**: RSSM at same p; lambda = 0 ablation (corrections unpriced); fixed-lambda no-controller arm.
- **seeds**: 5 per arm.
- **compute_measurement**: MACs and wall-clock logged per arm.
- **quality_measurement**: 1-step and 10-step open-loop prediction MSE; correction-norm spike at the switch (peak vs pre-switch sigma); post-switch decay half-life.
- **failure_threshold**: credit only if lambda > 0 matches lambda = 0 MSE within 10%, spike >= 3 sigma, decay half-life < 500 steps.
- **null_expectation**: lambda = 0 arm: flat, noisy correction profile with no spike-decay structure - corrections carry no acquisition signal.

### 11. Prior-art differentiation
**Closest existing equation/algorithm:** Kalman-filter correction step zhat = f(z) + K(y - Hf(z)) (Kalman, 1960); RSSM prior-posterior fusion (Hafner et al., 2019); world models (Ha & Schmidhuber, 2018).

**Side-by-side:** Kalman: correction = residual times an analytically optimal gain, unlearned and unpriced; RSSM: learned prior-posterior fusion trained only for reconstruction, correction magnitude unpenalized; here: correction is a tiny network's output whose L1 magnitude is itself the training pressure and the ignorance readout.

**Exact new interaction:** a penalized, annealed correction economy as the knowledge-acquisition tracer - not found among the named methods; closest unsearched neighbor: sparse-innovation state-space models (uncertain).

**TEAM-F2 label:** KNOWN_VARIANT (3 retrieved sources — see PRIOR_ART_VERIFICATION_EXPANSION.md)

### 12. Verdict
**DEV: READY_FOR_PROTOTYPE → TEAM-L FINAL: PRIOR_ART_COLLISION**

TEAM-G found no mathematical defect (SURVIVES); the only gaps - unmechanized lambda annealing and collapse risk - are closed by the developed controller and near-zero g init without touching any registered equation. Cost is honestly 0.4-0.8x vs encoder-per-step world models and exactly 1.0x vs same-architecture backprop. The falsification test is sharp and carries its own null arm.


---

## 7. IDEA-0391 — Error-Anisotropy Prototype Fission Tree

*Domain: Concept formation and compositional learning · Source: registry · prov_id: TEAM09A-13 · Lead weighted score: 3.6*

| Reviewer | Outcome |
|---|---|
| DEV verdict | MATHEMATICAL_REVISION_REQUIRED |
| **TEAM-L final** | **MATHEMATICAL_REVISION_REQUIRED** — Split gate provably misfires on rank-deficient E_u and child formula contradicted prose; both repaired; keep, but do not lead with ~0.4x cost (diagonal tree beats it ~d-fold). |
| TEAM-G adversary | NEEDS_REVISION — NEEDS_REVISION. (1) The split rule lambda_1/lambda_2 > rho has no sample-size or noise-floor gate: rank-deficient E_u (n_u < d) forces the ratio to explode, so spurious fission on  |
| TEAM-H cost | ADVANTAGE (0.3-0.5 (~ (d^2 + depth*d)/6d^2; caveat: a diagonal-statistics growing tree — the cheaper conventional cluster baseline — runs O(d)/step and would beat this mechanism ~d-fold on compute)) |
| TEAM-F2 prior art | KNOWN_VARIANT — Error-driven node insertion/splitting: Growing Cell Structures (Fritzke 1994) inserts new units where accumulated error  |

### 1. Formal definition
- **state**: tree nodes u with center m_u in R^d; error second-moment matrix E_u in R^{dxd} accumulated about the running error mean c_u in R^d; error count n_u in N; typicality scale tau_u >= 0 (input-distance^2 units); ancestry pointer parent(u); leaf class counts n_{u,c} in N^C; bounded ring buffer B_u of the K_buf = 2d most recent error instances (x_i in R^d, y_i) [DEVELOPED, needed for mass-center children].
- **inputs**: labeled stream (x in R^d, y in {1..C}).
- **outputs**: leaf label yhat; radial typicality typ(x) in [0,1].
- **parameters**: split gate: eigen-ratio rho (default 4), sample floor n_min (default 2d), noise-floor coefficient gamma_mp; margin threshold theta_m; one-sided guard phi_min = 0.1; merge radius mu; cadences T_check, T_cool, M_check; depth cap D_max.
- **memory**: persistent: tree with per-node E_u O(nodes*d^2), centers O(nodes*d), counts, ancestry; temporary: routing path O(depth*d).
- **learning_variables**: per-node statistics (E_u, c_u, n_u, tau_u, class counts) and ring buffers.
- **update_variables**: node statistics per error instance; tree structure (split/merge) at gated events only.
- **domains**: supervised classification streams; no backpropagation anywhere (verified by TEAM-G and TEAM-H).

### 2. Mathematical learning rule
**Update equations:**
- `routing: child = argmin_v ||x - m_v||_2^2, descended from root to leaf;  x, m_v in R^d`
- `leaf readout: yhat = argmax_c n_{leaf,c};  margin = (n_top1 - n_top2)/n_leaf`
- `error accumulation at leaf u (iff yhat != y or margin < theta_m): c_u <- c_u + (x - c_u)/n_u;  E_u <- E_u + (x - c_u)(x - c_u)^T;  n_u <- n_u + 1;  tau_u <- EMA(||x - m_u||^2);  B_u <- append (x, y), drop oldest`
- `[G-PATCH APPLIED] split gate (tested every T_check error instances at u): eigendecompose Sigma_u = E_u/n_u; fire iff n_u >= n_min AND lambda_1/lambda_2 >= rho AND lambda_1 >= gamma_mp * sigmahat^2 * (1 + sqrt(d/n_u))^2, where sigmahat^2 = median eigenvalue of Sigma_u (Marchenko-Pastur-scale noise floor)  [TEAM-G: the registered bare lambda_1/lambda_2 provably explodes when n_u < d]`
- `[DEVELOPED] mass-center children: v_1 = top eigenvector; partition B_u by sign of <x_i - m_u, v_1>; m_+ and m_- = per-side mean of x_i; if one side holds < max(phi_min*n_u, 2) instances: single-child fission (child at dominant-side mass center, parent retained); else two children; both inherit parent(u) and nearest-center class counts`
- `[DEVELOPED] merge gate: siblings u1, u2 merge iff ||m_1 - m_2||^2 <= mu*max(tau_1, tau_2) for M_check consecutive checks AND the pooled node would not immediately re-fire the split gate; merged center m = (n_1 m_1 + n_2 m_2)/(n_1 + n_2); E = E_1 + E_2 + (n_1 n_2/(n_1 + n_2))(m_1 - m_2)(m_1 - m_2)^T (exact pooled second moment); ancestry archived`
- `typicality: typ(x) = (1/depth(x)) * sum_{u in path(x)} exp(-||x - m_u||^2 / tau_u)`

**Term-by-term:**
- routing descends by nearest child in input space; the path defines the instance's category lineage.
- the leaf is a class-histogram readout; margin measures how typical the instance is for the leaf's current labels.
- only error or low-margin instances carry acquisition signal: their input displacement builds the leaf's error second-moment matrix about the running error mean.
- the patched gate adds what TEAM-G showed missing: a sample-size floor (rank-deficient E_u otherwise forces lambda_1/lambda_2 -> infinity on pure noise) and a Marchenko-Pastur-scale noise floor so small-sample anisotropy cannot fire fission.
- children are placed at the true error-mass centers, honoring the registered prose and removing the registered m_u +/- alpha*v_1 formula's dead-child degeneracy under one-sided error mass; the ring buffer supplies the signed masses that second moments alone cannot.
- the merge criterion the registry left as 'basins overlap' is registered exactly, with the exact pooled-covariance cross term.
- typicality averages per-node radial kernels along the ancestry path; tau_u has input-distance-squared dimension.

**Observable:** x, y (labeled stream), leaf margins, E_u, c_u, n_u, tau_u statistics, eigenvalues at split tests

**Learned:** tree structure (fission/merge history, ancestry), node centers and error second moments, typicality scales tau_u

### 3. Step-by-step learning algorithm
```text
1. initialize root at the data mean; empty statistics
2. per instance: route to leaf by nearest-child descent; update leaf class counts; readout; if error/low-margin: accumulate c_u, E_u, tau_u, ring buffer
3. every T_check error instances at leaf u: run the split gate (n_min, eigen-ratio, MP floor); on fire, create mass-center children (single-child fission if one-sided); apply cooldown T_cool
4. periodically: sibling merge test with M_check confirmations; pool statistics exactly; archive ancestry
5. on query: return leaf label and typ(x)
```
**On each training example:** routing O(depth*d); class counts O(1); error instances cost O(d^2) (E_u update) plus O(d) buffer write; split tests O(d^3) amortized every T_check; no backward pass.

**Changes:** leaf statistics every error instance; tree structure only at gated, cooled events.

**Unchanged:** ancestry pointers immutable; internal-node statistics frozen after split (statistics accrue at leaves); registered typicality formula unchanged.

### 4. Knowledge acquisition
Instances route down the tree to leaves; correct, high-margin instances only refresh class counts. Errors are the acquisition signal: each error instance contributes its input displacement to the leaf's second-moment matrix about the running error mean. When that error mass concentrates along one direction - the leaf conflates two distinguishable sub-populations - the patched anisotropy gate fires and the leaf fissions at the error mass centers. Ancestry records the split, preserving the parent's semantics. Merges fold statistically indistinct children back together. Knowledge enters as tree geometry induced by supervised error structure, not as weight gradients.

### 5. Retention
The tree with per-node second moments, centers, typicality scales and ancestry persists. Cooldowns and significance gates make structure piecewise-stable: splits stop once error mass is isotropic. Ancestry preserves earlier category semantics across fission. Ring buffers are bounded and transient. Nothing about individual instances persists beyond the running statistics.

### 6. Generalization
Routing carries the learned structure to unseen instances. Typicality is computed from path depth and per-node radial kernels, so graded membership emerges from tree geometry rather than a stored score. Marginal instances near internal nodes receive kernel contributions from several descendants. New variants of known categories land in the subtree whose error direction they match, because splits were cut along supervised error mass.

**Synthetic example:** Planted depth-2 radial category tree in R^16 (root, 2 variants, 4 sub-variants) with radius encoding typicality: observable is the rank correlation of typ(x) with the planted gradient versus k-means cluster distance, plus split alignment with true variant boundaries.

### 7. Learning stability
- **convergence**: No theorem. Per-node statistics converge (running means/covariances); structure converges only with hysteresis (cooldown T_cool + M_check merge confirmations) - argued, not proven; split/merge limit cycles are possible without hysteresis.
- **oscillation_divergence**: Hysteresis and the one-sided guard prevent dead-child churn; merges are denied if the pooled node would immediately re-split.
- **catastrophic_interference**: Routing errors can corrupt subtree statistics (registered limitation); bounded buffers and significance gates mitigate but do not eliminate this.
- **initialization_sensitivity**: Low: root starts at the data mean and everything is statistics-based; no gradients, no learning-rate sensitivity.
- **numerical_stability**: Covariance accumulated about the running mean c_u; periodic rescale E_u <- E_u/2 with count tracking prevents float32 overflow; eigendecomposition only at split tests.
- **noise_sensitivity**: The decisive registered defect - with n_u < d, lambda_2 ~ 0 and the registered gate fires on noise - is repaired by the patched n_min + Marchenko-Pastur floor [G-PATCH APPLIED]; heavy-tailed error distributions can still spike lambda_1, partially mitigated by the median-based noise estimate.

### 8. Computational analysis
- **per_step_cost**: routing O(depth*d); class counts O(1); error instances O(d^2) for E_u plus O(d) buffer; split-test eigendecomposition O(d^3) amortized every T_check; merge tests O(d); typicality O(depth*d) at read.
- **hidden_operations**: ring buffers O(2d^2) per node worst case (same order as E_u); median eigenvalue at split tests; cooldown bookkeeping; the registry omitted the O(d^2) per-error-instance accumulation - it is the dominant term (TEAM-H).
- **baseline_comparison**: vs a 2-layer MLP classifier (d -> d -> C = 16 -> 16 -> 8) trained by SGD/backprop (~6d^2 MACs/example): here ~ (depth*d + frac_err*d^2), giving 0.3-0.5x (TEAM-H); caveat: a diagonal-statistics growing tree runs O(d)/step and would beat the full-covariance version ~d-fold on compute.
- **fairness_caveat**: full-covariance statistics are required by the registered anisotropy identity; a diagonal ablation is cheaper but can only split along coordinate axes - comparing against it would be unfair to the expressiveness claim; the MLP baseline gets early stopping and matched tuning.

**TEAM-H independent derivation:** forward=Routing down the tree O(depth*d) distance computations; radial typicality O(depth) at the leaf.; update=Prototype move O(d); residual second-moment accumulation E_u += r r^T: O(d^2) PER INSTANCE at the assigned node — the anisotropy criterion lambda1/lambda2 requires the full covariance, this is the hidden per-step cost; split test: eigendecomposition of E_u O(d^3) per split event (amortized, an iterative linear solve, not a gradient); merge tests O(d); significance gates O(1).; backward_required=None — verified. Running means, covariance accumulation, eigenvector splits and count-gated merges are closed-form or standard linear algebra; no derivative of a learned function is required. 'No backpropagation' claim HOLDS.; memory traffic=Dominant: leaf second-moment matrix read/write O(d^2) words per instance; path stats O(depth*d).; persistent=Tree with per-node second moments O(nodes * d^2) + centers O(nodes*d) — heavy vs diagonal-statistics trees.; temporary=Routing buffers O(d).; inference=O(depth*d) routing + O(depth) typicality — cheap.; scaling dominant term=d^2 covariance accumulation per instance; nodes*d^2 persistent; d^3 eigendecomposition spikes per split event..

### 9. Scaling hypothesis
- **sequence_length**: unbounded stream; all statistics online.
- **representation_dimension**: E_u is O(d^2) per node - practical d up to a few hundred; a diagonal variant is the declared ablation for larger d (loses off-axis anisotropy).
- **concept_count**: node budget caps concepts; depth cap D_max denies splits beyond it (registered deep-tree failure mode).
- **dataset_size**: needs >= n_min error instances per node before structure solidifies; low-data is the weak regime (the patched gate prevents noise fission but also delays legitimate splits).
- **memory_capacity**: O(nodes*d^2) persistent - heavy versus diagonal-statistics trees (TEAM-H caveat, retained honestly).

### 10. Minimal falsification experiment
- **task**: recover a planted category fission tree and radial typicality.
- **dataset_generation**: R^16; planted depth-2 tree (root, 2 variants, 4 sub-variants); Gaussian blobs with radius encoding typicality; 20% held out.
- **model_size**: d = 16, C = 8, node cap 64, K_buf = 32.
- **baselines**: k-means (k = 7) distance typicality; growing neural gas; 2-layer MLP (accuracy only); ablation arms: registered gate without n_min/floor (expected over-split); quantization-error gate.
- **seeds**: 10 per arm.
- **compute_measurement**: MACs and wall-clock logged per arm.
- **quality_measurement**: Spearman correlation of typ(x) with the planted gradient; split-boundary F1 against the true variant partition; classification accuracy.
- **failure_threshold**: fail if Spearman(typ) <= k-means baseline, or split F1 < 0.7, or accuracy < MLP - 5%.
- **null_expectation**: quantization-error ablation splits follow density, not supervised error semantics; depth and typicality correlations collapse toward zero while accuracy barely moves.

### 11. Prior-art differentiation
**Closest existing equation/algorithm:** growing neural gas insertion on quantization error (Fritzke, 1995); ISODATA variance-threshold cluster splitting (Ball & Hall, 1965) [confidence: medium]; Hoeffding trees' significance-gated streaming splits (Domingos & Hulten, 2000).

**Side-by-side:** GNG inserts nodes at max quantization error, unlabeled, no semantics; ISODATA splits on per-cluster variance, unsupervised; Hoeffding gates on information-gap bounds, axis-aligned; here the gate is supervised ERROR-mass anisotropy (eigen-ratio + noise floor + sample size) with children at error mass centers and typicality read from geometry.

**Exact new interaction:** label-error anisotropy as the fission gate signal with radial typicality semantics - a new gate signal on known tree-growing machinery; search 'error-covariance oblique splits' to confirm distinctness (uncertain).

**TEAM-F2 label:** KNOWN_VARIANT (3 retrieved sources — see PRIOR_ART_VERIFICATION_EXPANSION.md)

### 12. Verdict
**DEV: MATHEMATICAL_REVISION_REQUIRED → TEAM-L FINAL: MATHEMATICAL_REVISION_REQUIRED**

TEAM-G proved the registered split gate provably misfires in low data (rank-deficient E_u forces the eigen-ratio to explode on noise) and that the m_u +/- alpha*v_1 child formula contradicts the registered mass-center prose, creating dead children. Both are repaired identity-preservingly: the gate patch [G-PATCH APPLIED] and the developed mass-center children with a registered merge criterion. The mechanism identity - error-anisotropy fission with radial typicality - is untouched and testable.


---

## 8. IDEA-0130 — Gist-Exception Online Splitter

*Domain: Memory and knowledge acquisition · Source: registry · prov_id: TEAM03A-10 · Lead weighted score: 3.55*

| Reviewer | Outcome |
|---|---|
| DEV verdict | MATHEMATICAL_REVISION_REQUIRED |
| **TEAM-L final** | **MATHEMATICAL_REVISION_REQUIRED** — DISTINCT_ENOUGH: split algebra credited to online RPCA (Vaswani 2016); unclaimed = utility-trained router + consolidation economy; three repaired defects (raw anchors, QR schedule, shrink path) must be registered. |
| TEAM-G adversary | NEEDS_REVISION — NEEDS_REVISION. Three registered-math defects: (1) y = L q + match*r_j is inconsistent with an evolving L - stale residuals double-count and the readout overcorrects more as L gets |
| TEAM-H cost | PARITY (0.9-1.3 (per-step parity: RLS update = SGD update in MACs; RLS's genuine edge is one-shot CONVERGENCE vs multi-epoch SGD — sample efficiency, not step cost; exception store + dual-readout tuning add small overhead)) |
| TEAM-F2 prior art | KNOWN_VARIANT — Robust PCA: decomposition of a data matrix into low-rank + sparse components (Candes et al. 2010 RPCA; Handbook chapters |

### 1. Formal definition
- **state**: gist factors L in R^{d x k} (columns kept orthonormal [DEVELOPED]); exception dictionary S = {(q_j in R^k, x_j in R^d)} storing RAW anchors [G-PATCH APPLIED: registered (q_j, residual r_j) replaced - stale residuals double-count as L improves]; router threshold tau >= 0 (dimension: ||x||^2); LSH tables over keys q_j; per-exception utility counters.
- **inputs**: online stream of items x in R^d; the code q = L^T x in R^k is derived, no separate encoder.
- **outputs**: readout y in R^d = gist prediction + exception override; per-item route decision (gist vs exception).
- **parameters**: RLS rate alpha (dimensionless after normalization); tau bounds [tau_min, tau_max]; warmup tau_high; cadences T_ortho, T_cons, T_tune; capacity |S|max.
- **memory**: persistent: L O(dk), S O(|S|*d), LSH tables, tau; temporary: residual r in R^d, probe buffers O(d).
- **learning_variables**: L (continuous rank-1 updates), S (discrete insert/delete/consolidate), tau (scalar SA).
- **update_variables**: L by gated rank-1 RLS; S by insert/evict/consolidate; tau by probe-cadence SA.
- **domains**: fully online streams with low-rank bulk plus sparse exceptions; no backpropagation (RLS is a closed-form recursive ridge solve, verified by TEAM-H).

### 2. Mathematical learning rule
**Update equations:**
- `q = L^T x in R^k;  r = x - L q in R^d;  with orthonormal L: ||r||^2 = ||x||^2 - ||q||^2 (cheap novelty test)  [DEVELOPED: projection and identity made explicit]`
- `route (registered predicate): if ||r||^2 <= tau: L <- L + alpha * r q^T/(1 + alpha*||q||^2)  (rank-1 recursive least squares, exact recursive ridge step);  else: S <- S union {(q, x)}  [G-PATCH APPLIED: raw anchor stored, not residual r (TEAM-G defect 1: readout y = Lq + match*r_j overcorrects as L improves)]`
- `read: y = L q + sum_j w_j (x_j - L q_j), w_j = match(q, q_j);  top-1 override form: y = x_{j*} + L(q - q_{j*}) - staleness-free, O(dk) per hit`
- `[DEVELOPED] orthonormality maintenance: every T_ortho L-updates, L <- QR(L) (Householder); amortized cost O(dk^2/T_ortho) per step  (TEAM-G defect 2: registered RLS presumed orthonormality without maintaining it)`
- `[DEVELOPED] consolidation S->L (TEAM-G defect 3: no registered shrink path): every T_cons steps, for each j with ||x_j - L q_j||^2 <= tau/2: apply the rank-1 RLS update with (x_j, q_j) and delete from S; at most 2 passes with residual recompute, then one QR`
- `[DEVELOPED] router: on probe cadence T_tune, tau <- clamp(tau - eta_tau*(err_L - err_S), tau_min, tau_max), err_L = ||x - Lq||^2, err_S = min_j ||x - x_j||^2 (dual readout on probes only, amortizing TEAM-H's flagged 2x cost)`
- `[DEVELOPED] eviction: if |S| > |S|max, delete the lowest-utility exception (smallest historical match frequency)`

**Term-by-term:**
- the projection and orthogonal-residual identity make the registered novelty test exact rather than biased.
- the registered routing predicate is unchanged; small residuals are absorbed by the exact RLS step, large residuals store the raw item - idiosyncratic knowledge is never averaged into the gist.
- storing raw anchors and recomputing residuals against the CURRENT L at read time removes the proven stale-residual overcorrection; the top-1 form is algebraically identical and O(dk) per hit.
- QR re-orthonormalization keeps the novelty identity valid; without it the registered threshold test silently drifts.
- consolidation implements the registered 'S grows and shrinks' with an explicit shrink mechanism: exceptions the gist has caught up with are folded into L and deleted.
- the router threshold moves toward whichever side reads better on probes - the registered 'trained from downstream readout utility' made concrete and budgeted.
- utility eviction bounds the registered early-S-bloat degeneracy by capacity rather than leaving it unbounded.

**Observable:** x (the item itself is ground truth), q, r (derived), match scores, probe errors err_L, err_S

**Learned:** L (bulk/gist structure), S (explicit exceptions), tau (the learned split policy)

### 3. Step-by-step learning algorithm
```text
1. initialize L = QR(random d x k), S = empty, tau = tau_high (warmup [DEVELOPED: early poor L should not absorb])
2. per item x: q = L^T x; r = x - Lq; if ||r||^2 <= tau: RLS absorb; else insert (q, x) into S with LSH
3. read on demand: y = Lq + top-1 exception override
4. every T_ortho absorbs: L <- QR(L)
5. every T_cons: consolidate small-residual exceptions into L, delete them, one QR; evict on |S|max
6. every T_tune: probe dual readout; update tau by clamped SA
```
**On each training example:** projection O(dk) + one gated RLS update O(dk) or an O(d) exception insert; consolidation/QR/probes amortized; no backward pass anywhere.

**Changes:** L (rank-1, gated), S (discrete), tau (probe cadence); nothing else.

**Unchanged:** rank k fixed per run (rank adaptation declared out of scope, per registered failure mode); no epochs; no replay; registered routing predicate unchanged.

### 4. Knowledge acquisition
Each item is projected onto the current gist (q = L^T x); the squared residual decides its fate. Small residuals are absorbed by one exact recursive-least-squares rank-1 update - the closed-form ridge step, so bulk structure converges in few presentations. Large residuals write the raw item into the exception dictionary keyed by its code: idiosyncratic knowledge is stored verbatim, never averaged into the gist. The router threshold is tuned on probes comparing gist-only versus exception-overridden readout error, making the split a learned policy. Periodic consolidation folds exceptions the gist has caught up with back into L and deletes them.

### 5. Retention
L's factors persist under tiny gated updates; exceptions persist verbatim in S and are individually protected from interference. tau and the LSH tables persist. QR re-orthonormalization keeps L a stable basis so the novelty test stays calibrated. Consolidation shrinks S as bulk knowledge grows - retention is the evolving L+S split itself, with exceptions never averaged away.

### 6. Generalization
Novel inputs read the gist first, so learned bulk structure transfers to anything sharing the subspace. Exceptions fire only on tight key matches, so idiosyncratic knowledge never leaks onto unrelated items. After consolidation, an exception's content rides in L and generalizes as structure rather than as a lookup.

**Synthetic example:** 95% rank-k synthetic items plus 5% anomalies: gist error on bulk decays while anomaly error stays near zero via S; |S| shrinking toward the true 5% as consolidation proceeds is the observable.

### 7. Learning stability
- **convergence**: For stationary streams, L's RLS is the exact recursive ridge solution and converges to the least-squares optimum (argued); joint convergence of L, S, tau is unknown.
- **oscillation_divergence**: tau SA on noisy probe differences can chatter - clamped [tau_min, tau_max] with slow eta_tau; consolidation can transiently un-absorb other exceptions - at most 2 passes with residual recompute.
- **catastrophic_interference**: Exceptions are protected verbatim; gist interference is the standard rank-k subspace limitation.
- **initialization_sensitivity**: Early poor L routes almost everything to S (registered failure mode) - warmup tau_high plus the |S|max cap bound the bloat; eviction removes never-matched exceptions.
- **numerical_stability**: QR every T_ortho keeps the ||r||^2 = ||x||^2 - ||q||^2 identity exact; RLS denominator 1 + alpha*||q||^2 > 0 always.
- **noise_sensitivity**: Noisy anomalies inflate |S| - utility eviction bounds it; threshold miscalibration silently shifts knowledge between sides (registered) - probe tuning mitigates, imperfectly.

### 8. Computational analysis
- **per_step_cost**: projection O(dk); RLS update O(dk) or exception insert O(d) with LSH O(1) amortized; read with top-1 override O(dk) per hit; probes: dual readouts every T_tune (TEAM-H's flagged 2x cost, amortized); consolidation O(|S|*dk) every T_cons; QR O(dk^2) every T_ortho.
- **hidden_operations**: re-orthonormalization (the registered rule presumed it silently), consolidation passes, probe dual readouts, LSH maintenance - all now explicitly budgeted.
- **baseline_comparison**: vs the SAME rank-k linear readout (64 x 8) trained by SGD (1 fwd O(dk) + 1 bwd O(dk) per step): per-step parity, 0.9-1.3x (TEAM-H); RLS's genuine edge is one-pass convergence versus multi-epoch SGD - sample efficiency, not step cost.
- **fairness_caveat**: parity holds for LINEAR readouts only; a 2-layer MLP (~6d^2 per step) is slower per step but more expressive - the mechanism must win on data with true rank-k structure to be fairly compared; batch robust PCA is an oracle (sees all data at once).

**TEAM-H independent derivation:** forward=Gist projection r = x - L*q: O(d*k); exception check over S with LSH prefilter O(1) amortized (O(|S|*d) worst); read y = Lq + sum_j match(q,q_j)*r_j: O(d*k + hits*d).; update=Rank-1 recursive least squares L += alpha*r*q^T/(1 + alpha*q^T*q): O(d*k) per step; exception add O(d); threshold tuning compares L-only vs S-overridden readouts — a DUAL readout O(d*k + match) per tuning step the registry does not count (flagged).; backward_required=None — verified. RLS is the closed-form recursive EXACT solution of ridge regression (an algebraic solve, not gradient descent); no parametric chain requires a derivative.; memory traffic=Dominant: L read/write O(d*k) words per step + exception scan O(|S|*d) worst (LSH-tamed); residual O(d).; persistent=L factors O(d*k) + exceptions O(|S|*d).; temporary=Residual vectors O(d); LSH tables.; inference=O(d*k) projection + match-and-override — cheap, same order as the training read.; scaling dominant term=|S|*d exception matching dominates as exceptions accumulate (LSH keeps it ~amortized O(1)); d*k core..

### 9. Scaling hypothesis
- **sequence_length**: unbounded single-pass stream; RLS is single-pass.
- **representation_dimension**: L O(dk); k fixed per run - rank adaptation is a declared open gap, not silently handled.
- **concept_count**: explicit exceptions O(|S|max); gist concepts implicit in the subspace.
- **dataset_size**: sample-efficient for the bulk (one-pass RLS convergence); exceptions need >= 1 presentation each.
- **memory_capacity**: O(dk + |S|*d); |S|max caps the sparse side; gist capacity is the subspace's expressiveness.

### 10. Minimal falsification experiment
- **task**: online readout of a planted gist/exception stream.
- **dataset_generation**: 95%: x = W z (z sparse latent in R^8, W random 64x8); 5% anomalies: x = W z + a, a off-subspace; near-duplicates included; 50k shuffled stream.
- **model_size**: d = 64, k = 8.
- **baselines**: L-only (pure RLS); S-only (pure dictionary); batch robust PCA (oracle); same-rank linear SGD.
- **seeds**: 10 per arm.
- **compute_measurement**: MACs and wall-clock logged.
- **quality_measurement**: readout error per population (bulk vs anomaly); |S| trajectory vs true 5%; tau trajectory.
- **failure_threshold**: fail unless combined readout beats BOTH single-side baselines by >= 20% on their weaker populations, or |S| > 3x true anomalies.
- **null_expectation**: mistuned fixed tau: too high and S bloats with bulk items (readout = S-only, no gist transfer); too low and anomalies average into L (anomaly error = L-only) - unstable split.

### 11. Prior-art differentiation
**Closest existing equation/algorithm:** robust PCA low-rank + sparse decomposition (Candes, Li, Ma & Wright, 2011); incremental SVD with rank-1 updates and re-orthonormalization (Brand, 2002) [confidence: medium].

**Side-by-side:** RPCA is batch with the sparse side = corruption to remove; Brand maintains a subspace with no acquisition policy; here the same rank-1 algebra absorbs the bulk while the sparse side is legitimate knowledge, the split is an online learned policy (tau from readout utility), and consolidation S->L is registered.

**Exact new interaction:** a learned gist/exception routing policy over exact online low-rank algebra with consolidation - the gate/consolidation economy, not the algebra, is the claim; nearest unexamined neighbor: online dictionary learning with outliers (uncertain).

**TEAM-F2 label:** KNOWN_VARIANT (3 retrieved sources — see PRIOR_ART_VERIFICATION_EXPANSION.md)

### 12. Verdict
**DEV: MATHEMATICAL_REVISION_REQUIRED → TEAM-L FINAL: MATHEMATICAL_REVISION_REQUIRED**

TEAM-G proved three registered-math defects: the readout overcorrects as L improves (stale residuals double-count), orthonormality is assumed but never maintained, and S has no shrink path so early bloat is permanent. All three are repaired identity-preservingly ([G-PATCH APPLIED] raw anchors; [DEVELOPED] QR schedule, consolidation pass, probe-tuned tau, eviction). The registered acquisition interaction - residual-gated gist-versus-exception routing - is unchanged and falsifiable.


---

## 9. IDEA-0143 — Surprise-Bounded Reconsolidation

*Domain: Memory and knowledge acquisition · Source: registry · prov_id: TEAM03A-26 · Lead weighted score: 3.55*

| Reviewer | Outcome |
|---|---|
| DEV verdict | MATHEMATICAL_REVISION_REQUIRED |
| **TEAM-L final** | **MATHEMATICAL_REVISION_REQUIRED** — G-FAIL patched to a bounded error-correcting write (delta form + leaky-bucket budget); flagship claim inverted (ratchet -> bucket); credit the patched economy only. |
| TEAM-G adversary | FAILS — FAILS. The registered reconsolidation write M <- M + eta_t*PE*v*k^T is Hebbian in an undefined v, not error-correcting. Read as write-the-new-value (the only consistent reading), r |
| TEAM-H cost | ADVANTAGE (0.5-0.8 (~ (1 + phi)/2 with phi = surprise-gate open rate; risk: sub-tau drift never corrected — a learning-quality risk, not a cost)) |
| TEAM-F2 prior art | KNOWN_VARIANT — Memory reconsolidation: retrieval destabilizes a trace which must re-consolidate (Nader, Schafe & LeDoux 2000, Nature);  |

### 1. Formal definition
- **state**: associative trace store M in R^{dv x dk}; per-trace metadata: window state (open/closed, time since open in inter-presentation units) and leaky-bucket rewrite mass mass_i >= 0 (dimension: value units dv, defined as induced readout displacement); per-class budget B_c >= 0 (dv units) and window length W_c (time units); lazy snapshot Mtilde in R^{dv x dk} refreshed every T_probe steps; per-class anchor key set (keys only).
- **inputs**: stream of retrieval events (k in R^{dk}, observed corrected value v in R^{dv}).
- **outputs**: read(k) = M k in R^{dv}; window/open and novelty report.
- **parameters**: gate threshold tau >= 0 (dv units); eta_0 (dimensionless); budget leak rate rho_B (1/time units); contraction guard gamma_max = 1.5 (dimensionless); normalization floor epsilon > 0 (key-unit^2).
- **memory**: persistent: M O(dv*dk) (O(dv*r) low-rank), per-trace window metadata (a few scalars - registry's memory hypothesis upheld), per-class B_c/W_c, snapshot Mtilde; temporary: PE buffer O(dv).
- **learning_variables**: B_c, W_c (scalar SA from probes), per-trace masses and window states.
- **update_variables**: M by gated, budgeted delta writes; B_c, W_c by probe SA.
- **domains**: online associative correction streams with delayed corrections and repeats; no backpropagation (PE-gated delta write is closed-form, verified by TEAM-H).

### 2. Mathematical learning rule
**Update equations:**
- `e = v - M k in R^{dv};  PE = ||e||_2 >= 0   [G-PATCH APPLIED: the registered write M <- M + eta_t*PE*v*k^T is Hebbian in an undefined v with NO error-correcting term; the registered minimal repair M <- M + eta_t*(v - read(k))*k^T is adopted, PE kept as the surprise gate/amplitude]`
- `gate: write iff PE > tau AND window_i open;  tau in R_>=0 (fixed hyperparameter)`
- `write: DeltaM = gamma_t * e * k^T/(||k||^2 + epsilon);  gamma_t = clip(eta_t * PE, 0, gamma_max), gamma_max = 1.5;  eta_t = eta_0 * exp(-Delta_t_i / W_c)  [DEVELOPED: key-norm normalization + per-step contraction guard - read-shift of key k is gamma_t*e*||k||^2/(||k||^2+epsilon), a contraction for gamma_t < 2]`
- `[DEVELOPED] leaky-bucket budget: m_req = ||DeltaM k_i||_2 (~ gamma_t * PE);  mass_i <- min(B_c, mass_i * exp(-rho_B * Delta_t));  if mass_i + m_req <= B_c: admit;  else: DeltaM <- DeltaM * (B_c - mass_i)/m_req;  mass_i <- B_c`
- `[DEVELOPED] budget/window learning via lazy-snapshot probes (replaces the registered updated-vs-frozen comparison that TEAM-G showed needs unbudgeted trace duplication): every T_probe steps Mtilde <- M; on a re-queried anchor (k_a, v_a): B_c <- clamp(B_c + eta_B*(||v_a - Mtilde k_a||^2 - ||v_a - M k_a||^2), B_min, B_cap);  W_c tuned from the corrected-vs-stale rate`
- `window: a retrieval with PE > tau opens window_i; it closes after W_c elapses (re-stabilization)`

**Term-by-term:**
- the write direction is now the error e = v - read(k): the trace moves TOWARD the observed value and extinguishes as PE -> 0, giving the fixed point read(k) = v the registered rule provably lacked.
- the registered surprise gate and labile window are unchanged: only retrievals that disagree with memory open rewriting.
- amplitude stays proportional to surprise (eta_t*PE) inside the window, decaying exponentially as the window closes; the clip bounds the per-step contraction factor, removing the registered quadratic-step divergence TEAM-G found in the write-the-error reading.
- rewrite mass is charged as induced readout displacement (~ PE*||e||, quadratic in discrepancy): legitimate corrections fit the bucket, grossly wrong 'corrections' request ~100x more mass and are truncated to the remainder - the bound that protects against adversarial values is the budget, not the amplitude.
- the budget and window length are learned from two cheap reads against a lazy pre-update snapshot on anchor keys - the frozen-trace counterfactual TEAM-G flagged as inaccessible is now a budgeted amortized probe.
- windows close automatically and traces re-stabilize; bucket refill (leak rho_B) makes retention history-dependent.

**Observable:** k, v (presented corrections), PE (readout discrepancy), masses and window states, probe errors on anchors

**Learned:** M (trace content), B_c, W_c (the learned rewrite economy per class)

### 3. Step-by-step learning algorithm
```text
1. initialize M = 0; per-class budgets B_c = B_0; windows closed; Mtilde = M
2. on retrieval event (k, v): read M k; e = v - M k; PE = ||e||
3. if PE > tau and window open: compute DeltaM with gamma_t = clip(eta_t*PE, 0, gamma_max); charge the leaky bucket; truncate if over budget; write
4. close windows after W_c; masses leak by exp(-rho_B * Delta_t)
5. every T_probe: refresh Mtilde; probe anchor keys; scalar-SA B_c and W_c
```
**On each training example:** one read O(dv*dk) always (the gate needs PE); one write O(dv*dk) only on gated events (fraction phi); metadata O(1); no backward pass.

**Changes:** M on gated events only; window/mass metadata every event; B_c, W_c on probe cadence.

**Unchanged:** trace keys and class structure; no trace duplication; no replay of full traces; the registered window-decay form eta_t = eta_0*exp(-t/W) unchanged.

### 4. Knowledge acquisition
A retrieval that disagrees with the stored trace (PE > tau) opens the trace's labile window. Inside it the trace is rewritten by an error-correcting delta write whose amplitude decays as the window closes, so early post-retrieval presentations rewrite strongly and late ones barely. Every write is charged to the trace's leaky bucket: grossly wrong 'corrections' request mass ~ PE*||e||, overshoot the remaining budget and are truncated, so no single event can erase a trace. The per-class budget and window length are learned from cheap probes comparing current readout against a lazy pre-update snapshot. Acquisition happens exactly when reality contradicts memory, in bounded doses.

### 5. Retention
M persists; per-trace window state and bucket masses persist as a few scalars, upholding the registry's memory hypothesis. The lazy snapshot Mtilde persists as the frozen-trace reference for budget learning. Windows close automatically and traces re-stabilize. Budget refill at rate rho_B makes retention history-dependent: recently rewritten traces resist further rewriting.

### 6. Generalization
A correction at key k shifts readout at novel keys proportionally to key correlation - standard superposed-store generalization, now rate-limited by the budget. The window/budget policy is keyed to coarse trace classes, so it transfers to novel traces without re-learning. Surprise measurement (readout discrepancy) is generic across domains. Partially-known traces receive graded updates as the window decays: a recency-weighted acquisition profile.

**Synthetic example:** Store 50 random key-value pairs; one legitimate correction moves the read essentially fully toward it; one adversarial 10x-wrong value moves it under 20%; neighboring traces are disturbed only within key-correlation times budget.

### 7. Learning stability
- **convergence**: Per-write contraction is proven for the normalized form (factor gamma_t*||k||^2/(||k||^2+epsilon) < 2); the patched rule's fixed point IS read(k) = v with writes extinguishing as PE drops below tau (argued); global convergence under many superposed traces is unknown (crosstalk).
- **oscillation_divergence**: The gamma_max clip prevents overshoot; the registered budget-cap self-lock (trace frozen mid-error) is replaced by leaky refill - a permanently surprising trace converges to a bucket equilibrium instead of locking.
- **catastrophic_interference**: Collateral on correlated keys is DeltaM k' = gamma_t*e*(k^T k')/(||k||^2+epsilon), bounded by the same budget; worse than clean-slate rewrite, standard for superposed stores.
- **initialization_sensitivity**: Low: M = 0 start, statistics-free rule, no learning-rate tuning beyond eta_0 and the clip.
- **numerical_stability**: epsilon floor prevents division by zero; the clip bounds step size; masses live in [0, B_c].
- **noise_sensitivity**: Sensor noise produces spurious surprise (registered failure mode) - tau plus the bucket absorb isolated spikes; sustained noisy channels drain buckets (conservative staleness, not corruption); probe-based budget learning uses small eta_B.

### 8. Computational analysis
- **per_step_cost**: read O(dv*dk) every event (the gate needs PE); write O(dv*dk) only on open-gated events (fraction phi); metadata O(1); snapshot refresh O(dv*dk) every T_probe (amortized negligible); probes: 2 reads every T_probe.
- **hidden_operations**: snapshot maintenance and probe scheduling - the registered 'updated versus frozen' comparison silently required trace duplication (TEAM-G axis 3); replaced by lazy snapshot + anchor keys, now budgeted; bucket refill bookkeeping O(1).
- **baseline_comparison**: vs a plain delta-rule associative memory M 64x64 writing on every presentation (1 read + 1 write O(dv*dk) per step): (1 + phi)/2 ~ 0.5-0.8x with genuine write-traffic reduction (TEAM-H); vs a 2-layer MLP 64 -> 64 -> 64 trained by SGD/backprop (~3 forward-equivalents per step): cheaper per step but strictly linear in its readout - expressiveness differs and is stated.
- **fairness_caveat**: the cost win assumes low surprise rate phi on consolidated regimes; on perpetually novel streams phi -> 1 and parity holds; low-rank M (dv x r) reduces both sides equally; the MLP baseline can fit nonlinear mappings the linear store cannot.

**TEAM-H independent derivation:** forward=PE = ||y_obs - read(k)||: read O(d^2) (O(d*r) low-rank) EVERY step — the surprise gate needs the error; norm O(d).; update=Gated write M += eta_t*PE*v*k^T: O(d^2) ONLY when PE > tau AND window open (expected fraction phi); eta_t exponential decay O(1); rewrite-mass bookkeeping O(1)/trace; window/budget params tuned by updated-vs-frozen ablation probes (2 extra reads, amortized/periodic — finite-difference, not gradients).; backward_required=None — verified. PE-gated delta write is closed-form; ablation tuning is probing, not backprop. Claim HOLDS (unlike IDEA-0129, the gate here truly SKIPS the write: no refresh branch).; memory traffic=Dominant: M read O(d^2) words every step; M write O(d^2) only on the surprise fraction phi — genuine write-traffic reduction vs always-write delta memory.; persistent=M O(d^2) (or d*r) + per-trace window metadata (a few scalars).; temporary=PE computation buffer O(d).; inference=O(d^2) read; retrieval opens the correction window — no extra cost.; scaling dominant term=d^2 read dominates; phi*d^2 writes shrink on consolidated regimes; d/r low-rank reduces both equally..

### 9. Scaling hypothesis
- **sequence_length**: unbounded event stream; O(1) metadata per event.
- **representation_dimension**: M O(dv*dk), O(dv*r) low-rank; metadata O(traces).
- **concept_count**: traces = keys; capacity bounded by superposition interference (standard linear associative scaling, ~O(dk) near-orthogonal keys).
- **dataset_size**: single-pass corrections suffice per trace (one-step contraction toward v).
- **memory_capacity**: standard linear associative capacity; budget tiers add O(1) per trace.

### 10. Minimal falsification experiment
- **task**: bounded reconsolidation under legitimate and adversarial corrections.
- **dataset_generation**: N = 200 random pairs (dv = dk = 64); one legit correction per selected trace; one adversarial v + 10*delta random direction per other trace; then repeated adversarial presentations.
- **model_size**: M in R^{64x64}.
- **baselines**: always-write delta memory (no protection); REGISTERED rule PE*v*k^T (expected ratchet + budget self-lock); magnitude-gated always-write.
- **seeds**: 10 per arm.
- **compute_measurement**: MACs and write counts logged.
- **quality_measurement**: displacement toward presented value as fraction of initial discrepancy, per event; neighbor disturbance; residual error after repeats.
- **failure_threshold**: fail if legit correction leaves > 20% residual, OR one adversarial event moves the read > 20%, OR repeated adversarial presentation displaces it without bound.
- **null_expectation**: registered rule: ratchets read(k) past v, self-locks mid-error (overshoot grows under repeats); always-write memory moves fully toward adversarial values - both fail.

### 11. Prior-art differentiation
**Closest existing equation/algorithm:** delta rule, DeltaM = eta(v - Mk)k^T (Widrow-Hoff, 1960; Anderson, 1972; delta-rule fast weights, Schlag, Irie & Schmidhuber, 2021 [confidence: medium-high]); reconsolidation (Nader, Schafe & LeDoux, 2000); test-time training (Sun et al., 2020).

**Side-by-side:** delta rule writes on EVERY presentation with constant rate and no rewrite memory; here the SAME correcting direction [G-PATCH APPLIED] is gated on surprise (PE > tau), amplitude-decayed in a learned labile window, truncated by a learned per-trace leaky bucket; test-time training rewrites network weights via self-supervised tasks - different plastic object and signal.

**Exact new interaction:** the retrieval-conditioned bounded-rewrite economy (window x budget x surprise gate) on a known write rule; the economy, not the equation, is the claim.

**TEAM-F2 label:** KNOWN_VARIANT (3 retrieved sources — see PRIOR_ART_VERIFICATION_EXPANSION.md)

### 12. Verdict
**DEV: MATHEMATICAL_REVISION_REQUIRED → TEAM-L FINAL: MATHEMATICAL_REVISION_REQUIRED**

TEAM-G proved the registered write is Hebbian in an undefined v, has no error-correcting fixed point, ratchets unboundedly under repeated corrections, and self-locks at the budget. The repair ([G-PATCH APPLIED]: DeltaM proportional to (v - read(k))k^T) preserves the plastic object M, the signal source (retrieval-time PE), the window and the budget identity; developed normalization, contraction guard, leaky-bucket and probe-based budget learning complete it. As registered the mechanism cannot learn corrections; as patched it is a bounded, testable reconsolidation rule.


---

## 10. IDEA-0246 — Meta-Predicted Error Surprise

*Domain: Prediction-based learning · Source: registry · prov_id: TEAM05-34 · Lead weighted score: 3.55*

| Reviewer | Outcome |
|---|---|
| DEV verdict | MATHEMATICAL_REVISION_REQUIRED |
| **TEAM-L final** | **MATHEMATICAL_REVISION_REQUIRED** — G-FAIL fixed-point manifold patched (OR magnitude floor + amplitude booster); headline inverted (bias keeps teaching until corrected); falsification redesigned so passing-while-wrong is impossible. |
| TEAM-G adversary | FAILS — FAILS. The joint (W, m) dynamics have a manifold of fixed points {m predicts e exactly, W arbitrary} and the registered ordering (meta-model fast, weights slow) converges onto it w |
| TEAM-H cost | ADVANTAGE (0.4-0.7 (~ (1 + phi_s)/3 with locally computed errors; ~1.1-1.3 DISADVANTAGE if the architecture is deep and e_i needs backprop)) |
| TEAM-F2 prior art | POTENTIALLY_DISTINCT — Uncertainty-driven plasticity modulation: expected vs unexpected uncertainty (Dayan & Yu lineage; Dayan 2006 'Phasic nor |

### 1. Formal definition
- **state**: weights W in R^{q x d} (q output units, d inputs); per-unit meta-forecaster m_i = (muhat_i in R, sigmahat_i in R_>0) - running location/scale of past errors (2-4 scalars per unit) [DEVELOPED: registered 'small mixture over error quantiles' developed to location/scale trackers, closed-form, no chain rule]; per-unit standardized surprise s_{t,i} >= 0 (dimensionless); gate theta_s (dimensionless, quantile-tracked); magnitude floor theta_e (error units); write-fraction target phi*.
- **inputs**: stream (x_t in R^d, target y_t in R^q); error e_t = y_t - W x_t in R^q observed at the output layer - no hidden-unit backprop is needed in this scope.
- **outputs**: prediction W x_t in R^q; per-unit novelty report s_{t,i}.
- **parameters**: eta (weight rate, dimensionless), eta_mu, eta_sigma (tracker rates), a_max (amplitude cap), sigma floor epsilon_sigma > 0 (error units), warmup length W_warm (steps).
- **memory**: persistent: W O(qd), per-unit trackers O(q) - the registered O(d*params_m) overhead upheld with params_m = 2-4; temporary: short error-history buffer O(q * window).
- **learning_variables**: W (gated row updates), {muhat_i, sigmahat_i} (every step), theta_s (quantile-tracked).
- **update_variables**: W rows on gate events; m_i trackers every step; theta_s by quantile tracking.
- **domains**: online prediction with output-layer-readable errors; deep hidden-unit errors are declared OUT of the cheap-cost scope (TEAM-H: there the advantage collapses to parity or worse).

### 2. Mathematical learning rule
**Update equations:**
- `e_{t,i} = y_{t,i} - (W x_t)_i in R;  e_t in R^q observed directly at the output layer`
- `muhat_i <- muhat_i + eta_mu*(e_{t,i} - muhat_i);  sigmahat_i^2 <- sigmahat_i^2 + eta_sigma*((e_{t,i} - muhat_i)^2 - sigmahat_i^2)   [DEVELOPED: registered quantile-mixture meta-model as location/scale EWMA]`
- `s_{t,i} = ((e_{t,i} - muhat_i)/max(sigmahat_i, epsilon_sigma))^2 >= 0 (dimensionless)   [DEVELOPED: standardized per-unit form of the registered s_t = ||e_t - ehat_t||^2]`
- `[G-PATCH APPLIED] gate: unit i writes iff s_{t,i} > theta_s OR |e_{t,i}| > theta_e   (TEAM-G: the registered pure-unpredictability gate has the fixed-point manifold {m predicts e exactly, W arbitrary} - the flagship bias is absorbed by m and never corrected; the OR floor removes that manifold)`
- `DeltaW[i,:] = eta * a_{t,i} * e_{t,i} * x_t^T/(1 + ||x_t||^2);  a_{t,i} = min(1 + s_{t,i}/theta_s, a_max)   [DEVELOPED: the registered amplitude eta*s_t vanishes exactly on TEAM-G's pathological manifold (s -> 0 while the gate opens via magnitude); the amplitude floor 1 keeps OR-branch writes non-vanishing, surprise acts as a booster, a_max caps the per-row contraction rate]`
- `[DEVELOPED] rate control: theta_s <- running (1 - phi*)-quantile of recent s values (implements the registered 'rate controller keeps write frequency sane')`

**Term-by-term:**
- errors are read where they are cheapest - the output layer - keeping the declared no-backprop cost story honest.
- each unit learns its own error habits first: the tracker updates every step regardless of gating (registered 'm trains continuously from the start').
- standardizing by sigma makes surprise scale-free: calibrated irreducible noise sits near s = 1 and stops gating writes, which raw ||e - ehat||^2 cannot do.
- the OR-gate is TEAM-G's required repair: predictable-but-large errors keep teaching until W corrects them; only small calibrated errors stop writing.
- the write is a per-row normalized delta rule: contraction factor eta*a_max*||x||^2/(1+||x||^2) <= eta*a_max < 2; the meta-model modulates the learning rate rather than manufacturing it.
- quantile tracking ties theta_s to the realized write fraction phi*, bounding update cost by construction.

**Observable:** x_t, y_t (stream), e_t (output-layer error), s_{t,i} (computed), recent s distribution

**Learned:** W (the model), per-unit error-regime trackers m (durable knowledge of error habits), theta_s (the learned write economy)

### 3. Step-by-step learning algorithm
```text
1. initialize W small; muhat = 0, sigmahat = 1 (floor epsilon_sigma); theta_s high; warmup W_warm steps always-write [DEVELOPED: m uncalibrated at start]
2. per example: forward yhat = W x; e = y - yhat
3. per unit: update muhat, sigmahat (EWMA); s_i = ((e_i - muhat_i)/max(sigmahat_i, epsilon_sigma))^2
4. after warmup: write row i iff s_i > theta_s or |e_i| > theta_e; DeltaW[i,:] = eta*a_i*e_i*x^T/(1 + ||x||^2), a_i = min(1 + s_i/theta_s, a_max)
5. update theta_s to the (1 - phi*)-quantile of recent s; emit per-unit novelty report
```
**On each training example:** forward O(W) + O(q) tracker updates + phi_s*q gated row writes (row-wise sparse); theta_s update O(1); no backward through the network.

**Changes:** m trackers every step; W rows on gate events; theta_s every step.

**Unchanged:** architecture; no replay; the registered meta-model's role (absorb error habits, modulate plasticity) unchanged in kind, developed in form.

### 4. Knowledge acquisition
Every step each output unit's error is observed and the unit's error-regime tracker (running mean and scale) updates - the system learns its own error habits first. A unit writes weights only when its realized error is unpredictable given that history (standardized surprise above a tracked quantile) or plainly large (magnitude floor). Novel regimes spike surprise and open writes with boosted amplitude. Steady correctable errors keep writing through the floor until W cancels them; after cancellation the residual noise calibrates, surprise settles near one, and writes stop. Examples teach twice: once the weights, once the error-regime model that triages future writes.

### 5. Retention
W persists with structurally protected rows - predictable small errors never write. The per-unit trackers persist as durable knowledge of each unit's error regime; knowing one's error habits is retained knowledge. theta_s persists as the learned write economy. Error-history buffers are short and transient. Regime knowledge survives task gaps because trackers update only from errors, which are absent when idle.

### 6. Generalization
Transferred knowledge is both W's mapping and the trackers' regime model. On a new error regime, standardized surprise explodes immediately because muhat and sigmahat are stale, re-opening writes with boosted amplitude. Familiar noise or bias patterns are calibrated and stop wasting plasticity - but only small ones; large errors keep writing through the floor. The mechanism reads only error dynamics, so it transfers across tasks sharing error-regime structure.

**Synthetic example:** Linear associator; a constant bias is injected on 10% of units mid-stream: those units keep writing until their readout error hits the noise floor, then stop; bias removal spikes surprise within 2 steps and re-convergence beats the cold start.

### 7. Learning stability
- **convergence**: Argued for the linear/output-layer case: gated row updates are normalized delta-rule contractions (factor <= eta*a_max < 2); the OR-gate removes TEAM-G's frozen-wrong manifold - no fixed point exists with |e_i| > max(theta_e, sigmahat_i*sqrt(theta_s)) on a correctable direction; global proof not attempted; the m/W race damps because both contractions reduce e, and whichever converges first the OR-gate keeps writes alive until e is small.
- **oscillation_divergence**: amplitude saturates at a_max; quantile-tracked theta_s is bounded; the registered two-timescale oscillation risk is bounded by the same contractions, though not proven away.
- **catastrophic_interference**: gating localizes writes to surprising units (row-wise sparsity); crosstalk via shared inputs is the standard linear-layer limitation.
- **initialization_sensitivity**: cold start equals plain SGD during warmup; epsilon_sigma prevents early division blowups; mis-set eta_mu/eta_sigma only shift which errors count as surprising.
- **numerical_stability**: division guarded by epsilon_sigma; s clipped at s_max for telemetry; amplitude capped at a_max.
- **noise_sensitivity**: irreducible noise calibrates (s ~ 1) and stops writes - the intended economy; non-stationary noise faster than the trackers re-opens writes, which fails safe (more writes, not fewer).

### 8. Computational analysis
- **per_step_cost**: forward O(W) every step (errors are needed); tracker updates O(q); surprise O(q); gated row writes phi_s*O(W); theta_s O(1).
- **hidden_operations**: the registered 'expected update cost a small fraction of full backprop' holds ONLY where per-unit errors are locally computable (output/associative layers); for deep-net hidden units e_i requires backprop and the advantage collapses to parity or worse (TEAM-H caveat, adopted here as an explicit scope limit); the warmup phase writes every row.
- **baseline_comparison**: vs the SAME linear layer W in R^{16x128} trained by full SGD/backprop each step (1 fwd + 1 bwd ~ 3 forward-equivalents): (1 + phi_s*abar)/3 ~ 0.4-0.7x on stationary data; parity on perpetually novel streams (phi_s -> 1).
- **fairness_caveat**: a deep-net comparison would be unfair to the cost claim (declared scope); baselines get the same warmup budget; the advantage grows only when the stream is eventually predictable - under adversarial non-stationarity the mechanism is a no-op versus SGD.

**TEAM-H independent derivation:** forward=Main model forward O(W) EVERY step (errors e_t needed for both the meta-model and the gate); meta-forecast m(e_<t) per unit O(params_m) (tiny quantile mixture); surprise s_t O(params_m).; update=Meta update m += eta_m*(e_t - ehat)*grad_m EVERY step: for a linear forecaster grad_m = its input features — closed-form O(params_m), NOT backprop through W; weight update w_ij += eta*s_t*e_i*x_j on surprise events (fraction phi_s): closed-form local delta O(W_event); rate controller O(1).; backward_required=MINIMAL/CONDITIONAL. The sketch's m-update literally contains grad_m, but for a linear/quantile forecaster this is the feature vector (closed form, no chain rule). No backward through W is needed IF e_i are locally computable (single-layer/local-readout reading of the sketch); for a deep architecture, per-unit errors e_i require backprop and the claimed advantage collapses to parity + meta overhead. Missing specification: how e_i is obtained at depth.; memory traffic=Dominant: main-model forward reads O(W) + surprise-event writes phi_s*O(W); meta params O(units*params_m) written every step (small).; persistent=W + per-unit meta-forecaster m O(units * params_m).; temporary=Short error-history buffers O(units * window).; inference=Forward only; m idle; optional novelty report O(1).; scaling dominant term=Forward O(W) constant floor; phi_s*W updates shrink toward zero on stationary data (advantage grows); nonstationarity keeps phi_s high -> parity..

### 9. Scaling hypothesis
- **sequence_length**: unbounded stream; O(1) tracker state per unit.
- **representation_dimension**: W O(qd); trackers O(q) - negligible overhead (params_m = 2-4 per unit).
- **concept_count**: error regimes per unit are implicit and coarse (location/scale only); richer mixtures cost more and are deferred.
- **dataset_size**: single-pass; W_warm examples are effectively spent on calibration (declared).
- **memory_capacity**: that of the linear layer; trackers add q scalars - capacity unchanged.

### 10. Minimal falsification experiment
- **task**: injected-bias stream redesigned so passing-while-wrong is impossible.
- **dataset_generation**: linear teacher y = W* x + noise; constant bias b on 10% of units during [T1, T2), removed at T2.
- **model_size**: W in R^{16x128}; 2 trackers/unit.
- **baselines**: plain SGD; magnitude-gated writes (Titans-style); REGISTERED pure-surprise rule (exhibits the trap).
- **seeds**: 10 per arm.
- **compute_measurement**: MACs and wall-clock logged.
- **quality_measurement**: joint criteria: (1) biased-unit error reaches unbiased noise floor within 2k steps of T1 (hard); (2) post-correction write rate on bias units < 2x noise-unit rate; (3) at T2 surprise spikes within 2 steps, re-convergence >= 20% faster than cold start.
- **failure_threshold**: (1) violated - fail outright; (2) or (3) violated - meta-surprise not operative.
- **null_expectation**: registered pure-s rule: write rate -> 0 while error plateaus at |b| - its own test would pass; the joint criterion fails it.

### 11. Prior-art differentiation
**Closest existing equation/algorithm:** Titans surprise-gated memory (Behrouz et al., 2024) - gate on loss-gradient MAGNITUDE [confidence: high]; metaplasticity (Abraham & Bear, 1996) - plasticity-of-plasticity, no equation [confidence: medium]; RMSProp - adjacent in tracking error second moments.

**Side-by-side:** Titans: surprise = magnitude of the momentary fitting loss; RMSProp: per-parameter scaling by gradient second moments; here: gate and amplitude driven by the standardized UNPREDICTABILITY of each unit's error under a learned per-unit tracker, with a magnitude floor added [G-PATCH APPLIED] and surprise as an amplitude booster.

**Exact new interaction:** forecast-error-of-the-error as a write gate/amplitude with a magnitude floor - not found among the named magnitude-gated or adaptive-rate methods; search 'meta-surprise gating' beyond Titans to confirm (uncertain).

**TEAM-F2 label:** POTENTIALLY_DISTINCT (6 retrieved sources — see PRIOR_ART_VERIFICATION_EXPANSION.md)

### 12. Verdict
**DEV: MATHEMATICAL_REVISION_REQUIRED → TEAM-L FINAL: MATHEMATICAL_REVISION_REQUIRED**

TEAM-G proved the registered pure-unpredictability gate has a fixed-point manifold where m absorbs the error and W stays wrong, and that its own falsification test passes while the model is wrong. The repair ([G-PATCH APPLIED]: OR magnitude floor plus the developed non-vanishing amplitude and standardized per-unit surprise) preserves the plastic objects (W, m) and signal sources (e, m's forecast) and removes the manifold. The registered headline behavior - 'predictable persistent errors eventually stop teaching' - is inverted for large errors by design; the developed mechanism claims it only for small calibrated errors.


---

## 11. IDEA-0394 — Constructed-Counterexample DNF Growth

*Domain: Concept formation and compositional learning · Source: registry · prov_id: TEAM09A-17 · Lead weighted score: 3.55*

| Reviewer | Outcome |
|---|---|
| DEV verdict | MATHEMATICAL_REVISION_REQUIRED |
| **TEAM-L final** | **PRIOR_ART_COLLISION** — DOWNGRADED: constructed max-disagreement queries published (QBC 1992/Angluin 1988/CEGIS); DNF class + lazy constraints + weight budget are parameterizations; solver cost still not derivable. |
| TEAM-G adversary | NEEDS_REVISION — NEEDS_REVISION. (1) The query synthesis argmax and the termination entropy are model-counting problems misregistered as 'one SAT call' (#P-hard at the stated cost) - replace the fu |
| TEAM-H cost | COST_NOT_DERIVABLE (n/a) |
| TEAM-F2 prior art | KNOWN_VARIANT — Query-by-committee (Seung, Opper & Sompolinsky 1992; Freund et al. 1997): query at points where the committee of consist |

### 1. Formal definition
- **state**: Hypothesis DNF H = {c_1..c_k}, each cube c_j a conjunction of <= n literals (n = number of Boolean variables, dimensionless count); sampled ensemble S = {H'_1..H'_m}, each H'_j a minimal DNF over the same n variables; exception list E of misclassified (x,y) pairs with |E| <= floor(epsilon*t), t = labeled examples seen (integer).
- **inputs**: Stream of labeled examples (x, y) in {0,1}^n x {0,1} plus an on-demand labeling oracle for constructed queries.
- **outputs**: Prediction H(x) in {0,1}; next constructed query x* in {0,1}^n with ||x*||_1 <= b; termination signal.
- **parameters**: m = 200 (ensemble size), epsilon = 0.05 (exception budget), b = 3 (Hamming weight budget of queries), Q_sat = 10^4 (SAT-call budget per ensemble refresh), tau_H = 0.1 (disagreement termination threshold).
- **memory**: Persistent: cubes O(k*n), exception list O(epsilon*t), sampled ensemble O(m*kbar*n); temporary: SAT solver workspace bounded by call budget Q_sat.
- **learning_variables**: Ensemble membership S; exception list E; cube structure of H.
- **update_variables**: Cube growth c -> c' by literal removal; blocking-cube spawn; ensemble resample; exception insert.
- **domains**: x in {0,1}^n; y in {0,1}; counts integers; all quantities are counts or Booleans — no unit mixing.

### 2. Mathematical learning rule
**Update equations:**
- `(1) [G-PATCH APPLIED] epsilon-consistency: H' is epsilon-consistent with history D_t = {(x_i,y_i)}_{i<=t} iff |{(x,y) in D_t : H'(x) != y}| <= floor(epsilon*t); the exception list E stores exactly those pairs.`
- `(2) [G-PATCH APPLIED] Ensemble: S = SampleVS(D_t, epsilon, m): m minimal DNFs generated by randomized cube-growth search, each accepted only if a SAT call confirms epsilon-consistency within budget Q_sat.`
- `(3) [G-PATCH APPLIED] Query synthesis: x* = argmax_{x in {0,1}^n, ||x||_1 <= b} sum_{j=1..m} 1[H'_j(x) != H(x)], computed by enumerating all C(n,<=b) assignments of weight <= b and scoring each in O(m*|H|); ties broken uniformly at random.`
- `(4) [registered; integration detail DEVELOPED] Label integration: if y*=1 and H(x*)=0, grow the cube c whose literals falsified by x* can be removed while keeping epsilon-consistency, else spawn cube AND_{j: x*_j=1} x_j; if y*=0 and H(x*)=1, for each cube c covering x* add the literal NOT x_j (j chosen to minimize positives lost) restoring epsilon-consistency, and record the blocking constraint AND_{j: x*_j=1} NOT x_j in the sampler's constraint set; afterwards one SAT re-check of H's epsilon-consistency.`
- `(5) [G-PATCH APPLIED] Termination: halt when dbar = (1/100) * sum_{v=1..100} min(#{j: H'_j(xtilda_v)=1}, #{j: H'_j(xtilda_v)=0})/m < tau_H, xtilda_v drawn uniformly from {0,1}^n.`

**Term-by-term:**
- epsilon, t: noise tolerance and number of labeled examples seen; floor(epsilon*t) is the hard cap on tolerated mislabels — this is what prevents the single-mislabel halt TEAM-G found.
- m: ensemble size replacing the exponentially large consistent family; |H| = number of cubes of H; kbar = mean cube count of ensemble members.
- Q_sat: worst-case solver-call budget per ensemble refresh, bounding what the registry mis-registered as 'one SAT call'.
- b: maximum Hamming weight of a constructed query; C(n,<=b) = number of assignments of weight <= b, polynomial for fixed b (O(n^b)); the enumeration replaces #P-hard model counting over the full family.
- 1[H'_j(x) != H(x)]: ensemble-vote disagreement indicator; the sum scores how evenly assignment x splits the ensemble against H.
- Blocking constraint: a negative cube used only by the sampler and consistency checker, not by H's prediction.
- dbar: sample-based estimate of the minority-vote fraction — the registry's 'disagreement entropy' made computable without model counting.

**Observable:** Labels (x,y) from the stream and the oracle; H(x) predictions; ensemble votes H'_j(x); exception count |E|; measured disagreement dbar.

**Learned:** Cube structure of H (grown/spawned/pruned); ensemble membership S; exception list E. Hyperparameters (m, epsilon, b, Q_sat, tau_H) are fixed, not learned.

### 3. Step-by-step learning algorithm
```text
1. step 1: draw bootstrap sample D_0 of 3n random labeled examples; initialize H as the constant-1 DNF (one empty cube); E <- empty; build S by eq (2).
2. step 2: present stream example (x,y): if H(x)=y, refresh exception bookkeeping only (O(|H|)).
3. step 3: on a stream error, or at a periodic check when dbar >= tau_H (at most one constructed query per 5 stream examples [DEVELOPED frequency policy]), synthesize x* by eq (3), request its label y*, integrate by eq (4).
4. step 4: every 5 queries, resample S (eq 2) within budget Q_sat; every 100 examples, recompute dbar (eq 5).
5. step 5: fail-safe: if the exception cap floor(epsilon*t) is hit on two consecutive windows, declare label noise and halt, emitting H (explicit failure, never a silent stall).
```
**On each training example:** O(|H|) DNF evaluation; the error/ambiguity path adds one query round: O(C(n,<=b)*m*|H|) enumeration scoring plus at most Q_sat SAT calls (ensemble refresh, amortized) plus 1 growth re-check.

**Changes:** Cubes of H (grow/spawn/prune), ensemble membership, exception list.

**Unchanged:** b, epsilon, m, Q_sat, tau_H; DNF evaluation semantics; the query-frequency budget.

### 4. Knowledge acquisition
A new example is checked against H in O(|H|). Agreeing examples only refresh exception bookkeeping. On disagreement, or when measured ensemble disagreement is high, the learner enumerates assignments of weight <= b, scores each by how evenly it splits sampled-ensemble votes against H, and requests that assignment's label. The answer grows a covering cube by literal removal, spawns a blocking constraint on negatives, or inserts an exception — then one SAT call re-verifies epsilon-consistency. One oracle answer thus restructures H toward the version-space boundary instead of merely incrementing counts. Ensemble refresh every five queries keeps the split signal current. The exception cap absorbs label noise, so a single mislabel cannot corrupt cube structure.

### 5. Retention
The grown DNF H is the only predictive object; cubes carry no numeric state. The exception list persists under the hard cap floor(epsilon*t). The sampled ensemble persists between refreshes as bookkeeping over the version space. The synthesizer is stateless given (H, S, E): nothing else accumulates. Total retention is O(k*n + m*kbar*n + epsilon*t) words, bounded by construction.

### 6. Generalization
Generalization is ordinary DNF induction: a cube covering positives with few literals fires on unseen assignments sharing those literals. The leverage is sample efficiency — constructed queries sit where the consistent family splits, so each answer eliminates a large fraction of version-space mass (exactly half noise-free; approximately with m samples). Small final DNFs overfit less than dense rule sets. Ensemble disagreement doubles as an uncertainty signal on stream examples. Cube growth keeps every retained literal evidence-backed.

**Synthetic example:** Target (x1 AND x2) OR (x3 AND x4) on 8 variables: 2 constructed queries separate it from (x1 AND x2) OR (x3 AND NOT x4); random sampling needs dozens.

### 7. Learning stability
- **convergence**: Proven noise-free and realizable under the EXACT family: each split query halves the consistent family (halving bound). With the sampled ensemble and epsilon-tolerance, only argued empirically — stated honestly as unknown in theory.
- **oscillation_divergence**: Grow/spawn cycles are possible under noise; bounded by the exception cap and the fail-safe stop. No numeric divergence is possible — the state is discrete.
- **catastrophic_interference**: None: cube edits are local; a new cube rewrites others only by subsumption deletion, which is checked.
- **initialization_sensitivity**: Low: H starts as the constant-1 DNF and the bootstrap sample of 3n examples stabilizes the version space before any query; ensemble resampling washes out early draws.
- **numerical_stability**: Exact Boolean/integer operations; only dbar uses floating point on bounded counts — no accumulated error.
- **noise_sensitivity**: Residual weak point: the epsilon = 0.05 cap absorbs about 5% mislabels; beyond the cap the run halts with an explicit noise declaration instead of corrupting H. Literal over-removal under noise is caught by the per-growth SAT re-check only when exceptions flag it.

### 8. Computational analysis
- **per_step_cost**: Passive example O(|H|). Query round: O(C(n,<=b)*m*|H|) enumeration + <= Q_sat SAT calls (ensemble refresh) + 1 SAT re-check per growth event. Termination probe O(100*m*|H|) per 100 examples. The registry's #P-hard counting is replaced by bounded enumeration plus m samples [G-PATCH APPLIED]: per-query cost is now derivable in (m, n, b, Q_sat), resolving TEAM-H's COST_NOT_DERIVABLE at the price of a bounded-approximation argument.
- **hidden_operations**: Everything the registry omitted, now budgeted: (i) ensemble maintenance by rejection sampling (<= Q_sat calls per refresh); (ii) per-growth epsilon-consistency re-checks; (iii) exception bookkeeping; (iv) the query-frequency policy (<= 1 constructed query per 5 stream examples).
- **baseline_comparison**: vs conventional GD training of an MLP n -> 64 -> 1 (1 forward + 1 backward, O(64n) per example) and vs CN2-style batch rule induction: per-example cost is higher here; the target metric is labels-to-accuracy at EQUAL LABEL BUDGET.
- **fairness_caveat**: Compare at equal label budgets only; SAT wall-clock is instance-dependent; m and b are hand-set, so a baseline tuned over the same hyperparameter grid must be reported or the comparison is rigged.

**TEAM-H independent derivation:** forward=DNF evaluation O(cubes * literals) per example — cheap and derivable.; update=Query synthesis x* = argmax_x sum_{H' consistent} 1[H'(x) != H(x)] under a Hamming budget, claimed 'solved as SAT': in fact the objective quantifies over the ENTIRE consistent-hypothesis ensemble — a model-counting/MaxSAT query (#P-hard worst case), NOT one SAT call (OVERTURNED). Cube growth O(literals); blocking cube O(1); termination needs disagreement entropy over the SAME ensemble.; backward_required=None (symbolic).; memory traffic=Cubes + constraint set O(cubes * n); SAT/#SAT solver workspace — practically large, worst case unbounded.; persistent=Cubes + constraint set O(cubes * n).; temporary=SAT solver state — size unspecified; can dominate in practice.; inference=O(cubes * literals) OR-of-cube-tests — cheap.; scaling dominant term=NOT DERIVABLE — missing specifications: (1) representation/maintenance of the consistent-hypothesis ensemble H' over which BOTH the query objective and the termination entropy are computed (version spaces are exponential in general); (2) solver budget/encoding for the quantified objective (#SAT, #P-hard); (3) constructed-query frequency policy. Registry's 'one SAT call, cheap for small n' is contradicted by its own math..

### 9. Scaling hypothesis
- **sequence_length**: Not applicable — i.i.d. Boolean examples; no temporal state.
- **representation_dimension**: n = 8-32 variables in the prototype; cube length <= n; cube count k bounded near the target's term count.
- **concept_count**: One target concept; m <= 200 alternative concepts tracked in the ensemble.
- **dataset_size**: Target <= ~400 labels total (bootstrap 3n + constructed queries); exception cap 0.05*t grows sublinearly in usage.
- **memory_capacity**: O(k*n + m*kbar*n + epsilon*t) words; SAT workspace bounded by call budget, not memory.

### 10. Minimal falsification experiment
- **task**: Learn planted 12-variable, 5-term DNF targets from a stream plus oracle.
- **dataset_generation**: Uniform random assignments; labels from the planted DNF; one arm with 5% flipped labels.
- **model_size**: n=12, k<=10 cubes, m=200; compared to MLP 12 -> 64 -> 1.
- **baselines**: Random passive sampling; uncertainty sampling; CN2 batch induction.
- **seeds**: 20 targets x 20 seeds.
- **compute_measurement**: SAT calls, enumeration operations, and label counts logged per run.
- **quality_measurement**: Labels to 90% held-out accuracy; final cube count.
- **failure_threshold**: Constructed queries must cut labels-to-90% by >= 30% versus uncertainty sampling at equal total labels; otherwise the mechanism adds nothing.
- **null_expectation**: Under noise and epsilon-tolerance, expect parity with uncertainty sampling, not superiority.

### 11. Prior-art differentiation
**Closest existing equation/algorithm:** Query-by-committee (Seung, Opper & Sompolinsky, 1992): sample a hypothesis committee and query points of maximal vote split; Angluin (1988) membership-query learning [confidence: high].

**Side-by-side:** QBC: argmax_x sum_j 1[h_j(x) != majority vote], hypotheses drawn from a Bayesian posterior, instances drawn passively from a distribution; answers reweight beliefs. This: the same split objective, but instances are CONSTRUCTED under a Hamming budget, hypotheses are epsilon-consistent minimal DNFs maintained by SAT, and answers integrate by literal removal, not belief reweighting.

**Exact new interaction:** Constructed-assignment synthesis plus symbolic cube-growth integration. QBC constructs no inputs and updates probabilistically; Angluin's protocol has no hypothesis-family disagreement objective. Their composition is the new element.

**TEAM-F2 label:** KNOWN_VARIANT (4 retrieved sources — see PRIOR_ART_VERIFICATION_EXPANSION.md)

### 12. Verdict
**DEV: MATHEMATICAL_REVISION_REQUIRED → TEAM-L FINAL: PRIOR_ART_COLLISION**

TEAM-G's #P-hard model-counting and zero-noise-halt flaws are patched without identity change — sampled ensemble, weight-<=3 bounded enumeration, epsilon-tolerant exceptions — making per-query cost derivable in (m, n, b, Q_sat). Unproven remain the fidelity of the m-sample ensemble to the true version-space split and termination under sampled disagreement, where the exact halving guarantee no longer applies.


---

## 12. IDEA-0395 — Calibration-Triggered Rule Specialization

*Domain: Concept formation and compositional learning · Source: registry · prov_id: TEAM09A-19 · Lead weighted score: 3.55*

| Reviewer | Outcome |
|---|---|
| DEV verdict | READY_FOR_PROTOTYPE |
| **TEAM-L final** | **READY_FOR_PROTOTYPE** — PARITY cost, exact conjugate updates, four standard repairs; decisive lag test vs CN2 re-induction; quantify the between-re-induction margin before running (flag, not a blocker). |
| TEAM-G adversary | NEEDS_REVISION — NEEDS_REVISION. The registered drift statistic D_r = |mean(theta_r) - p_hat_r(window)| / se(theta_r) divides a small-window discrepancy by the posterior SE - the wrong scale: the t |
| TEAM-H cost | PARITY (0.8-1.2 (matching cost identical to the conventional rule pool; event-gated beam ~ amortized batch re-induction; drift monitoring adds small overhead)) |
| TEAM-F2 prior art | KNOWN_VARIANT — Statistical rule induction: CN2 (Clark & Niblett 1989) accepts/refines rules gated by a likelihood-ratio significance te |

### 1. Formal definition
- **state**: Ordered rule set r_1..r_R; rule r = literal conjunction l(r) over Boolean features x_1..x_n (n = feature count) plus a Beta posterior (alpha_r, beta_r), alpha_r, beta_r >= 1 pseudo-counts (dimensionless); per-rule window W_r of the last n_w covered labels; per-rule cooldown counter chi_r (examples); retired-rule archive.
- **inputs**: Stream of labeled examples (x, y) in {0,1}^n x {0,1}.
- **outputs**: Pooled predictive p(x) in [0,1] with rule provenance; specialization/pruning/retirement events.
- **parameters**: n_w = 200; n_min = 30 (minimum window before testing); Benjamini-Hochberg rate q = 0.05; beam width B_w = 5; re-generalization audit interval W_gen = 2000 examples; priors alpha_r = beta_r = 1; retirement floor n_floor = 20.
- **memory**: Persistent: literal sets O(R*L) with L <= 8 literals per rule, counts O(R), window statistics O(R*n_w), archive; temporary: beam frontier per drift event O(B_w*n).
- **learning_variables**: alpha_r, beta_r; literal sets l(r); rule order.
- **update_variables**: Count increments per covered example; literal addition on drift; literal removal on audit; retirement.
- **domains**: All rates dimensionless; counts integers; p in [0,1]; every statistic is a rate or count — no unit mixing.

### 2. Mathematical learning rule
**Update equations:**
- `(1) [registered] Posterior: for each rule r covering x: (alpha_r, beta_r) <- (alpha_r + y, beta_r + (1-y)).`
- `(2) [G-PATCH APPLIED] Drift test: D_r = |phat_r - mu_r| / sqrt(phat_r*(1-phat_r)/n_eff), where phat_r = window positive rate over the last n_eff = min(n_w, coverage since last structural event) covered labels and mu_r = alpha_r/(alpha_r+beta_r); flag r iff D_r exceeds the BH(q=0.05) critical value across rules tested in the same window, and only when n_eff >= n_min.`
- `(3) [registered; refit DEVELOPED] If flagged: l* = argmax_{l not in l(r)} E[delta log-likelihood | split on l], computed from stored window counts; l(r) <- l(r) UNION {l*}; posterior refit on the new coverage window: (alpha_r, beta_r) <- (1 + sum_W y, 1 + sum_W (1-y)); chi_r <- W_gen.`
- `(4) [G-PATCH APPLIED] Re-generalization every W_gen examples: for each rule and each literal l in l(r), if removing l keeps the enlarged-coverage rule calibrated at level q and held-out pooled log-loss does not worsen, remove l.`
- `(5) [G-PATCH APPLIED] Pooled predictive: p(x) = sum_{r covers x} w_r*mu_r / sum_{r covers x} w_r, with responsibility weight w_r = (alpha_r + beta_r)*exp(-|l(r)|/n).`
- `(6) [registered] Retire r iff alpha_r + beta_r < n_floor and window coverage < 1%; archive with counts.`

**Term-by-term:**
- alpha_r, beta_r: Beta pseudo-counts of positive/negative labels covered by r; mu_r the posterior mean — the rule's own calibrated rate.
- phat_r, n_eff: recent empirical rate and its sample size; sqrt(phat(1-phat)/n_eff) is the WINDOW binomial standard error — replacing the registered posterior SE, which shrinks with counts and caused chronic overspecialization (TEAM-G's statistical bug).
- BH(q): Benjamini-Hochberg critical value controlling false flags across the R rules tested per window [DEVELOPED multiple-testing fill].
- E[delta log-likelihood | split on l]: expected window log-likelihood gain of adding literal l, from stored covered-count tables.
- w_r: responsibility weight — posterior confidence times a specificity factor exp(-|l(r)|/n) — so narrow, well-counted rules dominate pooling and correlated rules no longer double-count.
- chi_r: cooldown preventing re-testing a rule within W_gen examples of its last structural event.

**Observable:** Labels y of covered examples; window rates phat_r; coverage counts; match sets.

**Learned:** Literal sets l(r); Beta counts (alpha_r, beta_r); rule order; retirement archive.

### 3. Step-by-step learning algorithm
```text
1. step 1: initialize one broad rule per coarse feature group with (alpha, beta) = (1, 1).
2. step 2: per example: find covering rules O(R*L); update eq (1); append labels to windows.
3. step 3: on each window fill: run eq (2) with the BH correction; flagged rules run beam search eq (3); set cooldowns.
4. step 4: every W_gen examples: run re-generalization eq (4) and retirement eq (6).
5. step 5: inference: pooled predictive eq (5) with rule provenance.
```
**On each training example:** O(R*L) matching plus O(1) count updates; beam search O(B_w*n*n_w) only on drift events (observed fraction phi_d of examples).

**Changes:** Counts every example; literal sets on drift/prune events; rule order and archive at retirement.

**Unchanged:** n_w, n_min, q, B_w, W_gen, n_floor; Beta conjugacy; pooled-prediction semantics.

### 4. Knowledge acquisition
Each covered example increments its rule's Beta counts — closed-form conjugate learning, zero gradients. Between structural events the rule set is frozen; only the probability layer moves. A sliding window of the last n_w covered labels per rule feeds the calibration monitor. When a rule's window rate departs from its posterior mean beyond a window-SE-normalized, BH-corrected threshold, that rule alone enters beam search, adding the literal with maximal expected log-likelihood gain from stored window counts. The posterior is refit on the newly covered window, keeping structure and statistics synchronized. A per-rule cooldown prevents repeat testing; everything else on the stream is O(1) counting.

### 5. Retention
Rules persist with cumulative Beta counts across the entire stream; specializations accumulate between audits. Window buffers persist as O(R*n_w) rolling statistics. Retired rules are archived with their counts, not deleted. Cooldown counters persist per rule. Numeric state is two counters per rule; total memory is O(R*(L+n) + R*n_w).

### 6. Generalization
A new example matches rules by literal conjunction; responsibility-weighted pooling yields calibrated probabilities, including through broader sibling rules where narrow ones fail to match. Because specialization triggers only on demonstrated miscalibration of the covering rule, the rule that must carry a shifted region is exactly the one that gains literals there. Other regions' counts and literals are untouched, so adaptation is local. Pooling weights keep correlated rules from inflating confidence. Retirement removes dead rules without touching live coverage.

**Synthetic example:** Planted shift: rule over subpopulation A sees P(y=1) drop 0.8->0.3; within ~n_w covered examples D_r fires, the rule gains literal x_7=1, predictions recalibrate; rules over A unchanged.

### 7. Learning stability
- **convergence**: Argued: conjugate counting is exact; the drift test has asymptotically controlled false-positive rate (window SE + BH); specializing a miscalibrated rule strictly improves its window likelihood. Global convergence on nonstationary streams is not claimed.
- **oscillation_divergence**: Specialize/prune cycles near boundaries are possible; hysteresis via cooldown chi_r = W_gen and the held-out log-loss guard make sustained oscillation require genuinely alternating data — which is the correct response.
- **catastrophic_interference**: Local: one rule's literals change only on its own drift; pooled double-counting is corrected by responsibility weights.
- **initialization_sensitivity**: Low: uniform Beta(1,1) priors; counts dominate after n_min; rule order affects only tie-breaking.
- **numerical_stability**: Integer counts; Beta mean/variance in closed form; no iteration, no learning rate.
- **noise_sensitivity**: The binomial window SE keeps test size near q under label noise; the n_min = 30 gate prevents small-sample firing; residual risk: heavy noise slows window refill and delays detection.

### 8. Computational analysis
- **per_step_cost**: Matching O(R*L); count update O(1); drift monitor O(R) per window plus O(R log R) BH sort; beam O(B_w*n*n_w) on drift events only; audit O(R*L*n_w) per W_gen. No gradients anywhere (TEAM-H verified).
- **hidden_operations**: Added by development and counted: BH multiple-testing correction; posterior refit after specialization; held-out log-loss guard for pruning.
- **baseline_comparison**: vs CN2/RIPPER-style periodic batch re-induction (amortized) and vs a backprop MLP 50 -> 64 -> 2 on rule-match features (~3 forward-units of R*L per step): TEAM-H verdict PARITY, multiplier 0.8-1.2x.
- **fairness_caveat**: Batch baselines see the whole history the stream method cannot; enforce identical example order and equal re-induction compute.

**TEAM-H independent derivation:** forward=Rule matching O(R * literals) per example; pooled Beta predictives O(matched rules).; update=Beta posterior count updates O(1) per matched rule (closed form); drift monitor D_r O(1) per rule per window; specialization beam O(beam * candidates * window) ONLY on drift events (fraction phi_d); held-out pooled evaluation forward-only.; backward_required=None — verified. Beta posteriors are closed-form counts; l* = argmax E[log-likelihood after split] is computed from window counts; beam search is bounded combinatorial search. No derivative anywhere.; memory traffic=Rule counts O(R) read/write per example; drift monitor O(R) per window; beam frontier per drift event O(beam * L).; persistent=Rules with 2 count parameters each: O(R) — tiny.; temporary=Beam frontier per drift event.; inference=O(R * literals) matching + Beta pooling with rule provenance.; scaling dominant term=R * literals matching linear in rule count; beam bounded per drift event; drift frequency scales with nonstationarity..

### 9. Scaling hypothesis
- **sequence_length**: Unbounded stream; per-rule state independent of t except counts and a slowly growing archive.
- **representation_dimension**: n = 20-200 Boolean/one-hot features; L <= 8 literals per rule.
- **concept_count**: R = 50-500 live rules; archive grows with retirements.
- **dataset_size**: Any stream length; drift responsiveness measured in units of n_w = 200 examples.
- **memory_capacity**: O(R*(L+n) + R*n_w) counters, about R*(8n + 200).

### 10. Minimal falsification experiment
- **task**: Adaptation lag after a planted subpopulation shift in a streaming binary task.
- **dataset_generation**: n=50 features, 8 planted rules; at t=20k flip one subpopulation's positive rate 0.8->0.3; 5% label-noise arm.
- **model_size**: R <= 200 rules; compared to MLP 50 -> 64 -> 2.
- **baselines**: CN2 batch re-induction every 1k examples; fixed-threshold rule pool; MLP.
- **seeds**: 20.
- **compute_measurement**: Examples-to-recalibration and total operations logged; drift events counted.
- **quality_measurement**: Post-shift held-out log-loss; adaptation lag in examples until shifted-region predictions return within +/-0.05 of truth.
- **failure_threshold**: Lag exceeding CN2's next re-induction point, or no recovery within 2*n_w, falsifies the trigger.
- **null_expectation**: Parity with periodic batch re-induction and no advantage between re-induction points.

### 11. Prior-art differentiation
**Closest existing equation/algorithm:** CN2 specialization loop (Clark & Niblett, 1991) plus stream drift detection (DDM, Gama et al., 2004), on Beta-Bernoulli conjugate reliability per rule [confidence: high].

**Side-by-side:** CN2: batch beam search on entropy/coverage; no per-rule probability state; no re-generalization. DDM: monitors global stream error and triggers a full model rebuild. This: per-rule Beta posterior versus that rule's own window rate, window-SE normalized and BH-corrected; only the flagged rule specializes, and a pruning audit can re-generalize it.

**Exact new interaction:** The statistic that scores predictions (calibration) also gates structure change at single-rule granularity — CN2 and DDM operate globally.

**TEAM-F2 label:** KNOWN_VARIANT (3 retrieved sources — see PRIOR_ART_VERIFICATION_EXPANSION.md)

### 12. Verdict
**DEV: READY_FOR_PROTOTYPE → TEAM-L FINAL: READY_FOR_PROTOTYPE**

All four TEAM-G repairs — window-SE normalization, n_min gate, re-generalization pruning, responsibility-weighted pooling — are identity-preserving and statistically standard; TEAM-H rates cost PARITY (0.8-1.2x) with no hidden backward pass. The mechanism is fully specified and learns by exact conjugate updates; residual lag under heavy noise is exactly what the falsification test measures.


---

## 13. IDEA-0405 — Concept-Permanence Retention Operator

*Domain: Concept formation and compositional learning · Source: registry · prov_id: TEAM09B-09 · Lead weighted score: 3.55*

| Reviewer | Outcome |
|---|---|
| DEV verdict | READY_FOR_PROTOTYPE |
| **TEAM-L final** | **READY_FOR_PROTOTYPE** — Retention as learned operator on (absence-gap, utility-at-return); O(1) per event at PARITY; decisive vs LRU/LFU; pre-register a numeric advantage margin (flag: threshold currently unquantified). |
| TEAM-G adversary | NEEDS_REVISION — NEEDS_REVISION. (1) The promotion integral is dimensionally incoherent as registered (P_hat is an event utility, not a density) - reformulate as E[u_return * 1(return within T)] -  |
| TEAM-H cost | PARITY (1.0-1.2 (same O(1) per-access machinery + amortized audits; revocation mistakes cause re-acquisition spikes)) |
| TEAM-F2 prior art | COMBINATION — (a) Spaced repetition models: trainable prediction of recall probability as a function of the inter-review gap (Settles  |

### 1. Formal definition
- **state**: Working set W and permanent set P of concepts C; per concept: utility scale u_bar_C (utility per return, in [0, u_max]), decay rate lambda_C >= 0 (1/time), EWMA sufficient statistics (S0, Sa, Sy, Saa, Say) with forgetting rho; absence timer a_C (time since last access).
- **inputs**: Stream of concept invocations (C, t, u_return): u_return in [0, u_max] is utility-at-return measured by the host task; miss events (decayed concept needed) carry u = kappa_reacq.
- **outputs**: Tier decisions promote(C), revoke(C); working-set contents.
- **parameters**: Horizon T = audit-cycle duration (time); storage price c_store (utility per unit time); permanent capacity K_perm; forgetting rho = 0.99; lambda bounds [lambda_min, lambda_max]; hysteresis K_h = 3 audits; absence threshold a_0 = 75th percentile of observed absences; keep-cost threshold c_keep (utility over window); re-acquisition cost kappa_reacq (utility units, measured by host).
- **memory**: Persistent: permanent store O(K_perm), working store, per-concept statistics O(6*N) scalars; temporary: audit buffers O(N).
- **learning_variables**: u_bar_C, lambda_C and their sufficient statistics — the permanence model.
- **update_variables**: Statistic EWMAs on each return event; tier membership at audits; c_store recalibration.
- **domains**: a >= 0 time; u in [0, u_max] utility; lambda in 1/time; scores S_C in utility*time (matched units, see eq 3).

### 2. Mathematical learning rule
**Update equations:**
- `(1) [DEVELOPED parametric form per TEAM-G] Decay model u_C(a) ~ u_bar_C*exp(-lambda_C*a). On return event (C, a_i, u_i) with weight w = 1-rho: (S0, Sa, Sy, Saa, Say) <- rho*(S0, Sa, Sy, Saa, Say) + w*(1, a_i, log u_i, a_i^2, a_i*log u_i); then lambda_C <- clip[(Say*S0 - Sa*Sy)/(Saa*S0 - Sa^2), lambda_min, lambda_max] and u_bar_C <- exp[(Sy + lambda_C*Sa)/S0] (log-linear regression through origin, O(1) per event).`
- `(2) [DEVELOPED] Miss event: when C is needed but decayed, log the return event (C, a_C, kappa_reacq) — the avoided re-acquisition cost — and update eq (1) with it, so rare-but-critical concepts earn large positive evidence immediately.`
- `(3) [G-PATCH APPLIED] Promotion score: S_C = u_bar_C*(1 - exp(-lambda_C*T))/lambda_C - c_store*T; the first term is expected utility over horizon T (u_bar in utility per return times (1-exp(-lambda*T))/lambda in time gives utility*time) and c_store*T is storage cost in the same units — dimensionally coherent, replacing the registered integral of an event value.`
- `(4) [G-PATCH APPLIED] Capacity-coupled tier moves: if |P| < K_perm, promote argmax_{C in W} S_C; otherwise promote C in W iff S_C > min_{C' in P} S_{C'}, simultaneously revoking that argmin incumbent; a revocation executes only if the incumbent has been the minimum for K_h consecutive audits.`
- `(5) [registered; a_0 DEVELOPED] Immediate revoke iff E[u | a > a_0, last window] < c_keep for K_h consecutive audits.`

**Term-by-term:**
- u_bar_C: expected utility per return; lambda_C: how fast utility decays with absence duration a — together a 2-parameter replacement for the registered per-(C,a) table whose cells got ~1 update each and could not converge.
- S0..Say: exponentially weighted moments for the closed-form log-linear fit; rho controls effective memory (~100 events).
- w = 1 - rho: per-event weight; log u_i requires u_i > 0, guaranteed by a small utility floor after clipping.
- T: audit-cycle duration, the natural promotion horizon; (1-exp(-lambda*T))/lambda converts rate to expected utility-time.
- c_store: price of one permanent slot per unit time; recalibrated at audits so |P| ~ K_perm.
- kappa_reacq: cost of re-acquiring a lost concept, observed by the host at miss time.
- K_h: hysteresis against churn near the auction boundary.

**Observable:** u_return per invocation; elapsed absence a_i; miss events with re-acquisition cost; audit-cycle duration T.

**Learned:** (u_bar_C, lambda_C) per concept; tier memberships P and W; c_store calibration.

### 3. Step-by-step learning algorithm
```text
1. step 1: on invocation of stored C: compute a_C, execute, observe u_return, update eq (1).
2. step 2: on miss: re-acquire C, log the event per eq (2), update eq (1).
3. step 3: every access: reset the absence timer (O(1)).
4. step 4: each audit cycle (duration T): score all concepts by eq (3), O(N); apply the auction eq (4) and the immediate-revoke check eq (5); recalibrate c_store to hold |P| ~ K_perm.
5. step 5: log all tier moves for audit replay.
```
**On each training example:** O(1) statistic update per event; audit O(N) scoring plus O(N log N) auction sort per cycle.

**Changes:** (u_bar_C, lambda_C) on events; tier membership at audits; c_store at calibration.

**Unchanged:** rho, T, K_perm, K_h, lambda bounds, u_max; host-task parameters.

### 4. Knowledge acquisition
A concept's usefulness after absence is the learning signal. Every return event (C, a_i, u_i) updates a two-parameter permanence model — utility scale u_bar_C and decay rate lambda_C — by exponentially weighted log-linear regression: closed form, O(1), no gradients. A missed concept is itself evidence: the avoided re-acquisition cost is logged as a return event with the elapsed absence, so a concept needed once after a long gap earns large positive evidence immediately. Each audit scores every concept by expected utility over the horizon minus storage cost in matched units. Promotion is a two-way capacity auction with hysteresis, not an absolute threshold. Between audits nothing structural changes.

### 5. Retention
Concept payloads, two permanence parameters, and five sufficient statistics persist per concept. Permanent concepts stay pinned until an incumbent loses a capacity auction three audits running. Working concepts may decay, but their permanence parameters survive decay, so a re-encountered concept resumes with its history intact. Revoked concepts keep archived statistics. Memory is O(N) scalars — the unconverging per-(C,a) table is gone.

### 6. Generalization
Generalization operates at two levels. The permanence policy maps utility-after-absence history to keep/evict — a task-agnostic function, so learned parameters transfer across tasks sharing the store. Promoted concepts pre-empt relearning: after any gap a permanent concept is instantly available. A concept's learned decay rate lambda_C predicts whether future gaps are survivable, so promotion decisions improve as recurrence statistics accumulate. Miss events feed back, making the policy sensitive to rare-but-critical concepts without any task-specific code.

**Synthetic example:** Concept A recurs every ~500 steps with high utility; concept B once per 10^4 steps: the auction pins A; B's eventual kappa-weighted miss event restores its score without touching A.

### 7. Learning stability
- **convergence**: Argued: the EWMA log-linear fit is a contraction with weights rho; the auction is a bounded sorting operation; joint stability of estimates and tier moves is empirical, not proven.
- **oscillation_divergence**: Near-threshold churn is suppressed by hysteresis (K_h = 3) and by relative (auction) rather than absolute thresholds — the structural permanence inflation TEAM-G flagged is removed by capacity coupling.
- **catastrophic_interference**: None across concepts: updates are per-concept; the only global object is the c_store calibration.
- **initialization_sensitivity**: Moderate: lambda_C needs >= 3 return events; before that the population prior (median lambda over audited concepts) is used — a declared cold-start [DEVELOPED].
- **numerical_stability**: Log-domain regression; clipping lambda_C to [lambda_min, lambda_max] prevents division blowups; scores in double precision.
- **noise_sensitivity**: Single-event estimates are noise-dominated — mitigated, not eliminated, by kappa-weighted miss events and EWMA forgetting; utility outliers are bounded by u_max clipping.

### 8. Computational analysis
- **per_step_cost**: O(1) per invocation (EWMA statistics + timer); audit O(N) scoring + O(N log N) auction sort per cycle. No backward pass anywhere (TEAM-H verified).
- **hidden_operations**: Registered by development: (i) the episodic re-acquisition bill for wrongly revoked concepts (expected cost = revocation error rate x kappa_reacq per cycle — TEAM-H's flagged hidden cost, now explicit); (ii) audit replay O(N); (iii) c_store recalibration.
- **baseline_comparison**: vs an LRU/LFU memory manager (O(1) per access) and EWC-style importance pinning at task boundaries, at equal storage budget K_perm: TEAM-H verdict PARITY, multiplier 1.0-1.2x.
- **fairness_caveat**: The host must expose u_return identically to every method; recurrence distributions and kappa magnitudes decide the winner — both must be varied in the test.

**TEAM-H independent derivation:** forward=Normal execution (inherited); utility-at-return telemetry O(1) per event.; update=P_hat(C,a) += eta*(u_return - P_hat): O(1) stochastic approximation per re-invocation; decay update O(1) per access; promotion/revoke tests O(1)-O(bins) (utility integral maintained incrementally); audit cycles O(N) per cycle (amortized).; backward_required=None — verified. All updates are scalar stochastic approximation on table entries; threshold recalibration replays statistics (a measurement, not a gradient).; memory traffic=P_hat entry read/write O(1) per access; audit sweep O(N) per cycle — dominant at audit time.; persistent=Permanent store + P_hat table O(N * bins).; temporary=Working store with per-concept decay state O(N).; inference=Normal execution; HIDDEN COST: re-acquisition of wrongly-decayed concepts (full relearning) — an episodic compute bill fed back as telemetry, not counted in steady state.; scaling dominant term=N*bins P_hat table; audit O(N) per cycle; re-acquisition cost scales with revocation error rate..

### 9. Scaling hypothesis
- **sequence_length**: Unbounded event stream; sufficient statistics forget with rho = 0.99 (effective window ~100 events).
- **representation_dimension**: d_ctx <= 8 context features are registered; v1 uses absence duration only, context-conditioned lambda_C deferred to v2 [DEVELOPED scope limit].
- **concept_count**: N = 10^3 - 10^5 concepts; K_perm ~ 10% of N.
- **dataset_size**: >= 20 return events per concept for a stable lambda_C.
- **memory_capacity**: O(6N) scalar statistics plus concept payloads in store.

### 10. Minimal falsification experiment
- **task**: Continual stream with staggered recurrence gaps; measure re-acquisition cost avoided at fixed storage budget.
- **dataset_generation**: 500 concepts, log-normal inter-return gaps (median 10^2-10^4 steps), utility uniform [0.3, 1]; 10% critical concepts with rare returns and kappa = 50x mean utility.
- **model_size**: N=500 concepts, K_perm=50 slots; baselines need no training.
- **baselines**: LRU; LFU; EWC-style importance pinning; random permanent set.
- **seeds**: 20.
- **compute_measurement**: Operations per event and per audit logged; re-acquisition events counted.
- **quality_measurement**: Total re-acquisition cost avoided versus baselines at equal slots.
- **failure_threshold**: No advantage over LRU/LFU at equal budget means the learned policy adds nothing.
- **null_expectation**: Under exponential gaps LRU is near-optimal: expect parity; the learned policy should win only under heavy-tailed heterogeneous gaps.

### 11. Prior-art differentiation
**Closest existing equation/algorithm:** Adaptive Replacement Cache (Megiddo & Modha, 2003): adapts recency/frequency balance from hit history; EWC (Kirkpatrick et al., 2017): pins parameters by Fisher importance at task boundaries [confidence: high].

**Side-by-side:** ARC adapts internal list sizes from hit/miss counts and evicts by recency: no utility model, no absence model. EWC computes importance once per task boundary and never revokes. This: a per-concept utility-after-absence model u_bar_C*exp(-lambda_C*a) scored against storage price in matched units, maintained by O(1) EWMA regression, with a two-way capacity auction.

**Exact new interaction:** Utility-at-return — including kappa-weighted misses — as the trainable signal for a revocable, concept-granular permanence policy; neither ARC (no utility model) nor EWC (no revocation, no absence model) uses it.

**TEAM-F2 label:** COMBINATION (4 retrieved sources — see PRIOR_ART_VERIFICATION_EXPANSION.md)

### 12. Verdict
**DEV: READY_FOR_PROTOTYPE → TEAM-L FINAL: READY_FOR_PROTOTYPE**

TEAM-G's three findings are repaired exactly as suggested — horizon-discounted utility in matched units, a two-parameter decay model replacing the unconverging table, and capacity-coupled two-way promotion — all identity-preserving and O(1) per event (TEAM-H: PARITY, 1.0-1.2x). The exponential-decay family is a falsifiable assumption, and the registered test decides it.


---

## 14. IDEA-0446 — Anticipatory Apoptosis Viability Auction

*Domain: Unconventional directions · Source: registry · prov_id: TEAM10B-14 · Lead weighted score: 3.55*

| Reviewer | Outcome |
|---|---|
| DEV verdict | MATHEMATICAL_REVISION_REQUIRED |
| **TEAM-L final** | **MATHEMATICAL_REVISION_REQUIRED** — Demotion review confirmed: censoring self-confirmation needs propensity/DR correction; 1.2-2.0x training cost against a parity-with-magnitude-pruning null; last in queue, no first-wave resources. |
| TEAM-G adversary | NEEDS_REVISION — NEEDS_REVISION. Hindsight labels are censored by the policy's own deletions: the viability forecaster can never be corrected on the units it removes, so systematic under-scoring is |
| TEAM-H cost | DISADVANTAGE (1.2-2.0 per training step (baseline backprop + auction + probes; drops below baseline only late in training as W_t falls); inference ~0.6-0.9 after deletions) |
| TEAM-F2 prior art | COMBINATION — (a) Saliency pruning: Optimal Brain Damage lineage and Optimal Brain Surgeon (Hassibi & Stork 1993) - estimate the loss  |

### 1. Formal definition
- **state**: Network weights theta in R^{W_t} (W_t = parameter count at width N_t units); per-unit statistics s_i in R^{d_s}, d_s = 8 (usage EWMA, |gradient| EWMA, downstream dependence, activation variance, trophic history, age, layer one-hot pair); viability network N_phi: R^{d_s} -> R_{>=0} with parameters phi in R^h; shadow set S_sh of units selected for apoptosis but not yet deleted.
- **inputs**: Standard training stream (x, y); probe batch B_p of n_p = 1024 held-out examples.
- **outputs**: Per-auction apoptosis candidate set A (|A| = B); after grace, structural deletions; the surviving network for inference.
- **parameters**: B (per-auction deletion budget); G_s = 5 shadow-grace epochs; K_s = 2 confirming probe rounds; deletion threshold tau_del; probe rate rho_p = 0.1; learning rates eta_SGD, eta_phi; warm-up E_warm = 5 epochs; survivor-advantage E_s = 10 epochs.
- **memory**: Persistent: theta O(W_t) shrinking, phi O(h); temporary: statistic buffers O(N_t*d_s), probe labels O(n_p), shadow compute overhead.
- **learning_variables**: phi (viability forecaster); theta (main weights).
- **update_variables**: theta by SGD backprop; phi by least-squares regression on hindsight labels; unit set by confirmed structural deletion.
- **domains**: s_i, phi real vectors; trophic scores >= 0; y_i in loss-reduction units per batch (dimensionless); costs in forward-pass units.

### 2. Mathematical learning rule
**Update equations:**
- `(1) [registered] Trophic score: trophic_i = N_phi(s_i) in R_{>=0}.`
- `(2) [registered] Auction: A = argmin_{A subset of units, |A| = B} sum_{i in A} trophic_i — the B lowest scores.`
- `(3) [registered] Hindsight label: y_i = F_{B_p}(theta) - F_{B_p}(theta with unit i ablated), F_{B_p} = loss on probe batch; 2 forwards per probed unit per probe round.`
- `(4) [registered] Forecaster training: phi <- phi - eta_phi * sum_{i probed} grad_phi (N_phi(s_i) - y_i)^2.`
- `(5) [H OVERTURNED — added] Main training: theta <- theta - eta_SGD * grad_theta L(x, y): full backprop each training step; the registry listed no backward pass at all.`
- `(6) [G-PATCH APPLIED] Deletion gate: units in A enter S_sh for G_s epochs, collecting y_i each probe round while keeping normal forward/backward participation (overhead (|S_sh|/N_t) x per-step cost); structural deletion executes iff shadow labels stay <= tau_del for K_s consecutive rounds; otherwise the unit returns to the pool with refit statistics.`
- `(7) [registered] Survivor advantage: units above median trophic for >= E_s epochs skip one deletion round.`

**Term-by-term:**
- s_i: generic per-unit statistics — the only inputs to the forecaster, so the learned statistic-to-utility map can transfer across tasks.
- trophic_i: the learned viability forecast; the auction deletes the B lowest, i.e., selection by predicted FUTURE utility, not past magnitude.
- y_i: measured marginal utility of unit i on the probe batch — the ablation ground truth; labels exist for shadow units too, which is what breaks the censoring TEAM-G identified.
- tau_del, K_s: confirmation thresholds making deletion evidence-based rather than forecast-only.
- G_s: grace period during which a condemned unit still costs compute — the price of uncensored labels, registered in the cost story.
- E_s: survivor advantage damping single-bad-epoch deletions of established units.

**Observable:** Probe-batch losses with and without ablations (y_i); per-unit statistics s_i; ordinary training pairs (x, y).

**Learned:** phi; theta; the surviving unit set. No unit is deleted without counterfactual confirmation [G-PATCH APPLIED].

### 3. Step-by-step learning algorithm
```text
1. step 1: warm-up — train theta by backprop for E_warm epochs and refresh s_i EWMAs; no auctions yet [DEVELOPED: prevents untrained-forecaster deletions].
2. step 2: auction — compute trophic scores; eq (2) selects A; members enter shadow mode (eq 6), not immediate deletion.
3. step 3: each epoch — probe rho_p*N_t units (shadow units prioritized, random fill); compute y_i (eq 3); update phi (eq 4); train theta by eq (5).
4. step 4: delete shadow units meeting the K_s rule; release the rest; apply survivor advantage (eq 7).
5. step 5: stop at target width; inference runs on the surviving network only.
```
**On each training example:** 1 forward + 1 backward, O(2 x W_t), plus shadow overhead (|S_sh|/N_t) x per-step; per epoch: 2*rho_p*N_t extra probe forwards.

**Changes:** theta every step; phi every probe round; unit count at confirmed deletions.

**Unchanged:** phi architecture; B, G_s, K_s, rho_p, tau_del; inference semantics.

### 4. Knowledge acquisition
Experience reaches the mechanism twice. Main weights learn by ordinary backprop — omitted by the registry, now registered and costed. Each epoch, a probe subset is ablated on the probe batch and the loss difference y_i labels that unit's marginal utility. The viability network regresses onto these labels, learning to map generic per-unit statistics to future usefulness. Under the G-patch, auction losers are not deleted immediately: they enter a shadow grace period during which their hindsight labels remain collectible, so low scores are checked against reality before deletion becomes irreversible. Confirmed-low units are structurally deleted; refuted units return with refit statistics. Scoring is anticipatory; execution is confirmatory.

### 5. Retention
Two objects persist: the shrinking weight set theta and the viability parameters phi, which carry cross-task knowledge of the statistics-to-utility map. Per-unit statistic EWMAs persist as the forecaster's inputs. Shadow units persist temporarily with full compute enabled. No archive of deleted units is kept — deletion is unrecoverable, an accepted risk under the K_s confirmation gate.

### 6. Generalization
Deletion of forecasted-dead capacity regularizes toward compact reusable features. Survivor statistics feed the forecaster, whose learned statistic-to-utility map transfers across tasks with the same architecture because its inputs are generic unit statistics. On a new task, early auctions use transferred forecaster priors before task-specific labels accumulate. Because deletion requires counterfactual confirmation, transferred forecasts are also corrected on the new task rather than trusted blindly. Structural deletion makes the inference speedup real, unlike soft masks.

**Synthetic example:** MNIST then Fashion-MNIST on a width-128 CNN: the auction deletes forecast-low units early, freeing width that task 2 redistributes; compare accuracy at equal final width against magnitude pruning.

### 7. Learning stability
- **convergence**: phi-regression is stable (least squares on bounded labels); theta SGD is standard; the phi-deletion loop is NOT proven — residual selection bias remains (see noise_sensitivity); claim argued, not proven.
- **oscillation_divergence**: Deletion/refit cycles are bounded by hysteresis (K_s, survivor advantage); width is monotone non-increasing, so no blow-up.
- **catastrophic_interference**: Deletion is permanent and structural — wrongly confirmed units cannot return; the mitigation is the grace period, not recovery.
- **initialization_sensitivity**: High early: phi is untrained and early auctions could delete slow-awakening units; mitigation: no auctions before E_warm [DEVELOPED].
- **numerical_stability**: Standard; y_i can be near-degenerate (tiny loss differences) — labels with |y_i| < 10^-6 are floored to 0 [DEVELOPED].
- **noise_sensitivity**: y_i is context-dependent and noisy (registered); K_s consecutive-round confirmation reduces single-round noise; residual: shadow labels are measured pre-deletion, so phi still trains on a distribution biased by past deletions — acknowledged open issue.

### 8. Computational analysis
- **per_step_cost**: Standard backprop O(2 x W_t) per step [H OVERTURNED — added]; auction O(N_t*d_s + N_t log N_t) per auction; probes: 2 forwards per probed unit per epoch = 2*rho_p*N_t extra forwards; shadow overhead (|S_sh|/N_t) x per-step until grace expires [G-PATCH — costed].
- **hidden_operations**: Registry omitted: (i) main-model backprop entirely; (ii) phi's backward pass; (iii) shadow-period compute for condemned units; (iv) statistic refresh O(N_t*d_s). All now budgeted.
- **baseline_comparison**: vs plain SGD on a fixed-width 128-unit CNN (1 fwd + 1 bwd per step, forever): TEAM-H verdict DISADVANTAGE, 1.2-2.0x per training step; inference 0.6-0.9x after deletions — the only genuine win.
- **fairness_caveat**: Equal final sparsity must be enforced against magnitude pruning; wall-clock includes probe and shadow overhead; the baseline gets no early-stopping favors.

**TEAM-H independent derivation:** forward=Standard network forward O(W_t) per training step; viability net N_phi over per-unit stats O(N*h) per auction; hindsight labels y_i = F(model) - F(model - {i}): 2 probe FORWARDS per probed unit on the probe batch.; update=Weights train BY GRADIENT (TRAIN field: 'alternate gradient epochs') — full backprop O(2x fwd) every step, which the registry's computational_hypothesis omits ENTIRELY (OVERTURNED: it lists only viability eval + probes + shrinking inference); phi trained by grad of (N_phi(stats) - y)^2: tiny backward O(h); auction argmin O(N log N); probe ablations = probe_rate x extra forwards per epoch.; backward_required=Yes — main-model backprop (mandatory, omitted by registry) + small grad phi.; memory traffic=Dominant: standard training traffic O(W_t) + per-unit stats buffers O(N*h) + probe batch/labels O(batch).; persistent=Weights O(N_t) shrinking over time + viability params O(h).; temporary=Stats buffers, probe outcome labels O(batch).; inference=Standard forward on the SURVIVING network — genuine structural speedup ~ (1 - deleted fraction). This part of the claim is REAL (structural deletion, not masking).; scaling dominant term=W_t shrinking; probe_rate x forward per epoch dominates the added cost; auction O(N*h) per step..

### 9. Scaling hypothesis
- **sequence_length**: Epoch-based training; no sequence dependence.
- **representation_dimension**: CNN width N_0 = 128 units (3 conv layers); d_s = 8; h = 32.
- **concept_count**: One task per run (second arm: two tasks); N_t shrinks by B per auction.
- **dataset_size**: 50k training images per task; probe batch 1024.
- **memory_capacity**: theta O(W_t) shrinking; phi O(h); buffers O(N_t*d_s).

### 10. Minimal falsification experiment
- **task**: Prune a small CNN at equal final sparsity; second arm: two-task transfer.
- **dataset_generation**: MNIST / Fashion-MNIST standard splits; probe batch of 1024 held-out images.
- **model_size**: 3-conv CNN width 128; viability net 2-layer MLP h=32.
- **baselines**: One-shot and iterative magnitude pruning; random pruning; RigL-style dynamic sparse [confidence: high].
- **seeds**: 10.
- **compute_measurement**: All forwards + backwards logged, including probe ablations and shadow overhead.
- **quality_measurement**: Post-pruning accuracy at equal sparsity; deletion precision (true y_i of deleted units versus forecast).
- **failure_threshold**: Auction accuracy <= magnitude pruning at equal sparsity means forecasting adds nothing over retrospective scoring.
- **null_expectation**: Parity with iterative magnitude pruning, at strictly higher training compute.

### 11. Prior-art differentiation
**Closest existing equation/algorithm:** Optimal Brain Damage (LeCun, Denker & Solla, 1990): delete by a fixed saliency (sensitivity x weight^2 x Hessian diagonal); RigL (Evci et al., 2020): prune/grow by instantaneous gradient magnitude [confidence: high].

**Side-by-side:** OBD's criterion is computed once and never learns; RigL re-scores by instantaneous gradients with no deletion commitment. This: score = N_phi(s_i), trained by regression on measured ablation utility y_i, auctioned under a budget, with deletion deferred until shadow-mode counterfactual confirmation.

**Exact new interaction:** A pruning criterion trained on hindsight ablation ground truth — none of the named methods learns its score from ablation outcomes.

**TEAM-F2 label:** COMBINATION (5 retrieved sources — see PRIOR_ART_VERIFICATION_EXPANSION.md)

### 12. Verdict
**DEV: MATHEMATICAL_REVISION_REQUIRED → TEAM-L FINAL: MATHEMATICAL_REVISION_REQUIRED**

The censoring self-confirmation loop is patched by a shadow-mode grace period (identity-preserving), and every omitted backward pass is now costed (TEAM-H: DISADVANTAGE, 1.2-2.0x training). What remains is a concrete revision: shadow labels are measured pre-deletion, so phi still trains on a distribution biased by past deletions — a propensity-weighted or doubly-robust correction must be added before the anticipatory claim is testable.


---

## 15. IDEA-0447 — Effector Class Switching Memory

*Domain: Unconventional directions · Source: registry · prov_id: TEAM10B-16 · Lead weighted score: 3.55*

| Reviewer | Outcome |
|---|---|
| DEV verdict | READY_FOR_PROTOTYPE |
| **TEAM-L final** | **READY_FOR_PROTOTYPE** — Standard RL repairs applied (baseline, episodic credit, exploration floor, exchange rate); 15% cost-reduction test decisive; retained on DEV-2A condition of early promise vs best single class. |
| TEAM-G adversary | NEEDS_REVISION — NEEDS_REVISION. Required: (1) advantage baseline (or moving-average r) in theta <- theta + eta*(r - b)*grad log pi; (2) episodic-return credit for commitment transitions instead of |
| TEAM-H cost | DISADVANTAGE (1.2-1.5 (same data partitioned across effectors ~ one module's training + policy-gradient overhead + switch bookkeeping)) |
| TEAM-F2 prior art | COMBINATION — (a) BlockDrop (Wu et al. 2017/18): a context-conditioned RL policy selects which residual blocks execute per example; re |

### 1. Formal definition
- **state**: Specificity store {(key k_i, content pointer)}_{i=1..N} (records never modified by switching); effector modules E_c with parameters theta_E_c for classes c in {recall, verify, escalate, compress}, C = 4; switch policy pi_theta(.|ctx, s) on the C-simplex with theta in R^{C*h}; per-record commitment state m_i and discounted-return accumulator R_i; ordered successor map Succ (recall -> verify -> escalate; compress unordered).
- **inputs**: Query stream (s, ctx): s in R^d query embedding (d = 64), ctx in R^{d_ctx} (d_ctx = 8: stakes, budget, latency, prior outcomes); outcome utility u(a) in [0,1]; per-execution cost cost(E_c) in latency-normalized units.
- **outputs**: Chosen class c*, executed answer a, commitment transitions.
- **parameters**: h = 32; exploration floor epsilon = 0.05; learning rate eta = 0.01; baseline decay beta_b = 0.9; commitment gate M = 5 consecutive confirmations; discount gamma = 0.9; reward scale: u and cost pre-scaled to [0,1] in the same latency-normalized unit by calibration on a probe stream (the declared exchange rate) [DEVELOPED]; warm-up E_w = 100 uses per record before any commitment.
- **memory**: Persistent: records O(N*d), effector modules, policy theta O(C*h), commitment states; temporary: context buffer, class scores O(C), return accumulators.
- **learning_variables**: theta (switch policy); theta_E_c (effector parameters).
- **update_variables**: Policy gradient on theta; effector gradients on class losses; commitment state transitions.
- **domains**: ctx, s real vectors; u in [0,1]; cost >= 0 in the same unit; pi on the simplex; Succ a DAG on classes.

### 2. Mathematical learning rule
**Update equations:**
- `(1) [registered; floor G-PATCH APPLIED] Class choice: pi(.|ctx, s) = (1-epsilon)*pi_theta(.|ctx, s) + (epsilon/C); sample c* ~ pi.`
- `(2) [registered; units DEVELOPED] Reward: r = u(a) - cost(E_{c*}), both pre-scaled to [0,1] in the same latency-normalized unit by calibration, resolving TEAM-G's undeclared utility-cost exchange rate.`
- `(3) [G-PATCH APPLIED] Policy update: theta <- theta + eta*(r - b)*grad_theta log pi_theta(c*|ctx, s), with moving-average baseline b <- beta_b*b + (1-beta_b)*r.`
- `(4) [G-PATCH APPLIED] Commitment credit: when record i commits c_prev -> c_new in Succ(c_prev), update theta <- theta + eta*(R_i - b_i)*grad_theta log pi_theta(c_new|ctx_i, s_i), where R_i = sum_{j>=1} gamma^j * r_j over the uses of record i since its last commitment and b_i is a per-record baseline EWMA — replacing the registered instantaneous-r credit that mis-assigned credit across the commitment boundary.`
- `(5) [DEVELOPED] Commitment gate: a transition is allowed only after the challenger class shows positive mean advantage over M = 5 consecutive uses of record i.`
- `(6) [registered; H OVERTURNED — costed] Effector training: theta_E_c <- theta_E_c - eta*grad L_c(E_c) on class-specific losses: standard backprop through each effector.`

**Term-by-term:**
- pi_theta: C-way softmax switch network on (ctx, s); the exploration floor epsilon keeps every class sampling mass — the registered cheap-class collapse requires the floor mass to also lose, i.e., the cheap class must genuinely pay worse everywhere.
- r: scalar reward in one declared unit; b and b_i: global and per-record baselines converting raw reward into advantage.
- R_i: discounted return accumulated per record between commitments — commitment decisions are credited with the payoff that spans their future uses, not the instant of switching.
- M: gate making the near-irreversible ordered switch evidence-based; Succ: the registered ordering constraint (verify before escalate).
- L_c: class-specific effector objective (e.g., verification accuracy for verify, latency for recall).

**Observable:** u(a) per execution; per-class execution costs; chosen class; context; commitment events.

**Learned:** theta; effector parameters; commitment states. NOT learned during switching: specificity record content (the registered content/deployment decoupling).

### 3. Step-by-step learning algorithm
```text
1. step 1: on query: look up the specificity record O(log N); compute ctx; sample the class via eq (1).
2. step 2: execute E_{c*}; observe u(a) and cost; form r by eq (2).
3. step 3: update theta by eq (3); accumulate R_i for the record's current class (eq 4).
4. step 4: if the challenger's advantage confirms over M consecutive uses and c_new in Succ(c_prev): commit via eq (4) (frozen for the first E_w uses of a record [DEVELOPED warm-up]).
5. step 5: train effectors by eq (6) on their class-specific streams.
```
**On each training example:** Switch forward O(C*h) + switch backward O(2*C*h) [H OVERTURNED — added] + class-dependent effector execution (recall O(1), verify O(task), escalate O(k*task)) + effector backward (inherited standard cost).

**Changes:** theta each step; effector parameters on their losses; commitment states at gated transitions.

**Unchanged:** Record content (never modified by switching); the Succ map; epsilon, gamma, M, beta_b.

### 4. Knowledge acquisition
Solving a problem writes a specificity record once; afterward only its execution pathway adapts. Each execution emits (ctx, c*, r) and the switch policy updates by a baselined policy gradient — one scalar reward, one log-probability gradient, zero effect on record content. Effector modules train on class-specific losses by standard backprop. The G-patches add an exploration floor, keeping every class sampling mass, and a moving-average baseline so the gradient follows advantage rather than raw reward. Commitment transitions — ordered, near-irreversible class switches — are credited with the discounted return over subsequent uses of that record, repairing the registered instantaneous-reward mis-credit. A commitment fires only after M consecutive confirmations.

### 5. Retention
Specificity records persist untouched across class switches — the registered content/deployment decoupling. Switch parameters theta persist and accumulate class-choice competence over the system lifetime. Per-record commitment states and discounted-return accumulators persist until the next commitment. Effector modules persist and improve independently of switching. Nothing in a record's content changes at commitment; only its class pointer moves.

### 6. Generalization
Generalization lives in theta, a learned context-to-class map, not in the records. A new context selects an execution class for an old record without relearning content. High-stakes contexts route previously cheap-recalled records to the verify effector automatically. Because the exploration floor keeps all classes sampled, rare contexts still receive calibrated exploration. Commitment gates convert repeated contextual advantage into durable per-record deployment knowledge.

**Synthetic example:** Toy QA with 3 effectors: a record recalled cheaply 50 times routes to verify under a high-stakes, high-budget context; after M confirming uses it commits, while low-stakes records keep recall.

### 7. Learning stability
- **convergence**: Argued: REINFORCE with baseline converges under standard stochastic-approximation conditions; per-record commitment makes each record's bandit non-stationary, handled by the M-gate and warm-up, not proven.
- **oscillation_divergence**: Cheap-class collapse (registered) is blocked by the epsilon-floor and the baseline; commitment oscillation is suppressed by the M-gate.
- **catastrophic_interference**: Records are never rewritten, so content interference is impossible; policy interference across contexts is the standard RL caveat, mitigated by per-record baselines.
- **initialization_sensitivity**: Moderate: pi starts near-uniform; an untrained escalate effector makes that class look bad early — commitments are frozen for the first E_w uses per record [DEVELOPED].
- **numerical_stability**: Log-probability gradients clipped at norm 1; reward pre-scaled to [0,1]; no exponentials beyond the softmax.
- **noise_sensitivity**: Single-sample policy gradients remain high variance even with a baseline — the registered flaw, mitigated (baseline + episodic credit), not eliminated; u and cost measurement noise enters r directly.

### 8. Computational analysis
- **per_step_cost**: Switch forward O(C*h) + policy backward O(2*C*h) per step [H OVERTURNED — added]; specificity lookup O(log N); effector execution class-dependent (recall O(1), verify O(task), escalate O(k*task)); effector training backward inherited; commitment bookkeeping O(1).
- **hidden_operations**: The registry's cost hypothesis covered inference only. Added and costed: policy-gradient backward per step; effector training backward; the reward-calibration stream; per-record return accumulators.
- **baseline_comparison**: vs a single fixed module trained on all data by standard backprop (1 fwd + 1 bwd per step): TEAM-H verdict DISADVANTAGE, 1.2-1.5x; inference is genuinely cheaper for recall-class traffic versus always-recompute.
- **fairness_caveat**: The baseline must get the same latency budget per query; if effectors are pretrained for this method but trained from scratch for the baseline, the comparison is rigged.

**TEAM-H independent derivation:** forward=Switch choice pi(c | ctx, s): O(C*h); specificity lookup O(log N); effector execution class-dependent (recall O(1)-O(log N), recompute O(task), escalate O(k*task)).; update=Policy-GRADIENT theta += eta*r*grad log pi: backward through the switch policy O(2 x C*h) per step — omitted by the registry's computational_hypothesis (OVERTURNED: it lists only choice + effector + lookup costs, no training costs at all); effector modules trained on class-specific objectives: backward through each effector (inherited standard cost, also unlisted); successor-constraint masking O(1); specificity records untouched (no gradient) — verified.; backward_required=Yes — policy gradient through pi + effector training backward; the registry's cost hypothesis covers inference only.; memory traffic=Dominant: specificity store reads O(log N) (indexed); policy params O(C*h) r/w per step; effector params per class use.; persistent=Specificity records O(N*d) + effector modules + switch params O(C*h) — total machinery exceeds a single fixed module.; temporary=Context buffers, class scores O(C).; inference=O(C*h) switch + one effector — genuinely cheap for the recall class; the cost-ADAPTIVE inference claim vs always-recompute is real.; scaling dominant term=C*h switch cost; class-dependent effector cost at inference; N*d specificity store..

### 9. Scaling hypothesis
- **sequence_length**: Unbounded query stream; per-record accumulators reset at each commitment.
- **representation_dimension**: d = 64 query embedding; d_ctx = 8; C = 4 classes; h = 32.
- **concept_count**: N = 10^3 - 10^4 specificity records.
- **dataset_size**: >= 100 uses per record for reliable commitment decisions.
- **memory_capacity**: Records O(N*d) + effector modules + policy O(C*h) — exceeds a single fixed module (TEAM-H-flagged, accepted).

### 10. Minimal falsification experiment
- **task**: Mixed-budget QA stream; learned switching must cut total latency-plus-error cost against the best single class.
- **dataset_generation**: 5k queries; context types with correlated stakes, budget, latency; utility graded by correctness; per-effector costs measured.
- **model_size**: Effectors: 2-layer MLPs 64 -> 128 -> 1; policy width h=32; C=4.
- **baselines**: Each single class run alone; a soft MoE gate without ordering; epsilon-random routing.
- **seeds**: 20.
- **compute_measurement**: Wall-clock latency plus effector-training FLOPs logged per method.
- **quality_measurement**: Total (error + latency) cost over the stream; commitment precision on committed records.
- **failure_threshold**: Registered test: below 15% reduction versus the best single-class baseline, switching dynamics add nothing.
- **null_expectation**: If context features are uninformative, the floored policy degenerates to near-uniform routing and loses to the best single class.

### 11. Prior-art differentiation
**Closest existing equation/algorithm:** Mixture-of-experts gating (Jacobs et al., 1991; Shazeer et al., 2017): learned gate routes inputs to experts; abstention/early-exit (Geifman & El-Yaniv, 2017) trades compute for confidence [confidence: high].

**Side-by-side:** MoE: gate picks WHICH expert computes; content and computation chosen jointly; no commitment semantics. This: content (the specificity record) fixed, only the execution class chosen; reward = utility minus declared-unit cost; transitions ordered and near-irreversible under an M-gate; policy trained by baselined REINFORCE with episodic commitment credit.

**Exact new interaction:** Ordered, near-irreversible class commitment over a fixed-content store — MoE and early-exit inference have no commitment state; abstention has no ordered classes.

**TEAM-F2 label:** COMBINATION (3 retrieved sources — see PRIOR_ART_VERIFICATION_EXPANSION.md)

### 12. Verdict
**DEV: READY_FOR_PROTOTYPE → TEAM-L FINAL: READY_FOR_PROTOTYPE**

All four TEAM-G repairs — advantage baseline, episodic commitment credit, exploration floor, declared utility-cost exchange rate — are standard, identity-preserving, and applied, and TEAM-H's omitted policy-gradient backward is now costed (DISADVANTAGE, 1.2-1.5x). The mechanism learns by well-understood updates; whether it beats the best single class by the registered 15% is exactly what the falsification test decides.


---

## 16. IDEA-0469 — Entropy-Budget Thermodynamic Learner

*Domain: Unconventional directions · Source: registry · prov_id: TEAM10D-01 · Lead weighted score: 3.55*

| Reviewer | Outcome |
|---|---|
| DEV verdict | MATHEMATICAL_REVISION_REQUIRED |
| **TEAM-L final** | **MATHEMATICAL_REVISION_REQUIRED** — Registered update was a zero-drift random walk; repaired to budgeted SGLD; selling point must reframe to uncertainty-aware sampling (1.5-2.0x/step, 2-5x steps-to-target vs SGD). |
| TEAM-G adversary | NEEDS_REVISION — NEEDS_REVISION (severe). (1) The registered update equation is a zero-drift random walk - the learning force (-grad U) exists only in prose and must be written into the sketch. (2) |
| TEAM-H cost | DISADVANTAGE (1.2-2.0 per step after repair (+ effectively 2-5x steps-to-target: Langevin noise mixes slower than SGD); AS WRITTEN: no learning at any cost) |
| TEAM-F2 prior art | KNOWN_VARIANT — Adaptive temperature schedules in (parallel) simulated annealing: Miki et al. 2003 adapt per-subsystem temperatures in p |

### 1. Formal definition
- **state**: Parameters theta in R^n (parameter units), partitioned into S subsystems theta_i in R^(n_i), sum_i n_i = n; temperature vector T in R^S_{>=0} (dimensionless, temperature-budget units); smoothed gains I~ in R^S (loss units). [DEVELOPED] the registry never defined 'subsystem': subsystem = one layer/block of the network.
- **inputs**: Minibatch B_t of (x, y) pairs; minibatch loss L_B(theta) in R_{>=0} (loss units).
- **outputs**: Predictions f_theta(x); the Langevin trajectory acts as a posterior sampler over theta; per-subsystem temperature T_i exposed as an uncertainty flag (dimensionless).
- **parameters**: gamma > 0 (parameter^2/loss units; converts loss-gradients to parameter steps and calibrates noise under the standard SGLD convention); B_tot > 0 (dimensionless total temperature budget, fixed for the run); T_min > 0 dimensionless temperature floor; epsilon > 0 (loss units, gain denominator); rho in (0,1] gain EWMA rate (dimensionless); s(t) = t mod S: round-robin probe index [DEVELOPED].
- **memory**: Persistent: theta (n values), T (S values), I~ (S values) — O(n) total; temporary: probe snapshot of one subsystem theta_{s(t-1)} in R^(n_s), minibatch gradient grad U~ in R^n, gain estimates O(S).
- **learning_variables**: T_i (per-subsystem temperature, dimensionless) and I~_i (smoothed measured gain, loss units) — the entropy allocation is the learned quantity.
- **update_variables**: theta (drift + Langevin noise), I~ (EWMA of measured per-subsystem loss drop), T (budgeted reallocation).
- **domains**: Continuous-parameter supervised/self-supervised training; subsystems = layers or blocks; no discrete structure; requires differentiable loss.

### 2. Mathematical learning rule
**Update equations:**
- `theta_i(t+1) = theta_i(t) - gamma * grad_{theta_i} U~(theta_t) + sqrt(2 * gamma * T_i(t)) * xi_i,  xi_i ~ N(0, I_{n_i})   [G-PATCH APPLIED: drift term written into the sketch; the registered update theta_i += sqrt(2*T_i*gamma)*xi was a ZERO-DRIFT random walk, learning force existed only in prose]`
- `I^_{s(t)}(t) = max(0, L_B(theta with subsystem s(t) reverted to its t-1 value) - L_B(theta_t))   [DEVELOPED: budgeted loss-drop gain estimator, 1 extra forward per step; replaces the registered KL-displacement gain, which (a) needs per-step posterior density estimation and (b) rewards MOVEMENT not progress (hot-stay-hot), per TEAM-G finding 2]`
- `I~_i(t) = I~_i(t-1) + rho * (I^_i(t) - I~_i(t-1)) for the probed subsystem s(t); unchanged for i != s(t)`
- `T_i(t+1) = T_min + (B_tot - S*T_min) * I~_i(t) / (epsilon + sum_{j=1..S} I~_j(t))   [G-PATCH APPLIED: floor T_min breaks the registered cold-start lockout T->0 -> no movement -> no gain -> stays 0]`

**Term-by-term:**
- eq1: gamma*grad U~ is the directed learning force (drift toward lower loss, parameter units); sqrt(2*gamma*T_i)*xi is Langevin noise whose increment variance 2*gamma*T_i is read in parameter^2 units (standard SGLD calibration); hot subsystems random-walk more, cold ones follow the drift almost deterministically.
- eq2: reverting subsystem s(t) one step and re-evaluating the SAME minibatch isolates the loss drop attributable to that subsystem's last update (loss units); max(0,.) keeps gains nonnegative; L_B(theta_t) is reused from the training forward.
- eq3: EWMA smooths noisy per-minibatch gains; unprobed subsystems keep their last smoothed value; the probe cycles through all S subsystems in S steps.
- eq4: budget-reallocation: every subsystem is guaranteed T_min; the residual budget B_tot - S*T_min is split proportionally to smoothed gains; epsilon > 0 avoids 0/0 when all gains vanish (then every subsystem sits at the floor).

**Observable:** L_B(theta_t) (loss units; reused from the training forward), L_B on the reverted-probe forward (loss units; 1 extra forward/step), grad_{theta_i} U~ (loss/parameter units; from the training backward)

**Learned:** T_i allocation (dimensionless) — the registered learned quantity, I~_i (loss units), theta itself, via drift + noise (parameter units)

### 3. Step-by-step learning algorithm
```text
1. step 0: initialize theta ~ N(0, sigma_0^2); T_i = B_tot/S; I~_i = 0 for all i.
2. step 1: draw minibatch B_t; compute L_B(theta_t) and grad U~ (1 forward + 1 backward).
3. step 2: probe: revert subsystem s(t) = t mod S to its stored t-1 value; 1 extra forward gives I^; restore snapshot.
4. step 3: update I~ (eq3), then reallocate T (eq4) — O(S) bookkeeping.
5. step 4: apply the SGLD step (eq1) to every subsystem (O(n) writes).
```
**On each training example:** One minibatch: 2 forwards + 1 backward + O(S) bookkeeping + O(n) parameter writes; probe snapshot store/restore O(n_s).

**Changes:** theta, I~, T, and the probe snapshot change every step.

**Unchanged:** Subsystems never merge or split; architecture, S, and the budget B_tot are fixed for the run; gamma fixed (no annealing registered).

### 4. Knowledge acquisition
Each step the learner measures which subsystem's latest update actually reduced minibatch loss, by a revert-probe that re-evaluates the same batch without that subsystem's last change. The measured drop becomes that subsystem's smoothed information gain. A fixed total temperature budget is then re-allocated: subsystems still producing loss drops keep or gain temperature; plateaued subsystems cool toward the floor T_min. Temperature scales the Langevin noise, so hot subsystems take larger exploratory parameter steps while cold ones follow the drift term almost deterministically. Examples change internal state twice: the drift writes directed learning, and the gain probe writes the allocation. Over a run, the temperature map records where the learner is still acquiring information.

### 5. Retention
Parameters persist together with the S-dimensional temperature vector and smoothed gains. Cooled subsystems have near-zero noise variance, so their parameters move only through the drift term — consolidated knowledge is legible as cold entries in the map. The floor T_min guarantees every subsystem keeps minimal revisability, so no knowledge is permanently frozen. Hot subsystems are explicitly marked untrusted: their recent updates are noise-dominated. Memory cost is n parameter values plus S temperatures plus S gains — O(n) total, temperatures quantizable to 8 bits after smoothing. Nothing else persists; gain estimates and probe snapshots are per-step temporaries.

### 6. Generalization
Generalization rides on the shared drift term: every subsystem follows the loss gradient, so knowledge is function approximation as in ordinary descent; the allocation only modulates noise. Kept-warm subsystems (moderate T) continue adapting to related inputs, while fully cold subsystems behave like fixed features; a new task perturbs mainly the warm subset, giving reduced-interference transfer. The temperature map also exposes per-subsystem uncertainty on unseen inputs: high T_i flags subsystem i as still exploratory.

**Synthetic example:** Two-phase regression stream: train phase-A targets, then phase-B sharing one hidden block. Observable: the shared block stays warm and adapts while task-specific blocks cool — read from the per-subsystem temperature trace against per-block loss.

### 7. Learning stability
- **convergence**: Argued, not proven: with fixed gamma the drift is standard SGLD, whose stationary distribution concentrates near loss minima as gamma -> 0; the budget-constrained T_i makes noise nonuniform but bounded below by 2*gamma*T_min, so no subsystem's chain degenerates. No formal proof under the reallocation feedback.
- **oscillation_divergence**: EWMA smoothing (rho) plus the T_min floor bounds T within [T_min, B_tot - (S-1)*T_min]; a self-reinforcing loop (noise creating its own measured gains) is damped because gains are measured against the drifted parameter value, not displacement. 8-bit quantization flicker is damped by smoothing (bin hysteresis as fallback [DEVELOPED]).
- **catastrophic_interference**: No worse than any SGD/Langevin trainer on shared parameters; the warm/cold map reduces, but does not prevent, interference, since cold parameters still move via the drift term.
- **initialization_sensitivity**: Moderate: allocation re-adapts within ~1/rho steps; the registered cold start (all T equal) is the intended design; requires S*T_min < B_tot.
- **numerical_stability**: Guards: S*T_min < B_tot (else infeasible budget); epsilon > 0 avoids 0/0 when all gains vanish; noise variance bounded by 2*gamma*B_tot.
- **noise_sensitivity**: Per-minibatch gains are noisy (registered failure mode); EWMA plus round-robin probing trades latency (~S steps to refresh a subsystem) for stability. Post-patch, wrong allocation slows but cannot invert learning, because the drift term is gain-independent [G-PATCH APPLIED].

### 8. Computational analysis
- **per_step_cost**: 2 forwards + 1 backward + O(n) writes + O(S) bookkeeping. The registered 'O(n) gain evaluations, no backward pass' claim is OVERTURNED: the drift needs grad U (1 backward/step), and gain estimation costs 1 extra forward (revert probe), not a per-step KL over estimated posterior densities.
- **hidden_operations**: (1) the SGLD backward pass, omitted from the registered cost story; (2) the revert-probe forward per step; (3) probe-snapshot store/restore of one subsystem.
- **baseline_comparison**: vs conventional SGD on the same n-parameter MLP (1 fwd + 1 bwd/step): this is 2 fwd + 1 bwd = 1.5-2.0x per step, and Langevin noise mixes slower — TEAM-H estimates 2-5x steps-to-target. Verdict DISADVANTAGE as a learner; AS REGISTERED (zero drift) it was no learning at any cost.
- **fairness_caveat**: The honest comparison axis is uniform-temperature SGLD at equal total entropy (sampling quality per step), not raw speed vs SGD: the noise floor is a design feature (posterior exploration), not overhead. Pitching it against SGD as a learning accelerator would be an unfair framing the registry itself invited.

**TEAM-H independent derivation:** forward=Loss/KL evaluation per subsystem O(n) per step; information gain I_i = KL(q_i(theta_t+1) || q_i(theta_t)) O(n) (diagonal-Gaussian q assumed — q's parametrization unspecified); noise draw O(n).; update=theta_i += sqrt(2*T_i*gamma)*xi — AS WRITTEN this is zero-mean noise: E[delta theta] = 0, so the update CANNOT reduce loss; the learning claim contradicts the update equation (registry's 'no backward pass if gains are estimated forward-only' OVERTURNED: gain estimation feeds the TEMPERATURE allocation, not a drift direction — without a gradient or finite-difference drift the system is a random walk with reallocated covariance). Budget renormalization O(n) per step. Repairs: standard SGLD gradient (1 bwd ~ 2 fwd-units) or SPSA 2-forward probes — each restores learning at >= baseline cost.; backward_required=REQUIRED BUT OMITTED — any repair that makes the update learn needs a drift term: a gradient (backward) or 2-forward finite-difference probes per step.; memory traffic=Params + temperature vector r/w O(n) x 3 passes (measure, renormalize, update); gain estimates O(n).; persistent=Parameters n + temperature vector n (8-bit quantizable).; temporary=Gain estimates O(n) per step.; inference=Deterministic forward O(n) with temperatures frozen; temperature map exposed as uncertainty — fine.; scaling dominant term=n x (KL + renormalization + noise) per step; gain-probe forwards; the convergence gap vs SGD dominates as parameters/data grow..

### 9. Scaling hypothesis
- **sequence_length**: Standard minibatch streams; no temporal dependence in the mechanism.
- **representation_dimension**: n parameters in S subsystems; S in [10, 100] (layers/blocks), so allocation state O(S) is negligible next to n.
- **concept_count**: One loss surface per run; multi-task transfer handled by keeping shared subsystems warm, not by extra structure.
- **dataset_size**: Any stream size; gains are re-estimated continuously from minibatches.
- **memory_capacity**: O(n) parameters + O(S) allocation state; no episodic store; 8-bit quantizable T.

### 10. Minimal falsification experiment
- **task**: Small MLP (~50k params, S = 3 subsystems) on a two-phase stream; test loss at matched step counts vs uniform-temperature SGLD at equal entropy (registered test).
- **dataset_generation**: MNIST-style fixed split; phase B built by permuting output heads to force a regime shift mid-run.
- **model_size**: ~50k parameters, S = 3.
- **baselines**: Uniform-temperature SGLD (equal entropy) and plain SGD (speed reference).
- **seeds**: 10 seeds.
- **compute_measurement**: fwd/bwd counts and wall-clock per step; steps-to-target loss; posterior ESS.
- **quality_measurement**: Test loss trajectory; posterior effective sample size; correlation of final T map with per-block true usefulness.
- **failure_threshold**: Registered: if gain-guided allocation does not beat uniform SGLD within 2x steps, the allocation mechanism is not earning its cost — reject.
- **null_expectation**: If the allocation is worthless, loss curves coincide with uniform SGLD within seed noise and the temperature map tracks parameter magnitude, not usefulness.

### 11. Prior-art differentiation
**Closest existing equation/algorithm:** Preconditioned SGLD (Li et al., 2016) [medium-high]: per-parameter preconditioners for Langevin sampling; SGLD (Welling & Teh, 2011) [high]; simulated annealing (Kirkpatrick et al., 1983) [high].

**Side-by-side:** SGLD: theta <- theta - gamma*grad U + sqrt(2*gamma*T)*xi with one global or pre-scheduled T. Preconditioned SGLD: per-parameter preconditioner, free-running, unconstrained. This: per-subsystem T_i under a conserved budget sum_i T_i = B_tot, reallocated from measured loss drops.

**Exact new interaction:** The conservation constraint: temperatures cannot all rise, so exploration is a reallocated resource rather than an independent schedule — preconditioner rows in preconditioned SGLD carry no such coupling. The interaction is new but thin; confirm no budget-constrained gain-driven temperature schedule exists.

**TEAM-F2 label:** KNOWN_VARIANT (6 retrieved sources — see PRIOR_ART_VERIFICATION_EXPANSION.md)

### 12. Verdict
**DEV: MATHEMATICAL_REVISION_REQUIRED → TEAM-L FINAL: MATHEMATICAL_REVISION_REQUIRED**

As registered the update was a zero-drift random walk that cannot learn at any cost; the three G patches (drift term, loss-drop gains, temperature floor) restore a learnable budgeted-SGLD mechanism with identity preserved [G-PATCH APPLIED]. Remaining revisions before prototyping: the allocation's selling point must be reframed from learning acceleration to uncertainty-aware sampling, since the audited cost is 1.5-2.0x per step and 2-5x steps-to-target vs SGD; and the round-robin probe estimator [DEVELOPED] must be shown not to starve late subsystems at S-step refresh latency.


---

## 17. IDEA-0197 — Error-Driven Quotient Partition States

*Domain: Representation learning · Source: registry · prov_id: TEAM04B-05 · Lead weighted score: 3.5*

| Reviewer | Outcome |
|---|---|
| DEV verdict | READY_FOR_PROTOTYPE |
| **TEAM-L final** | **READY_FOR_PROTOTYPE** — Gradient-free, matrix-free at VFDT-parity; decisive ARI + merge-undo observables vs no-merge ablation; three-way tables, symmetric JS, dwell hysteresis registered. |
| TEAM-G adversary | NEEDS_REVISION — NEEDS_REVISION. (1) Register hysteresis between the split criterion P(C) < tau and the merge criterion (asymmetric thresholds or dwell time) - the registered dynamics admit split/m |
| TEAM-H cost | PARITY (1.0-1.3 (same order as VFDT; exact-count per-split scoring slightly heavier than Hoeffding bounds; beats a backprop MLP ~3-5x on raw MACs, but that is the representation class, not the mechanism)) |
| TEAM-F2 prior art | KNOWN_VARIANT — McCallum's UTree (Instance-Based Utile Distinctions, ICML 1995): grows a tree over observation histories and SPLITS leav |

### 1. Formal definition
- **state**: A partition P of situation space into K classes C. Per class: attribute signature (one accepted bin-set per attribute a in A, |A| = m), outcome count table N(C,o) in N for o in O, three-way count table N(C,a,v,o) in N over attributes and value bins [G-PATCH APPLIED: the split rule is computable only from this table; the registry implied but did not register it], hit count N(C) = sum_o N(C,o), parent pointer, dwell-age counter (steps since split).
- **inputs**: Streamed examples (x, y): x yields per-attribute bin indices v_a(x) in {1..V_a} (dimensionless categorical codes from fixed binning); y in O (outcome label).
- **outputs**: Predicted outcome distribution N(C,.)/N(C) for the matched class; abstention flag when N(C) < n_min.
- **parameters**: tau in (0,1): split purity threshold (dimensionless); eps_merge in (0,1): merge JS threshold [G-PATCH APPLIED: asymmetric hysteresis, eps_merge stricter than the split-side purity margin]; D_min: minimum dwell in steps before a freshly split class may merge [G-PATCH APPLIED]; alpha > 0: add-alpha smoothing pseudo-count (dimensionless) [G-PATCH APPLIED]; n_min (count): abstention floor; K_max: class cap; U: merge-test period (steps).
- **memory**: Persistent: signatures + count tables + parent pointers, O(K*m*max_a V_a + K*|O|) integers; temporary: the current example only.
- **learning_variables**: The partition itself (class set + signatures) is the learned structure; the count tables are its statistics.
- **update_variables**: Class counts (incremented per example); class set (split/merge events); signatures (spawn/refine).
- **domains**: Categorical or quantile-binned attributes; finite outcome set O; single-pass streaming; no gradients, no embeddings.

### 2. Mathematical learning rule
**Update equations:**
- `Match/spawn: find class C whose signature contains (v_1(x),...,v_m(x)); if none contains x, spawn a class with singleton signature {v_a(x)}_a.`
- `Count increment: N(C,o) += 1; N(C,a,v_a(x),o) += 1 for all a (O(m) writes).`
- `Split test: if purity P(C) = max_o N(C,o)/N(C) < tau: split on a* = argmax_a [ P(C) - sum_v (N(C,a,v,.)/N(C)) * max_o N(C,a,v,o)/N(C,a,v,.) ]; children C_v take exact outcome and a* tables from N(C,a*,v,.) [G-PATCH APPLIED: registered three-way table makes the split computable].`
- `Merge test [G-PATCH APPLIED: symmetric smoothed JS + dwell hysteresis replaces registered asymmetric zero-fragile KL]: merge classes C1, C2 if age(C1), age(C2) >= D_min and JS_alpha(N(C1,.), N(C2,.)) < eps_merge and overlap(sig(C1), sig(C2)) > 1 - eps_merge; merged class inherits summed counts and union signature.`
- `Abstain/fallback: if N(C) < n_min, output the pre-split ancestor's table (parent pointer) and flag abstention.`

**Term-by-term:**
- Purity P(C) = max_o N(C,o)/N(C) in [1/|O|, 1]: the dominant-outcome fraction; below tau the class is evidence-mixed and too coarse.
- impurity_drop(C,a): the purity gained by conditioning on attribute a's bins; argmax picks the most informative split attribute; bins with zero counts contribute 0.
- JS_alpha(P,Q) = 0.5*KL(P||M) + 0.5*KL(Q||M), M = (P+Q)/2, with add-alpha smoothing: symmetric and finite on streaming zero counts, unlike the registered KL.
- overlap(sig1, sig2) = (#attributes whose bin-sets intersect)/m [DEVELOPED]: signature compatibility for merging.
- Split initialization [DEVELOPED]: children get EXACT counts on the splitting attribute (from the three-way table) and proportionally inherited counts on other attributes, N^(C_v,a,o) proportional to N(C,a,o)*N(C,a*,v,o); this approximation is then corrected by the ongoing stream.

**Observable:** (x, y) bin codes and label per example, All count tables (exact running integer statistics), Dwell ages and the split/merge event log

**Learned:** The class set and signatures (discrete quotient structure), Outcome tables N(C,.) and three-way tables N(C,.,.,.) (counts)

### 3. Step-by-step learning algorithm
```text
1. step 1: bin incoming x; scan classes for signature containment (O(K*m), or O(m) via anchor-attribute index [DEVELOPED]); spawn if unmatched.
2. step 2: increment outcome and three-way tables of the matched class (O(m)).
3. step 3: run the split test on the touched class (O(m * max_a V_a * |O|)).
4. step 4: on violation, split; initialize children (exact for a*, proportional inheritance elsewhere [DEVELOPED]); set dwell ages to 0.
5. step 5: every U steps, run the merge test on candidate pairs; merge if JS + overlap + dwell criteria hold; age all classes.
```
**On each training example:** O(K*m) match worst case + O(m) increments + occasional O(m*V*|O|) split/merge tests on touched classes; no gradients, no matrix products (audit-verified).

**Changes:** Counts on every example; structure only on split/merge events; dwell ages every step.

**Unchanged:** Attribute set, binning, thresholds (tau, eps_merge, D_min, alpha) within a run.

### 4. Knowledge acquisition
A new example is matched by interval-containment against stored signatures; on a miss, a class is spawned with a singleton signature. The match increments exact outcome and three-way counts. If the class's purity falls below tau, the split rule picks the attribute whose value-bins best separate outcomes and partitions the class; children receive exact counts on the splitting attribute and proportionally inherited counts elsewhere [DEVELOPED], corrected as the stream continues. When two classes' outcome distributions become indistinguishable (smoothed JS below eps_merge) after the dwell time D_min, they re-merge, undoing bad splits. Every example either sharpens statistics or restructures the quotient; nothing is stored per example.

### 5. Retention
The partition persists: signatures, outcome tables, three-way tables, parent pointers, dwell counters. Count tables are exact integers, so retention is lossless for what was seen. The split/merge history is explicit inspectable state: parent pointers let the system fall back to a coarser ancestor when a fine class has too few hits, and merges reverse bad splits rather than leaving scar tissue. Memory is O(K*m*V + K*|O|) integers with no per-example store. Dwell counters age each class so freshly split children cannot be instantly re-merged.

### 6. Generalization
A novel situation matches a class by signature containment — an invariant test, not similarity in a vector space — and inherits that class's outcome distribution. Because signatures are intersections of attribute bin-sets, any example inside the covered region generalizes the class statistics immediately. Granularity-aware fallback consults the pre-split ancestor when hits are low, so early coarse knowledge still covers novel fine classes. Merges re-generalize by pooling children's counts upward into a coarser, better-supported class.

**Synthetic example:** Stream generated by 5 latent classes over 10 binned attributes with 3 outcomes; mid-stream, two latents recombine. Observable: adjusted Rand index vs truth rising past 0.8, with a merge event recovering a bad split within 10k samples.

### 7. Learning stability
- **convergence**: Argued, not proven: with hysteresis (D_min dwell + asymmetric eps_merge) the split/merge dynamics admit no two-cycle on the same pair, since a merge is barred until dwell expires and re-splitting requires purity to collapse again; each event strictly changes JS or purity margins in its direction. Adversarial orderings are not covered.
- **oscillation_divergence**: The registered churn failure mode is closed in practice by dwell + asymmetric thresholds [G-PATCH APPLIED]; residual risk is slow churn with period > D_min on borderline statistics — observable in the event log, tunable via U and eps_merge.
- **catastrophic_interference**: Counts are additive; nothing is overwritten. Concept drift appears as purity collapse followed by splits — graceful, but stale counts damp adaptation (no decay registered; windowed counts are a possible future revision, not applied here to preserve identity).
- **initialization_sensitivity**: Order-sensitive (registered): early examples fix the first signatures. Mitigation is the merge path itself; verified by the ARI test's mid-stream recombination phase.
- **numerical_stability**: Add-alpha smoothing removes zero-count KL explosions [G-PATCH APPLIED]; all decision quantities are bounded ratios of integer counts; no floating-point drift.
- **noise_sensitivity**: Low: exact integer counts; split/merge decisions are thresholded ratios whose variance shrinks as N(C) grows; single noisy examples cannot trigger events once N(C) >> 1.

### 8. Computational analysis
- **per_step_cost**: Per example: O(K*m) signature containment (O(m) with anchor index [DEVELOPED]) + O(m) count increments; split test O(m*max_a V_a*|O|) on the touched class; merge test O(|O| + m) per candidate pair. Genuinely gradient-free and matrix-free (audit-verified).
- **hidden_operations**: None material. The only registered omission was the three-way table's memory footprint (now registered [G-PATCH APPLIED]), raising persistent memory from O(K*|O|) to O(K*m*V) integers.
- **baseline_comparison**: vs streaming Hoeffding tree (VFDT, Domingos & Hulten 2000) with identical per-example cost: PARITY, multiplier 1.0-1.3 (exact per-split scoring is slightly heavier than Hoeffding bounds). Beats a backprop MLP 3-5x on raw MACs, but that reflects the representation class, not the mechanism.
- **fairness_caveat**: The MLP comparison is representation-driven and should not be used to claim efficiency; the fair baseline is the streaming-tree family, where this candidate is at parity and must earn its slot on merge-undo quality, not speed.

**TEAM-H independent derivation:** forward=Signature match (interval containment) O(depth * attributes) per example; outcome distribution read O(outcomes); abstention O(1).; update=Count-table increments O(1) per example; split test per touched class: purity + impurity-drop argmax O(attributes * outcomes) with exact stored counts; merge test KL(N(C1,.)||N(C2,.)) O(outcomes) + signature overlap O(attributes).; backward_required=None — verified. Counts, argmax impurity and closed-form KL on count vectors; genuinely gradient-free and matrix-free (an online Hoeffding-tree/CHAID counterpart).; memory traffic=Dominant: count-table rows O(attributes * outcomes) read/write per touched class per step (needed to score every split candidate).; persistent=Class signatures + count tables O(#classes * attributes * outcomes) integers.; temporary=None beyond the current example (claim verified).; inference=O(depth * attributes) match + distribution + abstention — cheap.; scaling dominant term=#classes * attributes * outcomes persistent tables; per-step attributes*outcomes scoring on touched classes..

### 9. Scaling hypothesis
- **sequence_length**: Pure stream; no temporal model; unbounded length.
- **representation_dimension**: m attributes x V_a bins each; K classes; signatures are bin-sets, not vectors.
- **concept_count**: K <= K_max classes (cap enforced by evicting the lowest-hit class [DEVELOPED]); recovers ~#latent concepts when separable.
- **dataset_size**: Unbounded streaming; persistent tables stay O(K*m*V) regardless of stream length.
- **memory_capacity**: O(K*m*V + K*|O|) integers — e.g. ~2k counts at K = 50, m = 10, V = 4; no per-example storage.

### 10. Minimal falsification experiment
- **task**: Synthetic stream with known latent partition; measure adjusted Rand index (ARI) of learned classes vs truth plus prediction accuracy.
- **dataset_generation**: 5 latent classes, 10 attributes (V_a = 4 bins), 3 outcomes with class-conditional distributions; 100k samples; mid-stream recombination of two latents to force a merge.
- **model_size**: K <= 50 classes; O(50*10*4) counts.
- **baselines**: Streaming Hoeffding tree (VFDT); ablation: same matcher without merge events.
- **seeds**: 10 stream orderings.
- **compute_measurement**: Samples to ARI >= 0.8; counts of split/merge events and their outcomes.
- **quality_measurement**: ARI trajectory; accuracy on a held-out shifted stream; number of bad splits recovered by merges.
- **failure_threshold**: Registered: ARI plateaus below 0.5, or merge events never undo a bad split.
- **null_expectation**: If the merge-undo loop adds nothing, ARI matches the no-merge ablation and merges are rare or harmful.

### 11. Prior-art differentiation
**Closest existing equation/algorithm:** Hoeffding/VFDT streaming trees (Domingos & Hulten, 2000) [high]: split leaves on impurity gain from streaming counts. Adjacent: BIRCH stream statistics (Zhang et al., 1996) [medium]; bisimulation aggregation (registered) [high].

**Side-by-side:** VFDT: leaf splits on information gain with a Hoeffding bound; never merges; per-leaf counts; attribute tests along a root path. This: split AND merge on outcome purity / smoothed JS with dwell hysteresis; interval-set signatures instead of path tests; abstention by hit count; strictly class-level storage.

**Exact new interaction:** The merge-undo loop with ancestor fallback: bad early splits reversed by pooling children's counts — bidirectional plasticity VFDT lacks — with hit-count-gated abstention on a quotient representation.

**TEAM-F2 label:** KNOWN_VARIANT (3 retrieved sources — see PRIOR_ART_VERIFICATION_EXPANSION.md)

### 12. Verdict
**DEV: READY_FOR_PROTOTYPE → TEAM-L FINAL: READY_FOR_PROTOTYPE**

The audit verified a genuinely gradient-free, matrix-free core at cost parity with the streaming-tree baseline (TEAM-H: PARITY, backward_required: none), and the three G patches — registered three-way tables, symmetric smoothed JS, dwell-time hysteresis — close the registered churn and zero-count fragility without changing mechanism identity [G-PATCH APPLIED]. The merge-undo interaction is the testable distinction from VFDT, and the registered falsification test (ARI vs known latent classes) is cheap and decisive. Residual order sensitivity is mitigated, not eliminated, by the merge path and is instrumented in the falsification log.


---

## 18. IDEA-0222 — Contract-Widening Predictive Coding

*Domain: Prediction-based learning · Source: registry · prov_id: TEAM05-02 · Lead weighted score: 3.5*

| Reviewer | Outcome |
|---|---|
| DEV verdict | READY_FOR_PROTOTYPE |
| **TEAM-L final** | **READY_FOR_PROTOTYPE** — DISTINCT_ENOUGH: tau recursion is equation-level ACI (Gibbs & Candes 2021) - credit mandatory; band-as-write-gate coupling (rate-controlled plasticity budget) unclaimed; pre-register numeric speedup margin. |
| TEAM-G adversary | NEEDS_REVISION — NEEDS_REVISION. tau_i(t+1) = tau_i(t) + kappa*(1[|e_i| > tau_i] - theta) drives tau to zero (then negative) in the converged regime: the gate self-destructs on success and the mech |
| TEAM-H cost | ADVANTAGE (0.5-0.8 (~ (1 + theta)/2 with theta = violation rate 5-50%; theta shrinks as bands tighten, advantage grows on consolidated regimes)) |
| TEAM-F2 prior art | COMBINATION — Adaptive Conformal Inference (Gibbs & Candès 2021, retrieved): the interval/quantile level is updated by a Robbins-Monro |

### 1. Formal definition
- **state**: Fixed random feature map U_l in R^(d_l x d_{l-1}) per layer (dimensionless entries; activities normalized dimensionless) producing actual activities x_l = f_l(U_l * x_{l-1}), x_0 = input; LEARNED predictive weights W_l in R^(d_l x d_{l-1}) per layer (the registered 'predictive weights W_l'), predicting x_l from x_{l-1}; linear head V in R^(|Y| x d_L); per-unit tolerance half-widths tau_i (activation units); slow noise scales sigma^_i (activation units); violation counters O(d). [DEVELOPED] architecture condition: features fixed and head linear/one-pass, so every residual is available in a single forward pass — the condition under which the audited cost advantage holds.
- **inputs**: Streamed (x, y); x in R^(d_0); labels y in Y (one-hot indicator).
- **outputs**: Per-layer predictions p_l = W_l * x_{l-1} in R^(d_l); head output y^ = V * x_L in R^|Y| (score units); optional band-edge confidence flag.
- **parameters**: kappa (activation units — carries error units, declared per TEAM-G axis-1); theta_t in (0,1): violation-rate target (dimensionless; optionally annealed down per registered training_process); eta > 0 (1/activation^2, delta step size); rho_sigma in (0,1): noise-scale EWMA rate; c_tau in (0,1), c_max > 1: floor/ceiling constants (dimensionless); A: audit period in steps [DEVELOPED, optional].
- **memory**: Persistent: W, V, tau, sigma^ ~= 2*(sum_l d_l*d_{l-1} + |Y|*d_L) floats + O(d) band state; temporary: violation counters O(d), rate history O(d).
- **learning_variables**: tau_i and sigma^_i — the tolerances are learned, first-class variables; per-unit violation rates.
- **update_variables**: W, V (gated delta rows on violations); tau (rate control); sigma^ (EWMA).
- **domains**: Supervised streams; stacked fixed-feature local predictive layers with a linear head; no iterative inference, no backward pass.

### 2. Mathematical learning rule
**Update equations:**
- `Residuals (one pass): e_l = x_l - W_l * x_{l-1} in R^(d_l) (activation units); head residual e^y = y_onehot - y^ (score units).`
- `tau_i(t+1) = clamp( tau_i(t) + kappa*( 1[|e_i(t)| > tau_i(t)] - theta_t ), c_tau*sigma^_i(t), c_max*sigma^_i(t) )   [G-PATCH APPLIED: floor tied to the unit's noise scale prevents the registered tau -> 0 (then negative) gate self-destruction at convergence; ceiling added DEVELOPED]`
- `sigma^_i(t+1) = (1 - rho_sigma)*sigma^_i(t) + rho_sigma*|e_i(t)|   (activation units)`
- `On violation |e_i| > tau_i: W_l[i,:] <- W_l[i,:] + eta * e_i * x_{l-1}   (registered delta rule, O(d_{l-1}) writes); head: on |e^y_c| > tau^y_c: V[c,:] <- V[c,:] + eta * e^y_c * x_L`
- `Layer implication [G-PATCH APPLIED: registered] a violation at unit i of layer l updates ONLY row W_l[i,:]; a head violation updates ONLY V[c,:]; no cross-layer propagation.`

**Term-by-term:**
- eq1: each layer's predictor is compared against the actual next-layer activity computed by the fixed feature map in the same forward pass; e_i is a derived target-vs-prediction error, not an activity product (exclusion-clean).
- eq2: rate control — violations push tau up at expected rate kappa*(1-theta_t), calm stretches pull it down at kappa*theta_t; the clamp keeps tau in [c_tau, c_max]*sigma^_i so a converged unit RETAINS a positive, noise-scaled band (structural protection survives success).
- eq3: slow EWMA tracks each unit's error scale so floors follow regime changes.
- eq4: gated delta — update magnitude proportional to the residual, standard delta direction, written only when the contract is violated (the theta_t-fraction of steps).
- clamp(a, lo, hi) = min(max(a, lo), hi).

**Observable:** e_i per unit (activation units), e^y per class (score units), Violation indicators and realized per-unit rates, sigma^_i (activation units)

**Learned:** W, V (weights), tau_i tolerances (activation units) — the registered learned variable, sigma^_i noise scales (activation units)

### 3. Step-by-step learning algorithm
```text
1. step 1: forward pass — compute activities x_l via the fixed feature map and predictions p_l = W_l*x_{l-1}; form residuals e_l, e^y (1 forward total).
2. step 2: band bookkeeping — compare |e_i| to tau_i; update sigma^_i; rate-control update tau_i (O(d)).
3. step 3: on violations only, gated delta row updates (eq4) — expected cost theta_t * O(W_pred).
4. step 4: every A steps (optional), force one audit-batch update regardless of gates [DEVELOPED: bounds silent in-band errors].
```
**On each training example:** 1 forward + O(d) band bookkeeping + gated writes on the violated fraction of units; no backward pass.

**Changes:** W/V rows on violations; tau and sigma^ every step; theta_t only if annealed.

**Unchanged:** Fixed feature map U_l; architecture; theta_t target within a regime.

### 4. Knowledge acquisition
An example passes through the network once; every unit's prediction residual is compared with its learned tolerance band. In-band units write nothing: under the current contract their sample carries no write-worthy information. A violation event triggers a local delta update confined to the violated unit's incoming weights. Independently, every band is rate-controlled: violations push it wider, calm stretches pull it narrower, so each band tracks the (1 - theta_t) quantile of its error distribution. Because bands are trained by their own loop, a regime change automatically re-engages learning: errors spike, bands widen, violations resume. Acquisition is event-driven, and the event rate itself is a controlled, observable quantity.

### 5. Retention
Weights and bands both persist. In-tolerance silence is structural protection: established rows are not overwritten by samples the current model already predicts within band. The band state is a compact per-unit memory of past reliability — narrow bands mark well-modeled directions, wide bands unstable ones. sigma^ tracks the error scale so protection adapts to regime changes rather than freezing. After the floor patch, a converged unit keeps a positive noise-scaled band, so protection survives convergence instead of self-destructing. Nothing per-example is stored; retention lives entirely in W, V, tau, sigma^.

### 6. Generalization
Tight bands on well-modeled regions mean similar future inputs also fall in-band, so the learned predictors apply to novel data without writes. When a new regime arrives, violations spike, bands widen, and the gated delta retrains only implicated rows — adaptation re-emerges from the rate loop with no scheduler. The band-edge flag exposes confidence on unfamiliar inputs. Generalization is the ordinary delta-rule kind plus a plasticity allocation: the learning budget flows to wherever contracts are violated.

**Synthetic example:** Piecewise-stationary regression through a fixed random 3-layer feature map, with an abrupt target shift at step 20k. Observable: per-unit violation rates stay near theta_t across the shift, and post-shift error drops faster than a fixed-tau trainer while pre-shift rows stay intact.

### 7. Learning stability
- **convergence**: Argued: for stationary residuals, the rate-control fixed point P(|e| > tau) = theta_t is a Robbins-Monro quantile tracker — convergent with decreasing kappa_t (sum kappa_t = inf, sum kappa_t^2 < inf [DEVELOPED]); constant kappa gives bounded jitter of order kappa around the quantile. The gated delta is the standard contraction for eta*||x||^2 < 1. Joint dynamics not formally proven.
- **oscillation_divergence**: kappa too large oscillates the bands (registered); the clamp bounds tau within [c_tau, c_max]*sigma^_i, so oscillation is bounded, never divergent, and cannot cross zero.
- **catastrophic_interference**: Reduced by design — in-band silence prevents overwriting on already-modeled inputs; out-of-band spikes still write and can interfere. No stronger guarantee than the gate affords; the audit batch trades a little protection for coverage of silent errors.
- **initialization_sensitivity**: Wide bands slow cold-start learning (registered); mitigated [DEVELOPED] by a short calibration pass setting tau_i = sigma^_i and starting at theta_0 = 0.5 so early violations are frequent enough to learn.
- **numerical_stability**: All band quantities bounded by the clamp; kappa carries error units (declared); c_tau > 0 prevents zero-width bands; no exponentials or divisions in the loops.
- **noise_sensitivity**: Per-step violation indicators are Bernoulli-noisy; rate control averages them over ~1/theta_t steps — robust. Adversarial in-band errors pass uncorrected (registered residual risk; forced audit batch [DEVELOPED] bounds the damage window at A steps).

### 8. Computational analysis
- **per_step_cost**: Forward O(W_ff + W_pred) EVERY step (residuals are needed to evaluate the gates — audit-verified); band bookkeeping O(d); gated writes theta_t * O(W_pred) expected; optional audit amortized 1/A per step.
- **hidden_operations**: None beyond registered bookkeeping under the fixed-feature/one-pass architecture. A fully-trainable stacked predictive-coding network would need iterative relaxation (or a backward pass) to settle residuals — that would multiply cost by the iteration count and VOID the advantage (declared condition, flagged by TEAM-H).
- **baseline_comparison**: vs uncontracted trainer on the SAME predictive weights (1 fwd + full delta every step, ~2 fwd-units): this runs ~ (1 + theta_t)/2 ~= 0.5-0.8x — TEAM-H's ADVANTAGE (~0.65x at typical theta). vs a fully-trainable backprop MLP of equal size (~3 fwd-units/step): cheaper per step, but the fixed-feature map caps achievable quality — stated, not hidden.
- **fairness_caveat**: The advantage is conditional on the fixed/linear-head one-pass architecture; comparing against backprop on hard tasks understates backprop's fewer-steps advantage, and comparing only per-step costs hides the representation restriction. The honest like-for-like baseline is the fixed-tau gated trainer on the same weights.

**TEAM-H independent derivation:** forward=Predictive forward per layer O(d * fan_in) EVERY step (errors e_i are needed to evaluate the gate); band bookkeeping |e_i| vs tau_i O(d) per layer; violation-rate estimation O(d).; update=Gated delta w_ij += eta*e_i*x_j*1[|e_i| > tau_i]: O(d * fan_in) on the theta-fraction of steps ONLY; tau adaptation O(d) per step. Registry's 'expected update cost ~ theta x full update' is accurate for the WRITE, but the forward/error pass still runs every step — the saving is on updates only, not the forward.; backward_required=None under the sketch's single-pass local-error reading (closed-form local delta) — CONDITIONAL: full predictive coding conventionally requires an iterative inference (relaxation) loop to settle e_i; if that loop is needed, multiply by the iteration count and the advantage disappears. Assumption flagged.; memory traffic=Dominant: forward reads O(W) every step + gated writes theta*O(W) — genuine write-traffic reduction; tau/counters O(d).; persistent=W + tau ~ 2d floats per layer.; temporary=Violation counters O(d) + rate history.; inference=Feedforward only; bands idle (optional confidence flag) — verified.; scaling dominant term=Forward O(W) constant floor; theta(t)*W updates decay as contracts widen; nonstationarity re-inflates theta..

### 9. Scaling hypothesis
- **sequence_length**: No temporal state; pure per-example stream.
- **representation_dimension**: d_l per layer; band state O(d); feature map width free (fixed, so trainable state is W_pred + |Y|*d_L).
- **concept_count**: One prediction task; regime count unbounded — each new regime re-opens bands automatically via rate control.
- **dataset_size**: Unbounded streaming; expected writes theta_t * O(W_pred) shrink as contracts tighten on consolidated regimes.
- **memory_capacity**: 2*(W_pred + |Y|*d_L) floats (weights + bands); no episodic memory.

### 10. Minimal falsification experiment
- **task**: Stream with abrupt regime changes; verify (i) per-unit violation rates track theta_t, (ii) per-regime error drops faster than a fixed-tau baseline (registered test).
- **dataset_generation**: Piecewise-stationary synthetic map, 3 regimes x 20k samples, targets through a fixed random feature map.
- **model_size**: 3 layers, d = 64, ~13k predictive weights.
- **baselines**: Fixed-tau gated trainer (same eta); uncontracted delta trainer; backprop MLP (reference only).
- **seeds**: 10.
- **compute_measurement**: fwd-units per sample; total fwd-units to target error per regime.
- **quality_measurement**: Realized violation rate vs theta_t per unit; post-shift steps-to-error-target; band trajectories.
- **failure_threshold**: Registered: rate control diverges, or no speedup vs fixed-tau.
- **null_expectation**: On a stationary stream the gated trainer matches the fixed-tau baseline (no advantage); bands sit at the (1-theta_t) quantile and writes converge to the theta_t-fraction.

### 11. Prior-art differentiation
**Closest existing equation/algorithm:** Predictive coding with local delta errors (Rao & Ballard, 1999) [high]; Robbins-Monro stochastic quantile estimation for the band loop (Robbins & Monro, 1951) [high]; surprise-gated memory writes in Titans (Behrouz et al., 2024) [medium].

**Side-by-side:** Rao-Ballard: every sample writes; precision fixed by hand. Titans: surprise-MAGNITUDE gate, hand-set threshold. This: a band whose WIDTH is trained by a violation-rate loop to target theta_t — gate and rate controller are one learned variable.

**Exact new interaction:** Rate-controlled tolerance doubling as the plasticity gate: the learned band simultaneously calibrates sensitivity and allocates the write budget, closing a loop absent from predictive coding and from magnitude-gated memory methods.

**TEAM-F2 label:** COMBINATION (3 retrieved sources — see PRIOR_ART_VERIFICATION_EXPANSION.md)

### 12. Verdict
**DEV: READY_FOR_PROTOTYPE → TEAM-L FINAL: READY_FOR_PROTOTYPE**

The registered fatal flaw — tau drifting to zero (then negative) at convergence, making the gate self-destruct into an always-on noise updater — is repaired by the noise-scale floor with identity preserved [G-PATCH APPLIED]; the layer-implication rule and kappa's units are now registered, and the audited cost is a genuine 0.5-0.8x advantage under the declared one-pass/linear-head condition (TEAM-H: ADVANTAGE ~0.65x). The central claim — event-driven learning with a self-calibrating write gate — is sharply falsifiable on a regime-shift stream at trivial cost. Accepted residual risks (in-band adversarial errors, cold-start slowness) are mitigated and stated.


---

## 19. IDEA-0449 — Lineage-Committed Memory Lifetimes

*Domain: Unconventional directions · Source: registry · prov_id: TEAM10B-18 · Lead weighted score: 3.5*

| Reviewer | Outcome |
|---|---|
| DEV verdict | MATHEMATICAL_REVISION_REQUIRED |
| **TEAM-L final** | **MATHEMATICAL_REVISION_REQUIRED** — Gradient rule, epsilon-exploration, dwell registered; >= 10% lifecycle-savings claim unresolved at 1.3-2.0x overhead until toggle-off attribution windows are budgeted. |
| TEAM-G adversary | NEEDS_REVISION — NEEDS_REVISION. (1) The registered parameter update phi <- phi + eta*(realized - predicted)^2 omits grad_phi(predicted): as written it is not a gradient rule at all. (2) The commit |
| TEAM-H cost | DISADVANTAGE (1.3-2.0 (plasma per-step writes + commitment-net backward + lifecycle bookkeeping on top of the unchanged trainer)) |
| TEAM-F2 prior art | COMBINATION — Learned/adaptive memory management for agents: the 2026 survey 'Agent Memory in the Second Half: Towards Self-Evolving a |

### 1. Formal definition
- **state**: Base module (parameters theta, trainer inherited UNCHANGED) plus three lineage stores: effector traces E = {(key_k in R^d, strength e_k in [0,1])}; dormant memory M = {(k_m in R^d, v_m in R^d, stats_m)}; plasma set P = {(k_p in R^d, v_p in R^d)}. Commitment heads phi = {(w_L in R^h, b_L in R)} for L in {eff, mem, pla} (w dimensionless, b in cost units).
- **inputs**: Solved-problem tuples (features z in R^h dimensionless [DEVELOPED: domain id bins, delay-since-last-use stats, stakes, re-derivation cost estimate], solution record (key, value)); downstream state h_down(t) in R^d; demand events (key matches, re-derivation requests, downstream loss readings).
- **outputs**: Lineage assignment per solved problem; plasma secretion h_down(t) += v_p each step; three-store parallel lookup at inference (effector boost, dormant key probe, plasma already injected).
- **parameters**: gamma_e in [0,1): effector decay (dimensionless); epsilon in (0,1]: exploration probability [G-PATCH APPLIED]; eta > 0 (1/cost units); delta_m >= 0 migration margin (cost units); D_mig (consecutive stable evaluations, count) [G-PATCH APPLIED]; W_r review window (steps); P_probe (toggle-probe length, steps) [DEVELOPED]; c_p, c_s, c_r >= 0: per-step plasma compute, per-step dormant storage, per-re-derivation costs (cost units; 1 unit = one base-module forward pass).
- **memory**: Persistent: dormant O(N*d), plasma O(|M_p|*d) with ONGOING per-step compute, effector O(|E|), phi O(3*(h+1)); temporary: probe buffers, outcome logs.
- **learning_variables**: phi (commitment heads); lineage membership of each record; plasma set composition.
- **update_variables**: w_L, b_L (descent on realized outcomes [G-PATCH APPLIED]); assignments L*; migrations (dwell-gated); effector decay; plasma retirement.
- **domains**: Problem/task streams with re-demand; base module any architecture; lifecycle machinery is trainer-external and gradient-free except the tiny head regression.

### 2. Mathematical learning rule
**Update equations:**
- `Assignment: L* = argmax_L (w_L^T z + b_L); with probability epsilon, replace L* by a uniformly drawn lineage   [G-PATCH APPLIED: epsilon-exploration corrects bandit censoring — TEAM-G axis 4: predictors for rarely-chosen lineages were never corrected]`
- `Commitment training on outcome (u_real, L taken, z): w_L <- w_L - eta*(u_real - (w_L^T z + b_L))*z ;  b_L <- b_L - eta*(u_real - (w_L^T z + b_L))   [G-PATCH APPLIED: registered phi <- phi + eta*(realized - predicted)^2 is NOT a descent rule — no grad factor, always-positive magnitude; this is the proper squared-loss gradient step]`
- `Effector decay: e_k(t+1) = gamma_e * e_k(t)   (strength units; dimensionless multiplicative decay)`
- `Plasma secretion: h_down(t) <- h_down(t) + v_p for each plasma record, EVERY step (inference included), at cost c_p*|M_p|   [DEVELOPED: identity secretion g(m_p) = v_p — cheapest faithful reading of the registered h_down += g(m_p)]`
- `Migration: record m migrates to L' = argmax_L (w_L^T z_m + b_L) only if the predicted advantage >= delta_m for D_mig consecutive evaluations   [G-PATCH APPLIED: dwell stops lineage churn — TEAM-G axis 5]`
- `Retirement: plasma record p reverts to dormant if measured downstream benefit over window W_r < c_p * W_r   [DEVELOPED: concrete rule for the registered 'periodic cost-utility review']`

**Term-by-term:**
- u_real per lineage, in cost units [DEVELOPED]: effector = compute saved when the trace is used within its lifetime - decay cost; dormant = re-derivation cost c_r avoided + latency saved on re-activation - c_s * dormant time; plasma = downstream loss reduction ATTRIBUTABLE to secretion (measured by toggle-off A/B probe: disable secretion for P_probe steps, take the loss delta) - c_p * elapsed.
- eq1: heads predict NET utility (utility - cost) per lineage; argmax picks the cheapest adequate cost/latency profile; exploration purchases off-policy outcomes so every head gets corrected.
- eq2: gradient of the squared regression loss (u_real - u^_L)^2 w.r.t. the linear head is (u_real - u^_L)*(z, 1) — hence the descent form.
- eq4: plasma pays per step forever — the expensive lineage; retirement (eq6) is its only brake, now with a measured benefit threshold.
- eq5: both the margin delta_m and dwell D_mig must hold, so fluctuating statistics cannot flip a lineage back and forth, paying repeated recompression/secretion costs.

**Observable:** z features per solved problem (dimensionless), Demand events: re-activations, re-derivations (counts), Downstream loss with/without secretion via toggle probes (loss units), Elapsed costs c_p, c_s, c_r (cost units)

**Learned:** phi heads (w_L, b_L) — predicted net utility per lineage, Per-record lineage memberships and migrations, Plasma set composition

### 3. Step-by-step learning algorithm
```text
1. step 1: solve the problem with the base module (unchanged training); log z and the solution record.
2. step 2: predict u^_L for all three lineages; assign L* with epsilon-exploration; file the record in that store.
3. step 3 (every step): decay effector strengths; secrete plasma values into h_down; probe dormant keys on demand (hash index, O(1) amortized [DEVELOPED]).
4. step 4 (on outcome events): compute u_real in cost units; update the taken lineage's head by eq2.
5. step 5 (periodically): run dwell-gated migration tests; run the W_r retirement review with the toggle-off A/B probe.
```
**On each training example:** Solve (inherited cost) + O(h) head evaluation + O(d) filing; per-step store maintenance O(|E| + |M_p|*d).

**Changes:** phi on outcomes; memberships on migrations/retirements; effector strengths every step; h_down every step.

**Unchanged:** Base module theta and its training; dormant records untouched while dormant.

### 4. Knowledge acquisition
After the base module solves a problem, the record's feature vector z is scored by three linear heads predicting each lineage's net utility: effector (fast, decaying), dormant memory (cheap, key-indexed), plasma (continuously secreted, paying per step). The best-predicted lineage receives the record; with probability epsilon a different lineage is forced so its outcome is observed, correcting bandit censoring [G-PATCH APPLIED]. As demand events arrive — key matches, re-derivations, downstream loss deltas measured by periodic toggle-off probes — realized net utility is computed in common cost units and regressed into the heads by a proper gradient step [G-PATCH APPLIED]. Dwell-gated migration moves records whose statistics have durably changed [G-PATCH APPLIED]. Each solved problem both stores knowledge and trains the lifecycle predictor.

### 5. Retention
All three stores persist with distinct semantics: effectors decay by design toward zero strength; dormant records persist indefinitely at storage cost c_s ~ 0 until a key match reactivates them; plasma records persist only while their measured downstream benefit covers c_p, else retire to dormant. The commitment heads persist and improve with every logged outcome. Migration history is logged per record, so lifecycle state is inspectable and reversible. Nothing decays silently: every transition is an explicit, auditable event with a cost rationale.

### 6. Generalization
Key-indexed reactivation generalizes to similar demands: partial key matches reactivate dormant knowledge for related problems. Plasma secretion generalizes continuously: injected values influence downstream computation on novel inputs without any lookup. Effector traces boost responses on recent related problems. The heads generalize the POLICY: features z that predicted re-demand for past problems route new problems to the right cost/latency profile, so the lifecycle policy itself transfers across problems.

**Synthetic example:** 200-problem stream where 30% of problems re-occur after delays predictable from z. Observable: learned commitments cut total lifecycle cost (storage + compute + re-derivation) by >= 10% versus a single-dormant-store policy, with the plasma set concentrated on high-frequency records.

### 7. Learning stability
- **convergence**: Argued: head regression is online least squares (convergent under decreasing eta_t on stationary demand); the assignment policy converges to the argmax of converged heads. The full loop is a bandit process: convergence requires epsilon-exploration to keep covering all lineages — argued, not proven.
- **oscillation_divergence**: Lineage churn near decision boundaries is damped by the delta_m margin + D_mig dwell [G-PATCH APPLIED]; secretion addiction is braked by the W_r retirement rule with a measured benefit threshold.
- **catastrophic_interference**: Records do not overwrite each other; interference appears only as mis-commitment (a record stranded in the wrong lineage), which dwell-gated migration corrects once fresh demand evidence accumulates.
- **initialization_sensitivity**: Uninformed heads give near-uniform assignments; epsilon-exploration bootstraps all three heads; early mistakes are recoverable through migration.
- **numerical_stability**: All utilities and costs in one declared unit (one base forward pass); eta small; no products of unbounded signals; toggle probes bounded in length.
- **noise_sensitivity**: Toggle-off probes and demand events are noisy; retirement decisions use EWMA over the W_r window [DEVELOPED]; epsilon-exploration adds variance by design (its cost is accounted in the falsification test).

### 8. Computational analysis
- **per_step_cost**: Per solved problem: O(h) head evaluation + O(d) filing. Per step: effector decay O(|E|); plasma secretion O(|M_p|*d) — the expensive lineage pays EVERY step, inference included; dormant probe O(log N) on demand. Commitment training: O(h) per outcome (linear heads: the registry's omitted backward is now registered and is trivial — TEAM-H OVERTURNED the omitted-gradient claim).
- **hidden_operations**: (1) the commitment-head gradient step per outcome, omitted by the registry; (2) toggle-off A/B probes: P_probe steps of deliberately degraded downstream performance every W_r; (3) epsilon-exploration outcomes on lineages predicted worse — paid by design; (4) migration/retirement bookkeeping.
- **baseline_comparison**: vs plain model + single dormant store (1 fwd + 1 bwd per step, no per-step secretion): 1.3-2.0x overhead (TEAM-H: DISADVANTAGE). The registered claim is TOTAL LIFECYCLE cost (storage + compute + re-derivation), which wins only if demand is predictable enough that effector/plasma savings exceed their bills including exploration and probes.
- **fairness_caveat**: Step-cost vs SGD is the wrong axis for the registered claim, but the >= 10% lifecycle-savings bar must be met INCLUDING exploration and probe costs — both easy to understate; the 'three cheap lookups' inference framing hides the permanent plasma bill (flagged by TEAM-H).

**TEAM-H independent derivation:** forward=Normal solve (inherited) + plasma secretion h_down += g(m_p) EVERY STEP at cost c_p x |M_p| — the expensive lineage pays per-step forever; dormant probe O(log N) on key match; commitment evaluation O(h) per solved problem.; update=Commitment network phi += eta*(realized - predicted)^2: REQUIRES grad phi — a backward through the commitment net per outcome (omitted by the registry's computational_hypothesis — OVERTURNED); effector decay O(1); migration argmax O(#lineages); plasma cost-utility review periodic.; backward_required=Yes — grad phi (small); plasma/decay writes closed-form.; memory traffic=Dominant: plasma writes O(|M_p| * d) words EVERY step (continues at inference too); dormant store O(log N) lookups; effector traces O(|E|).; persistent=Dormant O(N*d) (cheap) + plasma O(|M_p|*d) + phi — the plasma set is persistent state with an ONGOING compute bill.; temporary=Effector traces O(|E|).; inference=Three stores consulted in parallel + plasma secretion CONTINUES — inference permanently carries the plasma overhead; the registry's 'three cheap lookups' framing hides this.; scaling dominant term=|M_p|*d per-step plasma writes grow with plasma demand; N*d dormant store cheap; migration churn..

### 9. Scaling hypothesis
- **sequence_length**: Stream of problems with interleaved demand events; no sequence model.
- **representation_dimension**: Records d-dimensional; features h = 16; heads O(3h).
- **concept_count**: Three lineage profiles; per-record statistics unbounded; lifecycle policy shared across all records.
- **dataset_size**: 200-100k problem streams; stores grow with N; plasma compute grows with |M_p| demand.
- **memory_capacity**: Dormant O(N*d) cheap; plasma O(|M_p|*d) storage PLUS O(|M_p|*d) compute per step — plasma capacity is bought with ongoing compute; effector O(|E|).

### 10. Minimal falsification experiment
- **task**: Simulated 200-problem stream with known re-demand statistics; compare total lifecycle cost of learned commitment vs fixed single-store policies (registered test).
- **dataset_generation**: Re-exposure delays drawn per domain and predictable from z; re-derivation cost c_r varied over 1-20 cost units.
- **model_size**: Linear heads, h = 16; <= 200 records.
- **baselines**: All-dormant single store; all-plasma; oracle commitment with true demand probabilities (upper bound).
- **seeds**: 20 demand-stream draws.
- **compute_measurement**: Total cost units: storage + compute + re-derivations + exploration + probes.
- **quality_measurement**: Cost ratio vs baselines; fraction of records placed in the oracle-correct lineage; migration/churn counts.
- **failure_threshold**: Registered: learned commitment must reduce total cost >= 10% vs the single-store policy, else lifecycle learning is not earning its complexity.
- **null_expectation**: If demand is unpredictable from z, heads converge to lineage-agnostic averages, assignment approaches random, and cost matches the all-dormant baseline minus exploration/probe overhead.

### 11. Prior-art differentiation
**Closest existing equation/algorithm:** Prioritized experience replay (Schaul et al., 2016) [high]: one store, one learned sampling priority (TD error). Complementary Learning Systems (McClelland et al., 1995) [high]: fixed fast/slow store roles. Generative replay (Shin et al., 2017) [high].

**Side-by-side:** PER: sampling priority only, store mechanics fixed. CLS: store roles assigned globally by hand. This: three stores with different COST/LATENCY mechanics; each record's placement is predicted per-record from features, revised by dwell-gated migration, with the placement policy trained on realized cost outcomes.

**Exact new interaction:** Cost-profiled lifecycle commitment: the learned variable is a record's compute-vs-latency contract — including an always-paying secretion lineage; migration between contracts is learned from measured costs.

**TEAM-F2 label:** COMBINATION (3 retrieved sources — see PRIOR_ART_VERIFICATION_EXPANSION.md)

### 12. Verdict
**DEV: MATHEMATICAL_REVISION_REQUIRED → TEAM-L FINAL: MATHEMATICAL_REVISION_REQUIRED**

The three G patches — a proper gradient rule for phi, epsilon-exploration against bandit censoring, and migration dwell — restore a learnable, churn-resistant lifecycle mechanism with identity intact, and the commitment-head backward is now honestly costed [G-PATCH APPLIED]. Remaining revisions before prototyping: realized utility requires the toggle-off attribution probe [DEVELOPED], which adds budgeted but previously unbudgeted degraded-performance windows; and the audited 1.3-2.0x step overhead (TEAM-H: DISADVANTAGE) leaves the registered >= 10% lifecycle-savings claim unresolved until the 200-problem simulation passes. The mechanism's value hinges exactly on what the falsification test measures: re-demand predictability from z.


---

## 20. IDEA-0450 — Regulatory T-Cell Interference Suppression

*Domain: Unconventional directions · Source: registry · prov_id: TEAM10B-19 · Lead weighted score: 3.5*

| Reviewer | Outcome |
|---|---|
| DEV verdict | MATHEMATICAL_REVISION_REQUIRED |
| **TEAM-L final** | **MATHEMATICAL_REVISION_REQUIRED** — DISTINCT_ENOUGH: multiplicative gating credited to SGP 2023 (equation twin); unclaimed = damage-event-created suppressor lifecycle; validate rank-1 coverage and the aggressive 20%-vs-EWC bar. |
| TEAM-G adversary | NEEDS_REVISION — NEEDS_REVISION (borderline). Two registered-math defects: (1) g' = g*(1 - sum_k sigmoid(...)) can INVERT the gradient (sum sigma > 1 -> negative gate) in the normal overlapping-sup |
| TEAM-H cost | DISADVANTAGE (1.1-1.3 vs naive SGD (gating + probes are pure additions); ~0.8-1.0 vs a replay baseline of comparable protection) |
| TEAM-F2 prior art | KNOWN_VARIANT — Scaled Gradient Projection (Saha & Roy 2023, retrieved): modulates the gradient by learned per-direction scalars/masks t |

### 1. Formal definition
- **state**: Learner parameters theta in R^n (parameter units; standard trainer, unchanged); suppressor bank {(w_k >= 0 [log-odds per unit cosine], p_k in R^r unit-norm projected prototype)}_{k=1..K}; shared FIXED random projection R in R^(r x n), r << n (dimensionless; Johnson-Lindenstrauss compression [DEVELOPED]); running old-task reference loss on probe batch B_old (loss units).
- **inputs**: New-task training batches B_new; old-task probe batch B_old (512 samples per interval, 128-sample per-step variant); task context.
- **outputs**: Gated update g' applied to theta; suppressor diagnostics (which suppressors fired, at what alignment); old-task accuracy traces.
- **parameters**: eta_w > 0 (log-odds per loss unit); lambda in (0,1): per-interval decay of false-blocking suppressors (dimensionless) [G-PATCH APPLIED]; Delta_min >= 0: interference threshold (loss units); beta in (0,1): prototype refresh rate; b_0 >= 0: gate offset (dimensionless); w_min > 0: removal floor; I_probe: probe interval (steps); merge threshold 0.95 (dimensionless cosine).
- **memory**: Persistent: theta (n values) + bank O(K*(r+1)); temporary: per-step probe losses, damage buffers O(|B_old|).
- **learning_variables**: The suppressor bank (w_k, p_k, K) — the suppression repertoire is the learned variable, grown from interference events.
- **update_variables**: w_k (event growth + interval precision decay), p_k (creation/expansion/merge), K (birth/death).
- **domains**: Supervised continual learning; suppression acts on training-time gradient updates only; inference forward pass untouched.

### 2. Mathematical learning rule
**Update equations:**
- `Base gradient: g = grad_theta L_new(B_new) (parameter-update units; standard backprop, unchanged).`
- `Gate: g' = g * prod_{k=1..K} (1 - sigma_k),  sigma_k = sigmoid(w_k * max(0, cos(R g, p_k)) - b_0) in (0,1)   [G-PATCH APPLIED: PRODUCT aggregation replaces the registered sum g' = g*(1 - sum_k sigma), which goes NEGATIVE under overlapping suppressors (sum sigma_k > 1) and REVERSES the update — worse than blocking]`
- `Interference event [DEVELOPED: counterfactual detection so prevention precedes damage]: Delta_L_old = L_{B_old}(theta + g) - L_{B_old}(theta), evaluated WITHOUT committing g (1 extra probe forward per step; L_{B_old}(theta) cached from the previous step); event fires if Delta_L_old > Delta_min.`
- `Create/expand: on event, damage direction g^_proj = ( <g, g^_old> / ||g^_old||^2 ) * g^_old, with g^_old = grad_theta L_old(theta) from one probe backward   [G-PATCH APPLIED: the registered prototype credited the FULL update direction, which self-blocks legitimate new-task learning (TEAM-G axis 6); only the old-task-damage component is stored]. If cos(R g^_proj, p_k) > 0.95 for some k: p_k <- normalize((1-beta)*p_k + beta*R g^_proj), w_k <- w_k + eta_w * Delta_L_old; else spawn suppressor (p = normalize(R g^_proj), w = eta_w * Delta_L_old).`
- `Precision decay per interval: if suppressor k fired (sigma_k > 0.5) but the gated-vs-ungated comparison on B_old shows no damage reduction, w_k <- (1 - lambda)*w_k   [G-PATCH APPLIED: prevents the registered immunodeficiency absorbing state — all plasticity blocked]; delete if w_k < w_min.`
- `Consolidation: if cos(p_k, p_l) > 0.95: p_k <- normalize(p_k + p_l), w_k <- w_k + w_l, delete l.`

**Term-by-term:**
- eq2: product of independent attenuations keeps the gate in (0,1) — g' is never reversed, only scaled down; max(0, cos) makes the gate respond ONLY to damage-aligned directions, so orthogonal new-task learning passes with gate ~ 1.
- eq3: the event measures the damage the RAW update would cause on the old task; gating then prevents it, matching the registered prose 'attenuating self-reactive updates before they do damage'.
- eq4: the projection coefficient <g, g^_old>/||g^_old||^2 is dimensionless (param * loss/param over loss^2/param^2), so g^_proj has parameter-update units like g — a rank-1 shield along the actual old-task damage direction.
- eq5: suppressors that block without benefit decay and die; suppressors that prove useful persist — a precision loop over the repertoire.
- eq6: near-duplicate prototypes consolidate (clonal shrinkage), bounding K growth.

**Observable:** g, g' (parameter-update units), Delta_L_old per step (loss units), g^_old from probe backward (loss/parameter units), sigma_k responses and firing counts

**Learned:** Suppressor bank: weights w_k, prototypes p_k, population size K — learned from interference events

### 3. Step-by-step learning algorithm
```text
1. step 1: compute g on the new batch (standard backprop; unchanged).
2. step 2: project g via R; evaluate all K suppressor responses (O(K*r)); form g' by the product gate.
3. step 3: counterfactual probe: evaluate L_{B_old}(theta + g) without committing (1 extra forward); compare to cached L_{B_old}(theta).
4. step 4: if event: one probe backward gives g^_old; create/expand the suppressor with the projected damage direction; then apply g' to theta.
5. step 5: every I_probe steps: precision test (gated vs ungated gradient applied on B_old — 2 gradient applications + 2 loss evals); decay false blockers; merge near-duplicate prototypes.
```
**On each training example:** 1 fwd + 1 bwd on the new batch (unchanged) + O(K*r) gate + 1 probe forward per step + occasional probe backward (events) and bank updates.

**Changes:** The bank only on events and interval reviews; theta via gated updates.

**Unchanged:** Base architecture, forward pass, inference; the new-task gradient direction (only its magnitude along damage directions is attenuated).

### 4. Knowledge acquisition
While the learner trains normally by backprop, every update is counterfactually evaluated on a fixed old-task probe batch. A projected rise in old-task loss beyond Delta_min is an interference event: the update's component parallel to the old-task gradient — the actual damage direction — is projected out and stored as a new suppressor prototype, or expands an existing prototype aligned above 0.95. From then on, any incoming update aligned with that damage direction is multiplicatively attenuated before it reaches theta, while orthogonal components — including legitimate new-task learning — pass with gate near one. Repeated events strengthen a suppressor; precision tests decay suppressors that block without benefit. The repertoire grows from damage history itself, not from a preset penalty.

### 5. Retention
What persists is the suppressor bank: unit-norm projected prototypes with nonnegative weights, plus the shared projection R. Each mastered competency accrues shields that persist across tasks at O(K*r) memory. Redundant shields merge; false-blocking shields decay and die, so the bank tracks currently threatening directions rather than accumulating scar tissue. The base learner's weights persist exactly as in ordinary training. Suppression affects only training-time updates; at inference the forward pass is untouched.

### 6. Generalization
Suppressors operate in update-space, so a shield built around one competency's damage direction attenuates ANY gradient with similar alignment — including damage to old skills induced while learning new, overlapping material. Because only the old-task-damage component is stored, shields are specific: new-task directions orthogonal to old-task gradients are untouched, which is what prevents self-blocking. As the bank grows, overlapping shields consolidate into broader region coverage; cross-task shield transfer is the observable generalization signal.

**Synthetic example:** Permuted-MNIST pairs: task A mastered, then task B trained with gating active. Observable: old-task accuracy drop reduced >= 20% relative to EWC at equal probe budget, gate activity concentrated on damage-aligned steps, and new-task accuracy within 1% of ungated training.

### 7. Learning stability
- **convergence**: Argued for the bank: w_k growth is bounded by event frequency x Delta_L_old, precision decay bounds the lifetime of useless suppressors, and merges cap K; the base learner is standard SGD with a gate in (0,1), so every gated update remains a descent direction — the gate cannot invert learning [G-PATCH APPLIED]. Joint convergence not proven.
- **oscillation_divergence**: The gate cannot exceed 1, so no reversal; blocking/learning oscillation is damped by lambda-decay; a too-low Delta_min would spawn noise suppressors, which the precision decay then removes (false blockers die).
- **catastrophic_interference**: The mechanism's purpose: interference events are converted into persistent shields. Residual interference occurs for damage directions that drift away from stored prototypes (covered only within cosine width); rank-1 shields may need several events to tile a damage region.
- **initialization_sensitivity**: Empty bank = naive SGD at start; the bank builds from the first events; no initialization sensitivity beyond ordinary SGD.
- **numerical_stability**: sigma_k in (0,1) bounded; prototypes unit-norm; R fixed at start; cosines well-defined via normalization; Delta_L_old bounded by the probe batch; no unbounded products.
- **noise_sensitivity**: Per-step Delta_L_old on 128 probes is noisy; events are thresholded at Delta_min with margin; interval precision tests use the full 512 batch to avoid decaying on noise [DEVELOPED].

### 8. Computational analysis
- **per_step_cost**: New-task training unchanged: 1 fwd + 1 bwd, O(W); gate O(K*r); per-step counterfactual probe forward O(|B_old| * W); per-event probe backward for g^_old; per-interval precision test: 2 gradient applications + 2 loss evals on B_old, amortized 1/I_probe.
- **hidden_operations**: (1) the per-step probe forward (the registry budgeted probes per INTERVAL only; per-step counterfactual attribution is tighter and now costed); (2) the probe backward per event — REQUIRED by the projection repair [G-PATCH APPLIED] to obtain g^_old; (3) bank bookkeeping (create/merge/decay); (4) the R projection's one-time O(r*n) storage.
- **baseline_comparison**: vs naive SGD fine-tuning (1 fwd + 1 bwd, no protection): 1.1-1.3x, pure overhead (TEAM-H: DISADVANTAGE). vs EWC: similar magnitude plus probes, but no Fisher estimation pass. vs a replay baseline of comparable protection (~2x per step): 0.8-1.0x. The registered 'O(K*h) + probes, otherwise unchanged' story omitted the per-event backward and the per-step probe.
- **fairness_caveat**: Protection value must be compared at EQUAL probe budget against EWC/GEM (registered test); a replay baseline carries its own memory traffic — raw step-cost comparison flatters the bank, accuracy-only comparison flatters replay.

**TEAM-H independent derivation:** forward=Unchanged model forward O(W); suppressor evaluation prod(1 - sigmoid(T_wk(g, ctx))) O(K*h) per update step; old-task probe loss O(old batch) per interval; gated-vs-ungated precision tests: 2 gradient applications + 2 loss evals on the old batch, periodic.; update=Main-task training BY GRADIENT unchanged (full backprop — the baseline cost, correctly absent from the registry's delta claim); suppressor scalar weights w_k += eta*delta_L_old: O(1) per interference event; suppressor merge O(K*d) periodic; prototype update O(d) per event. Suppressor FUNCTIONS T_wk: their own training is unspecified (scalar-weight reading assumed — if they are trained nets, add backward). Missing specification: T_wk fitting.; backward_required=Yes — the main task trains by standard backprop (unchanged); probes apply gradients to the old batch periodically; suppressor gating itself is forward-only.; memory traffic=Dominant: standard training traffic O(W) + suppressor reads O(K*h) per step + probe batches per interval.; persistent=W + suppressor bank O(K*(h + d)) — grows with interference events.; temporary=Probe batches, damage buffers.; inference=Unchanged forward — verified.; scaling dominant term=K*h suppressor evaluation grows with accumulated interference events; probe cost scales with probe interval and old-batch size..

### 9. Scaling hypothesis
- **sequence_length**: Task stream; suppression is per-step, no temporal model.
- **representation_dimension**: Prototypes r = 256 via random projection (exact O(K*n) prototypes feasible only for small n in the falsification test) [DEVELOPED].
- **concept_count**: K suppressors grows with distinct damage directions; merges consolidate, precision decay prunes — K stays bounded in practice.
- **dataset_size**: Task-stream length unbounded; bank O(K*r) bounded by decay + merge.
- **memory_capacity**: theta (n) + bank O(K*r) + one-time O(r*n) projection; probe batches temporary.

### 10. Minimal falsification experiment
- **task**: Permuted-MNIST pairs (registered): master task A, train task B with suppression; measure retention and new-task learning.
- **dataset_generation**: Standard MNIST with fixed random pixel permutations per task.
- **model_size**: 2-layer MLP, 100 units, ~100k params; bank K <= 50, r = 256.
- **baselines**: EWC (tuned lambda) and naive SGD at equal probe budget; GEM if implementable in-budget [medium confidence].
- **seeds**: 10 task-pair draws.
- **compute_measurement**: fwd/bwd units per step including probes; probe budget matched across methods.
- **quality_measurement**: Old-task accuracy drop after B; new-task accuracy; gate coverage; bank growth/decay trace.
- **failure_threshold**: Registered: suppressors must cut the old-task accuracy drop by >= 20% RELATIVE to EWC, else learned suppression is not better than the fixed penalty.
- **null_expectation**: If learned suppression is worthless, retention equals naive SGD, gate activity correlates with gradient NORM rather than damage, and false-positive decay empties the bank.

### 11. Prior-art differentiation
**Closest existing equation/algorithm:** Gradient Episodic Memory (Lopez-Paz & Ranzato, 2017) [high]: hard projection using stored old-task gradients; EWC (Kirkpatrick et al., 2017) [high]: fixed Fisher penalty. A learned POPULATION of damage detectors with birth/expansion/decay: none I can confidently name — uncertain.

**Side-by-side:** GEM: hard projection from stored old-task gradients. EWC: fixed penalty set BEFORE interference. This: soft multiplicative gate from a detector population CREATED BY interference events, grown, consolidated, pruned by measured damage.

**Exact new interaction:** Damage-event-driven repertoire dynamics — birth from projected damage directions, clonal expansion, merge consolidation, precision decay on false blocks — no named prior learns its protection structure from observed damage.

**TEAM-F2 label:** KNOWN_VARIANT (4 retrieved sources — see PRIOR_ART_VERIFICATION_EXPANSION.md)

### 12. Verdict
**DEV: MATHEMATICAL_REVISION_REQUIRED → TEAM-L FINAL: MATHEMATICAL_REVISION_REQUIRED**

The two registered math defects are repaired with identity intact — product gate (no gradient inversion under overlapping suppressors) and projected damage prototypes (no self-blocking of legitimate new-task learning) — plus precision decay against the registered over-suppression absorbing state [G-PATCH APPLIED]. Remaining revisions before prototyping: the per-step probe forward and per-event probe backward are now mandatory costs the registered claim ignored; rank-1 shields' coverage of multi-directional damage regions is unvalidated; and the registered >= 20%-relative-to-EWC bar is aggressive. Prototype only after the falsification test passes at equal probe budget.


---

## 21. IDEA-0125 — Conflict-Controlled Replay Dosage

*Domain: Memory and knowledge acquisition · Source: registry · prov_id: TEAM03A-05 · Lead weighted score: 3.45*

| Reviewer | Outcome |
|---|---|
| DEV verdict | READY_FOR_PROTOTYPE |
| **TEAM-L final** | **READY_FOR_PROTOTYPE** — G: SURVIVES - bounded stable control law, signals accessible; decisive 20% forgetting cut vs fixed-replay-at-matched-compute on 4/5 seeds; curvature blind spot registered as limitation. |
| TEAM-G adversary | SURVIVES — SURVIVES. The control law is bounded and stable by construction, signals are accessible, and the extra gradient is budgeted. Strongest attacks (non-decisive): the first-order cosin |
| TEAM-H cost | DISADVANTAGE (1.3-2.0 vs plain SGD (anchor gradient + controller + dosed replay); ~1.1-1.3 vs fixed-replay (the added anchor gradient is the marginal cost)) |
| TEAM-F2 prior art | COMBINATION — Learning to Replay (Yu, Feng, Qiu, Wang, Pattern Recognition, DOI 2026/114745, retrieved): a meta-RL policy learns HOW t |

### 1. Formal definition
- **state**: theta in R^W: network weights (falsifier architecture MLP d_in=784-256-256-d_out=10, W~=269k); n_t in [n_min, n_max] subset R: replay dosage = number of replay samples in next mixed batch (dimensionless count); u_g in R for each layer group g (G groups, theta = concat_g theta_g): leaked conflict integrators; anchor set A = {(x_i, y_i)}_{i=1..m}, m = 512, A subset R^{d_in} x R^{d_out} frozen old-task data; bandit weights w_a in R_+ over gain arms a = (kappa, c*).
- **inputs**: new-task minibatch B_t = {(x,y)}, |B_t| = b_new = 128; every N_probe steps an old-task probe batch P_tau, |P| = b_probe = 256, from held-out old-task data [DEVELOPED: probe cost registered, was unbudgeted per TEAM-G].
- **outputs**: theta_{t+1} (mixed-gradient step); n_{t+1} (controller output); gain choice (kappa, c*); anchor refit decisions.
- **parameters**: controller gains kappa in {0.25,0.5,1,2,4}, setpoint c* in {0.1,0.2,0.3,0.45,0.6} (discrete arm sets [DEVELOPED]); n_min = 0, n_max = b_new; eps_c = 1e-8 cosine floor; EMA alpha_c = 0.1; leak N_int = 200; drift alarm u_max = 1.0; probe period N_probe = 500; forgetting rate rho_f = 0.05; anchor refit period N_refit = 2000; learning rate eta; bandit gamma = 0.1.
- **memory**: persistent: theta O(W); anchor set O(m * d_in); controller scalars O(G); bandit weights O(25 arms). temporary: gradient buffers g_new, g_mem in R^W, replay gradients g_replay,j in R^W, probe-loss scalar.
- **learning_variables**: kappa, c* (bandit-selected gains); anchor set membership A (refit); bandit weights w_a.
- **update_variables**: theta (weights), n_t (dosage), u_g (integrators), w_a (bandit weights).
- **domains**: theta in R^W; n_t in [0, b_new] integer-valued; c_t, c* in [0,1]; kappa > 0; u_g in [-u_max, u_max] clamped; w_a in R_+.

### 2. Mathematical learning rule
**Update equations:**
- `g_new,t = grad_theta L_{B_t}(theta_t) in R^W — backward on the new batch B_t (L = mean per-example loss over the batch).`
- `g_mem,t = (1/m_s) * sum_{i in S_t} grad_theta l(f_theta(x_i), y_i) in R^W — forward+backward on anchor subsample S_t subset A, |S_t| = m_s = 16 [DEVELOPED: subsample size registered].`
- `c_t = |g_new^T g_mem| / (||g_new||_2 ||g_mem||_2 + eps_c) in [0,1] — dimensionless conflict cosine; per group c_g,t = same formula on the theta_g slices of the two gradients.`
- `c_bar_t = (1 - alpha_c) c_bar_{t-1} + alpha_c c_t [DEVELOPED: EMA smoothing of the noisy subsampled cosine feeding the controller].`
- `n_{t+1} = clip(n_t * exp(kappa (c_bar_t - c*)), n_min, n_max) — registered core, unchanged; replay share rises when conflict exceeds the learned setpoint.`
- `theta_{t+1} = theta_t - eta ( g_new,t + (1/n_t) sum_{j=1}^{n_t} g_replay,j ) — mixed step; g_replay,j = grad_theta l(f_theta(x_j), y_j) on n_t replay samples drawn from A plus the replay buffer; n_t = 0 gives the pure SGD step [DEVELOPED: step normalization registered].`
- `u_g,t+1 = clip(u_g,t + (c_g,t - c*) - u_g,t/N_int, -u_max, u_max) [DEVELOPED: registered 'one scalar integrator per layer group' given a defined role — slow drift alarm; |u_g| > u_max triggers early anchor refit].`
- `Telemetry and gain learning [DEVELOPED: 'gains learned from forgetting-event telemetry' made executable]: every N_probe steps measure F_tau = L_P(theta) on probe batch P; forgetting event iff F_tau > (1+rho_f) min_{tau'<tau} F_{tau'}; chosen arm a_tau: w_{a_tau} <- w_{a_tau} exp(gamma r_tau / p_{a_tau}), reward r_tau = -(F_tau - min_{tau'<tau} F_{tau'}) / max(min_{tau'<tau} F_{tau'}, eps_c), p_a = arm sampling prob; (kappa, c*) <- argmax_a w_a at each probe event.`

**Term-by-term:**
- Eq1: the new-task gradient — the signal the mechanism must protect without blocking; cost 1 fwd + 1 bwd on b_new examples.
- Eq2: the memory-direction gradient on a 16-example anchor subsample — cheap probe of where old knowledge wants the step to go; cost is a full-network fwd+bwd per anchor example (NOT O(W_anchor); corrected per TEAM-H).
- Eq3: normalized disagreement between the two gradients; eps_c prevents division by zero; the groupwise version localizes which layer groups conflict.
- Eq4: smoothing because m_s = 16 makes c_t noisy (variance O(1/m_s)).
- Eq5: the registered multiplicative control law; clip makes it input-to-state stable for any gain error (TEAM-G axis 4); exp argument bounded since |c_bar - c*| <= 1 and kappa <= 4.
- Eq6: replay samples enter with equal per-sample weight; the dose n_t is the share, so dosage control modulates batch composition, never the update direction itself.
- Eq7: leaky integrator of per-group conflict excess; a persistent positive u_g means that group is chronically conflicting — escalate anchor refit rather than wind up dosage.
- Eq8: episodic bandit over 25 gain arms with probe-measured relative forgetting as reward; EXP3-style importance weighting handles the episodic noisy reward; with fixed gains the controller already functions (TEAM-G), the bandit is the registered adaptive layer made concrete.

**Observable:** g_new (computed), g_mem (computed), c_t / c_g,t (computed from gradients), probe losses F_tau (measured on held-out old-task data the system owns), forgetting events (derived from F_tau).

**Learned:** theta (primary knowledge), (kappa, c*) via the gain bandit, anchor membership A via refits, n_t trajectory (controlled state, not learned).

### 3. Step-by-step learning algorithm
```text
1. step t: draw new batch B_t; compute g_new (bwd 1).
2. subsample S_t of 16 anchors; compute g_mem (fwd+bwd 2).
3. compute c_t (and c_g,t per group); EMA update c_bar_t; controller: n_{t+1} = clip(n_t exp(kappa(c_bar_t - c*)), n_min, n_max).
4. draw n_t replay samples; compute their gradients (fwd+bwd 3, batched); mixed step theta <- theta - eta(g_new + mean(g_replay)).
5. update leaked integrators u_g; if any |u_g| > u_max, schedule early anchor refit.
6. every N_probe steps: run probe batch P, measure F_tau; forgetting-event check; bandit update; (kappa, c*) <- argmax w_a.
7. every N_refit steps (or on alarm): refit anchors by stratified gradient-norm coreset selection over the old-task buffer [DEVELOPED].
```
**On each training example:** one new-example fwd+bwd inside B_t; the anchor and replay gradients are per-step batched operations, not per-example loops beyond the stated batch costs.

**Changes:** theta every step; n_t every step; u_g every step; bandit weights and gains at probe events; anchor set at refits.

**Unchanged:** the base optimizer form (SGD/Adam untouched), the loss, the inference path (forward only; controller inactive at inference), and the update direction (never projected or surgically modified).

### 4. Knowledge acquisition
A new example enters through the new-task batch: its gradient contribution is measured against memory directions via the anchor cosine on the same step, and the controller converts that measurement into the next step's replay share. High-conflict examples raise tomorrow's replay dosage; low-conflict examples proceed nearly undamped. The example's knowledge is stored in theta by ordinary SGD; regime-level meta-knowledge ('this region is dangerous') accumulates in the dosage trajectory, the per-group integrators, and the bandit posterior over (kappa, c*) updated from probe-measured forgetting. Periodic anchor refits re-choose which old examples define the protected directions.

### 5. Retention
After the example: updated weights theta; the anchor set defining protected directions; the dosage scalar n_t; per-group integrators u_g; bandit weights over gain arms. Retention is enforced online, not hoped for: the controller bounds the component of new updates opposing memory directions, while probe telemetry measures realized forgetting and feeds the gain bandit. Old knowledge degrades at a measured, bounded rate; anchors are the explicit carrier of what must persist, refit when integrators signal chronic conflict.

### 6. Generalization
Controller gains live on task-generic statistics — dimensionless gradient cosines and relative forgetting — so an unfamiliar high-conflict task immediately raises protection with no re-tuning; the mechanism transfers because it regulates gradient alignment, not task content. Synthetic_example: Task A = MNIST digits 0-4; Task B = digits 5-9 relabeled to collide with A (high conflict); Task C = digits 5-9 with fresh labels (low conflict). Observable in the n_t trace: dosage rises through B and relaxes on C without any hyperparameter change.

**Synthetic example:** Three-task MNIST stream above; the n_t trace is the observable — high dosage through B, low through C, learned gains stable across tasks.

### 7. Learning stability
- **convergence**: ARGUED, not proven. For fixed gains the dosage loop is a clipped multiplicative map: input-to-state stable, n_t stays in [n_min, n_max] for any gain error (TEAM-G axis 4); theta follows ordinary SGD with a bounded additional replay term; the bandit converges to the best arm under stationary telemetry (standard stochastic-bandit argument) and tracks under drift without proof.
- **oscillation_divergence**: Delay between conflict measurement and dosage effect can oscillate n_t; the clip keeps oscillation inside [n_min, n_max] and small-kappa arms damp it; integrators are leaked and clamped (anti-windup) [DEVELOPED].
- **catastrophic_interference**: The design target. Registered limitation kept honest: the first-order cosine is blind to curvature-mediated interference (orthogonal-but-damaging updates, TEAM-G non-decisive attack); probe telemetry closes the loop on REALIZED forgetting regardless of the conflict model, so damage is measured even when the cosine misses it; residual risk registered.
- **initialization_sensitivity**: Low: n_0 = b_new/2 mid-range; gain arms cover damping to aggressive; anchors initialized from first-task data; bandit uniform.
- **numerical_stability**: eps_c floor in cosine denominator; |exp argument| <= 4 so log-dosage steps bounded; integrator clamps; gradients are means over batches.
- **noise_sensitivity**: c_t noise O(1/m_s) handled by EMA (alpha_c = 0.1); probe rewards noisy and episodic — EXP3 importance weighting; anchor subsample bias (registered) bounded by stratified refit sampling.

### 8. Computational analysis
- **per_step_cost**: fwd+bwd on b_new = 128 (new batch) + fwd+bwd on m_s = 16 anchors + fwd+bwd on n_t <= 128 replay samples + cosine O(W) + controller O(G) + EMA O(1); per probe event (every N_probe = 500 steps): b_probe = 256 fwd+bwd; per refit (every N_refit = 2000): O(m d_in) coreset selection. Amortized telemetry cost O(b_probe W / N_probe) per step — the item TEAM-G flagged unbudgeted, now budgeted.
- **hidden_operations**: all counted: second backward (anchor set) per step; replay-batch backward when dosed; probe batch for telemetry; bandit update O(25); anchor refit. Registry's 'one extra gradient on a small anchor set' corrected per TEAM-H: the anchor gradient is a full-network backward per anchor example.
- **baseline_comparison**: vs conventional SGD on the same MLP (784-256-256-10, W ~= 269k): baseline = 1 fwd + 1 bwd on 128 per step; candidate ~= 1.3-2.0x (TEAM-H) at full dosage. vs fixed-size replay baseline (same extra samples, no controller): ~= 1.1-1.3x — the marginal cost is the anchor gradient plus controller.
- **fairness_caveat**: fair only at matched new-task accuracy: the candidate buys lower forgetting at equal new-task steps, so the fair axes are (new-task acc, forgetting) at matched wall-clock. If the fixed-replay baseline is handed the same total compute as extra replay samples, the gap narrows to the anchor-gradient overhead; probe frequency must be identical across arms.

**TEAM-H independent derivation:** forward=Batch forward O(W); conflict c_t needs g_new (backward on the batch) AND g_mem (forward+backward on the anchor set) EVERY step; cosine O(W); controller O(1).; update=Dosage n_t update O(1); training step applies n_t replay samples: forward+backward on the replay batch (the anti-forgetting machinery itself); anchor refit every N steps O(anchor).; backward_required=Yes — TWO backward passes per step minimum (new batch + anchor set) plus the replay-batch backward when dosed. The registry's 'one extra gradient on a small anchor set' is honest, but the per-step total is strictly above baseline.; memory traffic=Dominant: two gradient buffers O(2W) per step + anchor-set reads O(W_anchor) + replay reads.; persistent=Weights O(W) + anchor set O(W_anchor).; temporary=Two gradient buffers O(2W); conflict scalars.; inference=Forward only; controller inactive — verified.; scaling dominant term=W_anchor gradient per step; replay dosage n_t; anchor refits every N steps..

### 9. Scaling hypothesis
- **sequence_length**: unbounded task stream; controller state O(G + 25) regardless of T.
- **representation_dimension**: scales with W (network size); anchor gradient cost is m_s full backwards — linear in m_s, independent of W beyond a normal backward.
- **concept_count**: any number of tasks; 25 gain arms fixed; anchor set capped at m = 512.
- **dataset_size**: old-task buffer capped; per-step cost independent of total stream size.
- **memory_capacity**: O(W + m d_in + G + 25) persistent; O(2W) temporary gradient buffers — the two-buffer traffic TEAM-H flags is real and counted.

### 10. Minimal falsification experiment
- **task**: five-task continual benchmark (split + permutation MNIST).
- **dataset_generation**: disjoint digit splits with two label-permutation tasks; 5 seeds.
- **model_size**: MLP 784-256-256-10, W ~= 269k.
- **baselines**: plain SGD; fixed replay ratio swept to its best at matched wall-clock; EWC reference; controller with frozen random gains (gain-bandit ablation).
- **seeds**: 5.
- **compute_measurement**: MACs and wall-clock per step logged; probe and refit costs included.
- **quality_measurement**: mean accuracy drop over all seen tasks after the final task; final-task accuracy; n_t trace vs measured conflict.
- **failure_threshold**: controller must cut mean forgetting >= 20% relative vs fixed-replay-at-matched-compute on >= 4/5 seeds at equal new-task accuracy, else feedback dosage control is disconfirmed.
- **null_expectation**: if dosage feedback is worthless, the controller matches fixed replay in forgetting and compute within seed noise, and the gain bandit shows no preference structure.

### 11. Prior-art differentiation
**Closest existing equation/algorithm:** GEM (Chaudhry et al., 2019, high confidence): projected gradient satisfying per-memory margin constraints via a QP; A-GEM (Chaudhry et al., 2019, high): average-margin projection with a fixed replay budget; PCGrad (Yu et al., 2020, high): pairwise gradient projection.

**Side-by-side:** all three modify the update VECTOR itself (projection/surgery); this rule never touches the gradient — it modulates the replay sample count via n_{t+1} = clip(n_t exp(kappa(c_t - c*))), a scalar closed loop over batch composition with gains learned from forgetting telemetry, which none of the three has; A-GEM's budget is fixed, not controlled.

**Exact new interaction:** closed-loop replay-dosage control with telemetry-learned gains and integrator-driven anchor refits; none found among the named methods.

**TEAM-F2 label:** COMBINATION (3 retrieved sources — see PRIOR_ART_VERIFICATION_EXPANSION.md)

### 12. Verdict
**DEV: READY_FOR_PROTOTYPE → TEAM-L FINAL: READY_FOR_PROTOTYPE**

TEAM-G verdict SURVIVES: the control law is bounded and stable by construction, signals accessible. Development budgets the previously unbudgeted telemetry probes and registers the bandit, integrator role, anchor refit and step normalization — every gap closed without touching the mechanism identity. Cost is honestly 1.1-2.0x over SGD baselines (TEAM-H); the purchase is regulated forgetting, and the registered falsification test decides it.


---

## 22. IDEA-0404 — Transfer-Criterion Schema Grammar Composition

*Domain: Concept formation and compositional learning · Source: registry · prov_id: TEAM09B-08 · Lead weighted score: 3.45*

| Reviewer | Outcome |
|---|---|
| DEV verdict | READY_FOR_PROTOTYPE |
| **TEAM-L final** | **READY_FOR_PROTOTYPE** — Multiplicity-corrected LCB + under-guard validation close the winner's curse; decisive +0.1 held-out delta vs return-gated admission; admission rate under conservative bounds is make-or-break. |
| TEAM-G adversary | NEEDS_REVISION — NEEDS_REVISION. (1) Add multiplicity-aware admission bounds (Hoeffding/Bernstein per candidate with correction across the C candidates per batch): the registered bare-delta test ad |
| TEAM-H cost | DISADVANTAGE (1.3-2.0 (RL baseline + C x H validation rollouts per batch + mining; the purchased good is compositional generalization, not per-step compute)) |
| TEAM-F2 prior art | COMBINATION — Compositional Transfer in Hierarchical Reinforcement Learning (Wulfmeier et al., RSS 2020, retrieved): composes hierarch |

### 1. Formal definition
- **state**: option set O = {o_i} with inherited RL parameters theta_o (untouched by the grammar layer); grammar G_scr = {S = (o1, o2, gamma_S, L_S, pi_S)}: operands o1, o2 in O union G_scr (recursive — a validated schema may be an operand); guard gamma_S = conjunction of banded feature conditions (feature f_j in R with band [l_j, u_j]); ledger L_S = (n_S in N, r_hat_S in R, s2_S in R_+) deployment success statistics; usage prior pi_S in R.
- **inputs**: state stream s_t in R^F (F guard features, tens); option co-activation logs (which options fired at s_t and outcomes); rollout outcomes on demand.
- **outputs**: action = composed schema execution (operand o1 then o2 as one unit) when a guard matches, else primitive option; admission/demotion/eviction events.
- **parameters**: admission delta delta_adm in R_+ (return units); rollouts per candidate n_val = 8; min under-guard held-out contexts n_min = 64; family-wise false-admission rate alpha_0 = 0.05; band margin mu_b = 1.0 (in feature std units sigma_j); mining binomial level 0.01; demotion window W_dem = 32; grammar cap G_max = 200; prior rate eta_pi = 0.01.
- **memory**: persistent: productions + guards + ledgers + priors O(G_max * (guard + ledger)); option params inherited. temporary: pending-candidate set, validation rollout buffers O(H) per candidate (H = rollout horizon).
- **learning_variables**: guards (banded conjunctions), ledgers, usage priors, grammar structure (admissions/demotions/evictions).
- **update_variables**: co-activation counts; pending set; ledger triples; pi_S; |G_scr|.
- **domains**: guards over R^F with banded thresholds in feature units; success metrics and returns in environment reward units; delta_adm > 0; ledgers are integer or real statistics with registered windows.

### 2. Mathematical learning rule
**Update equations:**
- `Mining [DEVELOPED: 'above-chance success' made a registered test]: pair (o1, o2) with co-firing count n_pair(K) above the independence chance level (binomial tail p < 0.01 under co-firing rates q1 q2) across context set K (the states where the pair fired) gives candidate S = (o1, o2).`
- `Guard fit [G-PATCH APPLIED: guards fitted BEFORE validation, per TEAM-G's regime-mismatch finding; solver registered]: gamma_S = greedy minimal banded conjunction covering all of K with stream coverage mass >= n_min; per feature band [min_K f_j - mu_b sigma_j, max_K f_j + mu_b sigma_j]; greedy adds the condition covering the most uncovered K-states per feature; cost O(|features| |K|); minimality = fewest features.`
- `Validation set [G-PATCH APPLIED: validation runs UNDER the deployed guard]: K' = held-out stream states with gamma_S(s) = 1, disjoint from K, collected until |K'| >= n_min; the candidate is parked in the pending set until then.`
- `Paired validation [DEVELOPED: pairing and counts registered]: for each s in K', n_val = 8 paired seeded rollouts of S (execute o1 then o2) vs the best single operand; delta_hat_S = mean paired success delta, s_hat_S = sample std.`
- `Admission [G-PATCH APPLIED: multiplicity-corrected LCB replaces the registered bare-delta test that admits lucky schemas at rate proportional to candidate count C]: admit iff delta_hat_S - z_{alpha_m} s_hat_S sqrt(2/n_val) >= delta_adm, family size m = C B (C candidates per batch, B batches per mining sweep), alpha_m = alpha_0/m, z the standard normal quantile — union bound caps family-wise false admission at alpha_0.`
- `Ledger [DEVELOPED: Welford running stats]: per deployment L_S <- (n_S + 1, r_hat_S + (r - r_hat_S)/n_S, s2_S Welford update); demotion iff r_hat_S - z_{0.95} sqrt(s2_S / n_S) < 0 over window W_dem = 32 — post-admission quality control.`
- `Usage prior [DEVELOPED: registered sketch 'P(S|state) updated by eta(return - baseline)' made executable]: pi_S <- pi_S + eta_pi (r - b_bar_state), b_bar_state = mean return of all guard-matching schemas at s; used ONLY for arbitration tie-breaks.`
- `Arbitration and eviction [DEVELOPED]: among guard-matching schemas execute the one with highest ledger LCB; ties by pi_S, then by composition depth (deeper = more specific); if |G_scr| > G_max evict the min-stale-ledger schema.`

**Term-by-term:**
- Eq1: the chance model kills noise pairs before any rollout cost is spent; K records where the pair co-fired.
- Eq2: bands (mu_b sigma_j margins) stop minimal guards from degenerating to the exact K slice — the coverage-mass constraint guarantees validation material exists inside the deployed guard.
- Eq3: the TEAM-G decisive fix — transfer evidence is collected where the schema will actually be allowed to act.
- Eq4: paired seeds cut rollout variance; the comparator is the best single operand (registered criterion).
- Eq5: the TEAM-G decisive fix — the winner's curse (max over C noisy deltas) is bounded by Bonferroni/union allocation alpha_0/(CB); admits are conservative by construction.
- Eq6: deployment keeps auditing the schema; a lucky survivor decays out via its own ledger LCB.
- Eq7: the prior is a tie-break statistic with a defined baseline, not a free-floating 'usage prior'.
- Eq8: caps matching cost O(|G_scr|) at inference and keeps the grammar finite.

**Observable:** co-activation counts, stream features s_t, rollout outcomes (paired, seeded), deployment returns r.

**Learned:** guards (structure), ledgers (parametric statistics), usage priors, grammar membership — the grammar layer learns; option policies are inherited and untouched.

### 3. Step-by-step learning algorithm
```text
1. log co-activations O(1) per step; when a pair passes the binomial test, mine the candidate and fit its banded guard (greedy, coverage-constrained).
2. park candidate in the pending set; collect guard-matching held-out contexts until n_min.
3. run n_val paired seeded rollouts (schema vs best single operand) on K'.
4. apply multiplicity-corrected LCB admission; admitted -> grammar; rejected -> discard (ledger-free).
5. at decision time: match state against guards O(|G_scr|); execute the winning schema as one unit; fallback to primitive options.
6. update ledgers and priors per deployment; demote by ledger LCB; evict at cap.
```
**On each training example:** base options train by inherited standard RL (the dominant, baseline-equal cost); the grammar layer adds O(1) logging plus event-gated validation rollouts when pending candidates exist.

**Changes:** grammar structure (admission/demotion/eviction), ledgers, priors; guards refit only at mining events.

**Unchanged:** option policies and their RL training; inference shape (guard match -> execute unit); no gradient flows through the grammar layer (verified: admission is a measured rollout comparison).

### 4. Knowledge acquisition
A trajectory first feeds co-activation counting: when an option pair co-fires above chance across a context set K, a candidate production is mined and a banded guard is fitted to cover K while guaranteeing held-out coverage mass. The candidate is parked until its guard accumulates n_min guard-matching held-out contexts; paired seeded rollouts then compare the composed sequence against the best single operand on identical contexts. Admission requires a multiplicity-corrected lower confidence bound to exceed delta_adm, so luck cannot scale with the candidate count. Admitted schemas join the grammar and re-enter mining as operands, so experience compounds into larger guarded compositions.

### 5. Retention
The grammar persists: productions, banded guards, success ledgers, usage priors — small, symbolic, gradient-free. Option parameters are untouched by the grammar layer. Ledgers keep per-schema deployment statistics, so retention is auditable: a schema keeps firing only while its under-guard success lower bound holds; demotion disables firing without erasing evidence. Guards persist as feature-band conditions; eviction occurs only at the size cap, pruned by ledger value. Rollout buffers and pending candidates are temporary.

### 6. Generalization
Generalization is manufactured at admission: a schema is stored only if it beat single options on guard-matching contexts disjoint from the mining set, so guard firing in a new state predicts success rather than replaying memorized trajectories. Recursion lets validated compositions become operands of further candidates, so coverage grows from validated parts. Synthetic_example: grid-world of rooms joined by doors; options corridor-follow and door-open learned in rooms A-B; candidate corridor->door mined there must beat either option alone in unseen rooms C-D matching the guard; observable: positive paired success delta in C-D and zero-shot success in room E.

**Synthetic example:** Door-corridor grid-world above; the admission gate itself is the generalization test, run before storage.

### 7. Learning stability
- **convergence**: ARGUED. Admission is conservative (union-bound LCB: family-wise false admission <= alpha_0 = 0.05 per sweep under rollout independence); grammar growth is capped (G_max) with value-ordered eviction; ledger LCB demotion prunes lucky survivors; no optimality claim for the grammar — the argument covers admission stability, not the inherited option RL.
- **oscillation_divergence**: adopt/demote thrash prevented by asymmetric thresholds: demotion needs the ledger LCB to go negative over 32 deployments, strictly harder than staying admitted [DEVELOPED]; option-training oscillation is the baseline's own.
- **catastrophic_interference**: none by construction: the grammar layer is symbolic and gradient-free; overlapping guards arbitrated deterministically (ledger LCB, prior, depth); option-level interference is inherited from the RL baseline.
- **initialization_sensitivity**: depends on base option competence (inherited); the mining binomial level 0.01 prevents noise candidates from ever reaching expensive validation.
- **numerical_stability**: Welford running variance; count bounds; no unguarded divisions (n_S >= 1 at update by construction).
- **noise_sensitivity**: rollout noise handled by n_val = 8 paired seeds + LCB; band margin mu_b trades guard coverage vs specificity; conservative bounds mean low admission rates in high-noise domains — a registered empirical risk, covered by the falsification test.

### 8. Computational analysis
- **per_step_cost**: inherited RL step (dominant, baseline-equal); logging O(1); mining test O(1) on counts; guard fit O(|features| |K|) per mined candidate (event-gated); validation C H environment rollouts per batch when pending candidates exist — the real cost TEAM-H flagged, budgeted here; decision-time guard matching O(|G_scr|) <= O(G_max).
- **hidden_operations**: all counted: validation rollouts are environment interactions, not MACs; paired seeding doubles bookkeeping; pending-set storage; guard-fit greedy passes; eviction sweep O(G_max).
- **baseline_comparison**: vs base options trained by standard RL with no grammar machinery (same environment stream, no validation rollouts, no mining): candidate ~= 1.3-2.0x in environment steps (TEAM-H) — the purchased good is compositional generalization, not per-step compute.
- **fairness_caveat**: fair only if the baseline receives the same extra environment interactions as its own exploration budget; if the baseline spends C H steps on epsilon-greedy exploration it may find compositions implicitly — the honest comparison is then sample-allocation efficiency, not raw capability.

**TEAM-H independent derivation:** forward=Option RL training inherited (environment steps + policy fwd/bwd — the dominant baseline cost); candidate mining from logs O(1) counting; guard matching O(|G|) at decision time.; update=Validation: O(C) candidate productions per batch, EACH costing a full rollout of horizon H on held-out contexts — REAL environment rollouts, the hidden per-step cost; admission test = composed-vs-best-single comparison (2 rollouts x H); guard learning = minimal-conjunction cover, greedy O(|K| * features); usage-prior update O(1).; backward_required=None through the grammar layer (verified — admission is a measured rollout comparison); the base options inherit standard RL backprop (baseline cost).; memory traffic=Dominant: validation rollout buffers O(H) per candidate; experience logs; guards O(|G|).; persistent=Productions + guards + success ledgers O(#schemas) + option params (inherited).; temporary=Validation rollout buffers O(H).; inference=O(|G|) guard match + composed schema executed as one unit — genuine inference saving vs executing o1 then o2 separately (modest).; scaling dominant term=C x H validation rollouts per batch dominate; #schemas growth; guard matching |G| at inference..

### 9. Scaling hypothesis
- **sequence_length**: rollout horizon H per validation; option episodes inherited; stream length unbounded with O(1) logging per step.
- **representation_dimension**: F guard features (tens); grammar capped at G_max = 200 productions; guard size (features per conjunction) minimal by construction.
- **concept_count**: schemas <= 200; operands recursive so composition depth is bounded only by the cap; option count inherited (6 in the falsifier).
- **dataset_size**: admission needs n_min * n_val = 512 held-out under-guard contexts per candidate; mining sets K bounded by the co-firing window.
- **memory_capacity**: O(G_max (guard + ledger)) persistent + option params; temporary buffers O(H) per validating candidate.

### 10. Minimal falsification experiment
- **task**: 8-room grid-world where success requires two-option sequences (corridor -> door); train on 4 rooms, test on 4 held-out rooms.
- **dataset_generation**: procedural room layouts, randomized door positions per episode; 10 seeds.
- **model_size**: 6 options, tabular/linear policies (~5k params each); grammar cap 200.
- **baselines**: flat Q-learning; options with return-gated chaining (no transfer test) — the critical ablation; random admission (sanity); plain options.
- **seeds**: 10.
- **compute_measurement**: environment steps to criterion plus validation-rollout count, logged separately.
- **quality_measurement**: held-out-room success, steps-to-success, precision of admitted schemas (re-tested post hoc on fresh rooms).
- **failure_threshold**: admitted schemas must show >= +0.1 mean paired success delta on held-out rooms and beat return-gated admission, else the transfer criterion is not predictive and the mechanism fails.
- **null_expectation**: without a real transfer signal, LCB admission admits near-nothing and performance collapses to plain options; lucky schemas show as low post-hoc precision.

### 11. Prior-art differentiation
**Closest existing equation/algorithm:** skill chaining (Bacon et al., 2017, high confidence): admit a new option when its value improves on the source-task distribution; options framework with initiation sets (Sutton, Precup and Singh, 1999, high); hierarchical-DQN (Kulkarni et al., 2016, medium).

**Side-by-side:** chaining and option-growth admit structure by IN-distribution return gains; this rule admits by an out-of-mining-context, multiplicity-corrected transfer delta measured under the deployed guard, with ledger-based demotion — the admission statistic, not the option, is the learned object; guards here are coverage-constrained banded conjunctions, not value-derived initiation sets.

**Exact new interaction:** guarded production admitted by held-out transfer LCB and audited in deployment by its own ledger; none found in the named hierarchies.

**TEAM-F2 label:** COMBINATION (3 retrieved sources — see PRIOR_ART_VERIFICATION_EXPANSION.md)

### 12. Verdict
**DEV: READY_FOR_PROTOTYPE → TEAM-L FINAL: READY_FOR_PROTOTYPE**

Both TEAM-G decisive findings are repaired within identity by registered patches: multiplicity-corrected LCB admission and validation under the deployed, coverage-constrained guard [G-PATCH APPLIED x2]; the set-cover solver, arbitration, pairing and eviction are registered [DEVELOPED]. All hidden costs (C H rollouts) are budgeted; the residual risk — admission rate under conservative bounds — is empirical and decided by the registered falsification test.


---

## 23. IDEA-0457 — Cell-Lineage Differentiation Tree

*Domain: Unconventional directions · Source: registry · prov_id: TEAM10C-06 · Lead weighted score: 3.45*

| Reviewer | Outcome |
|---|---|
| DEV verdict | READY_FOR_PROTOTYPE |
| **TEAM-L final** | **READY_FOR_PROTOTYPE** — Whole-neuron commitment + frozen upstream closure fix functional coherence; decisive 5% few-shot vs independent heads without trailing flat MLP > 2%; early-commitment irreversibility is the registered bet. |
| TEAM-G adversary | NEEDS_REVISION — NEEDS_REVISION. theta_uL = theta_u ⊙ m_L with flat masks can inherit dead parameters (upstream zeroed) and drop live ones (needed downstream): the registered masking algebra does n |
| TEAM-H cost | ADVANTAGE (0.3-0.6 (~ W_leaf/W_total + routing + monitors; contingent on masked-only training actually converging — a quality risk)) |
| TEAM-F2 prior art | KNOWN_VARIANT — Growing Hierarchical Tree SOM (Forti & Foresti 2006, retrieved): an unsupervised neural tree that grows by splitting nod |

### 1. Formal definition
- **state**: binary lineage tree; node u: program theta_u in R^{W_p} (leaf-block parameters, e.g. MLP block W_p ~= 50k), commit mask c_u in {0,1}^{W_p} constant on whole-neuron subgraphs [G-PATCH APPLIED: dependency-aware masks], frozen-support mask f_u in {0,1}^{W_p} (upstream closure of c_u, values frozen at division), routing statistics: EMA centroids mu_{u,1}, mu_{u,2} in R^{d_rout} (d_rout <= d_in routing-feature dim), per-cluster RMS sigma_{u,1}, sigma_{u,2} in R, residual monitor: EMA mean m_r,u and variance s2_r,u in R (squared-error units), routed count n_u in N.
- **inputs**: stream (x_t, y_t) in R^d x R^{d_out}; routing features r_t = phi(x_t) in R^{d_rout} (phi = first-layer projection [DEVELOPED]).
- **outputs**: prediction y_hat_t = blend of leaf and parent outputs; division events.
- **parameters**: division thresholds s2_th (squared error; set at 75th percentile of root residual variance [DEVELOPED]), separation threshold s_min, min routed samples n_min_div = 256, leaf learning rate eta, blend range s_max = 2 s_min, routing margin eps_rout = 0.05 sigma, depth cap D_max, centroid EMA equivalent to running mean by count n_{u,j}.
- **memory**: persistent: structure-shared storage — root program O(W_p) + committed-slice deltas sum_u |c_u| + masks/centroids O(nodes (W_p bits + d_rout)); worst case O(W_p D_max), no per-node full copies [DEVELOPED: answers TEAM-H's mask-overlap inflation flag]. temporary: per-path residual monitors O(depth d_rout).
- **learning_variables**: committed-slice parameters (per leaf), EMA centroids/cluster RMS/residual statistics; commit masks are FIXED at division.
- **update_variables**: theta committed slices (masked SGD), routing EMAs, division events.
- **domains**: c_u, f_u in {0,1}^{W_p} with c_u constant on neuron groups; theta in R^{W_p}; centroids in R^{d_rout}; s2_r,u >= 0; s_u >= 0.

### 2. Mathematical learning rule
**Update equations:**
- `Routing [DEVELOPED: registered 'descend by cluster distance' made executable]: at internal node u descend to child argmin_{j in {1,2}} ||r_t - mu_{u,j}||_2, r_t in R^{d_rout}; margin hysteresis eps_rout: stay on the previous child unless the other is better by eps_rout.`
- `Streaming two-means [DEVELOPED: the registered 'cluster_silhouette' is given a registered procedure]: per routed example, nearest centroid mu_{u,j} <- mu_{u,j} + (r_t - mu_{u,j})/n_{u,j}; per-cluster RMS sigma_{u,j} by count-weighted EMA of ||r_t - mu_{u,j}||^2; separation statistic s_u = ||mu_{u,1} - mu_{u,2}||_2 / (sigma_{u,1} + sigma_{u,2} + eps_s), eps_s = 1e-8.`
- `Division trigger [DEVELOPED: registered trigger made executable]: fire iff n_u >= n_min_div AND s2_r,u > s2_th AND s_u > s_min, where s2_r,u is the count-weighted EMA variance of the leaf residual e_t = ||y_t - y_hat_t||_2^2 (squared-error units).`
- `Division inheritance [G-PATCH APPLIED: dependency-aware masks replace the registered flat elementwise masks theta_uL = theta_u * m_L, which inherit dead parameters and drop live ones]: partition the parent block's neurons into complementary whole-neuron sets (N_L, N_R), N_L intersect N_R = empty, by two-means on accumulated neuron activation statistics; child c in {L,R}: theta_c = theta_u (structure-shared), commit mask c_c = whole-neuron indicator of N_c (incoming row i of W_in + outgoing column i of W_out + bias move together), frozen support f_c = upstream closure of N_c held at parent values; m_L + m_R >= 1 holds on the active slice (strict partition gives = 1, which also closes TEAM-H's overlap-inflation flag).`
- `Refinement [registered sketch kept, cost corrected per TEAM-H]: theta_c <- theta_c - eta * g_c * c_c on routed data only, g_c = grad_{theta_c} l(y, y_leaf) — leaf-LOCAL backward through the leaf block, O(2 W_p) MACs, counted; no global backward pass.`
- `Inference blend [DEVELOPED: registered prose 'optionally blended with parent outputs' made an equation]: y_hat = lambda * y_leaf + (1 - lambda) * y_parent, lambda = clip((s_u - s_min)/(s_max - s_min), 0, 1).`
- `Grandchild division: partitions the child's committed slice only (irreversible narrowing down the lineage); depth capped at D_max.`

**Term-by-term:**
- Eq1: descent by centroid distance with hysteresis to stop boundary flapping; O(depth d_rout) per example.
- Eq2: count-weighted online Lloyd updates give the registered cluster statistics at O(d_rout) per example; the separation statistic is a silhouette-type proxy computable from EMAs alone (no O(cluster^2 d) pass).
- Eq3: all three conditions are observable from routed data; n_min_div prevents premature commitment on thin evidence; s2_th calibrated from root residuals.
- Eq4: the TEAM-G decisive fix — a child's committed neurons arrive with their incoming weights (whole-neuron groups), so no kept parameter reads a dead upstream input; the frozen closure keeps the rest of the program functionally valid at parent values; sibling commit masks are complementary, satisfying the registered m_L + m_R >= 1.
- Eq5: masked SGD on a fixed slice is ordinary SGD — stable under eta * lambda_max < 2; the local backward is real and budgeted (registry's 'no global backward' is literally true, not zero-cost).
- Eq6: confidence from the separation margin; weak cluster match leans on the frozen ancestor — the registered interpolation between specializations.
- Eq7: commitment narrows monotonically down each lineage; ancestors never re-open.

**Observable:** routed inputs r_t and x_t, leaf residuals e_t, predictions y_leaf, y_parent, neuron activation statistics (accumulated locally).

**Learned:** committed-slice parameters per leaf, EMA routing statistics and residual monitors, the tree structure itself (division events) — masks never learn after division.

### 3. Step-by-step learning algorithm
```text
1. route x_t down the tree by centroid distance (O(depth d_rout)) to a leaf.
2. leaf forward O(W_p); optional parent blend (Eq6) -> y_hat.
3. masked local step on the leaf's committed slice: theta <- theta - eta g * c_leaf (local bwd O(2 W_p)).
4. update leaf EMAs: centroids, cluster RMS, residual mean/variance, routed count (O(d_rout + d_out)).
5. division test from EMAs (O(1)); accumulate neuron activation statistics per routed step (O(W_p), event-gated use).
6. on fire: two-means-partition neurons, instantiate children (masks O(W_p) bits; values structure-shared), reset child monitors; freeze parent.
```
**On each training example:** one routed leaf-local masked step + EMA updates; division events are bursty O(W_p) mask/partition operations.

**Changes:** leaf committed parameters, EMA statistics, occasionally structure (division).

**Unchanged:** root and ancestor frozen values (bit-exact via frozen closure), mask identities after division, the absence of any global optimizer or global backward pass.

### 4. Knowledge acquisition
A routed example updates only its leaf's committed neurons — whole-neuron groups (incoming row, outgoing column, bias) so no kept parameter reads a dead input [G-PATCH APPLIED: dependency-aware masks]. The same example updates the leaf's streaming two-means centroids and residual statistics. When residual variance stays high while routed inputs separate into two well-separated clusters, the unit divides: children inherit the full parent program, commit complementary neuron sets, and refine only those slices on their routed data. Divisions are one-way; the example's legacy is committed-parameter drift plus updated routing statistics.

### 5. Retention
The lineage tree persists: commitment masks, frozen ancestor values (structure-shared, not copied), committed-slice parameters, EMA centroids and residual monitors. Ancestor programs survive bit-exact through the frozen closure, so ancestral competence stays addressable at every level, and the tree doubles as the taxonomy of specializations. Storage grows by committed deltas only: O(W_p * depth) worst case, typically far less — no per-node full copies. Only routed leaves train; division freezes the parent permanently.

### 6. Generalization
Unfamiliar inputs descend by centroid distance to a leaf; the separation-confidence blend leans on the frozen ancestor when the leaf's cluster match is weak, interpolating inherited general competence and committed specialization. Because children refine inherited programs rather than random new parameters, near-new inputs receive functionally coherent outputs. Synthetic_example: 20-class stream as 4 coarse groups then 5 subclasses each; observable: subclass arrivals trigger divisions; leaf accuracy on new subclasses beats equal-parameter independent heads; the ancestor blend yields above-chance accuracy on inputs between learned clusters.

**Synthetic example:** Two-phase 20-class stream above; observables are division timing, few-shot subclass accuracy, and blend accuracy on interpolated inputs.

### 7. Learning stability
- **convergence**: ARGUED. Fixed-mask leaf SGD on a fixed routed slice is standard SGD (stable for eta * lambda_max < 2); count-weighted EMA statistics converge a.s. under stationary routing; the division process terminates when no leaf exceeds s2_th or D_max is hit. No global proof; the growth process is the argued part.
- **oscillation_divergence**: routing flapping at child boundaries stopped by margin hysteresis eps_rout [DEVELOPED]; division thrash prevented by n_min_div and one-way commitment (a division can never be undone); depth cap D_max bounds growth.
- **catastrophic_interference**: by construction: leaves train disjoint routed data on disjoint committed slices; the shared frozen support never moves, so no cross-leaf weight interference. Early wrong commitments are irreversible (registered) — that is the mechanism's bet; the blend limits downstream damage.
- **initialization_sensitivity**: root program quality dominates (children inherit it); s2_th needs calibration — set from root residual quantiles [DEVELOPED]; separation thresholds s_min moderate (0.5-1.0).
- **numerical_stability**: EMA updates bounded; count-weighted means; eps_s and eps_rout floors; mask indexing exact; no exponentials.
- **noise_sensitivity**: the separation statistic is noise-sensitive at low n_u — guarded by n_min_div = 256 and RMS normalization; routing-statistic drift under shift is absorbed by leaf EMA adaptation and, when residuals rise, by new divisions (registered failure mode, partially self-correcting).

### 8. Computational analysis
- **per_step_cost**: routing O(depth d_rout); leaf fwd O(W_p); leaf-local bwd O(2 W_p) on routed data only; EMA updates O(d_rout + d_out); neuron-activation accumulation O(W_p) per routed step (event-gated); division events bursty O(W_p) partition + mask ops.
- **hidden_operations**: all counted: the leaf-local backward is real (registry's 'no global backward' holds literally; TEAM-H's partial overturn accepted and budgeted); neuron-activation statistics for the partition; structure-shared storage adds O(1) mask indirection per parameter access; monitors are maintained path-only (O(depth d_rout)), not globally — resolving TEAM-H's unspecified O(nodes d) risk.
- **baseline_comparison**: vs a flat network of the same total parameters (W_total = sum of leaf blocks, <= 400k) trained by SGD/backprop (1 fwd + 1 bwd over W_total per step, ~6 W_total MACs): candidate ~= (3 W_p + routing)/6 W_total ~= 0.3-0.6x per step (TEAM-H), improving as the tree grows.
- **fairness_caveat**: unfair if the baseline lacks the tree's growing-capacity schedule; fair axes are accuracy at matched params AND matched compute. Honest adverse baseline: a diagonal-statistics growing tree (the cheaper conventional cluster baseline) runs O(d)/step and would beat this mechanism ~d-fold on compute — the mechanism must win on quality, not cost, against that baseline.

**TEAM-H independent derivation:** forward=Routing O(depth) via cluster statistics; leaf program forward O(W_leaf); optional parent blend.; update=Children refine the masked slice: theta_uL -= eta*masked_grad — leaf-LOCAL BACKPROP through the leaf program O(2 x W_leaf) on routed data only (the sketch's own masked_grad; registry's 'no global backward pass' is literally true but a local backward is NOT zero — PARTIALLY OVERTURNED); residual monitors O(d) along the routed path per step (if maintained at ALL nodes: O(nodes*d) — flagged, unspecified); silhouette check O(cluster^2 * d) per division test (periodic); division = masked copies O(W_slice).; backward_required=Yes — leaf-local masked backprop (per trained leaf); no global backward.; memory traffic=Dominant: routed leaf params read/write O(W_leaf) per step — a shrinking fraction of W_total as the tree grows; routing stats O(depth); division copies O(W_slice).; persistent=Nodes with masks + stats: worst case O(N*d) with mask overlap >= 1 — overlapping commitments can inflate storage ABOVE a flat model (flagged).; temporary=Per-node residual monitors O(depth*d) along the path (O(nodes*d) if global — unspecified).; inference=Descend O(depth) + leaf forward O(W_leaf) — genuine sparse inference.; scaling dominant term=Per-step cost tracks the routed leaf; tree depth grows log-wise; mask overlap inflates persistent memory; division events O(W_slice) bursty..

### 9. Scaling hypothesis
- **sequence_length**: unbounded stream; per-example cost bounded by depth and W_p.
- **representation_dimension**: W_p fixed per block (50k in falsifier); d_rout <= d_in; tree grows nodes, depth <= D_max.
- **concept_count**: leaves grow with input variety (worst case linear in variety — registered); depth capped; nodes <= 2^D_max.
- **dataset_size**: unbounded; per-leaf monitors O(1); division needs n_min_div routed samples.
- **memory_capacity**: O(W_p + sum_u |c_u| + nodes d_rout) persistent (structure-shared) <= O(W_p D_max) worst case — TEAM-H's inflation flag answered with a hard bound instead of O(N d).

### 10. Minimal falsification experiment
- **task**: streamed 20-class classification, 4 super-classes x 5 subclasses arriving in two phases.
- **dataset_generation**: synthetic Gaussian hierarchy (shared parent means, subclass offsets) plus a CIFAR-100 coarse/fine variant; 10 seeds.
- **model_size**: tree of MLP blocks, W_p ~= 50k, W_total <= 400k cap.
- **baselines**: equal-parameter flat MLP (SGD); independent per-class heads at equal params; diagonal-statistics growing tree (cheaper conventional alternative).
- **seeds**: 10.
- **compute_measurement**: MACs per example and persistent bytes, logged.
- **quality_measurement**: streaming accuracy; few-shot subclass accuracy after arrival; blend accuracy on interpolated inputs; division count vs depth cap.
- **failure_threshold**: tree must beat independent heads by >= 5% few-shot subclass accuracy without trailing the flat MLP by > 2%, else inherited-commitment specialization fails.
- **null_expectation**: with worthless commitment, the tree ~= independent heads plus routing overhead, and blend accuracy shows no interpolation benefit.

### 11. Prior-art differentiation
**Closest existing equation/algorithm:** Cascade-Correlation (Fahlman and Lebiere, 1990, high confidence): install new units driven by global residual error, freeze candidate inputs; Growing Neural Gas (Fritzke, 1995, high): insert nodes at measured error; Random Forests (Breiman, 2001, high): tree taxonomy by splits.

**Side-by-side:** cascade installs NEW randomly-connected units and freezes inputs; here children inherit the parent's TRAINED program under complementary whole-neuron commitment masks and refine only the committed slice, with the same tree serving as router and taxonomy — inheritance-with-commitment, absent in all three.

**Exact new interaction:** irreversible committed-slice inheritance with a frozen ancestor chain doubling as the routing structure; none found among the three.

**TEAM-F2 label:** KNOWN_VARIANT (2 retrieved sources — see PRIOR_ART_VERIFICATION_EXPANSION.md)

### 12. Verdict
**DEV: READY_FOR_PROTOTYPE → TEAM-L FINAL: READY_FOR_PROTOTYPE**

TEAM-G's decisive flaw (flat elementwise masks break functional coherence) is repaired within identity by whole-neuron commitment with frozen upstream closure [G-PATCH APPLIED]; the unspecified clustering trigger is registered as streaming two-means with a separation statistic, and structure-shared storage bounds memory [DEVELOPED]. Residual risks — irreversible early commitments, routing drift — are the mechanism's registered bets, decided by the falsification test.


---

## 24. SUR-0021 — Interference Pre-Compensation Writes

*Domain: Memory and knowledge acquisition · Source: surplus · prov_id: TEAM03B-27 · Lead weighted score: 3.45*

| Reviewer | Outcome |
|---|---|
| DEV verdict | READY_FOR_PROTOTYPE |
| **TEAM-L final** | **READY_FOR_PROTOTYPE** — Joint Gram solve satisfies the bundle's own tolerance objective; identifiability exact under the closed-form fitter (residual = C_j x_new); decisive drift-budget test; 0.2-0.5x vs rehearsal survives. |
| TEAM-G adversary | NEEDS_REVISION — NEEDS_REVISION. The registered bundle delta_j = -alpha*C_j*x_new is a per-entry (diagonal) solution that cannot satisfy its own joint tolerance objective under dense coupling: comp |
| TEAM-H cost | ADVANTAGE (0.2-0.5 vs rehearsal baseline (~ (d*r + 3k*d)/(k*d*r)); 1.1-1.3 vs the unprotected plain write) |
| TEAM-F2 prior art | POTENTIALLY_DISTINCT — Digital pre-distortion (DPD) in communications engineering (retrieved: Berenguer et al. 2017; Seimiya et al. 2025; Cao/E |

### 1. Formal definition
- **state**: associative store M in R^{v x d} with entries (a_j, y_j): a_j in S^{d-1} unit-norm addresses [DEVELOPED normalization], y_j in R^v payloads; readout(a) = M a in R^v; coupling sketch: learned rows C_hat_j in R^{v x d} for tracked entries only (sparse set; rows store the deviation of true coupling from the linear kernel); pre-write readout snapshots y_hat_j in R^v for audited entries; tolerance eps_t in R_+ (annealed); drift log (capped).
- **inputs**: write stream (a_new, y_new) in S^{d-1} x R^v; downstream loss sensitivity signal s_hat_t in R (EMA of readout-error effect on task loss [DEVELOPED: registered 'tolerance adapts from downstream loss sensitivity' made a registered signal]).
- **outputs**: write bundle: M-update = y_new a_new^T + sum_{j in K_t} delta_j a_j^T — new trace plus k = |K_t| <= k_max = 64 compensation deltas; verification/audit decisions.
- **parameters**: entanglement width k = 16 per write (k_max = 64); ridge lambda engaged when cond(K_t) > kappa_max = 1e3; LMS rate eta_C = 0.01; eps floors 1e-8; probe fraction eps_probe = 0.02; delta-norm cap delta_max; sampled verification s = ceil(k/4) per write; full audit period N_audit = 200 writes; tolerance SA rate eta_eps; footprint floor rho (entries with predicted drift < rho are untracked).
- **memory**: persistent: store O(N v) ... M in R^{v x d} O(v d) parameters plus per-entry payloads; sparse coupling sketch O(nnz) rows; snapshots O(k v). temporary: drift-measurement buffers O(k v), Gram/solve workspace O(k^2 + k v).
- **learning_variables**: coupling rows C_hat_j (learned), tracked-entry membership (promoted/demoted by audits), tolerance eps_t.
- **update_variables**: M (bundle write), C_hat rows (delta-rule correction from residuals), eps_t (scalar SA), K_t selection.
- **domains**: a in unit sphere S^{d-1}; C_hat_j in R^{v x d}; eps_t > 0; delta_j in R^v with ||delta_j|| <= delta_max; k <= k_max.

### 2. Mathematical learning rule
**Update equations:**
- `Footprint [computed, not retrieved]: f_j = C_hat_j x_new in R^v per tracked entry j (x_new = a_new in R^d, the write key vector); K_t = top-k tracked entries by ||f_j||_2 via the sparse sketch.`
- `Address Gram [DEVELOPED: substrate made explicit]: K[i,j] = a_i^T a_j in R computed from stored unit-norm addresses; K[i,i] = 1 — computable per write, never stored as a lookup table.`
- `Joint solve [G-PATCH APPLIED: replaces the registered per-entry rule delta_j = -alpha C_j x_new, which provably fails its own joint tolerance objective under dense coupling (TEAM-G axis 4)]: Delta = -(K + lambda I_k)^{-1} F in R^{k x v}, F stacking f_j row-wise; exact zero-drift solution of D = F_flat + (K tensor I_v) delta_flat = 0 at lambda = 0; cost O(k^3 + k^2 v); lambda > 0 only under ill-conditioning (skip-and-log beyond kappa_max).`
- `Bundle write: M <- M + y_new a_new^T + sum_{j in K_t} delta_j a_j^T.`
- `Drift verification [DEVELOPED: TEAM-H's omitted 2k-readout cost restructured and budgeted]: exact algebraic bookkeeping d_j = y_new (a_new^T a_j) + sum_i (a_j^T a_i) delta_i — an identity on the linear substrate, O(k d); physical re-read of a random s = ceil(k/4) subset per write against cached pre-write snapshots y_hat_j, O(s v d); full audit every N_audit writes.`
- `Coupling update [DEVELOPED: the missing compensator fitter, registered as closed-form delta-rule — gradient-free]: residual r_j = drift_measured,j - (K Delta)_j in R^v; C_hat_j <- C_hat_j + eta_C r_j x_new^T / (||x_new||^2 + eps). Under the closed-form compensator the applied cross-terms give drift_measured,j = (C_j - C_hat_j) x_new + (K Delta)_j, so r_j = C_j x_new exactly — post-compensation residuals are unbiased coupling samples; TEAM-G's identifiability gap is closed by the fitter's linearity, analyzed and registered.`
- `Probe writes [G-PATCH APPLIED: TEAM-G's identifiability repair, retained as unmodeled-dynamics safeguard]: each write is uncompensated with prob eps_probe = 0.02; probe drift measured directly (approx C_j x_new) against the algebraic prediction; the probe's drift is repaired by the standard compensator on the next write (one-step exposure, bounded by delta_max).`
- `Tolerance SA [DEVELOPED]: eps_t <- eps_t exp(-eta_eps (s_hat_t - s_tgt)); delta-norm cap ||delta_j|| <= delta_max bounds third-entry cascade drift <= kappa_max delta_max per write; periodic sampled audit of untracked entries promotes violators into the tracked sketch (cascade control).`

**Term-by-term:**
- Eq1: the learned rows predict each old entry's drift from the write descriptor; top-k selects the compensation set — selection is computed from the sketch, and compensation itself is computed by solving, never retrieved from a stored table (lookup exclusion holds).
- Eq2: the k x k address Gram is the coupling between compensation deltas and old readouts; on the pure linear substrate it is exact and known.
- Eq3: the joint solve inverts the full k x k coupling (K = I + off-diagonal), matching TEAM-G's required form; per-entry deltas are the diagonal-only special case that fails dense coupling.
- Eq4: the registered bundle — new trace plus paired corrective deltas, one rank-1 write each.
- Eq5: on the linear substrate the bundle's effect on any readout is an algebraic identity, so bookkeeping is exact; physical re-reads are a sampled safeguard against unmodeled dynamics, with snapshots replacing before-reads (persistent O(k v), not per-write O(2k) full reads).
- Eq6: residuals are readout-ERROR signals (measured minus predicted), not activity products — the exclusion-clean learning signal; linearity of the compensator makes them unbiased (see Eq6 statement).
- Eq7: probes keep the estimate honest against nonlinearity; cold start C_hat = 0 makes early writes de facto probes — fast, unbiased warm-up [DEVELOPED].
- Eq8: the registered adaptive tolerance, with a cascade budget and audit-promotion loop bounding the registered cascade failure mode.

**Observable:** before/after readouts (cached snapshots + re-reads), addresses and payloads (owned), downstream loss sensitivity s_hat_t, probe drifts.

**Learned:** coupling rows C_hat_j (the learned interference model), tracked-entry membership, tolerance eps_t — no other parameters; inference unchanged.

### 3. Step-by-step learning algorithm
```text
1. per write: compute footprints f_j on tracked entries via the sparse sketch; select K_t = top-k.
2. compute Gram K from stored addresses; solve Delta = -(K + lambda I)^{-1} F (O(k^3 + k^2 v)).
3. write the bundle: new trace + k rank-1 deltas; update algebraic drift bookkeeping O(k d).
4. re-read s = ceil(k/4) sampled entries; compare to cached snapshots; log residuals.
5. delta-rule update of the k coupling rows from residuals (Eq6); occasionally probe (Eq7).
6. every N_audit: sampled audit of untracked entries; promote cascade violators into the sketch; anneal eps_t from downstream sensitivity.
```
**On each training example:** one bundled write with footprint + Gram + solve + verification + LMS; no backward pass through any fitted nonlinear function (updates are linear-model delta corrections on a linear substrate).

**Changes:** M every write; C_hat rows every write; eps_t and sketch membership on audit/probe events.

**Unchanged:** the readout path (inference untouched, O(v d) as before — stability lives entirely in the write path).

### 4. Knowledge acquisition
Each write computes its predicted interference footprint on tracked old entries from learned coupling rows; the top-k most entangled entries form the compensation set. The write is issued as a bundle: new trace plus k corrective deltas obtained by solving the k x k address-Gram system so all k old readouts stay at their pre-write values to first order. After writing, drift is verified — exactly by algebra on the linear substrate, physically on a sampled subset; the residual between predicted and realized drift updates the coupling rows by delta-rule correction, and a small probe fraction writes uncompensated to keep the estimate unbiased against unmodeled dynamics.

### 5. Retention
The store, sparse coupling sketch, tolerances and drift-log summaries persist. Retention is an enforced invariant: every write pays bounded footprint, solve and verification costs to certify old readouts within tolerance, so old knowledge degrades at a measured, bounded rate. Compensation is computed per write from learned coupling rows and stored addresses — never retrieved from a precomputed compensation table — so the lookup-exclusion ruling (CLEAN) survives. Untracked entries are protected only by the cascade budget and periodic sampled audits, which promote violators into the tracked sketch.

### 6. Generalization
Coupling rows generalize by content: C_hat_j predicts any new write's footprint on entry j, so compensation works for entries and writes never seen as a pair. Writes whose predicted footprint falls below the tolerance floor skip compensation entirely — protection cost scales with actual entanglement, not store size. Synthetic_example: superposed store of 1k key-value pairs (v = 64) receiving 1k correlated-key writes; observable: max per-entry readout drift per write stays within tolerance under bundled writes at all tested key-coherence levels, while plain writes drift with cumulative coherence and the orthogonalization baseline loses new-trace fidelity.

**Synthetic example:** 1k-pair superposed store with controllable key coherence above; drift-versus-coherence curves are the observable.

### 7. Learning stability
- **convergence**: ARGUED + exact special case. On the linear substrate with C_hat = C and well-conditioned K, cancellation is an algebraic identity (drift = 0 on the k-set exactly — not a convergence claim); C_hat converges by LMS under persistent excitation (standard argument); eps_t SA converges under bounded sensitivity; no global proof on adversarial non-stationary streams — argued.
- **oscillation_divergence**: the compensation-verification loop is feed-forward per write (no feedback oscillation); the ratchet risk (registered: compensation errors accumulating when C is wrong) is broken by error-driven residuals — wrong C_hat produces measurable drift that corrects C_hat; delta_max caps single-write corrections.
- **catastrophic_interference**: dense coupling handled by the joint solve [G-PATCH APPLIED]; ill-conditioned Gram -> ridge lambda, then skip-and-log beyond kappa_max; third-entry cascade bounded by delta_max * kappa_max and audited (Eq8) — the registered cascade failure mode is bounded, not just observed.
- **initialization_sensitivity**: cold start C_hat = 0 gives direct unbiased coupling samples on every early write — fast warm-up; no random initialization anywhere.
- **numerical_stability**: ridge on the Gram; unit-norm addresses bound Gram entries in [-1,1]; eps floors in LMS denominators; log-domain drift bookkeeping optional.
- **noise_sensitivity**: readout measurement noise enters residuals — small eta_C averages it; physical re-reads on a deterministic substrate are exact; probe fraction adds bounded periodic drift (one-step exposure).

### 8. Computational analysis
- **per_step_cost**: footprint + selection O(nnz_footprint) ~<= O(k d); Gram O(k^2 d); solve O(k^3 + k^2 v); bundle O((k+1) d) rank-1 words; algebraic bookkeeping O(k d); sampled physical verification O(s v d), s = k/4; LMS O(k d); audits amortized O(N_sampled v d / N_audit). TEAM-H's 0.2-0.5x-vs-rehearsal estimate survives these additions (~0.3-0.5x at k = 16, v = 64, d = 256).
- **hidden_operations**: everything the registry omitted, now counted: the joint solve (TEAM-G's unbudgeted requirement); verification re-reads (TEAM-H's omitted cost, restructured to sampled + snapshots); probe writes and their repair; audit reads; snapshot memory O(k v).
- **baseline_comparison**: vs interleaved-rehearsal associative memory (k old entries re-read AND re-written per new write: O(2 k v d), still with residual drift): candidate ~= 0.3-0.5x. vs the unprotected plain write O(d): candidate ~= 1.1-1.3x — the honest statement is that protection, not the bare write, is what beats rehearsal.
- **fairness_caveat**: fair only at matched retention quality: rehearsal leaves residual drift, so the fair axes are (max old-entry drift, new-trace fidelity) at matched compute; on the PURE linear substrate the Gram is known and a rehearsal baseline with exact re-writes would also cancel drift at higher cost — the learned-coupling claim is load-bearing for generalized substrates (nonlinear readout maps, compaction), which is where C_hat earns its keep.

**TEAM-H independent derivation:** forward=Per write: interference footprint on k entangled entries via learned coupling rows C_j: O(k*d); compensation deltas delta_j = -alpha*C_j*x_new O(k*d); drift verification needs readout_j BEFORE and AFTER: 2 x k readouts O(k*d) — omitted by the registry's footprint figure (flagged).; update=Bundle write: new trace O(d*r) + k compensation deltas O(k*d); coupling/compensator trained from logged (footprint, delta, realized-drift) tuples — closed-form/RLS ASSUMED (if a fitted neural compensator: small backward, conditional); tolerance eps annealed O(1). Missing specification: compensator fitter.; backward_required=None under the closed-form compensator reading — CONDITIONAL: 'train C, alpha from logged tuples' is unspecified; least-squares/RLS keeps it gradient-free, a neural compensator would need a (small) backward.; memory traffic=Dominant: coupling-row reads O(k*d) + delta writes O(k*d) + drift re-reads O(k*d) per write — ~3k*d words/write.; persistent=Entries O(N*d) + sparse coupling sketch O(k*N) + compensator params.; temporary=Drift measurement buffers O(k*d).; inference=Unchanged readout O(d) — verified; stability lives entirely in the write path.; scaling dominant term=k*d per write with entanglement width k; coupling sketch k*N persistent; compensator accuracy degrades as k grows..

### 9. Scaling hypothesis
- **sequence_length**: unbounded write stream; per-write cost bounded by k, not store size N.
- **representation_dimension**: d address dim, v payload dim; k <= k_max = 64; coupling rows v x d per tracked entry (sparse sketch keeps nnz bounded by the footprint floor rho).
- **concept_count**: N entries; tracked fraction grows with store density; k per write fixed.
- **dataset_size**: unbounded writes; drift log capped (windowed statistics).
- **memory_capacity**: O(v d + N entries) store + O(nnz) sketch + O(k v) snapshots — persistent overhead is the sketch, bounded by the entanglement sparsity.

### 10. Minimal falsification experiment
- **task**: 1k-entry superposed associative store receiving 1k bundled writes with correlated keys.
- **dataset_generation**: keys from a mixture with pairwise coherence c_bar in {0.05, 0.2, 0.5} (dense at 0.5), random plus/minus-1 payloads; 10 seeds.
- **model_size**: d = 256, v = 64, k = 16, k_max = 64.
- **baselines**: plain writes; interleaved rehearsal of k entangled entries at matched compute; orthogonalization (project new key off old keys).
- **seeds**: 10.
- **compute_measurement**: MACs and memory words per write, including solve and verification costs.
- **quality_measurement**: max and mean old-entry readout drift per write; cascade drift on untracked entries; new-trace fidelity.
- **failure_threshold**: fails if compensated max drift exceeds plain-write drift, or untracked cascade drift exceeds the delta_max * kappa_max budget.
- **null_expectation**: with a worthless coupling model, bundled ~= plain drift and rehearsal wins on retention; with the diagonal-only special case, dense-coupling drift grows with c_bar.

### 11. Prior-art differentiation
**Closest existing equation/algorithm:** digital pre-distortion (communications engineering practice, high confidence): learn an inverse pre-compensator from measured post-amplifier distortion; delta-rule matrix memories (Kohonen, high confidence): error-correcting outer-product writes.

**Side-by-side:** DPD pre-compensates ONE channel's transfer function; here a k x k coupled multi-entry solve with a learned coupling sketch and per-entry tolerances. The delta rule corrects the written item's own readout error, never OTHER entries' readouts; projection/orthogonalization methods avoid the interfering subspace — this write deliberately enters it and cancels measured damage.

**Exact new interaction:** paired multi-entry cancellation writes trained from realized drift under a joint Gram solve; none found in associative-memory literature.

**TEAM-F2 label:** POTENTIALLY_DISTINCT (4 retrieved sources — see PRIOR_ART_VERIFICATION_EXPANSION.md)

### 12. Verdict
**DEV: READY_FOR_PROTOTYPE → TEAM-L FINAL: READY_FOR_PROTOTYPE**

TEAM-G's decisive findings are repaired within identity: the joint Gram solve [G-PATCH APPLIED] makes the bundle satisfy its own joint tolerance objective under dense coupling, and identifiability holds exactly under the registered closed-form fitter (residuals recover C_j x_new), with probe writes kept as an unmodeled-dynamics safeguard [G-PATCH APPLIED]. Compensation is computed per write from learned coupling rows and stored addresses — never retrieved — so the CLEAN lookup exclusion survives; TEAM-H's 0.3-0.5x-vs-rehearsal advantage survives the budgeted solve and verification costs.


---

## 25. IDEA-0181 — Learned-Period Residue Embeddings

*Domain: Representation learning · Source: registry · prov_id: TEAM04A-14 · Lead weighted score: 3.4*

| Reviewer | Outcome |
|---|---|
| DEV verdict | READY_FOR_PROTOTYPE |
| **TEAM-L final** | **READY_FOR_PROTOTYPE** — Product-of-experts over joint residue tuples fixes the marginal-mixture defect; 0.1-0.3x cheapest of the 30; decisive modulus precision/recall vs {7,24} and extrapolation NLL vs sinusoidal baseline. |
| TEAM-G adversary | NEEDS_REVISION — NEEDS_REVISION. The registered predictor P(out|x) = sum_i T_{i, x mod p_i}(out)/sum_i Z_i is a marginal mixture that discards the joint residue structure the idea is built on (conf |
| TEAM-H cost | ADVANTAGE (0.1-0.3 (closed-form counts vs iterative SGD descent on P features; period tests amortize; limited to integer-period structure — a coverage restriction, not a cost)) |
| TEAM-F2 prior art | COMBINATION — Time2Vec (Kazemi et al. 2019, retrieved): learned periodic time embeddings via sinusoidal components with learned freque |

### 1. Formal definition
- **state**: adopted modulus set P = {p_1 < ... < p_k} subset N, k <= k_max = 6; per (p_i, residue r in Z_{p_i}) outcome tables T_i[r] in R_+^{|Y|} counts and n_i[r] in N; baseline table T_0 in R_+^{|Y|} with count n_0 (unconditional outcome histogram) [DEVELOPED: declared NLL baseline]; candidate test statistics per candidate period p in P_cand ({2..60} in the falsifier): per-bin tables and counts, O(|P_cand| * max_p * |Y|) temporary.
- **inputs**: stream (x_t, y_t): x_t in N (integer-indexed events — timestamps, positions, motif indices), y_t in Y categorical outcome, |Y| = C.
- **outputs**: P(y | x) via product-of-experts over residue tables; next-occurrence queries by modular arithmetic.
- **parameters**: adoption threshold theta_adm (nats/event, e.g. 0.05); retirement threshold theta_ret = theta_adm/4 (hysteresis); test window n_test = 1024; sweep period N_test = 4096 events; family-wise false-adoption rate alpha_fam = 0.01; smoothing alpha = 0.5; probability floor pi_min = 1e-3; minimum tenure n_tenure = 4 W_ret; retirement window W_ret = 2048.
- **memory**: persistent: adopted tables O(sum_i p_i * C) + baseline O(C); retirement prunes. temporary: candidate statistics O(|P_cand| * max_p * C).
- **learning_variables**: count tables T_i, n_i; the adopted set P (structural events only).
- **update_variables**: T_i[r], n_i[r], T_0, candidate statistics, adoption/retirement events.
- **domains**: P subset N; tables are nonneg counts; thresholds in nats; residues in Z_{p_i}; all probabilities floored at pi_min and normalized.

### 2. Mathematical learning rule
**Update equations:**
- `Table update: on event (x_t, y_t), for each adopted p_i in P: n_i[r_i] <- n_i[r_i] + 1 and T_i[r_i][y_t] <- T_i[r_i][y_t] + 1, with r_i = x_t mod p_i; T_0[y_t] += 1; O(k) per event.`
- `Predictor [G-PATCH APPLIED: product-of-experts replaces the registered marginal mixture sum_i T_{i, x mod p_i} / sum_i Z_i, which TEAM-G showed discards the joint residue tuple and double-counts correlated periods]: P(y|x) = prod_{i=1..k} T_tilde_i[x mod p_i][y] / Z(x), with Laplace-smoothed experts T_tilde_i[r][y] = (T_i[r][y] + alpha) / (n_i[r] + alpha C) [DEVELOPED: smoothing for rare residues], Z(x) the normalizer.`
- `Declared baseline [G-PATCH APPLIED: the registered adoption test had no registered baseline]: P_base(y) = T_0[y]/n_0 — the unconditional outcome histogram; every gain is measured against the CURRENT predictor, whose cold start is this baseline.`
- `Conditional adoption [G-PATCH APPLIED: multiplicity control; gain measured conditionally on the already-adopted set]: delta_hat(p) = (1/n_test) sum_window [log P_cur(y_t|x_t) - log P_{P union {p}}(y_t|x_t)] — per-event incremental nats; adopt p iff delta_hat(p) + m_fam < -theta_adm, where m_fam = b_max * sqrt( ln(2 |P_cand| N_sweeps / alpha_fam) / (2 n_test) ), b_max = ln(1/pi_min), N_sweeps = sweeps so far — a Hoeffding-type bound with union allocation across candidates and sweeps [DEVELOPED: executable bound]. Conditional measurement makes harmonics of adopted periods (14 vs 7, 48 vs 24) add ~0 incremental gain, so correlated periods are never co-adopted.`
- `Retirement with hysteresis [DEVELOPED]: rolling conditional gain g_hat_i = (1/W_ret) sum [log P_{P without p_i} - log P_P] over the last W_ret events; retire p_i iff g_hat_i < theta_ret (< theta_adm: a modulus must contribute theta_adm nats/event to enter but only theta_ret to stay — no adopt/retire thrash); minimum tenure n_tenure between structural events.`
- `Arithmetic query [DEVELOPED]: next occurrence of residue target rho under p_i: x_next = x + 1 + ((rho - x - 1) mod p_i) — closed form, O(1); multi-modulus targets combined by CRT when consistent.`

**Term-by-term:**
- Eq1: the only per-event learning op — exact count increments where the residue structure says similar future events will look; no gradients anywhere (verified: counts + histogram tests only).
- Eq2: the predictor now USES the joint residue tuple the registered representation claims; experts multiply so co-occurring residue evidence compounds; smoothing floors rare-residue tables.
- Eq3: gives the registered 'DeltaNLL(bins mod p) < -theta' a declared reference — the unconditional histogram, then the current predictor as moduli accumulate.
- Eq4: two TEAM-G fixes in one equation: the gain is CONDITIONAL (kills double-counting of correlated moduli) and the threshold carries a multiplicity margin m_fam so false adoption does not scale with the candidate count.
- Eq5: retirement prunes redundancy from below; hysteresis plus tenure prevents oscillation; the modulus set self-prunes to a non-redundant set (e.g. 12 retires after 24 is adopted).
- Eq6: the registered 'cyclic extrapolation / next occurrence' made an exact O(1) arithmetic operation.

**Observable:** the (x, y) stream, window NLL sums per candidate and per adopted modulus, modulus-set state.

**Learned:** count tables (parametric knowledge), the adopted modulus set P (structural knowledge) — nothing else; no continuous parameters exist.

### 3. Step-by-step learning algorithm
```text
1. per event: compute residues x mod p_i (O(k)); increment tables and baseline (O(k)).
2. every N_test events: for each candidate p in P_cand, evaluate its incremental conditional NLL over the last n_test events (O(|P_cand| n_test k)); apply the multiplicity-controlled adoption rule.
3. on adoption: add p to P; its table continues from the candidate statistics; re-evaluate existing moduli for retirement.
4. on retirement: drop p_i from P; its table is archived; events continue updating the remaining tables.
5. inference: reduce query to residues, aggregate experts by product, normalize; arithmetic next-occurrence queries by closed-form modular arithmetic.
```
**On each training example:** O(k) table increments; sweep cost O(|P_cand| n_test) amortized over N_test events — TEAM-H's reading confirmed and budgeted.

**Changes:** count tables every event; P only at gated structural events (adoption/retirement).

**Unchanged:** the residue embedding itself (x mod p for adopted p) once adopted; inference form; the absence of any gradient or continuous parameter.

### 4. Knowledge acquisition
Each event increments k count tables indexed by its residues — outcome evidence is stored exactly where the residue structure says similar future events will look. Periodically each candidate integer period is tested conditionally: NLL with and without the candidate expert over a window on the same events; adoption requires the incremental gain to beat a multiplicity-corrected threshold, so noise periods and harmonics of adopted periods (which add no conditional information) are rejected. Adoption makes the period a permanent embedding coordinate; retirement removes moduli whose conditional gain decays. No gradients anywhere — counts and histogram tests only.

### 5. Retention
The adopted modulus set, per-(modulus, residue) count tables and the baseline histogram persist — small, exact, with no continuous parameters. Tables are stable running counts; structural changes are gated adoption/retirement events with hysteresis thresholds and minimum tenure. Exactness holds for integer-periodic streams; non-integer true periods (365.25-day type) are an acknowledged coverage limit — table blur shows up as gain decay and the modulus retires honestly rather than pretending exactness.

### 6. Generalization
Cyclic extrapolation is free: a query x + q maps to residues by modular arithmetic — no relearning — so predictions extend beyond the observed range exactly, which fitted-phase encodings only approximate. Conditional adoption keeps the modulus set non-redundant: a period is admitted only for structure the current set cannot explain. Synthetic_example: stream with true periods 7 (weekday) and 24 (hour), outcomes depending on both; observable: the system adopts exactly {7, 24}, rejects 14/12/48 by conditional tests, and predicts correctly far beyond the training range where a learned-phase sinusoidal baseline extrapolates poorly.

**Synthetic example:** Two-period synthetic stream above; modulus precision/recall and extrapolation-range NLL are the observables.

### 7. Learning stability
- **convergence**: ARGUED. Count tables converge a.s. under stationary streams (law of large numbers); adoption tests are gated hypothesis tests with family-wise error <= alpha_fam by union bound (argued under window independence); the modulus set stabilizes once true periods are adopted and redundancy is pruned — argued, not proven for adversarial streams.
- **oscillation_divergence**: no continuous dynamics can diverge; adopt/retire thrash prevented by hysteresis (theta_ret < theta_adm) and minimum tenure [DEVELOPED]; structural events are monotone-gated.
- **catastrophic_interference**: tables are per-residue counts — no cross-residue interference; conflicting-period risk resolved by conditional adoption (correlated moduli never co-adopted, so no table fights another); stream shift decays gains and triggers honest retirement.
- **initialization_sensitivity**: none: no random initialization; the union bound makes adoption order-independent; cold start is the declared baseline histogram.
- **numerical_stability**: Laplace smoothing floors probabilities at pi_min; log-domain accumulation; Welford-style window statistics for gain tests.
- **noise_sensitivity**: sparse residue tables are noisy — smoothing alpha plus min-count pooling (bins with n < n_min pooled into the global table [DEVELOPED]); the multiplicity margin m_fam grows with candidate count, keeping false adoption bounded in noisy streams.

### 8. Computational analysis
- **per_step_cost**: O(k) table increments (k <= 6) + O(k) prediction aggregation; test sweeps O(|P_cand| n_test) every N_test events, amortized O(|P_cand| n_test / N_test) per event — TEAM-H's cost reading confirmed, nothing hidden.
- **hidden_operations**: candidate statistic storage O(|P_cand| max_p C) temporary — counted; conditional gain evaluation requires the current predictor per window event, O(k) each — counted; zero backward passes (verified: counts and histogram comparisons only).
- **baseline_comparison**: vs Fourier features (harmonics over the candidate period set) + linear softmax trained by SGD: ~3 forward-units of P features per step (fwd + bwd); candidate O(k) ~= 0.1-0.3x (TEAM-H) — the cheapest of the audited 30; the baseline additionally pays offline period-selection search that the candidate performs online.
- **fairness_caveat**: unfair if the baseline's harmonic set is hand-matched to the true periods; the fair comparison gives the baseline the same candidate set plus a model-selection sweep — the candidate's real purchase is online discovery and exact extrapolation, not curve-fitting speed on known periods; coverage restricted to integer periods (registered).

**TEAM-H independent derivation:** forward=Residue reduction x -> (x mod p_1, ..., x mod p_k) O(k); table aggregation + normalization O(k).; update=Per-event table increments O(k) (closed-form counts); period tests: delta-NLL(bins mod p) per candidate O(candidates * window) per test event (periodic, event-gated); retirement O(1) when gain vanishes.; backward_required=None — verified. Count tables and NLL-threshold adoption tests are closed-form; period discovery is histogram comparison, not gradient descent.; memory traffic=O(k) table rows per event; period-test sweeps O(candidates * bins) periodic — dominant at test time.; persistent=Per-(modulus, residue) tables O(sum_p p * outcomes) for adopted periods; retirement prunes.; temporary=Test statistics per candidate period O(candidates * bins).; inference=O(k) residues + aggregation; modular next-occurrence queries O(1) — genuinely tiny.; scaling dominant term=sum_p p*outcomes persistent tables; periodic test sweeps candidates x window; k stays small..

### 9. Scaling hypothesis
- **sequence_length**: unbounded stream; O(k) per event, structural events rare and gated.
- **representation_dimension**: k <= 6 moduli; the embedding is a k-tuple of integer residues — dimension fixed, no growth in x's magnitude.
- **concept_count**: sum_i p_i residue cells x C outcomes; retirement prunes; k_max caps the set.
- **dataset_size**: any stream length; tests need n_test windows per sweep; persistent memory independent of stream length.
- **memory_capacity**: O(sum_p p C) adopted tables + O(C) baseline + temporary candidate stats — the smallest persistent footprint among the audited 30 (TEAM-H).

### 10. Minimal falsification experiment
- **task**: stream prediction with true periods 7 and 24; 8 weeks train, 4 weeks extrapolation evaluation.
- **dataset_generation**: synthetic outcome = f(weekday, hour) + noise at levels {0.05, 0.2, 0.5}; 10 seeds.
- **model_size**: k <= 6 moduli; candidate set {2..60}; C = 8 outcomes.
- **baselines**: learned-phase sinusoidal + linear head (SGD); full Fourier over the candidate set with offline model selection; unconditional histogram.
- **seeds**: 10.
- **compute_measurement**: MACs per event and persistent bytes, including sweep costs.
- **quality_measurement**: extrapolation-range NLL (x beyond training); modulus precision/recall vs {7, 24}; retirement behavior under noise sweeps.
- **failure_threshold**: fails if the adopted set differs from {7, 24} on >= 4/10 seeds or extrapolation NLL does not beat the sinusoidal baseline.
- **null_expectation**: with worthless discovery, noise periods are adopted (caught by precision/recall) and extrapolation collapses to the histogram baseline; correlated-period double counting would show as 12/14/48 co-adoption.

### 11. Prior-art differentiation
**Closest existing equation/algorithm:** sinusoidal positional encodings (Vaswani et al., 2017, high confidence): fixed or learned continuous phases, fit by gradient; Time2Vec (Kazemi et al., 2019, medium confidence): learned periodic activations; circular statistics (Fisher, 1993, medium confidence).

**Side-by-side:** all fit CONTINUOUS phase parameters by gradient descent; here periods are discrete integer hypotheses adopted by multiplicity-controlled conditional NLL tests, the embedding is exact residues, updates are count increments — no phase regression anywhere; the predictor composes experts over the joint residue tuple rather than averaging marginals.

**Exact new interaction:** test-adopted integer moduli + product-of-experts residue prediction + gain-based retirement; none found among the named encodings.

**TEAM-F2 label:** COMBINATION (4 retrieved sources — see PRIOR_ART_VERIFICATION_EXPANSION.md)

### 12. Verdict
**DEV: READY_FOR_PROTOTYPE → TEAM-L FINAL: READY_FOR_PROTOTYPE**

TEAM-G's decisive findings are repaired within identity: the marginal mixture is replaced by a product-of-experts predictor over the joint residue tuple [G-PATCH APPLIED], adoption is conditional and multiplicity-controlled with a declared NLL baseline [G-PATCH APPLIED], and hysteresis retirement prunes redundant moduli [DEVELOPED]. Cost stays ~0.1-0.3x of the sinusoidal baseline (TEAM-H); the integer-period coverage limit is registered and covered by the falsification test.


---

## 26. IDEA-0194 — p-Adic Carry Abstraction Events

*Domain: Representation learning · Source: registry · prov_id: TEAM04B-02 · Lead weighted score: 3.4*

| Reviewer | Outcome |
|---|---|
| DEV verdict | READY_FOR_PROTOTYPE |
| **TEAM-L final** | **READY_FOR_PROTOTYPE** — Match-score and carry-gate sign bugs repaired; encoding declared fixed with shuffled-encoding control; decisive +5-point parent accuracy; CPU-only, no hidden backward. |
| TEAM-G adversary | NEEDS_REVISION — NEEDS_REVISION. (1) match(x) = max_c [ball contains x]*p^{-depth(c)} selects the most ABSTRACT containing code under the natural depth semantics, contradicting the stated longest-p |
| TEAM-H cost | PARITY (1.0-1.5 (correlation sweeps ~ CTW-style mixture overhead; the carry machinery is real added work vs a plain count model, offset by CTW's own weighting costs)) |
| TEAM-F2 prior art | KNOWN_VARIANT — Online hierarchical/agglomerative clustering with merge-driven abstraction (Online Hierarchical Clustering Approximation |

### 1. Formal definition
- **state**: Code set C; a code c = (d_L,...,d_1) with digits d_j in Z_p union {*} (wildcard); invariant: wildcards form the prefix {1..k(c)}, w(c) = #wildcards, level k(c) = w(c). ball(c) = {n in Z_{p^L} : d_j(n) = d_j for all fixed j} = residue class mod p^{w(c)}; balls of equal w are disjoint, balls of unequal w nest along lineages (laminar family). Per code: windowed outcome table N^W(c,o) in {0..w} for o in O (M outcomes) + ring buffer of its last w outcomes. Global base-rate vector q_bar in simplex Delta^{M-1}.
- **inputs**: Streaming pairs (n_t, o_t): n_t in Z_{p^L} (integers 0..p^L-1) encoded by the FIXED external digit map d_j(n) = floor(n/p^{j-1}) mod p; o_t in O the observed outcome.
- **outputs**: P_hat(o|n) = N^W(c_hat,o)/N^W(c_hat,.) for the matched code c_hat; granularity g = L - w(c_hat) (number of fixed digits of the match) [DEVELOPED: registered 'depth reported as granularity' made exact].
- **parameters**: p base, integer in {2..16}, default 4; L digit positions, integer, default 8; M = |O|, default 4; w window length, integer examples, default 500; tau carry threshold, dimensionless in (0,1], default 0.7; n_min minimum windowed count per sibling, integer, default 20; gamma inheritance truncation handled by buffer merge (see s2 eq5); D_max cascade depth cap, integer <= L; Delta_h hysteresis sweeps, integer, default 2 [DEVELOPED defaults].
- **memory**: persistent: per-code window table O(M) integers + ring buffer O(w) entries -> O(#codes*(M+w)) [DEVELOPED amendment: registry's O(#codes*M) omitted window storage]; temporary: per-position sibling grouping hashes O(#codes) per sweep.
- **learning_variables**: Code set structure C (grows only at carry events) and windowed count tables N^W(.,.).
- **update_variables**: N^W(c,o) via window insert/evict (evictions are the registered 'decays'); at carry: parent buffer seeded by recency-merged union of children buffers truncated to w entries.
- **domains**: n in Z_{p^L}; o in O; c in (Z_p union {*})^L with prefix-wildcard invariant; Pearson correlation rho12 in [-1,1]; w(c) in {0..L-1}; counts in {0..w}.

### 2. Mathematical learning rule
**Update equations:**
- `Match: S(n) = {c in C : n in ball(c)}; score(c) = p^{-w(c)}; c_hat = argmax_{c in S(n)} score(c), ties broken toward larger N^W(c,.). [G-PATCH APPLIED: registered match(x) = max_c [ball contains x]*p^{-depth(c)} selects the MOST ABSTRACT containing code under abstraction-depth semantics, contradicting the registered most-specific-first inference; scoring on wildcard count w(c) restores the registered intent.]`
- `Count update for every c in S(n): N^W(c, o_t) += 1; push o_t on c's ring buffer; evict oldest o_old: N^W(c, o_old) -= 1. Parents update automatically because n lies in their balls (registered: abstract codes updated whenever any concrete descendant is matched).`
- `Base-rate centering: x_i(o) = N^W(c_i,o)/N^W(c_i,.) - q_bar(o), with q_bar(o) = global windowed outcome frequency. [G-PATCH APPLIED: centers the carry criterion against shared-dominance base-rate similarity per TEAM-G.]`
- `Carry condition for concrete siblings c1, c2 sharing all digits above position k: rho12 = sum_o x1(o)x2(o) / sqrt(sum_o x1(o)^2 * sum_o x2(o)^2) > tau, with N^W(c_i,.) >= n_min for both, confirmed on Delta_h consecutive sweeps.`
- `Carry event: create parent c_p = shared digits at positions > k, wildcard on {1..k}; seed N^W(c_p,.) and its buffer from the recency-ordered union of the children buffers truncated to the w most recent entries (implements registered 'minus decays'); children keep their tables (registered retention). Cascade: re-test c_p against each sibling at level k+1; recursion depth <= D_max.`

**Term-by-term:**
- Every code whose residue ball contains n competes; p^{-w} ranks specificity so concrete (w=0) beats shallow wildcards; the tie-break prefers statistically heavier codes.
- Each containing code - leaf and ancestors - accumulates the observed outcome inside a sliding window; eviction implements the registered decay so tables stay bounded and recent.
- Subtracting the global base rate removes shared-dominance mass: two leaves both firing a common default outcome no longer correlate spuriously (TEAM-G's axis-4 finding).
- Pearson over the M outcome cells measures co-variation above baseline in [-1,1]; n_min and the two-sweep confirmation gate noise-driven carries.
- The parent inherits the decayed union of sibling mass (registered 'N(parent,o) = N(child1,o)+N(child2,o) minus decays'); children persist; cascades let parents merge upward, bounded by D_max against code explosion (registered failure mode 3).

**Observable:** n, _, t, ,,  , o, _, t,  , p, e, r,  , s, t, e, p, ;,  , a, l, l,  , w, i, n, d, o, w, e, d,  , t, a, b, l, e, s,  , a, n, d,  , q, _, b, a, r,  , a, r, e,  , i, n, t, e, r, n, a, l,  , a, g, g, r, e, g, a, t, e, s,  , o, f,  , t, h, e, s, e,  , o, b, s, e, r, v, a, b, l, e, s, ;,  , n, o,  , l, a, b, e, l, s, ,,  , n, o,  , f, u, t, u, r, e,  , d, a, t, a, ,,  , n, o,  , m, e, c, h, a, n, i, s, m, -, e, x, t, e, r, n, a, l,  , g, r, o, u, n, d,  , t, r, u, t, h, .

**Learned:** W, i, n, d, o, w, e, d,  , c, o, u, n, t,  , t, a, b, l, e, s,  , N, ^, W, (, ., ,, ., ), ;,  , t, h, e,  , c, o, d, e,  , s, e, t,  , C,  , (, n, e, w,  , w, i, l, d, c, a, r, d, e, d,  , p, a, r, e, n, t, s,  , c, r, e, a, t, e, d,  , o, n, l, y,  , a, t,  , c, o, n, f, i, r, m, e, d,  , c, a, r, r, i, e, s, ), .,  , N, o, t, h, i, n, g,  , e, l, s, e, .

### 3. Step-by-step learning algorithm
```text
1. step 1: encode n_t into digits d_j(n_t), O(L); compute S(n_t) by residue-class lookups, O(L).
2. step 2: c_hat = argmax_{S(n_t)} p^{-w(c)} (tie: larger mass); emit prediction P_hat(o|n_t) and granularity L - w(c_hat).
3. step 3: for every c in S(n_t): push o_t, update N^W(c,.) with eviction, O(L).
4. step 4: sibling sweep: for each position k, group concrete codes by residue mod p^k (hash, O(#codes)); for pairs with N^W >= n_min compute centered Pearson rho12, O(M) per pair.
5. step 5: for candidates that passed tau on Delta_h consecutive sweeps: fire carry (create parent, seed buffer from merged children buffers); attempt cascades up to D_max.
6. step 6: update global q_bar, O(M).
```
**On each training example:** One streaming pair (n_t, o_t): match, predict, window-update all containing codes, then one sibling-correlation sweep; carries are rare discrete events inside step 5. Single pass, never revisits past data (registered).

**Changes:** Windowed count tables (every example); code set C (only at confirmed carry events); global base rate q_bar.

**Unchanged:** The digit encoding (declared fixed prerequisite, see s4); parameters p, L, tau, w, n_min, Delta_h; children's tables at carry time (transfer is additive, not destructive).

### 4. Knowledge acquisition
A new pair (n_t, o_t) becomes knowledge as windowed count increments in every code whose ball contains n_t - leaves and ancestors (registered descendant-update). Knowledge crosses levels only through carry events: when two concrete siblings sharing all digits above k co-vary above base rate (centered Pearson > tau, >= n_min samples, confirmed twice), a wildcarded parent is created whose table is the recency-merged, truncated union of the siblings' windows. The parent immediately predicts, so one confirmed co-variation event converts leaf statistics into reusable superordinate knowledge with no replay. Declared prerequisite [DEVELOPED]: the encoding is fixed and external - the mechanism learns the abstraction hierarchy over a given code space, not the code space itself; s10's shuffled-encoding control tests this scope.

### 5. Retention
Everything persists: per-code window tables, ring buffers, and the code set survive the stream indefinitely; no replay and no checkpoints exist. Abstract codes keep their own tables independently of their children (registered), so leaf churn or pruning never erases a carried abstraction. Window eviction ('decays') caps statistical memory at the last w matches per code - a deliberate recency bias, the only non-permanent state. Carry events are irreversible: no demotion or pruning is registered, so a created parent persists even if later evidence weakens (registered failure mode 1, mitigated by gating but not eliminated). The global base-rate vector persists and adapts.

### 6. Generalization
Generalization is ball membership: a novel integer n matches every code whose residue class contains it, and the most specific match supplies the prediction. A parent learned from two leaves therefore answers any novel integer sharing the parent prefix - abstraction rather than memorization, because the parent's table came from sibling co-variation, not from the novel input. Specificity ranking (post-patch) guarantees the finest applicable knowledge wins; coarser ancestors back off automatically.

**Synthetic example:** p=4, L=8: leaves (P,1,0) and (P,0,1) both fire outcome 1 with prob 0.8 (base 0.25); the carry fires; novel n=(P,3,3), matching no leaf, is answered by the parent at about 0.8.

### 7. Learning stability
- **convergence**: Argued, not proven: tables are bounded windowed counts, the code set is bounded by p^L, and carries stop once no sibling pair clears tau. A fixed point exists (stable carry set); no proof it equals the true abstraction set.
- **oscillation_divergence**: No gradient dynamics: counts are monotone inside windows and structure is monotone (no pruning), so no divergence mechanism exists. Near-threshold pairs can toggle candidate status across sweeps; hysteresis (Delta_h = 2 double confirmation) suppresses churn.
- **catastrophic_interference**: None across codes (independent tables) and none at carry (children keep tables). Residual: a false parent, once created, persists forever and harms prediction only when it is the most specific match of some input - possible, unpruned (registered failure mode 1).
- **initialization_sensitivity**: Counts start at zero; no random initialization. The real sensitivity is the fixed encoding: semantic siblings must be digit-adjacent for carries to reach them (TEAM-G circularity finding, registered as declared prerequisite; shuffled-encoding control in s10).
- **numerical_stability**: Integer counts and Pearson on M-vectors with n_min >= 20: no overflow or saturation paths; all thresholds finite; correlation well-defined whenever n_min holds.
- **noise_sensitivity**: Windowing smooths noise; base-rate centering removes drift of shared dominance; n_min plus two-sweep confirmation bound the false-carry rate. Residual false carries from genuine noise co-variation remain possible (bounded, not zero).

### 8. Computational analysis
- **per_step_cost**: Match O(L) residue lookups; count updates O(L) plus O(1) buffer ops; sibling sweep O(#codes) hashing plus O(M) Pearson per candidate pair - TEAM-H's dominant hidden cost O(L*b*M) per step (the registry claimed O(b) pair checks, omitting the per-pair O(M) correlation and the grouping); carry event O(w + M) plus cascades O(depth*(M+w)) at rare event rates.
- **hidden_operations**: Per-pair correlation computation and per-step grouping/hashing (registry's 'O(b) sibling-pair checks'); window buffer memory O(#codes*w) (registry's O(#codes*M) omitted it); cascade management; q_bar maintenance O(M). All now budgeted.
- **baseline_comparison**: vs context-tree weighting (CTW) over the same digit contexts (TEAM-H baseline): PARITY, multiplier 1.0-1.5 - correlation sweeps cost about what CTW's mixture weighting costs. vs conventional GD on a 2x256 MLP over the one-hot digit vector (about 2*(L*p)*256 + 256*256 + 256*M weights): O(weights) MACs per example plus backward (about 3x forward), multi-epoch; the carry model is single-pass with no backward but is capped by the fixed encoding.
- **fairness_caveat**: The MLP can discover sibling structure that is not digit-adjacent - structure the carry rule can never reach; accuracy comparisons would confound mechanism with representation. CTW achieves soft context-length adaptation without discrete carry events; comparing abstraction events rather than raw perplexity changes the verdict, so both metrics are reported.

**TEAM-H independent derivation:** forward=Longest-prefix code match O(depth * b); per-example matching-code count updates O(L * b).; update=Sibling carry tests: corr(N(v1,.), N(v2,.)) over outcome tables — O(outcomes) per pair x O(b) pairs x L positions per step = O(L * b * outcomes) — the hidden per-step cost (~outcomes x a plain count update); carry event: parent creation + count merge O(outcomes); cascading carries O(depth * outcomes) event-based.; backward_required=None — verified. Counts and correlation thresholds; carry creation is table merging.; memory traffic=Dominant: sibling correlation sweeps O(L * b * outcomes) reads per step + count writes O(L*b); correlation windows O(b^2 * outcomes) per position temporary.; persistent=Per-code count tables O(#codes * outcomes); codes grow at carry events.; temporary=Sibling correlation windows O(b^2 * outcomes) per position.; inference=O(depth * b) wildcard match + distribution — cheap.; scaling dominant term=#codes * outcomes persistent; L*b*outcomes correlation sweeps per step; b^2 windows per position..

### 9. Scaling hypothesis
- **sequence_length**: Unbounded streaming; per-code statistical memory is capped at the last w matches (recency), and carries depend only on recent windows.
- **representation_dimension**: L*log2(p) bits per code; the hard code cap p^L squares with L, so encodings must keep L modest (<= 12) for memory sanity.
- **concept_count**: Codes <= p^L (hard cap); practical growth equals carries fired; cascades bounded by D_max.
- **dataset_size**: Any size, single pass; a sibling pair needs >= n_min windowed matches each before any carry is even testable.
- **memory_capacity**: O(#codes*(M+w)) integers [DEVELOPED amendment]; no other persistent state.

### 10. Minimal falsification experiment
- **task**: Registered test: does a carry event fire and improve parent-level prediction on leaf-XOR/parent-OR data versus a no-carry ablation?
- **dataset_generation**: p=4, L=8, M=4: sibling leaves (P,1,0),(P,0,1) fire outcome 1 with prob 0.8 (base 0.25); 50k stream; held-out: novel suffixes under the same parents; control: shuffled digit encoding.
- **model_size**: At most p^L codes; w=500; about #codes*(M+w) integers, far under 1M parameters.
- **baselines**: No-carry ablation; context-tree weighting; logistic regression on one-hot digits (SGD).
- **seeds**: 10.
- **compute_measurement**: Wall-clock plus op counts; single CPU; no GPU.
- **quality_measurement**: Carry-event log; parent-level held-out accuracy.
- **failure_threshold**: Fail if the carry never fires; fires without >= +5 points parent accuracy over the ablation; or the shuffled-encoding control performs equally.
- **null_expectation**: The ablation matches the full model (carries decorative), or carries fire equally under shuffled encoding (merging is encoding-blind).

### 11. Prior-art differentiation
**Closest existing equation/algorithm:** Adaptive Resonance Theory category recruitment (Grossberg 1976; high confidence); agglomerative merging by linkage (Ward 1963; high confidence).

**Side-by-side:** ART: top-down prototype matching; novelty above vigilance recruits or splits categories - the signal is input-vs-prototype mismatch. Ward: merges clusters by linkage distance over the full dataset in passes. Here: merge gate = base-rate-centered cross-sibling outcome correlation over a sliding window; the merged object is a wildcarded p-adic parent whose residue ball defines prediction; single streaming pass on local counts only.

**Exact new interaction:** A merge-driven abstraction event writing a metric-defined wildcard ancestor that immediately participates in specificity-ranked prediction. No named method combines these; POTENTIALLY_DISTINCT; confirm via search: online hierarchical count merging.

**TEAM-F2 label:** KNOWN_VARIANT (4 retrieved sources — see PRIOR_ART_VERIFICATION_EXPANSION.md)

### 12. Verdict
**DEV: READY_FOR_PROTOTYPE → TEAM-L FINAL: READY_FOR_PROTOTYPE**

TEAM-G's two decisive bugs are repaired within identity: the match score is redefined on wildcard count and the carry gate is base-rate centered, both as G prescribed. The encoding prerequisite is registered honestly as a declared fixed input with a shuffled-encoding control, because learning the code space would change the mechanism's identity. Every update symbol is dimensioned, the cost story includes TEAM-H's hidden sweep, and the falsification test is decisive.


---

## 27. IDEA-0274 — Interface-Front Rule Learning

*Domain: Dynamical systems and recurrent learning · Source: registry · prov_id: TEAM06A-16 · Lead weighted score: 3.4*

| Reviewer | Outcome |
|---|---|
| DEV verdict | READY_FOR_PROTOTYPE |
| **TEAM-L final** | **READY_FOR_PROTOTYPE** — Dual-task honest-fail design (must win on front-defined AND fail on bulk-defined) is the strongest falsifier in the set; < 100 params, CPU-only; dimensional incoherence repaired as prescribed. |
| TEAM-G adversary | NEEDS_REVISION — NEEDS_REVISION. The core update r_c <- r_c + eta*m_i*(y_i - sigma(r_c))*xbar_c is dimensionally incoherent as registered (scalar entry times vector feature; prediction sigma(r_c) m |
| TEAM-H cost | PARITY (0.8-1.0 (the O(N) detection sweep consumes most of the claimed O(F) saving; residual saving only on update writes, fraction F/N)) |
| TEAM-F2 prior art | KNOWN_VARIANT — Computational mechanics of cellular automata: Rupe & Crutchfield 2018 'Local causal states and discrete coherent structu |

### 1. Formal definition
- **state**: Lattice of N cells with binary states s_i(t) in {0,1}; neighborhood x_i = (s_{i-r},...,s_{i+r}) in {0,1}^{2r+1}, coded x_tilde_i in {+1,-1}^{2r+1}; class index c = sum_j s_{i+j-r} * 2^{2r-j} in C, |C| = 2^{2r+1}.
- **inputs**: Sequences of configuration pairs (s(t), s(t+1)) from a target CA (data containing regime boundaries); self-supervised: s(t+1) supplies the next-state label y_i for every cell.
- **outputs**: Per-cell next-state probability y_hat_i = sigma(<r_c, x_tilde_i>) in (0,1), c = class(x_i); a learned CA run predicts state 1 where y_hat_i > 0.5.
- **parameters**: radius r, integer, default 1; eta = 0.1 learning rate, dimensionless (per-entry contraction needs eta*(2r+1) < 2 since ||x_tilde||^2 = 2r+1) [DEVELOPED]; N* = 50 freeze count, integer; a_min = 0.9 freeze accuracy, dimensionless; rho_a = 0.05 accuracy EMA rate, dimensionless; a_bar init 0.5 [DEVELOPED]; tau_front = 0 in binary scope [DEVELOPED: the variance of binary values takes a single positive value k(2r+1-k)/(2r+1)^2, so threshold annealing is vacuous here; the anneal schedule is retained for the analog-state extension].
- **memory**: persistent: rule table {r_c} O(|C|*(2r+1)) reals; confidence counts n_c O(|C|) integers; accuracy EMAs a_bar_c O(|C|). temporary: predictor states y_hat_i O(N).
- **learning_variables**: Per-class rule entries r_c in R^{2r+1}; frozen trust set F subset of C.
- **update_variables**: r_c (front-gated delta), n_c (+= m_i), a_bar_c (EMA of correctness at front visits), F (freeze events).
- **domains**: s in {0,1}; x_tilde in {+1,-1}^{2r+1}; sigma: R -> (0,1); m_i in {0,1}; n_c in N; a_bar_c in [0,1]; r_c reals.

### 2. Mathematical learning rule
**Update equations:**
- `[G-PATCH APPLIED - repairs TEAM-G's dimensional finding] y_hat_i = sigma(<r_c, x_tilde_i>): the rule entry r_c in R^{2r+1} multiplies the +/-1 neighborhood vector; the registered sigma(r_c) omitted the inner product (scalar-entry-times-vector type error).`
- `Front gate: m_i = 1[Var(x_i) > tau_front]; in binary scope Var(x_i) > 0 exactly on mixed (heterogeneous) neighborhoods, so learning fires only at fronts (registered: interior agreement carries no signal).`
- `Update, applied only at front cells: r_c <- r_c + eta * m_i * (y_i - y_hat_i) * x_tilde_i - the exact per-entry logistic gradient in closed form; credit lands on exactly the visited entry (TEAM-G axis 6: clean).`
- `Confidence and accuracy: n_c <- n_c + m_i; a_bar_c <- (1 - rho_a) * a_bar_c + rho_a * 1[(y_hat_i > 0.5) = y_i], accumulated at front visits of class c.`
- `[G-PATCH APPLIED - TEAM-G freeze finding] Freeze entry c into the trust region F iff n_c > N* AND a_bar_c >= a_min: accuracy-gated, not raw count, so a confidently-wrong entry cannot freeze; frozen entries receive no further updates.`

**Term-by-term:**
- A per-class logistic readout on the neighborhood vector; within a class x_tilde is constant, so the entry acts as one effective per-class logit <r_c, x_bar_c> - the registered per-class 'front-propagation law'.
- The variance gate disables learning in homogeneous bulk: where the neighborhood carries no regime conflict, no update fires.
- (y_i - y_hat_i) is the exact negative-gradient factor of the logistic loss; eta bounded for per-entry contraction toward the class-conditional label mean.
- n_c counts front visits; a_bar_c tracks realized thresholded correctness, giving the freeze rule an accuracy basis.
- The freeze protects stable front laws from later drift (registered trust region), now gated on accuracy per TEAM-G so unstable classes never freeze.

**Observable:** C, o, n, f, i, g, u, r, a, t, i, o, n, s,  , s, (, t, ),  , a, n, d,  , s, (, t, +, 1, ),  , (, n, e, x, t,  , s, t, a, t, e, s,  , o, b, s, e, r, v, e, d, ,,  , s, e, l, f, -, s, u, p, e, r, v, i, s, e, d, ), ;,  , n, e, i, g, h, b, o, r, h, o, o, d, s,  , a, n, d,  , t, h, e, i, r,  , v, a, r, i, a, n, c, e, ;,  , n, o, t, h, i, n, g,  , b, e, y, o, n, d,  , t, h, e,  , d, a, t, a,  , s, t, r, e, a, m, .

**Learned:** r, _, c, ,,  , n, _, c, ,,  , a, _, b, a, r, _, c, ,,  , a, n, d,  , t, h, e,  , f, r, o, z, e, n,  , s, e, t,  , F, .,  , N, o, t, h, i, n, g,  , e, l, s, e, .

### 3. Step-by-step learning algorithm
```text
1. step 1: for each cell i: c = class(x_i); y_hat_i = sigma(<r_c, x_tilde_i>) - O(N*r).
2. step 2: observe y_i from s(t+1).
3. step 3: front sweep m_i = 1[Var(x_i) > tau_front], reusing the neighborhood reads - O(N*r) per step (TEAM-H: detection is O(N), NOT O(F); the registry's claim is overturned).
4. step 4: for front cells only: update r_c, n_c, a_bar_c - O(F*r) writes.
5. step 5: freeze check on visited entries (count + accuracy); anneal tau_front (vacuous in binary scope, kept for the analog extension).
```
**On each training example:** One CA step: predict all cells, observe all next states, update only front-visited class entries; bulk classes never train (registered).

**Changes:** Entries r_c for front-visited classes; confidence counts and accuracy EMAs; the freeze set F.

**Unchanged:** Entries of classes never seen at fronts (defaults r_c = 0, y_hat = 0.5, predict 0 on ties [DEVELOPED]); frozen entries; the lattice machinery itself.

### 4. Knowledge acquisition
Each configuration pair is a self-supervised training set of N labeled cells: the neighborhood is the feature, the observed next state the label. Knowledge enters only through fronts - cells whose neighborhoods mix regimes - because there the current entry's prediction is actually tested against the rule's consequence. At such cells the per-class logistic delta writes the observed transition into exactly the visited entry; homogeneous interior cells are silently skipped. Repeated front visits accumulate evidence per neighborhood class; entries that keep predicting correctly gain confidence and, once count and accuracy clear their bars, freeze into a trust region later learning cannot drift. Rare classes never seen at fronts stay default - honestly blind, by design.

### 5. Retention
The rule table, confidence counts, accuracy EMAs, and the frozen set persist across the whole run; there is no decay and no forgetting mechanism. Freezing is the retention safeguard: stable front laws become immune to later data drift, protecting established bulk regimes during continued learning (registered). Unfrozen entries keep adapting whenever their class appears at a front, so late evidence can revise early laws - bounded interference, since each class owns exactly one entry. Classes that never appear at a front keep their initialization defaults indefinitely. No other state exists: no replay buffer, no optimizer moments.

### 6. Generalization
Learned front laws apply wherever the same local configuration recurs, regardless of global position or history: the entry is indexed by neighborhood class alone, so novel configurations that generate familiar fronts are predicted by familiar entries - locality-based compositional generalization (registered). Bulk classes default; predictions there are initialization behavior, not learned knowledge.

**Synthetic example:** 1-D binary CA, r=1, front law '01 boundaries translate one cell per step' (rule-184-like): trained on configurations with boundaries at some positions, it predicts boundary motion at novel positions and densities because classes 001, 100 recur.

### 7. Learning stability
- **convergence**: Argued: independent per-class logistic deltas with eta*(2r+1) < 2 contract toward the class-conditional label mean; frozen entries stop updating. No global proof, since entries interact only through which fronts occur.
- **oscillation_divergence**: Within a class receiving conflicting labels, r_c oscillates boundedly around the class mean logit (no divergence for eta in range); the accuracy gate prevents freezing such unstable classes, so they stay plastic rather than freezing wrong.
- **catastrophic_interference**: Across classes: none (disjoint entries). Within a class: late examples overwrite early ones (running delta) until freeze; the freeze threshold bounds the window of plasticity.
- **initialization_sensitivity**: All entries start at r_c = 0 - a deterministic start; residual sensitivity is only data-order (which fronts occur early determines freeze order), not random seeds.
- **numerical_stability**: Sigma saturation makes updates vanish for confidently-wrong entries - a stuck-wrong entry receives no gradient until visits stop; bounded harm because its low accuracy a_bar_c blocks freezing. No overflow paths.
- **noise_sensitivity**: Label noise eps: entries converge to noisy posteriors; a_min = 0.9 is unreachable for genuinely stochastic classes, so they correctly never freeze. Front rarity slows learning (registered failure mode).

### 8. Computational analysis
- **per_step_cost**: Predictor O(N*r) table lookups and inner products (inherited CA-scale cost); front detection O(N*r) reusing neighborhood aggregates - TEAM-H OVERTURNED the registry's 'learning overhead only at fronts, O(F)': detection is O(N) per step; updates O(F*r) writes; freeze and anneal O(1).
- **hidden_operations**: The O(N) detection sweep and class-index computation (registry omitted both); accuracy-EMA updates; the registry's O(F) overhead claim is corrected per TEAM-H to PARITY, multiplier 0.8-1.0 versus the all-cells delta baseline.
- **baseline_comparison**: vs the 'grind everything' baseline (delta updates at every cell every step): about 2N forward-equivalents versus N predict + N detect + F writes - PARITY (0.8-1.0, TEAM-H). vs a Neural Cellular Automaton (16-channel perception, 2x64 MLP, about 8k params) trained by backprop through 8 unrolled steps: NCA pays about 2-3x forward per step for backward; this method pays zero backward.
- **fairness_caveat**: NCA learns continuous shared rules with cross-class structure; the per-class table (|C| = 2^{2r+1}) cannot share structure and is exponential in r - expressivity, not just cost, differs. Metrics must split front vs bulk accuracy or the comparison is confounded.

**TEAM-H independent derivation:** forward=Run the CA itself: O(N) cell updates per step (inherited predictor cost); front detection m_i = neighborhood-variance flag: O(N) sweep per step (reusing forward neighborhood aggregates) — registry's 'learning overhead only at fronts, O(F)' OVERTURNED: detection is O(N), not O(F).; update=Front-local delta r_c += eta*m_i*(y_i - sigma(r_c))*xbar_c: O(F * neighborhood) — closed-form logistic delta on independent rule entries (no chain rule needed); confidence counts O(1); freeze O(1); threshold anneal O(1).; backward_required=None — verified. Each rule entry is a logistic readout on neighborhood features; the (y - sigma(r))*xbar form is the exact local gradient computed in closed form.; memory traffic=Dominant: rule-table reads O(N) for the CA run (inherited) + O(F) entry writes; variance sweep O(N).; persistent=Rule table O(|C|) + confidence counts O(|C|).; temporary=Predictor states O(N).; inference=Run the learned CA O(N) — inherited.; scaling dominant term=O(N) per-step sweeps (run + detect); F/N update fraction; |C| rule table..

### 9. Scaling hypothesis
- **sequence_length**: Unbounded online CA steps; persistent state O(|C|*r) is independent of stream length.
- **representation_dimension**: |C| = 2^{2r+1} classes times (2r+1) reals: exponential in radius; r <= 2 is practical (32,768 entries at r=2).
- **concept_count**: |C| classes; only front-visited classes ever learn (registered failure mode: rare classes stay default).
- **dataset_size**: Front-limited: effective learning rate is set by front frequency F/N in the data, not by raw data volume.
- **memory_capacity**: O(|C|*(2r+1)) reals plus O(|C|) counts/accuracies; no growth dynamics.

### 10. Minimal falsification experiment
- **task**: Registered test: front-local learning must succeed on a front-defined ground-truth CA and honestly fail on a bulk-defined one; any other pattern falsifies the locality claim.
- **dataset_generation**: 1-D binary, N=100, r=1, 5k steps each: (A) rule-184-like boundary translation; (B) bulk transform (homogeneous blocks flip on a global counter); random initial configs.
- **model_size**: |C| = 8 entries x 3 reals: under 100 parameters.
- **baselines**: All-cells delta rule; NCA 16-channel/2x64 with backprop through 8 unrolled steps.
- **seeds**: 10.
- **compute_measurement**: Wall-clock plus MAC/op counts; CPU-only.
- **quality_measurement**: Per-cell next-state accuracy split front vs bulk; frozen-entry stability under continued training.
- **failure_threshold**: Fail if (A) front accuracy < 90%; (B) reaches >= 90% (locality claim falsified); or all-cells strictly dominates both.
- **null_expectation**: Front-only equals all-cells everywhere (gate decorative), or the bulk task succeeds (gate not selective).

### 11. Prior-art differentiation
**Closest existing equation/algorithm:** Neural Cellular Automata (Mordvintsev et al. 2020; high confidence); GA-evolved CA rules (Mitchell, Hraber, Crutchfield 1993; medium confidence); Toom interface rules (family; low confidence).

**Side-by-side:** NCA: one shared per-cell MLP; global-loss gradients reach every cell. Here: a per-class table entry; the update is gated to variance-flagged front cells; a closed-form per-entry logistic delta; no global loss; freeze by count plus accuracy. GA evolution: population fitness, offline; here online per-class accumulation. Toom: hand-fixed interface laws; here they are learned.

**Exact new interaction:** A front-gate (neighborhood-variance indicator) meeting a per-class logistic delta with accuracy-gated freeze - no named method combines these; POTENTIALLY_DISTINCT; nearest NCA (different plastic object and signal routing).

**TEAM-F2 label:** KNOWN_VARIANT (3 retrieved sources — see PRIOR_ART_VERIFICATION_EXPANSION.md)

### 12. Verdict
**DEV: READY_FOR_PROTOTYPE → TEAM-L FINAL: READY_FOR_PROTOTYPE**

TEAM-G's dimensional incoherence is repaired exactly as prescribed (per-class logistic form) and the freeze rule is accuracy-gated; both are identity-preserving three-line patches. TEAM-H's cost correction (front detection is O(N) per step, parity overall) is incorporated rather than argued away. The remaining limitations - bulk blindness and rare-class defaults - are registered design points that the two-CA falsification test targets directly.


---

## 28. IDEA-0454 — Wound Closure Self-Repair

*Domain: Unconventional directions · Source: registry · prov_id: TEAM10C-03 · Lead weighted score: 3.4*

| Reviewer | Outcome |
|---|---|
| DEV verdict | READY_FOR_PROTOTYPE |
| **TEAM-L final** | **READY_FOR_PROTOTYPE** — Source-redundancy gate + damping close whack-a-mole; decisive 2x-fresh-retraining and 10% healthy-region bounds; repair-episode length remains un-derivable (compute-measurement flag). |
| TEAM-G adversary | NEEDS_REVISION — NEEDS_REVISION. The registered migration v_i = chi*grad(rho_gap) - mu*v_i has no source-redundancy constraint: rim migration opens new gaps behind migrating units (whack-a-mole lim |
| TEAM-H cost | DISADVANTAGE (1.2-2.0 (continuous monitoring tax + iterative repair episodes of unspecified length; episode length is the un-derivable term)) |
| TEAM-F2 prior art | COMBINATION — Self-repair in neuromorphic SNNs via astrocyte-like signals (Han et al. 2022 'Astromorphic Self-Repair'; Rastogi et al.  |

### 1. Formal definition
- **state**: N units: positions x_i in R^d, radii R_i > 0, summary statistics (covered-input count n_i in N; mean mu_i in R^d; covariance sketch C_i in R^{d x d}, stored diagonal for d > 64 [DEVELOPED]); velocities v_i in R^d. Coverage field rho(x) = sum_j K(x - x_j), K(z) = exp(-||z||^2/(2h^2)), h = mean radius [DEVELOPED]; target density rho_target(x) = rho_bar_H, frozen at wound detection = mean rho over healthy-region probes [DEVELOPED - the registered sketch used rho_target undefined]; gap field rho_gap(x) = max(0, rho_bar_H - rho(x)).
- **inputs**: Normal phase: the input stream x_t (inference inputs double as free coverage probes); wound trigger: a detected coverage gap. No replay data, no checkpoints (registered design point).
- **outputs**: Responses from units whose coverage contains the input, aggregated by inverse-distance weights over their statistics-based responses (registered inference).
- **parameters**: chi = 1.0 gradient gain; mu = 0.5 damping; delta_source = 0.3*rho_bar_H redundancy-gate slack; delta = 0.2*rho_bar_H closure/gap threshold; delta_rim = delta/2 rim level; sigma_xi = h/2 offspring divergence sd; lambda_r = 0.3 re-integration blend; T_repair = 200 repair-episode cap; T_probe = 5000 active-probe period; S = 512 active probes; Q = 32 wound consensus probes; k_NN = 5 slough neighbors; theta_s = 0.1 slough threshold; N_max = 4x initial unit count [DEVELOPED defaults].
- **memory**: persistent: O(N*(d + d^2)) floats for positions, radii, statistics (diagonal covariances beyond d=64) [DEVELOPED]; temporary during repair: wound-region hashed field grid O(grid_w) points - never a dense d-dimensional grid (exponential in d; TEAM-H flag honored) [DEVELOPED].
- **learning_variables**: The unit set (positions, statistics) and a wound state machine (normal -> repair -> normal).
- **update_variables**: v_i (migration velocity), x_i (positions), unit count (duplication at rim crossings, sloughing), summary statistics (re-integration blending).
- **domains**: x, mu, v, xi in R^d; rho, rho_bar_H, rho_gap in R_+; K: R^d -> (0,1]; gates and scores in [0,1]; thresholds delta*, dimensionless multiples of rho_bar_H.

### 2. Mathematical learning rule
**Update equations:**
- `Gap gradient (closed form, no backward pass - TEAM-H verified): grad rho_gap(x_i) = -grad rho(x_i) while rho_gap > 0, with grad rho(x) = -sum_j (x - x_j)/h^2 * K(x - x_j); the damped term -mu*v_i in the registered velocity law is the wave damping TEAM-G required alongside the new gate.`
- `[G-PATCH APPLIED - TEAM-G whack-a-mole finding] Source-redundancy gate: m_i = 1[rho_target(x_i) - (rho(x_i) - K(0)) < delta_source]; v_i <- m_i * (chi*grad rho_gap(x_i) - mu*v_i). rho(x_i) - K(0) is coverage at the unit's site excluding its own contribution: a load-bearing unit is anchored, so migration cannot open new gaps behind movers.`
- `Sequential position update in random order, each gate evaluated against the latest positions: x_i <- x_i + v_i * dt, dt = 1 [DEVELOPED - prevents simultaneous correlated departures from jointly opening marginal gaps].`
- `[DEVELOPED - TEAM-G hidden-op fill] Rim crossing (rho_gap(x_i) crosses delta_rim outward): duplicate x_i -> {x_i, x_i + xi}, xi ~ N(0, sigma_xi^2 * I_d); offspring and parent split the statistics (n_i/2 each; C_i/2 each; means at the two positions); proliferation capped at 1.5x the pre-wound unit count (bounds registered failure mode 2, blind tiling).`
- `[DEVELOPED - TEAM-G hidden-op fill] Re-integration: for repaired unit u and its nearest healthy survivor s: w = lambda_r * n_s; mu_u <- (n_u*mu_u + w*mu_s)/(n_u + w); C_u <- same count-weighted blend; repaired function is rebuilt from surviving distributional knowledge (registered).`
- `Closure: max over the wound-region probe grid of rho_gap < delta ends the episode; hard cap T_repair steps, else abort and resume normal learning [DEVELOPED - bounds TEAM-H's 'unspecified episode length'; scoping the registered global max_x to the wound region plus margin h].`
- `[DEVELOPED] Sloughing: score(u) = exp(-||mu_u - mu_NN(u)||^2/(2h^2)) with mu_NN the k_NN-neighbor weighted mean; remove unit u iff score < theta_s AND n_u < 0.05 * n_init (statistically inconsistent AND effectively dead).`

**Term-by-term:**
- Kernel-field gradients are analytic; chi scales the pull toward deficit; mu damps velocity so the flow cannot overshoot.
- The gate makes 'move only if source-redundant' explicit: if removing self opens a gap above delta_source, the unit is load-bearing and its velocity is zeroed; together with damping this is TEAM-G's required wave control.
- Sequential gated updates stop waves: a unit's gate is checked against the field its predecessors have already changed.
- The registered 'duplicate with divergent offspring' now has an initialization: offspring inherit half the parent's count mass and covariance sketch, diverging in position only.
- The registered 'averaging with survivors' local input statistics' now has an equation: a count-weighted blend with the nearest healthy survivor.
- The closure test is evaluated on the wound region each repair step, with a hard episode cap so the cost term is derivable.
- The registered 'survival threshold' is concrete: a unit is sloughed only when both statistically inconsistent and dead.

**Observable:** U, n, i, t,  , p, o, s, i, t, i, o, n, s,  , a, n, d,  , s, t, a, t, i, s, t, i, c, s, ;,  , r, h, o, _, g, a, p,  , a, t,  , p, r, o, b, e,  , p, o, i, n, t, s, ;,  , w, o, u, n, d,  , t, r, i, g, g, e, r,  , e, v, e, n, t, s, ;,  , c, l, o, s, u, r, e,  , t, e, s, t,  , v, a, l, u, e, s, .,  , A, l, l,  , i, n, t, e, r, n, a, l,  , t, o,  , t, h, e,  , u, n, i, t,  , s, e, t,  , -,  , n, o,  , d, a, t, a,  , r, e, p, l, a, y, .

**Learned:** P, o, s, i, t, i, o, n, s, ,,  , s, t, a, t, i, s, t, i, c, s, ,,  , a, n, d,  , t, h, e,  , u, n, i, t,  , s, e, t,  , -,  , t, h, e,  , c, o, v, e, r, a, g, e, /, r, e, p, a, i, r,  , s, t, a, t, e, .,  , N, o, r, m, a, l, -, p, h, a, s, e,  , c, o, v, e, r, a, g, e,  , l, e, a, r, n, i, n, g,  , (, o, n, l, i, n, e,  , c, o, m, p, e, t, i, t, i, v, e, /, s, t, a, t, i, s, t, i, c, s,  , u, p, d, a, t, e, s, ),  , i, s,  , i, n, h, e, r, i, t, e, d,  , u, n, c, h, a, n, g, e, d, .

### 3. Step-by-step learning algorithm
```text
1. step 1 (normal): serve inputs; passive probes: rho_gap(x_t) at every incoming input via spatial hash, O(neighbors); every T_probe steps: S active probes over the running input bounding box.
2. step 2 (wound trigger): if >= Q probes in one locality have rho_gap > delta: freeze normal learning; estimate and freeze rho_bar_H from healthy-region probes; delimit wound region (bounding box of triggering probes + margin h).
3. step 3 (repair loop, <= T_repair steps): compute gates m_i (source redundancy); velocities; sequential gated moves; duplicate at rim crossings (cap); slough checks; closure scan over the wound grid.
4. step 4 (end): on closure or abort: re-integration blending of repaired units with nearest healthy survivors; resume normal learning.
```
**On each training example:** Normal phase: each input is served and doubles as a free probe. Wound repair is event-driven, not per-example; normal learning is frozen during an episode (registered).

**Changes:** During repair: unit positions, unit count, statistics blending. Nothing else.

**Unchanged:** During repair: the normal learning rule (frozen) and healthy units outside the gate. Outside wounds: everything.

### 4. Knowledge acquisition
New inputs normally update unit statistics through ordinary coverage learning; the wound path turns degradation itself into the learning event. When probes reveal a region where rho_gap exceeds threshold, the system freezes rho_bar_H and ordinary learning, then treats the gap as the target: healthy units compute the gap gradient and migrate, but only after the source-redundancy gate confirms their departure opens no new wound. Units crossing the rim duplicate with divergent offspring that inherit split statistics; repaired units blend their statistics with the nearest healthy survivor's, so the closed wound inherits distributional knowledge from survivors rather than exact parameters. Zero replay data is consumed: the only repair signal is the system's own coverage field.

### 5. Retention
What persists is the unit set with positions, radii, and summary statistics - the entire memory substrate (registered). Repaired units keep their blended statistics permanently; offspring keep their split inheritance; nothing decays after closure. The frozen rho_bar_H is discarded at episode end (temporary). Sloughing is the only deletion path, gated by joint inconsistency and dead coverage. Because repair edits the same substrate normal learning writes, repaired function persists under the same dynamics as originally learned function - no separate repair memory, no checkpoint. Wound state-machine state does not persist; episodes are self-contained.

### 6. Generalization
Generalization is metric proximity to surviving statistics: novel inputs falling in repaired coverage are answered by nearest migrated units whose statistics were blended from healthy survivors (registered). Repair therefore generalizes the survivors' distributional knowledge into the gap - and cannot exceed what survivors retained (registered cap).

**Synthetic example:** 2-D vector quantizer, 256 units over a bimodal blob; delete one lobe (30%); zero-replay repair: migrated, re-integrated units answer held-out lobe inputs at quantization error <= 1.5x pre-wound.

### 7. Learning stability
- **convergence**: Argued, not proven: damped gradient flow with anchored (non-redundant) sources moves coverage mass strictly from redundant to deficient locations; with sequential updates and finitely many units, wound-region gap mass decreases up to kernel rearrangement effects; closure is tested every step and the episode is capped. No formal proof.
- **oscillation_divergence**: TEAM-G's whack-a-mole waves are suppressed by the redundancy gate: a mover must leave coverage >= rho_target - delta_source behind. Damping -mu*v_i prevents overshoot oscillation; sequential gated updates handle correlated departures. Residual: if no surrounding unit is redundant, migration starves - closure then never triggers and the episode aborts at the cap (honest failure, not waves).
- **catastrophic_interference**: Normal learning is frozen during repair (registered), so no interference with healthy function; the gate prevents sacrificing healthy coverage; sloughing is bounded by the dead-coverage condition.
- **initialization_sensitivity**: Repair start depends on rho_bar_H estimated from survivors: wounds covering most of the support degrade the estimate - the honest cap registered as 'repair quality capped by survivors' statistics'. The dynamics themselves have no random init except offspring noise xi.
- **numerical_stability**: Kernel values bounded in (0,1]; sums via spatial hashing; gradient magnitude bounded by 1/h; blend denominators positive by construction (n_u + w > 0). No overflow paths.
- **noise_sensitivity**: Wound triggering needs Q = 32 consensus probes; offspring noise xi aids exploration; survivor-mean noise blends out through count weighting. Failure regime: distinctive-region damage - survivors hold no statistics of the wound's cluster, so repair tiles blind (registered, honest).

### 8. Computational analysis
- **per_step_cost**: Normal: inference O(neighbors) via spatial hash; passive probes free (attached to inputs); active monitoring O(S * N_hash) every T_probe steps (amortized). Repair episode - TEAM-H's iterative solve of unspecified length, bounded here by T_repair = 200: per step, gates O(N_hash), velocities O(N * neighbors * d), duplication O(1) each, closure scan O(grid_w) over the local wound grid (never dense in d) [DEVELOPED].
- **hidden_operations**: Registered omissions per TEAM-G/H, all now specified: offspring-statistics initialization (eq 4), re-integration averaging (eq 5), rho_target definition (s1), probe schedule (passive + active, s3), episode-length bound (T_repair), wound-grid representation (hashed local).
- **baseline_comparison**: vs conventional capacity repair (insert units at gap centroids + local SGD refit on resampled region data; TEAM-H baseline) and fresh retraining: TEAM-H scores DISADVANTAGE, multiplier about 1.2-2.0x (task brief cites 1.1-2.5x): the continuous monitoring tax plus iterative episodes buy zero-replay, zero-checkpoint repair. Reference conventional trainer: online VQ (one competitive update per example, O(k*d)); repair cost is strictly additional.
- **fairness_caveat**: Data-replaying baselines should win repair quality by construction; equal-wall-clock comparisons flatter neither side - the mechanism's claim must be tested at zero replay budget, with both budgets reported. The monitoring tax depends on T_probe; a hostile schedule makes it arbitrary.

**TEAM-H independent derivation:** forward=Normal coverage learning (inherited) + continuous coverage-field monitoring: probes via spatial hashing O(N) per probe (probe schedule unspecified — if per-step, a real per-step tax); wound detection threshold O(1).; update=Repair episode: migration dynamics v_i = chi*grad(rho_gap) - mu*v_i per unit O(neighbors * d) per repair step x N units; proliferation spawns O(1) each; closure test max_x rho_gap < delta: global field scan O(grid) per repair step — an ITERATIVE DYNAMICAL SOLVE with UNSPECIFIED episode length (the missing cost term; flagged, not rewarded).; backward_required=None — verified (kernel-field gradients are closed-form analytic; proliferation is structural). But gradient-free is not cheap: repair is an iterative solve of unspecified length.; memory traffic=Dominant during repair: unit positions O(N) reads + coverage-grid writes O(grid) per repair step; monitoring reads O(N) per probe during normal operation.; persistent=Unit positions, radii, summary stats O(N) — light.; temporary=Coverage-field grid during repair — representation over d-dim space UNSPECIFIED (a dense grid is exponential in d; hashed/local is assumed) — flagged.; inference=Aggregate over units whose coverage contains the input O(neighbors) — cheap.; scaling dominant term=repair_steps x N x neighbors*d per episode; monitoring O(N)/probe; closure scan O(grid)..

### 9. Scaling hypothesis
- **sequence_length**: Unbounded input stream; repair episodes bounded by T_repair; monitoring amortized over the stream.
- **representation_dimension**: d arbitrary; covariances go diagonal for d > 64 [DEVELOPED]; hashed coverage queries degrade in very high d (curse of dimensionality) - prototype scope d <= 64.
- **concept_count**: N units, capped at 1.5x per episode and N_max = 4x initial overall [DEVELOPED] against accumulation across repeated wounds.
- **dataset_size**: No stored dataset at all (registered design point); only per-unit counts and statistics accumulate.
- **memory_capacity**: O(N*(d + d^2)) floats (diagonal beyond d = 64); the coverage grid is temporary only.

### 10. Minimal falsification experiment
- **task**: Registered test: delete 30% of units from a trained vector quantizer; rim-migration repair with zero replay; held-out quantization error versus twice a fresh-retraining baseline.
- **dataset_generation**: 2-D bimodal and 32-d Gaussian-mixture toys; 100k training samples; deletion regimes: random 30% and clustered-lobe 30%.
- **model_size**: 256 units; d=2 and d=32; about 256*(d+d^2) floats (diagonal at 32).
- **baselines**: Fresh retraining from scratch (SGD, matched wall-clock); no-repair ablation; insert-at-gap + local SGD on replayed region data.
- **seeds**: 10.
- **compute_measurement**: Wall-clock plus op counts; repair-episode lengths logged.
- **quality_measurement**: Held-out quantization error post-repair; closure events; healthy-region error drift during repair.
- **failure_threshold**: Fail if repaired error > 2x fresh retraining (registered) or healthy-region error degrades > 10%.
- **null_expectation**: Repair equals no-repair (gate starves migration) or closure never triggers within the cap (waves persist despite the gate).

### 11. Prior-art differentiation
**Closest existing equation/algorithm:** Growing Neural Gas (Fritzke 1995; high confidence); Neural Gas (Martinetz and Schulten 1991; medium confidence); NCA regrowth (Mordvintsev et al. 2020; medium confidence).

**Side-by-side:** GNG inserts nodes at maximum global quantization error as data streams in; no damage concept, no source constraint. Here: repair triggered by detected coverage loss with zero data; migration gated by source redundancy; rim duplication inherits split statistics; survivors' statistics blended into repaired units. NCA regrowth: a fixed-size network regenerates channels by gradients; here a variable-size metric cover moves and duplicates units.

**Exact new interaction:** Damage-triggered, data-free rim migration with move-only-if-source-redundant gating plus statistics-inheriting duplication - no named method combines these; POTENTIALLY_DISTINCT; confirm via search: coverage repair without data replay.

**TEAM-F2 label:** COMBINATION (4 retrieved sources — see PRIOR_ART_VERIFICATION_EXPANSION.md)

### 12. Verdict
**DEV: READY_FOR_PROTOTYPE → TEAM-L FINAL: READY_FOR_PROTOTYPE**

TEAM-G's whack-a-mole objection is met by the source-redundancy gate plus the registered damping term, and its two required fills (offspring statistics, re-integration) are now equations; rho_target, the probe schedule, and episode length are defined and bounded. The cost position is honest: TEAM-H scores a 1.2-2.0x disadvantage, the price of zero-replay repair. The mechanism can genuinely repair partial damage; distinctive-region damage remains an admitted, registered ceiling.


---

## 29. IDEA-0402 — Learned Commutation License Algebra

*Domain: Concept formation and compositional learning · Source: registry · prov_id: TEAM09B-03 · Lead weighted score: 3.4*

| Reviewer | Outcome |
|---|---|
| DEV verdict | READY_FOR_PROTOTYPE |
| **TEAM-L final** | **READY_FOR_PROTOTYPE** — Confluence closed by scope-disjoint licenses + canonical orientation; alpha-spending bounds false licenses; decisive planted-truth precision/recall; 4n-forward probe cost budgeted at 1 test/100 compositions. |
| TEAM-G adversary | NEEDS_REVISION — NEEDS_REVISION. (1) Pairwise acceptance does not imply a confluent rewrite system: canonicalization via the license set is path-dependent without critical-pair arbitration - regist |
| TEAM-H cost | DISADVANTAGE (1.1-1.5 (scheduled 4n-forward probes on top of unchanged training; the purchased good is algebraic transfer, not compute)) |
| TEAM-F2 prior art | KNOWN_VARIANT — Statistical symmetry discovery from data: SymmetryGAN (Desai, Nachman, Thaler 2021, retrieved) discovers invariances of  |

### 1. Formal definition
- **state**: Concept/operator set V (|V| = K_c); each concept C owns a module f_C: R^{d_C} -> simplex Delta^{M_b - 1} (MLP 2x32, trained conventionally - inherited backprop, baseline cost); composition terms over V; context x in X subset R^{d_x}; context guard codebook: k-means, |K_max| = 64 cells, frozen at start [DEVELOPED]; license table L_set: entries (A, B, K, orientation, confidence e_L >= 0, evidence count n_L in N).
- **inputs**: Stream of compositions (term, x, observed outcome o in O_b) from tasks or a simulator; self-supervised order-swap experiments when simulator queries exist (registered); otherwise passive logs, used only as candidates [DEVELOPED].
- **outputs**: Prediction for a composition = module execution on the canonical (license-normalized) term order within the context's guard; the canonical form also enables execution caching (registered, unrealized saving).
- **parameters**: eps = 0.05 nats mean-distance threshold; eps2 = 0.10 nats max-distance threshold; n = m = 30 paired samples per test (registered n >= m made exact); alpha_0 = 0.05 total acceptance level (sequential spending); s_min = 10 co-occurrences to nominate a candidate; test budget: 1 test per T_sched = 100 compositions; re-acceptance sample size n' = 60 [DEVELOPED defaults].
- **memory**: persistent: license table O(|L| * guard size) + module weights (conventional); temporary: equivalence-test sample buffers O(n * M_b).
- **learning_variables**: The license set (structural: accept, promote, demote) and per-license confidences e_L, counts n_L (parametric).
- **update_variables**: License table insertions (acceptance), promotions to type-class rules, demotions on counterexamples; the spent-alpha counter t.
- **domains**: D_JS: Delta^{M_b-1} x Delta^{M_b-1} -> [0, ln 2] nats (Jensen-Shannon [DEVELOPED]); eps, eps2 in nats; guards K are subsets of the 64-cell index set; orientation: a total order on V (lexicographic concept IDs); e_L >= 0; t in N.

### 2. Mathematical learning rule
**Update equations:**
- `Equivalence test for candidate (A, B, K): draw n = m = 30 contexts x_i in K; d_i = D_JS(out(A*B, x_i), out(B*A, x_i)); accept iff mean_i d_i < eps AND max_i d_i < eps2 AND two one-sided tests (TOST) at spent level alpha_t = alpha_0/(t+1), t = tests so far [G-PATCH APPLIED - TEAM-G multiple-testing finding: sequential spending bounds cumulative false licenses at alpha_0]. Cost per test: 4n module forwards (2 orders x n samples x 2 modules - TEAM-H OVERTURNED the registry's 'two composed predictions'; the registered n >= m requirement forces this) plus O(n*M_b) distances.`
- `[G-PATCH APPLIED - TEAM-G non-confluence finding, using G's own scope-disjointness alternative] Confluence policy: reject candidate (A, B, K) if any existing license (C, D, K') satisfies K intersect K' != empty AND {A,B} intersect {C,D} != empty (two rules could rewrite one term-context). Orientation: store each rule oriented toward the lexicographically smaller concept; every rewrite decreases the index-inversion count, so the system terminates; disjoint guards give no critical pairs, hence local confluence; Newman's lemma gives global confluence - canonicalization is path-independent by construction and the registered arbitration worry disappears (at most one license applies per term-context).`
- `Demotion (registered): any later executed ordered pair inside K with d > eps2 deletes the license; re-acceptance requires a fresh full test with n' = 60 [DEVELOPED hysteresis against accept/demote churn].`
- `[DEVELOPED - makes the registered transfer claim operational] Type-class promotion: with declared concept types tau(C), a class license (tau_A, tau_B, K) is created once >= 3 distinct pair licenses of the same type pair have passed in K; it rewrites any type-matching pair in K; the same disjointness check applies at type level; a counterexample to a class license demotes only the class license (surviving pair licenses stand).`
- `Scheduling [DEVELOPED - TEAM-G hidden-op fill]: candidates = concept pairs co-occurring >= s_min times inside one guard; at most 1 test per 100 compositions, priority by co-occurrence; passive-log mode requires context-matched pairs (context distance < delta_m) and yields candidates only, never direct acceptances (order in logs is policy-confounded).`

**Term-by-term:**
- Paired same-context executions of both orders; JS distance is bounded in nats; the mean and max clauses implement the registered two-threshold test; TOST at the spent level is TEAM-G's control on false-license accumulation.
- TEAM-G's confluence requirement is met by its scope-disjointness alternative: no two licenses can compete on one term-context; orientation plus inversion-decrease gives termination; disjoint guards plus Newman give confluence - so the registered canonicalization is well-defined and arbitration logic is unnecessary.
- The registered demotion on counterexample, hardened by a doubled re-acceptance sample so noisy thresholds cannot oscillate a license.
- The registered generalization (licenses transfer across same-type pairs) operationalized: pair-level evidence promotes to type-class rules; counterexamples demote class rules alone.
- TEAM-G's scheduling gap closed: a co-occurrence-driven queue under a hard budget; passive logs are confounded because observed order tracks policy, so they only nominate candidates.

**Observable:** E, x, e, c, u, t, e, d,  , c, o, m, p, o, s, i, t, i, o, n, s, ,,  , c, o, n, t, e, x, t, s, ,,  , o, u, t, c, o, m, e, s,  , (, s, i, m, u, l, a, t, o, r,  , o, r,  , l, o, g, s, ), ;,  , o, r, d, e, r, -, s, w, a, p,  , e, x, p, e, r, i, m, e, n, t,  , o, u, t, c, o, m, e, s, ;,  , a, l, l,  , s, i, g, n, a, l, s,  , a, r, e,  , b, e, h, a, v, i, o, r, a, l,  , -,  , n, o,  , t, r, u, e, -, l, o, s, s,  , a, c, c, e, s, s,  , n, e, e, d, e, d, .

**Learned:** T, h, e,  , l, i, c, e, n, s, e,  , t, a, b, l, e,  , (, s, t, r, u, c, t, u, r, e, ,,  , o, r, i, e, n, t, a, t, i, o, n, ,,  , g, u, a, r, d, s, ,,  , c, o, n, f, i, d, e, n, c, e, s, ), .,  , M, o, d, u, l, e,  , w, e, i, g, h, t, s,  , t, r, a, i, n,  , b, y,  , t, h, e, i, r,  , o, w, n,  , c, o, n, v, e, n, t, i, o, n, a, l,  , S, G, D,  , o, u, t, s, i, d, e,  , t, h, i, s,  , m, e, c, h, a, n, i, s, m,  , (, r, e, g, i, s, t, e, r, e, d, :,  , c, o, n, c, e, p, t,  , i, n, t, e, r, n, a, l, s,  , u, n, c, h, a, n, g, e, d,  , b, y,  , l, i, c, e, n, s, i, n, g, ), .

### 3. Step-by-step learning algorithm
```text
1. step 1: on a composition request: determine guard K(x); normalize the term via oriented licenses applicable in K (unique normal form - confluent by policy); execute the modules once on the canonical order.
2. step 2: log (term, x, o); update co-occurrence counts, O(1).
3. step 3: every T_sched compositions: pick the top co-occurrence candidate with no conflicting license; run the equivalence test (4n module forwards, TOST at spent level alpha_t).
4. step 4: on pass: orient, disjointness-check, insert license; on fail: record spent level, no insert.
5. step 5: on any executed pair in a licensed guard with d > eps2: demote (class licenses demote alone).
6. step 6: when a third pair license of one type pair passes in K: create the type-class license (same disjointness check).
```
**On each training example:** Each composition is one inference-plus-log event; license-layer work is event-gated (tests amortized at 1 per 100 compositions); modules train by their own conventional gradient descent in parallel (inherited, unchanged).

**Changes:** The license table (insertions, orientations, promotions, demotions) and the spent-alpha counter.

**Unchanged:** Module weights (licensing never touches them - registered); the frozen context codebook; the execution semantics of single modules.

### 4. Knowledge acquisition
Knowledge acquisition is behavioral: the system runs both orders of a candidate composition on the same guard contexts and compares outcome distributions. If 30 paired executions show mean and max JS-distance under threshold with sequential-spending significance, the pair is licensed - order-freedom becomes a stored, oriented rewrite rule with a context guard, not a weight change. Further order-invariant executions accumulate confidence; one counterexample beyond eps2 deletes the license; three independently licensed pairs of the same type pair promote to a type-class license that transfers to never-tested pairs (registered transfer). Acceptance is confluence-guarded: a candidate that would overlap an existing license's scope is refused, so the learned algebra stays a conflict-free set of oriented swaps.

### 5. Retention
Licensed rules persist indefinitely with their confidence counts; nothing decays. Demotion is the only deletion path - evidence-based, not time-based - so a license that survives its guard's data outlives task changes (registered: order-freedom survives task changes better than task-specific weights). Modules persist by their own conventional training; licenses are orthogonal to weights and survive fine-tuning unless outcomes shift enough to trigger counterexample demotion. Rejected candidates leave a spent-alpha record, preventing silent re-testing loops. Type-class licenses persist like pair licenses but demote alone. The only ephemeral license state is the in-test sample buffer.

### 6. Generalization
A license learned for (A, B) in guard K rewrites any composition containing A*B inside K; promotion extends this to type-matched pairs (A', B') never tested (registered generalization, operationalized). Canonicalization composes: A*B*C normalizes through each applicable license; the confluence policy guarantees a unique final order regardless of rewrite path.

**Synthetic example:** 12 operators, planted truth: 5 pairs commute in guard K1, 7 do not. After licensing, a novel term C*A*B (C never co-tested with A) canonicalizes correctly because (A,B)'s license applies by type and guard, not by co-history.

### 7. Learning stability
- **convergence**: Argued for the license set: the pair-x-guard space is finite; sequential spending bounds false accepts (cumulative <= alpha_0); counterexample demotion removes true non-commuters; churn is damped by the n' = 60 re-acceptance rule. No proof the accepted set converges to the true commutation relation.
- **oscillation_divergence**: License churn is possible at threshold noise - damped by stricter re-acceptance and by spending (each retest consumes budget). The rewrite system itself cannot oscillate: termination holds because every rewrite strictly decreases the inversion count.
- **catastrophic_interference**: None within the license layer: demotion is targeted at a single license; modules are untouched by licensing (registered). Retained registry risk: a false license that never meets a counterexample persists silently - spending bounds its creation rate, not its lifetime.
- **initialization_sensitivity**: The frozen k-means codebook determines guard granularity - a breadth/false-accept tradeoff made before learning; module training order affects outcome noise but paired same-context designs cancel module drift within a test.
- **numerical_stability**: JS divergence is bounded in [0, ln 2]; TOST on a bounded statistic with n = 30 is stable; zero-probability outcomes are smoothed (+1e-9) before JS [DEVELOPED].
- **noise_sensitivity**: The registered failure mode (false licenses from weak tests) is addressed by spending plus the max-distance clause eps2, so one wild sample blocks acceptance; passive-log confounding is contained by context matching (candidates only).

### 8. Computational analysis
- **per_step_cost**: Per composition: O(|L|) rewrite checks plus one canonical execution - negligible against predictor cost (TEAM-H verified). Per license test: 4n = 120 module forwards plus O(n*M_b) distances, amortized at <= 1 test per 100 compositions, i.e., about 1.2 extra module forwards per composition at n = 30 [TEAM-H OVERTURNED the registry's 'two composed predictions': its own sketch requires n >= m paired samples]. Scheduling bookkeeping O(1) amortized.
- **hidden_operations**: Registered omissions per TEAM-G/H, now specified: test scheduling over the combinatorial candidate space (bounded by s_min and the budget), the per-sample composed executions (the 4n), arbitration among conflicting licenses (now unnecessary by the confluence policy), passive-mode confounding control (context matching).
- **baseline_comparison**: vs the same modules trained conventionally with design-fixed composition order (TEAM-H baseline): DISADVANTAGE 1.1-1.5x - scheduled 4n-forward probes on top of unchanged module training (inherited backprop stays the dominant cost). Reference architecture: modules are 2x32 MLPs; a comparable monolithic composition net (2x64) trained by GD pays about 2x forward in backward per example and cannot factorize order-freedom at all.
- **fairness_caveat**: The purchase is algebraic transfer (order-freedom reusable across pairs), not compute: equal-accuracy comparisons must include order-swap generalization tasks or the license layer reads as pure overhead. Simulator availability changes both cost and evidence quality (passive mode is weaker).

**TEAM-H independent derivation:** forward=Normal module predictions (inherited); per composition: license rewrite checks O(|L|) — negligible.; update=Per license test: TWO composed evaluations x n >= m samples = 4n module forwards (the registry's 'two composed predictions' undercounts by the factor n — OVERTURNED as stated; its own math requires n paired samples) + O(n*d) outcome distances; scheduling order-swap experiments inside the stream; license table update O(1).; backward_required=None for the license layer — verified (equivalence tests are measurements); the modules themselves train conventionally (inherited backprop, baseline cost).; memory traffic=Sample buffers O(n*d) per test; license table O(|L|) checks per composition.; persistent=License table with context guards O(|L| * guard size).; temporary=Equivalence-test sample buffers O(n*d).; inference=O(|L|) rewrite checks + canonical execution — near-zero overhead; canonical form enables caching (potential saving, unrealized in the sketch).; scaling dominant term=4n module forwards per license test x test schedule; |L| rewrite checks per composition; license-set growth..

### 9. Scaling hypothesis
- **sequence_length**: Composition terms up to about 12 operators are practical (rewrite checks O(|L| * len)); the guard is determined per composition.
- **representation_dimension**: d_x context dims (8 in the falsifier); 64 guard cells; module dimensions inherited and unchanged.
- **concept_count**: K_c concepts give K_c(K_c - 1)/2 pairs x 64 guards of candidate space; acceptances are bounded by alpha_0 spending; the confluence policy caps coexisting licenses around any concept.
- **dataset_size**: Any stream; each license needs s_min co-occurrences plus n = 30 paired executions.
- **memory_capacity**: O(|L| * guard) persistent plus O(n * M_b) buffers; |L| stays small in practice because scopes are disjoint.

### 10. Minimal falsification experiment
- **task**: Registered test: precision/recall of learned licenses on held-out order swaps with planted true and false commutation.
- **dataset_generation**: K_c=12 operators, d_x=8; 5 pairs truly commute in guard K1, 7 do not; outcomes = fixed response maps + noise; 200k compositions; 500 held-out swaps.
- **model_size**: 12 modules x 2x32 MLPs (about 26k params) plus the license table.
- **baselines**: Never-swap (recall 0); random-swap (precision = 5/12); fixed-threshold no-spending ablation; monolithic 2x64 net.
- **seeds**: 20 (tests are noisy).
- **compute_measurement**: Module-forward counts per accepted license; wall-clock.
- **quality_measurement**: License precision/recall on held-out swaps; composed accuracy with vs without canonicalization.
- **failure_threshold**: Fail if precision <= base rate + 0.05 or recall < 0.3; no-spending ablation must be worse.
- **null_expectation**: Licenses uncorrelated with planted truth (precision about 0.42): the equivalence test cannot separate true commutation from noise.

### 11. Prior-art differentiation
**Closest existing equation/algorithm:** Knuth-Bendix completion (Knuth and Bendix 1970; high confidence); fixed VSA binding algebra (Plate 1995; Kanerva 2009; high confidence); Angluin L* active DFA learning (high confidence; nearest active relative).

**Side-by-side:** KB derives rewrite rules exactly from given axioms via critical pairs, guaranteeing confluence, offline. Here rules are induced statistically from noisy paired behavioral outcomes, context-guarded, confidence-counted, demotable, online; confluence maintained by scope-disjoint acceptance plus canonical orientation instead of critical pairs. VSA assumes the binding algebra by design; here commutation is the learned object.

**Exact new interaction:** Spending-controlled statistical equivalence acceptance meeting an online rewrite system kept confluent by construction - no named method combines these; POTENTIALLY_DISTINCT; confirm via search: statistically induced rewrite rules.

**TEAM-F2 label:** KNOWN_VARIANT (4 retrieved sources — see PRIOR_ART_VERIFICATION_EXPANSION.md)

### 12. Verdict
**DEV: READY_FOR_PROTOTYPE → TEAM-L FINAL: READY_FOR_PROTOTYPE**

TEAM-G's decisive non-confluence gap is closed by its own scope-disjointness alternative plus canonical orientation, giving a terminating, confluent-by-construction rewrite system, and false-license accumulation is bounded by sequential alpha-spending. TEAM-H's corrected cost (4n module forwards per test) is registered and budgeted at one test per hundred compositions. The learned algebra is honestly scoped to conflict-free oriented swaps, and the planted-domain test decides precision and recall.


---

## 30. IDEA-0399 — Probe-Then-Merge Behavior Grammar

*Domain: Concept formation and compositional learning · Source: registry · prov_id: TEAM09A-24 · Lead weighted score: 3.4*

| Reviewer | Outcome |
|---|---|
| DEV verdict | READY_FOR_PROTOTYPE |
| **TEAM-L final** | **READY_FOR_PROTOTYPE** — Risk-weighted probes + minimum-separation commitment gate registered; steps-to-90% as primary currency measures exactly the claimed benefit; decisive 0.9x-step and 5x-wall-clock thresholds. |
| TEAM-G adversary | NEEDS_REVISION — NEEDS_REVISION. (1) The registered probe rule a* = argmax_a sum_j pi_j*KL(P_j||P_pool) has no risk/cost term: information-only probing is unsafe in costly environments - require a  |
| TEAM-H cost | PARITY (1.0-1.3 (online parse + event-gated probes ~ amortized EM re-passes; probes add environment cost that batch induction defers into data collection)) |
| TEAM-F2 prior art | COMBINATION — Query learning: Angluin 1987 'Learning regular sets from queries and counterexamples' and Angluin 1988 'Queries and Conc |

### 1. Formal definition
- **state**: Grammar G: productions P -> alpha over the terminal alphabet Sigma (action and observation tokens), each with count n(P -> alpha) in N; smoothed probabilities p(P -> alpha) = (n + 0.5)/(sum_alpha'(n + 0.5)) [DEVELOPED]; per-episode parse state; probe bandit values V(state, a) in R keyed by parse-state signature and action.
- **inputs**: Interactive environment episodes: alternating actions a in A (|A| = 4 in the gridworld falsifier) and observations o in Sigma_obs; episodes of at most len_max = 200 tokens.
- **outputs**: Response prediction P_hat(o | action sequence) by grammar parse; compressed episode logs (registered: the grammar doubles as log compression); probe action choices.
- **parameters**: k <= 20 merge candidates; l = 4 probe-horizon tokens; theta_c = 0.7 commit posterior threshold, dimensionless; kappa_min = 0.1 nats minimum expected separation; R_max = 3 probes per failure; lambda_risk = 0.5 (dimensionless weight on normalized cost); rho_v = 0.1 probe-value rate; alpha_s = 0.5 smoothing constant; G_max = 5000 production cap [DEVELOPED defaults].
- **memory**: persistent: grammar counts O(G) + probe values O(states x |A|); temporary: parse chart O(len * G), candidate lists O(k), candidate-evaluation buffers O(k * |A| * l).
- **learning_variables**: Grammar structure (merges, new productions) and production counts; probe-policy values V.
- **update_variables**: Candidate posteriors pi_j (proper Bayes per probe), production counts (success reinforcement), V(state, a) (realized discriminative power), grammar size.
- **domains**: pi in simplex Delta^{k-1}; KL in nats >= 0; counts in N; V in R; c_hat(a) in [0,1] normalized action cost; l, k, R_max integers.

### 2. Mathematical learning rule
**Update equations:**
- `Parse each episode O(len * G) (chart parser over action-observation tokens); on parse failure at position t: enumerate k <= 20 candidate merges that would repair the parse [DEVELOPED: (i) digram merges of existing nonterminals whose span covers the failure context, (ii) a new production over the failing token span of length <= 3]; priors pi_j = 1/k.`
- `[DEVELOPED - registers TEAM-G's hidden cost] Candidate response models: P_j(. | a) = predictive distribution over the next l observation tokens obtained by parsing/simulating action a's continuation under the grammar modified by candidate merge j - cost O(k * |A| * l * G) per selection (the registry's O(k*|A|) hid the per-candidate grammar evaluation; TEAM-G axis 2).`
- `[G-PATCH APPLIED - TEAM-G risk finding] Probe selection: a* = argmax_a [ sum_j pi_j * KL(P_j(. | a) || P_pool(. | a)) - lambda_risk * c_hat(a) ], with P_pool the candidate-pool mixture and c_hat(a) the empirical normalized cost of a (environment cost signal when present, else the probe-bandit average) [DEVELOPED]; the registered information-only argmax is recovered at lambda_risk = 0.`
- `Bayes update after response r: pi_j <- pi_j * P_j(r | a*) / sum_j' pi_j' * P_j(r | a*) - proper, closed form (TEAM-G axis 1 verified).`
- `[G-PATCH APPLIED - TEAM-G premature-commitment finding] Commitment gate: apply the merge argmax_j pi_j only if pi_(1) >= theta_c; otherwise re-probe (eq 3) while the expected separation >= kappa_min and probes used < R_max; otherwise abort the merge (log an uninformative failure; grammar unchanged).`
- `[DEVELOPED - closes TEAM-H's underspecified 'reinforce productions on successes'] Count-based reinforcement, no backward pass: productions used in correctly parsed and rewarded episodes get n(P -> alpha) += 1; probabilities re-smoothed per s1.`
- `Probe values: V(state, a) <- (1 - rho_v) * V(state, a) + rho_v * (pi_(1) - pi_(2)) realized after the probe [DEVELOPED: registered 'probe-policy values update from realized discriminative power' made concrete].`

**Term-by-term:**
- A parse failure localizes exactly where the grammar's model of the environment breaks; candidates are repair-shaped edits (digram merges or short new productions), as registered.
- Each candidate's prediction requires evaluating the grammar modified by that merge; the horizon cap l bounds the cost the registry hid inside O(k*|A|).
- TEAM-G's risk repair: expected information minus estimated action cost; setting lambda_risk = 0 recovers the registered objective verbatim.
- The registered proper-Bayes posterior over candidates; likelihoods come from the modified grammars of eq 2.
- TEAM-G's premature-commitment repair: commit only on a concentrated posterior; re-probe while information remains; abort rather than merge blindly.
- TEAM-H's underspecified reinforcement made count-based: successes increment production counts and probabilities are re-smoothed; zero gradients, preserving the verified Bayesian reading.
- The probe bandit accumulates realized discriminative power per state-action, so future probe choices reuse probing experience.

**Observable:** E, p, i, s, o, d, e, s,  , (, a, c, t, i, o, n, s, ,,  , o, b, s, e, r, v, a, t, i, o, n, s, ), ;,  , p, a, r, s, e,  , s, u, c, c, e, s, s, e, s,  , a, n, d,  , f, a, i, l, u, r, e, s, ;,  , p, r, o, b, e,  , r, e, s, p, o, n, s, e, s, ;,  , e, n, v, i, r, o, n, m, e, n, t,  , c, o, s, t,  , s, i, g, n, a, l,  , w, h, e, n,  , t, h, e,  , e, n, v, i, r, o, n, m, e, n, t,  , p, r, o, v, i, d, e, s,  , o, n, e, .

**Learned:** G, r, a, m, m, a, r,  , s, t, r, u, c, t, u, r, e,  , a, n, d,  , c, o, u, n, t, s, ;,  , p, r, o, b, e,  , v, a, l, u, e, s,  , V, .,  , N, o, t, h, i, n, g,  , e, l, s, e, .

### 3. Step-by-step learning algorithm
```text
1. step 1: act in the environment; append (a, o) tokens; parse incrementally, O(len * G).
2. step 2: on parse failure: enumerate at most k candidate merges; set pi uniform.
3. step 3: loop at most R_max times: score actions by expected separation minus lambda_risk * cost; execute a* (a REAL environment step, registered); observe r; Bayes-update pi; break if pi_(1) >= theta_c.
4. step 4: if committed: apply the surviving merge (grammar edit, count transfer, re-parse O(len * G)); else abort and log.
5. step 5: on successful episodes: reinforce used productions (+1 counts); periodically evaluate held-out response prediction to tune merge thresholds (registered).
```
**On each training example:** Each episode is parsed; failures trigger probe-then-merge (1-3 real environment steps); successes reinforce counts. Zero gradients anywhere (Bayesian-count reading, verified by TEAM-H).

**Changes:** Grammar structure and counts; probe values; transient candidate posteriors during a failure episode.

**Unchanged:** The environment; already-committed grammar parts except count increments; production probabilities outside merges and reinforcement.

### 4. Knowledge acquisition
Knowledge enters by interaction: each episode is parsed by the current grammar, and a parse failure marks exactly where the grammar's model of the environment breaks. Candidate repairs are enumerated, each carrying a predicted response distribution; the agent then buys information with real actions - the probe chosen to maximize expected separation between candidates' predictions minus its estimated cost. The observed response acts as a likelihood: Bayes shifts the candidate posteriors, and only a sufficiently concentrated posterior applies the merge, so grammar growth is experimentally validated rather than frequency-guessed. Successful parses reinforce the productions that produced them by count increments. Every new production therefore enters with a parse-failure reason, probe-validated support, and count-based probability.

### 5. Retention
The grammar (structure and counts) and the probe values persist across episodes indefinitely; probabilities are count-derived, so nothing decays except through the periodic held-out evaluation retuning merge thresholds (registered). Merges are additive: no rule deletion is registered, so retention is monotone; the registered overfitting risk is held down by probe validation before insertion and held-out tuning after. Probe values persist per parse-state signature, letting the agent reuse probing experience in similar states. Aborted merges leave no grammar residue, only logs. No replay buffer exists: the compressed grammar is itself the retention substrate (registered).

### 6. Generalization
Generalization is compositional: the grammar predicts responses for unseen action sequences by parsing them - productions validated by probes carry their response statistics to any string that reuses them (registered). Because merges were chosen by experimental separation, predictions hold where passive counts alone could not decide.

**Synthetic example:** Gridworld with a planted 8-mode response policy: after probing, the grammar merges the 'key-a then X' modes; it then predicts responses for novel action strings composing those modes without visiting them.

### 7. Learning stability
- **convergence**: Argued: against a planted regular-language environment, posteriors concentrate under informative probes and the grammar's predictive distribution converges (measured as steps-to-accuracy in s10); no formal proof; the grammar cap G_max keeps parse cost bounded.
- **oscillation_divergence**: Structure is monotone (merges only; aborted merges leave no residue) - no structural oscillation; posterior churn on borderline candidates is bounded by the theta_c / kappa_min / R_max gate; all updates are bounded-ratio Bayes and count increments, so no divergence mechanism exists.
- **catastrophic_interference**: A merge can make previously parseable episodes fail (structure change) - mitigated by probe validation and held-out threshold tuning (registered training process); counts have no forgetting path.
- **initialization_sensitivity**: The start grammar is trivial productions over tokens [DEVELOPED]; the growth path depends on early failure order (data-order sensitivity), not random seeds; probe values start at 0.
- **numerical_stability**: Counts are smoothed (+0.5) so no probability is zero; KL and Bayes ratios stay finite by smoothing; posterior renormalization is exact in closed form.
- **noise_sensitivity**: Registered failure mode 2 - similar response distributions give uninformative probes - is handled by the kappa_min gate, which aborts instead of forcing a merge (10% observation noise in the falsifier); probe cost/risk is handled by lambda_risk; environment-quirk overfitting is held by held-out evaluation.

### 8. Computational analysis
- **per_step_cost**: Parse O(len * G) per episode; failure path: enumeration O(k), selection O(k * |A| * l * G) [DEVELOPED registration of TEAM-G's hidden grammar-evaluation cost], 1-3 real environment steps (registered honestly), Bayes O(k), re-parse O(len * G); reinforcement O(1) per production used.
- **hidden_operations**: Per-candidate grammar evaluation for P_j(. | a) (TEAM-G axis 2 - now registered and horizon-capped); the probe as a real environment step (registered); the merge re-parse; periodic held-out evaluation passes for threshold tuning.
- **baseline_comparison**: TEAM-H: vs batch grammar induction (EM / inside-outside over the logged corpus, passes x corpus x G) or an online sequence model: PARITY, 1.0-1.3x. Reference conventional trainer: a 2-layer LSTM (128 hidden, about 200k params) on response prediction with SGD + backprop (about 3x forward per token, multi-epoch over logs); this method pays zero backward but spends real environment steps for probes the batch baseline assumes were already collected.
- **fairness_caveat**: Per-wallclock comparisons flatter the probe method (batch baselines get their data for free); the honest currency is environment steps - which is exactly the registered falsification metric. Grammar classes also differ (merge-induced context-free-style vs LSTM): accuracy parity does not imply representational parity.

**TEAM-H independent derivation:** forward=Parse each episode O(len * G) (chart/stack); response prediction via grammar O(G).; update=On failure: candidate enumeration O(k); probe selection argmax separation O(k * |A|); the probe itself is a REAL environment interaction (registry counts this honestly: 'probe costs are real environment steps'); posterior update pi_j ~ pi_j * P_j(r | a*) O(k) closed-form; merge apply + reparse O(len * G); reinforcement of productions on successes: count/weight increments O(1) (closed-form Bayesian reading; a policy-gradient reading would add backward — flagged as underspecified).; backward_required=None under the Bayesian count reading — verified; 'reinforce productions' is underspecified: any gradient-based reinforcement would add backward through production parameters.; memory traffic=Grammar O(G) reads per parse; chart O(len * G); probe value tables O(states).; persistent=Grammar productions O(G) + probe values O(states).; temporary=Parse stacks/chart O(len * G); candidate lists O(k).; inference=Parse O(len * G) per episode; the grammar also compresses logs (storage saving).; scaling dominant term=len * G parse cost; G growth at merges; probe count scales with grammar failure rate..

### 9. Scaling hypothesis
- **sequence_length**: Episodes up to 200 tokens (chart O(len * G)); the interaction stream is unbounded.
- **representation_dimension**: Terminal alphabet size Sigma; grammar O(G) productions; probe values on discretized parse-state signatures (O(states)).
- **concept_count**: Nonterminals at most G_max = 5000; merge growth stops at the cap (graceful).
- **dataset_size**: Unbounded interaction stream; learning is gated by failure events, not by passes over data.
- **memory_capacity**: O(G + states x |A|); the grammar doubles as log compression (registered).

### 10. Minimal falsification experiment
- **task**: Registered test: grammar convergence in response-prediction accuracy per environment step, with versus without probe-then-merge.
- **dataset_generation**: 10x10 gridworld; planted regular-language response policy: 8 hidden modes switched by key-actions; observations are mode-indexed tokens with 10% noise; 50,000 interaction steps.
- **model_size**: Grammar at most 5000 productions (far under the LSTM's 200k params).
- **baselines**: No-probe ablation (merge by frequency on failure); periodic batch inside-outside EM (every 5k steps); 2x128 LSTM trained online by SGD.
- **seeds**: 10.
- **compute_measurement**: Environment steps consumed (primary currency); wall-clock; probe-count log.
- **quality_measurement**: Held-out response-prediction accuracy versus environment steps; steps-to-90% accuracy.
- **failure_threshold**: Fail if probe-then-merge needs >= 0.9x the ablation's steps to reach 90% (no experimental value) or exceeds LSTM wall-clock by > 5x at equal accuracy.
- **null_expectation**: When candidates' response distributions are nearly identical (planted uninformative case), probe-then-merge matches the ablation - probes buy nothing.

### 11. Prior-art differentiation
**Closest existing equation/algorithm:** Sequitur (Nevill-Manning and Witten 1997; high confidence); grammatical inference (de la Higuera 2010; medium confidence); Angluin L* active DFA learning (high confidence; nearest active relative).

**Side-by-side:** Sequitur merges by digram frequency on passive streams. L* queries a perfect membership/equivalence oracle. Here the stochastic environment is the oracle: queries are costly actions scored by expected KL separation minus risk, candidate posteriors update by proper Bayes, and merges commit only past a concentration gate.

**Exact new interaction:** Risk-weighted information probes gating merge commitment in an online behavior grammar - no named method combines these; label POTENTIALLY_DISTINCT; confirm via search: active grammar induction through environment probes.

**TEAM-F2 label:** COMBINATION (4 retrieved sources — see PRIOR_ART_VERIFICATION_EXPANSION.md)

### 12. Verdict
**DEV: READY_FOR_PROTOTYPE → TEAM-L FINAL: READY_FOR_PROTOTYPE**

All three TEAM-G repairs are in: a risk-weighted probe objective, a minimum-separation re-probe and commitment gate, and explicit registration of the per-candidate grammar-evaluation cost. The Bayesian-count reading with no backward pass is verified by TEAM-H, and reinforcement is concretely count-based. Probe cost is carried honestly as real environment steps, and the falsification metric (steps-to-convergence) measures exactly the claimed benefit.
