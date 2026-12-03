# TEAM-G — MATHEMATICAL ADVERSARY REPORT

**Work unit:** ckpt_20261202_213658_ist_wu3_full_audit_screening — MASTER DIRECTIVE 2, Task 9-g
**Reviewer:** TEAM-G (mathematical adversary)
**Input:** `data/top30_core.jsonl` (30 Top-30 candidates, full registry entries)
**Output:** `data/math_adversary.json` (machine-readable verdicts) + this report
**Stance:** adversary. Default assumption: the learning rule hides a flaw. A SURVIVES verdict here is earned, not given.

---

## 1. Method

For each of the 30 candidates I attacked the registered `mathematical_sketch` (and only what is actually registered — prose claims are charged only when the sketch contradicts them) on seven axes:

1. **Dimensional analysis** — does every equation type-check (units, shapes, directional consistency)?
2. **Hidden computations** — gradients, targets, error signals, comparisons, inner loops, probes the sketch assumes but never writes or budgets?
3. **Signal accessibility** — does the update use information the learner cannot have at update time (future data, true loss, correct answers, counterfactuals)?
4. **Convergence/stability** — fixed points? oscillation? divergence? ignored catastrophic interference?
5. **Degenerate cases** — collapse to all-zero weights, empty children, saturated gates, unbounded stores under plausible inputs?
6. **Credit-assignment validity** — does the claimed credit actually reach the parameters that caused the outcome?
7. **Circularity** — is the learning signal defined in terms of something the mechanism must first learn?

Every axis was checked for every candidate; the JSON contains per-axis findings including explicit clears.

## 2. Verdict summary

| Verdict | Count | Candidates |
|---|---|---|
| **FAILS** | **2** | IDEA-0143, IDEA-0246 |
| **NEEDS_REVISION** | **26** | IDEA-0129, IDEA-0183, IDEA-0435, IDEA-0453, IDEA-0479, IDEA-0391, IDEA-0130, IDEA-0394, IDEA-0395, IDEA-0405, IDEA-0446, IDEA-0447, IDEA-0469, IDEA-0197, IDEA-0222, IDEA-0449, IDEA-0450, IDEA-0404, IDEA-0457, SUR-0021, IDEA-0181, IDEA-0194, IDEA-0274, IDEA-0454, IDEA-0402, IDEA-0399 |
| **SURVIVES** | **2** | IDEA-0224, IDEA-0125 |

The distribution is deliberately harsh and it is honest: 24 of 30 sketches contain at least one concrete equation-level defect (wrong sign, wrong normalizer, missing term, missing state, missing significance gate) that changes behavior in a plausible registered scenario — not a hyperparameter quibble. Sixteen of the 26 NEEDS_REVISION cases are repairable with one-to-three line fixes; the fixes are enumerated per candidate in §4.

## 3. The two FAILS — fatal flaws stated precisely

### IDEA-0143 (Surprise-Bounded Reconsolidation) — FAILS
Registered write rule: `M <- M + eta_t * PE * v * k^T` with `PE = ||y_obs - read(k)||` and `eta_t = eta_0 * exp(-t/W)`.

- **The symbol `v` is never defined in the sketch.** Under the only reading consistent with the registry's own notation (sibling IDEA-0129 writes `e = v - M k`, so `v` = the corrected value), the rule writes the **new value, not the correction**. There is no `(v - read(k))` term anywhere.
- **Consequence (ratchet):** each write moves `read(k)` along `v` only: `read(k) <- read(k) + eta_t*PE*||k||^2*v`. Any error component **orthogonal to v** (cross-talk from other traces — generic in any superposed store) is never corrected, so `PE > tau` stays true forever, and the registered training process ("delayed corrections **and repeats**") keeps adding along `v`: the readout grows **without bound along v**, overshoots the target, and simultaneously injects `eta_t*PE*(k·k')*v` damage into every other key on every write. The only brake is the class budget cap; once `rewrite_mass` saturates, updates **self-lock with the trace frozen mid-error**. The rule is not a contraction and has no fixed point at `read(k) = v`.
- Under the charitable reading (`v` = error vector) the step is `eta_t*||e||^2` — quadratic in surprise — and diverges for large surprises; no PE clip is registered.
- **Minimal repair:** `M <- M + eta_t*(v - read(k))*k^T` with PE as gate amplitude only. Everything else (window, budget) then becomes meaningful.

### IDEA-0246 (Meta-Predicted Error Surprise) — FAILS
Registered rule: `ehat_t = m(e_{<t})`; `s_t = ||e_t - ehat_t||^2`; `w_ij <- w_ij + eta * s_t * e_i * x_j` (and the same `s_t` hard-gates writes), with registered timescales **m fast, W slow**.

- **Fixed-point manifold:** any state where `m` predicts the error exactly (`ehat_t = e_t`) is a fixed point of **both** updates — m's update vanishes (`e - ehat = 0`) **and W's update vanishes (`s_t = 0`) — for arbitrary W**. The dynamics therefore admit "W wrong but m omniscient" equilibria.
- **The registered timescale ordering selects exactly those equilibria:** with the meta-model fast and the weights slow, persistent structure is absorbed by `m` before `W` can cancel it. In the registry's own flagship scenario — an injected **deterministic constant sensor bias** — `s_t → 0`, writes stop, and the bias remains in the model's predictions **forever**. Worse, the registry's proposed falsification test ("write rate near zero after m absorbs the bias") **passes while the model is still wrong**: the test measures the failure and calls it success.
- The design conflates "error is predictable" with "error is handled". Only stochastic residuals (unpredictable by construction) keep `s_t > 0` and permit learning — at which point the mechanism is noise-limited SGD with extra state.
- **Minimal repair:** gate on unpredictability **and** uncorrected magnitude (`write iff s_t > theta_s OR ||e_t|| > theta_e`), or invert the timescales so W converges on persistent components before m may suppress.

## 4. The 26 NEEDS_REVISION — required fixes, per candidate

Ordered by input-file order. "Decisive" marks the finding that forced the verdict.

**IDEA-0129 (Known-Item Suppressed Delta Writes).** Core delta-rule writes are sound contractions (`update ∝ e`, fixed point `e = 0`). Decisive: `theta <- theta + eta_t*(load - capacity_target)` is an **unclamped integrator of a noisy signal** — a random walk that provably leaves any operating range, locking the gate permanently open (DeltaNet degeneration) or shut (memory freeze). Also: `load` is **undefined**; the gate `||e|| > theta` is not scale-normalized (conflates novelty with value magnitude). Fixes: clamp `theta` to `[theta_min, theta_max]`; define `load` explicitly; use relative error `||e||/||v||`.

**IDEA-0183 (Prototype-Plus-Error-Archetype Codes).** Decisive: promotion `successes_k/n_k > tau` has **no sample-size guard** — `n_k = 1` promotes on a single trial, so noisy classes grow archetypes linearly in examples; and the anti-overgrowth **merge rule has no equation at all** (similarity, merged representative, post-merge validation all unregistered). Fixes: Beta-posterior lower-confidence promotion; registered merge operator with post-merge accuracy check; state whether archetype matching occurs in input space or in f's correction space.

**IDEA-0435 (Dormancy-Consolidation Memory States).** Decisive (concrete dimensional/directional bug): `cost_i(d) = d^2 * bytes_active + (1-d) * bytes_dormant` is **inverted** — with `d` the dormancy level (it raises the wake bar via `+d_i*theta`), `d = 1` should minimize active-byte cost, but as registered it maximizes it. Also decisive: the **cue cold-start circularity** (`score_i = cos(x,cue_i) - d_i*theta` has no exploration; items never reactivated never update their cues → permanently unreachable), and regret attribution needs counterfactual probes that are unbudgeted. Fixes: invert the cost model; add ε-wake or periodic full scan; register the regret procedure.

**IDEA-0453 (Combinatorial Patterning Code Growth).** Decisive (representational impossibility): `zone_i = prod_k H(g_k*r_i - b_k)` — each factor indicator flips **exactly once** along the collinear axis, so the address vector realizes **at most K+1 zones, not 2^K**. The claimed combinatorial code growth does not exist in the registered algebra; after K+1 zones a novel regime has **no address to open** and acquisition halts. Also the product form collapses the K-bit address into one bit. Fixes: independent axes or non-monotone factor profiles; a vector-valued address equation; a registered routing gradient for the hard top-2 blend; freeze zone membership, not just weights.

**IDEA-0479 (Log-Ratio Gear Skill Composition).** Decisive (sign bug): insertion fires only on `rho > floor` — **negative residuals (`rho < -floor`) never trigger correction**; must be `|rho| > floor`. Also: the greedy `O(m*k)` search contradicts the registered argmin premise (spurious insertions); on generic real ratios the insertion rule fires on **measure-one** of novel targets → catalog ∝ #targets, zero composition pressure (their own falsification test detects exactly this); the "coverage bound" holds only over ratios already observed. Fixes: absolute-residual insertion; quantization lattice or reuse-conditioned insertion; register the r-extraction pipeline.

**IDEA-0391 (Error-Anisotropy Prototype Fission Tree).** Decisive: the split gate `lambda_1/lambda_2 > rho` has **no sample-size or noise-floor guard**; with `n_u < d` accumulated error instances `E_u` is rank-deficient, `lambda_2 ≈ 0`, the ratio explodes — **spurious fission on noise is the registered behavior** in low data. Also: the sketch's children init `m_u ± alpha*v_1` (both children on one line; one-sided error mass → **empty child**) contradicts the prose's "residual mass centers"; the merge criterion has no equation. Fixes: `n_u >= n_min` + Marchenko-Pastur-scale noise floor; mass-center init; registered merge.

**IDEA-0130 (Gist-Exception Online Splitter).** Decisive (credit/consistency): the readout `y = L q + sum_j match(q,q_j)*r_j` uses residuals `r_j` stored under an **earlier L**; as L improves it absorbs part of each stored residual, so stored residuals **double-count** and the readout systematically overcorrects — more so the better L gets. Also: the rank-1 RLS update presumes **orthonormal L columns** but no re-orthonormalization is registered; S has **no consolidation path** (early-S bloat is permanent). Fixes: refresh `r_j <- x_j - L q_j` on L-updates (or key-anchored raw storage); periodic re-orthonormalization; S→L folding rule.

**IDEA-0394 (Constructed-Counterexample DNF Growth).** Decisive (hidden computation): `x* = argmax_x sum_{H'} 1[H'(x) != H(x)]` is **model counting (#P-hard), not "one SAT call"** — same for the disagreement-entropy termination test. Also decisive: **zero noise tolerance** — a single mislabel empties the consistent family and the argmax is undefined: the mechanism **halts on its first noisy label**. Fixes: sampled hypothesis ensemble; ε-tolerant consistency; budget the per-growth consistency checks.

**IDEA-0395 (Calibration-Triggered Rule Specialization).** Decisive (statistics bug): `D_r = |mean(theta_r) - p_hat_r(window)| / se(theta_r)` divides a small-window discrepancy by the **posterior** SE — the wrong scale. As counts accumulate, `se -> 0` and `D_r` fires on vanishing window fluctuations: **chronic overspecialization is the registered asymptotics**. Fixes: window-SE normalization (or Beta-binomial two-sample test); `n_min` gate; a re-generalization move; responsibility-weighted pooling.

**IDEA-0405 (Concept-Permanence Retention Operator).** Decisive (dimensional): `promote iff integral_0^inf P_hat(C,a) da - c_store > 0` integrates a **per-event utility value** over absence time — dimensionally incoherent (utility·time vs cost/time) unless `P_hat` is redefined as a return-rate density. Also: per-`(C,a)` table cells over continuous `a` receive ≈1 update each — **stochastic approximation never converges**; promotion has no capacity coupling (permanence inflation is structural). Fixes: horizon reformulation `E[u_return·1(return within T)] - c_store·T > 0`; parametric `P_hat`; top-K capacity-coupled promotion.

**IDEA-0446 (Anticipatory Apoptosis Viability Auction).** Decisive (signal accessibility/circularity): hindsight labels `y_i = F(model) - F(model minus {i})` exist **only for units the policy did not delete** — the training signal is **censored by the policy's own actions**; the forecaster can never be corrected on the units it removes, so wrong low scores are self-confirming. Fixes: shadow-mode grace period for deleted units (cost registered) or off-policy importance correction.

**IDEA-0447 (Effector Class Switching Memory).** Decisive (credit assignment): commitment events — whose payoff spans many future uses — are credited with the **instantaneous** reward of the current execution; plus raw-reward REINFORCE with **no baseline**. Fixes: advantage baseline; episodic-return credit for commitments; exploration floor; declared utility–cost exchange rate. Standard repairs; mechanism otherwise sound.

**IDEA-0469 (Entropy-Budget Thermodynamic Learner).** Decisive (three structural defects): (1) the registered update `theta_i <- theta_i + sqrt(2*T_i*gamma)*xi` contains **no drift term** — as an equation it is a zero-drift random walk; the learning force exists only in prose; (2) `I_i = KL(q_{t+1}||q_t)` measures **movement, not progress** — hot subsystems random-walk more → higher KL → stay hot (positive feedback misallocating heat to oscillators); (3) **cold-start lock** — `T → 0` → no movement → no gain → stays cold: frozen subsystems cannot detect regime shifts and can never re-melt. Fixes: write the SGLD drift `-gamma*grad U`; use loss/KL drop as gain; temperature floor or loss-triggered reheat.

**IDEA-0197 (Error-Driven Quotient Partition States).** Decisive (stability): **no hysteresis** between the split criterion `P(C) < tau` and the merge criterion — freshly split pairs with near-identical sparse counts immediately re-qualify for merging: split/merge limit cycles. Also the merge statistic `KL(N(C1)||N(C2))` is **asymmetric and zero-fragile** on streaming counts, and the three-way count table `N(C, attribute, outcome)` the split rule needs is not explicitly registered. Fixes: asymmetric thresholds/dwell time; JS divergence with smoothing; register the three-way table. Core is sound.

**IDEA-0222 (Contract-Widening Predictive Coding).** Decisive (degenerate fixed point): in the converged regime with residual noise, violations cease → `tau` decreases `kappa*theta` per step **without bound** → crosses zero → **gate permanently open** → every step writes `eta*e_i*x_j` with `e_i ≈ noise`: the gate **self-destructs on success** and the "structural protection" claim is mathematically absent exactly when learning succeeded. Fixes: `tau_min` floor tied to the noise scale; register the layer-implication rule for multi-layer updates.

**IDEA-0449 (Lineage-Committed Memory Lifetimes).** Decisive (equation bug): `phi <- phi + eta*(realized - predicted)^2` **omits `grad_phi(predicted)`** — as written it adds a positive scalar in an undefined direction: not a descent rule at all. Also: bandit censoring (lineage predictor never corrected on lineages it does not choose) and migration churn without hysteresis. Fixes: proper gradient form; ε-exploration or off-policy correction; migration dwell time.

**IDEA-0450 (Regulatory T-Cell Interference Suppression).** Decisive (aggregation bug): `g' = g*(1 - sum_k sigmoid(T_{w_k}(g, ctx)))` — with K ≥ 2 partially-responsive suppressors the sum can exceed 1 and the gate factor goes **negative**: the registered mechanism **REVERSES gradients** (a step against its own descent direction), which is worse than blocking, and overlapping suppressors are the normal state after clonal expansion. Also the prototype is built from the full damage gradient (blocks legitimate new-task directions). Fixes: product `prod_k(1 - sigma_k)` or clamped aggregation; project prototypes onto the old-task damage component; suppressor decay on false blocks.

**IDEA-0404 (Transfer-Criterion Schema Grammar Composition).** Decisive: (1) **winner's curse** — C candidates per batch admitted on bare noisy rollout deltas with no multiplicity correction: admitted schemas' true transfer gain is systematically below measured; (2) **guard/validation mismatch** — guards are fit to K but validation runs on K' disjoint from K, so the transfer evidence does not apply where the schema is deployed under its guard. Fixes: Hoeffding/Bernstein admission bounds with multiplicity correction; validate under the deployed guard (K' inside guard coverage with margin).

**IDEA-0457 (Cell-Lineage Differentiation Tree).** Decisive (functional coherence): `theta_child = theta_parent ⊙ m` with flat masks ignores **functional dependency** — kept parameters whose upstream inputs were zeroed are dead; masked parameters needed by kept downstream parameters break the program. `m_L + m_R >= 1` guarantees parameter coverage, not functional coverage. Also the per-unit clustering/silhouette procedure is unregistered. Fixes: dependency-aware (subgraph) masks; register the clustering procedure and cost.

**SUR-0021 (Interference Pre-Compensation Writes).** Decisive: the bundle `delta_j = -alpha*C_j*x_new` solves the **diagonal only** — compensation deltas re-disturb other entries via off-diagonal couplings `C_{jk}`, so the registered per-entry rule **cannot satisfy its own joint objective** `||readout_j(after) - readout_j(before)||^2 <= eps forall j` in exactly the dense-entanglement regime it targets (cascade). Also: `C` is learned from **post-compensation** drift — identifiability requires occasional uncompensated probe writes. Fixes: joint solve `delta = -alpha*(I + C_off)^{-1} C x_new` (cost registered); uncompensated probes.

**IDEA-0181 (Learned-Period Residue Embeddings).** Decisive (aggregation bug): `P(out|x) = sum_i T_{i, x mod p_i}(out)/sum_i Z_i` is a **mixture of marginals** — the joint residue-tuple structure the representation claims ("Concept = tuple of residues") is never used; conflicting period predictions are **averaged, not composed**, and correlated adopted periods (12/24/48 for true 24) double-count. Also: no NLL baseline and no multiplicity control on period adoption (false periods adopted at rate ∝ #candidates). Fixes: product-of-experts with smoothing (or joint tuple table with `prod p_i` cost); declared baseline; multiplicity control.

**IDEA-0194 (p-Adic Carry Abstraction Events).** Decisive (sign/definition bug): `match(x) = max_c [ball(c) contains x] * p^{-depth(c)}` — under the natural reading (depth = abstraction depth), `p^{-depth}` **decreases with specificity**, so the max selects the **most abstract** containing code, contradicting the registered "first try the most specific matching code". Also: the carry rule can only merge **digit-adjacent siblings of a fixed external p-adic encoding the mechanism never learns** (circular prerequisite); `corr(N(v1,.), N(v2,.)) > tau` fires on shared base rates (spurious carries). Fixes: depth-maximizing match; register/learn the encoding; base-rate-normalized carry test.

**IDEA-0274 (Interface-Front Rule Learning).** Decisive (dimensional): `r_c <- r_c + eta*m_i*(y_i - sigma(r_c))*xbar_c` mixes a **scalar** rule-table entry with a **vector** neighborhood summary `xbar_c`; if the entry is a weight vector the prediction must be `sigma(<r_c, xbar_c>)` — the registered `sigma(r_c)` omits the inner product. Also the freeze rule `n_c > N*` freezes on **count, not correctness** (confidently-wrong entries freeze). Fixes: per-class logistic form `sigma(<r_c, xbar>)`; accuracy-gated freezing.

**IDEA-0454 (Wound Closure Self-Repair).** Decisive (stability): the migration `v_i = chi*grad(rho_gap(x_i)) - mu*v_i` has **no source-redundancy constraint** — a unit leaving a marginally-covered location opens a new gap whose gradient recruits the next unit: **whack-a-mole limit waves**; the closure test `max_x rho_gap(x) < delta` may never trigger. Offspring-statistics initialization has no equation. Fixes: move-only-if-source-redundant constraint; registered offspring init; wave damping. The damped coverage flow itself is sound.

**IDEA-0402 (Learned Commutation License Algebra).** Decisive (algebra): pairwise statistical licenses **do not compose** — license(A,B) + license(B,C) does not license reordering A\*B\*C, and overlapping licenses make the rewrite system **non-confluent**: the canonical form depends on rewrite path, so "normalize then execute once" is path-ambiguous exactly when multiple licenses exist. The registered prior art (Knuth–Bendix critical pairs) exists precisely to fix this and is not used. Also no multiplicity control over license acceptance (false licenses accumulate ∝ tests). Fixes: confluence arbitration or non-overlapping guard scopes; sequential multiple-testing control.

**IDEA-0399 (Probe-Then-Merge Behavior Grammar).** Decisive: the probe rule `a* = argmax_a sum_j pi_j*KL(P_j||P_pool)` is **information-only** — no risk/cost term despite probes being real environment steps (the registry lists probe cost as a failure mode the math ignores); and the post-probe rule **commits after a single response** with no informativeness/confidence gate. Also `P_j(response|a)` requires evaluating the grammar **modified by each candidate** — parse cost hidden inside `O(k*|A|)`. Fixes: risk-weighted probe objective; minimum-separation re-probe gate; register per-candidate grammar-evaluation cost.

## 5. The two SURVIVES — and why that is meaningful

**IDEA-0224 (Minimal-Correction World Models).** Every equation type-checks; the loss `||d(z_{t+1}) - o_{t+1}||^2 + lambda*||c_t||_1` uses only observed data; fixed points exist (`c = 0` with f a perfect predictor); credit reaches f through the correct causal path; the correction network is trained by the same observed-data loss (no circularity). My strongest attacks — the unmechanized λ-annealing stop criterion ("monitor that prediction loss does not blow up" is a human-in-the-loop rule) and the competing optimum (g as one-step encoder, f inert) — are optimization-governance risks already registered as failure modes, not mathematical defects. Genuinely strong.

**IDEA-0125 (Conflict-Controlled Replay Dosage).** The control law `n_{t+1} = clip(n_t*exp(kappa*(c_t - c_star)), n_min, n_max)` is **bounded by construction** — no divergence is possible regardless of gain error; the conflict cosine is well-defined; the extra anchor gradient is budgeted. Strongest attacks (non-decisive): the first-order cosine is blind to second-order interference (orthogonal updates can still damage memory through curvature), and the forgetting-telemetry probes needed to learn (kappa, c_star) are unbudgeted — an accounting omission, not a learning flaw.

## 6. Cross-cutting failure patterns (what the Top-30 registry systematically misses)

1. **Significance gates asserted in prose, absent in equations.** IDEA-0183 (promotion ratio), IDEA-0391 (eigenratio), IDEA-0404 (admission delta), IDEA-0181 (period adoption), IDEA-0402 (license acceptance), IDEA-0394 (noise tolerance): every discrete structure-growth rule in the Top-30 lacks a sample-size or multiplicity guard in its registered math. Structure growth is where small-sample noise does the most damage, and every one of these mechanisms grows structure.
2. **Unclamped/unfloored controller states.** IDEA-0129 (theta integrator → Brownian lock), IDEA-0222 (tau → 0 at convergence → gate self-destructs). A rate-control loop with an unbounded or unfloored state variable is a latent lock/divergence.
3. **Wrong normalizer / wrong sign in one line.** IDEA-0395 (posterior SE vs window SE), IDEA-0479 (positive-only residual), IDEA-0194 (p^−depth), IDEA-0435 (inverted cost model), IDEA-0449 (squared residual without gradient), IDEA-0274 (scalar × vector). These are the cheapest fixes in the whole audit — and the most dangerous to ship unpatched.
4. **Censored training signals.** IDEA-0446 (deleted units produce no counterfactual labels), IDEA-0449 (lineage predictor never corrected off-policy), IDEA-0130 (stale residuals under an evolving L), SUR-0021 (C learned from post-compensation drift). Mechanisms that learn from the consequences of their own discrete decisions systematically never observe the cases that matter.
5. **Aggregation bugs.** IDEA-0450 (sum gate can invert gradients), IDEA-0181 (marginal mixture destroys joint structure), SUR-0021 (diagonal vs joint compensation), IDEA-0402 (non-confluent rewrite system). Combining learned components needs algebra designed for the combination, not the components.
6. **Circularity at the objective level.** IDEA-0246 (must fail to learn before W may learn), IDEA-0435 (cues only update on wake), IDEA-0469 (reheat requires movement requires heat), IDEA-0194 (encoding presupposed by its own abstraction rule).

## 7. Mathematical strength ranking (for the pipeline)

**Tier 0 — mathematically strongest as registered:**
1. **IDEA-0224** — clean equations, accessible signals, correct credit path; only optimization-governance risks.
2. **IDEA-0125** — provably bounded controller; clean statistics; minor accounting gaps.

**Tier 1 — strong cores, shallow one-to-three-line repairs:**
3. IDEA-0197 (hysteresis + divergence swap)
4. IDEA-0130 (residual refresh + orthonormalization + consolidation rule)
5. IDEA-0129 (clamp + define load + scale-normalize)
6. IDEA-0274 (one-line logistic rewrite + accuracy-gated freeze)
7. IDEA-0399 (risk term + re-probe gate)
8. IDEA-0454 (source-redundancy constraint)
9. IDEA-0447 (baseline + episodic credit)

**Tier 2 — sound concept, deep revision required (fixable, but the fix changes the mechanism):**
IDEA-0469 (needs a written drift term + progress gain + reheat path), IDEA-0453 (needs a real 2^K addressing algebra), SUR-0021 (needs joint compensation solve), IDEA-0446 (needs shadow counterfactuals), IDEA-0402 (needs confluence machinery), IDEA-0457 (needs dependency-aware masks), IDEA-0394 (needs model-counting replacement + noise tolerance), IDEA-0143's repair (delta-direction write) would be trivial but changes the registered rule — hence FAILS, not NEEDS_REVISION.

**Tier 3 — weakest mathematically (recommend de-prioritization even after repair):**
IDEA-0479 (1-D coverage; composition pressure absent on generic inputs), IDEA-0435 (three independent structural flaws: inverted cost, cue lockout, unbudgeted regret), IDEA-0246 (FAILS; repair inverts its headline behavior).

## 8. Bottom line for MASTER DIRECTIVE 2

- **2 of 30** candidates have learning rules that are mathematically sound as registered: **IDEA-0224, IDEA-0125**.
- **2 of 30** cannot learn as registered and carry fatal, precisely-stated flaws: **IDEA-0143** (non-error-correcting reconsolidation write → ratchet + budget self-lock), **IDEA-0246** (surprise gate freezes W at nonzero predictable error in its own flagship scenario).
- **26 of 30** are NEEDS_REVISION with enumerated, specific mathematical fixes; 16 of these are ≤3-line repairs, and the pipeline should treat the §4 fix lists as patch requirements rather than rejections.

*All 30 candidates were attacked on all seven axes; per-axis findings (including explicit clears) are in `data/math_adversary.json`.*
