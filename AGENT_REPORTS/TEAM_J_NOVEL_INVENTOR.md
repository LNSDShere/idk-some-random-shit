# TEAM-J REPORT — NOVEL MECHANISM INVENTOR

**Work unit:** `ckpt_20261202_213658_ist_wu3_full_audit_screening` — Task 9-j of MASTER DIRECTIVE 2
**Role:** Advisory invention of candidate learning mechanisms OUTSIDE the established architectural families.
**Status of output:** ADVISORY ONLY. Nothing here enters the 588-entry registry or the Top 100 this phase; no registry or clone file was modified. All registry reads were against `cp 2/ckpt_20261202_144523_d1-5_registry_complete/` (AGENT_SPEC.md, compact catalog, and ~40 full entries checked for collisions).

---

## 1. Method

1. Read the full compact catalog (500 names + tags + summaries) to map what already exists; additionally read the complete `core_insight` / `mathematical_sketch` / `closest_prior_art` of the ~40 entries my draft candidates could plausibly collide with (e.g., TEAM02A-13/17/21/25/26/30, TEAM02B-06/29, TEAM03B-09/17/23, TEAM04B-03/09, TEAM05-14/40/44, TEAM06B-07, TEAM08B-24, TEAM09A-07, TEAM09B-08/18/20/24, TEAM10D-07, TEAM10E-01/02/04/07).
2. Generated candidates across the Directive §9 exploration axes (discrete/algebraic/program-like/substrate/population/dynamical/information-theoretic), then applied two filters: (a) the screening-spec exclusion tests (no Hebbian activity-product writes — including "correlation-with-a-fudge-factor" disguises; no sparsity shortcut; no retrieval/lookup replacing learned computation; no hand rules; no pretrained/cloud assumptions), and (b) a collision filter against the registry and famous method families.
3. Applied the math-coherence checklist from the WU3 screening spec to each candidate: variables and dimensions defined, executable update, accessible signal, justified update direction, honest cost accounting including repeated forwards/probes/rollouts.

**Honesty notes up front.** Several candidates are honestly labeled as COMBINATION- or KNOWN_VARIANT-level claims (Correlation-Device, Interpolant Guard, Learned-Probe Volterra, Dimensionless-Group); two are flagged as possibly Type-B rather than Type-A (Rateless Fountain, and partially Free-Cumulant). I kept them because the deliverable asks for breadth with self-honesty, not for eleven inflated "novelty" claims. All prior art named below is real to the best of my knowledge, with confidence tags; nothing was fabricated.

---

## 2. The 11 candidates

Full machine-readable versions (with the exact `update_equations` strings) are in `data/team_j_candidates.json`. Narrative summaries:

### J-1. Beta-Function Scale-Flow Learner
**Axis:** dynamically changing representations; new mathematical formulation of generalization.
**Interaction:** the system re-summarizes each experience at several self-generated resolutions (a coarse-graining ladder over its own state channels). The learning event is the *scale contrast* Dg = g(l+b) − g(l) between couplings at adjacent rungs meeting a stored beta-function model; a closed-form ridge fit refines β̂(g). Fixed points of the learned flow are the retained concepts; tasks flowing to the same fixed point are one universality class.
**State:** g ∈ R^64 per rung; β̂ parameters O(p·h), h=16; ladder depth 3–5.
**Update:** θ = argmin Σ w_k (β̂(g_k;θ) − Δg_k/b)² + λ‖θ‖² (closed form for bilinear β̂); rung insertion when Var_l(β̂(g(l))) > τ; prediction by iterating g_{n+1} = g_n + b·β̂(g_n;θ) to a fixed point.
**Signal:** self-generated scale contrasts; outcome only gates attention. No backprop.
**Prior art / delta:** renormalization group (physics); mutual-information RG (Koch-Janusz & Ringel ~2018) [high]. Registry neighbors TEAM09B-20/TEAM05-14/TEAM09B-24 learn timescale-anchored features, lateral credit, or compression asymmetry — none learns a *flow equation* with fixed-point/universality semantics. Generalization = "same basin, same behavior."
**Cost:** O(L·p + p·h) per episode, no backward pass. Hidden: the blocking family is partially hand-designed (if learned, recursion risk); p may grow with task diversity.
**Falsification:** held-out coupling trajectories must match predicted flow (correlation > 0.5) and fixed-point clustering must beat single-scale clustering. One-step flow extrapolation failure kills it.
**Risk:** real tasks may have scale-chaotic couplings; fixed points may be summary artifacts.

### J-2. Interpreter Self-Specialization Residuals
**Axis:** program-like knowledge acquisition.
**Interaction:** one general interpreter I runs a task program P; a learned splitter classifies each variable site as static/dynamic from traces. When a site's static fraction exceeds threshold, the specializer partially evaluates I(P, ρ_static) — a Futamura projection — and the residual program P_res replaces the general path; P_res's outcome errors retrain the splitter and grow the static environment. The write is a *semantics-preserving compiler transform*; learning only chooses WHERE to specialize.
**State:** splitter weights (16 features/site), static environment ρ (the acquired knowledge), residual program size s_res.
**Update:** logistic IRLS per site (no chain rule); static-set growth under size+α·err acceptance; P_res = PE_I(P, S) regenerated deterministically.
**Signal:** traces + outcome error of P_res.
**Prior art / delta:** partial evaluation (Futamura ~1971; Jones-Gomard-Sestoft 1993) [high]; supercompilation (Turchin) [medium]. Registry's program learners (TEAM02A-13/26, TEAM02A-08) mutate/search program structure stochastically; here the write's correctness does not depend on learning quality — a categorically different write operation.
**Cost:** one specialization burst O(|P|·|trace|) per distribution shift; inference O(s_res). Hidden: infrastructure, code-blowup MDL gate, re-specialization on drift.
**Falsification:** perturbation test — a true specialized program degrades gracefully under input perturbation while a memorization table collapses to chance; if P_res behaves like a table, dead.
**Risk:** degenerate collapse into lookup (exclusion-adjacent — explicitly guarded); continuous tasks resist static/dynamic splits.

### J-3. Dimensionless-Group Scaling Learner
**Axis:** algebraic learning; information-efficient knowledge formation.
**Interaction:** every internal quantity carries semantic dimensions d(x) ∈ Z^k. The learner self-administers unit changes (rescaled replays) and watches what stays invariant. A scale-contrast residual that correlates with a candidate monomial π = Π x_i^{a_i} admits a new dimensionless group (integer null-space extension of the dimension matrix); prediction uses only group values through one learned power law.
**State:** dimension matrix D ∈ Z^(k×n); group basis A ∈ Z^(m×n), m ≤ 8; exponent vector β ∈ R^m. Tens of numbers total.
**Update:** A = integer null-space of D (HNF); log y = β^T log(π) by closed-form log-space least squares; group birth on corr(r, log π_new) > τ with BIC improvement. Unit-invariance is enforced by construction, not learned.
**Signal:** unit-change contrasts + outcome residuals; all closed-form.
**Prior art / delta:** Buckingham π (1914); AI-Feynman / AI-Poincaré [high]. Registry TEAM05-40 learns invariant functionals *on top of* a neural predictor; here there is no predictor at all and unit-invariance is a built-in guarantee.
**Cost:** ≤ 4 forward passes per episode + tiny closed-form fits. Hidden: scaled re-queries may require a simulator; dimension labeling of abstract features is unsolved.
**Falsification:** recover drag-law groups/exponents from ≤ 200 scale-varied episodes (< 10% exponent error) with ZERO-shot transfer under a never-seen unit change.
**Risk:** only power-law structure; degenerates to symbolic regression in disguise on structureless data.

### J-4. Algebraic-Extension Unit Birth
**Axis:** dynamically changing representations; discrete learning systems.
**Interaction:** representation lives in a number field K_t. When the outcome fit is *certified unsolvable* within K_t (tolerance-aware rank test), the system searches for a low-degree annihilating polynomial of the persistent residual and adjoins α: K_{t+1} = K_t[α], re-basing all stored codes. Birth is a representation-structure event justified by an infeasibility certificate, not by gradient saturation.
**State:** basis coordinates (d_t per item); ≤ 4 minimal-polynomial coefficients per adjoined element; re-basing maps.
**Update:** rank([F_t | r]) > rank(F_t) certifies infeasibility; annihilator fit min‖Σ c_j r^{(j)}‖ over degree ≤ 3 Hadamard powers; re-basing x' = vec(x ⊗ basis(α)).
**Signal:** infeasibility certificate + annihilator residual; closed-form linear algebra only.
**Prior art / delta:** cascade-correlation (Fahlman & Lebiere 1990) [high]; registry TEAM03B-17 births nodes from residual drift as ordinary parameters. Delta: unsolvability-certificate trigger + newborn carries exact algebraic semantics (minimal polynomial) that restructures multiplication of representations.
**Cost:** birth O(n·d_max·d_t) + one-off re-basing; steady-state fit O(d_t²). Hidden: degree MULTIPLIES per birth (explosion risk); numerical rank on approximate data is delicate.
**Falsification:** task family living in Q(√2): infeasibility in Q certified, α = √2 adjoined with t² − 2t − 1, post-extension error → 0.
**Risk:** real data rarely has exact algebraic structure; degenerate case = polynomial feature maps.

### J-5. Rateless Fountain Consolidation Memory
**Axis:** novel forms of memory (honest: Type-B with meta-learning).
**Interaction:** each consolidated concept is an LT/Raptor-coded symbol stream; encoding emits degree-d symbols from a *learned* distribution Ω(d); any sufficient subset decodes (peeling). Decode overhead/failure statistics per erasure regime meet Ω under a count gate; Ω is refit (multiplicative hedge on attributed overhead, or closed-form robust-soliton refit). Rateless = consolidation can add symbols forever, never needing the original set.
**State:** per-concept symbol store (k ~ 64–256, ~1.2–2× redundancy); Ω over degrees ≤ 12 per regime.
**Update:** Ω_{t+1}(d) ∝ Ω_t(d)·exp(−λ·overhead_t(d)); decode O(k log k); self-supervised consistency check (two disjoint subsets must agree).
**Signal:** self-observed decode-failure attribution; no labels, no gradients, no activity products.
**Prior art / delta:** LT codes (Luby 2002), Raptor (Shokrollahi 2006), SDM (Kanerva 1988) [high]; registry TEAM03B-09 learns a *fixed* parity encoder, TEAM03B-23 prices replica placement. Delta: the learned object is the per-regime degree distribution itself (the redundancy structure is the adaptive part).
**Cost:** encode O(k·mean-degree), decode O(k log k). Hidden: redundancy inflates memory; "what is a symbol of a concept" is the hard unsolved part; catastrophic below k symbols.
**Falsification:** erode stores at 10–50% across regimes; learned-per-regime Ω must beat a fixed robust soliton by ≥ 20% overhead in the dominant regime, else Ω-learning is inert.
**Risk:** shallow learning; exclusion-borderline (decoding ≈ reconstruction) — defended by requiring post-decode concept composition; demote to memory component if composition cannot be specified.

### J-6. Catalysis-Contrast Stoichiometry Growth
**Axis:** alternative substrate (chemical) + causal learning; deliberately anti-Hebbian write.
**Interaction:** mass-action reaction network; knowledge is the STOICHIOMETRY S (who catalyzes whom), not rate constants. Learning = replicated do-interventions (clamp species j present/absent); a contrast |Δ_j| > 3·replicate-SE meets the edge-evidence accumulator under a false-discovery-budget gate; committed edges rewrite S ∈ {−1,0,+1}. The write gate is a *difference statistic*, structurally incapable of being an activity product.
**State:** S ∈ {−1,0,1}^(R×n), R ~ 100, n ~ 1000, sparse; evidence accumulators; replicate-variance estimates.
**Update:** dx/dt = S·v(x;k) mass action; Δ_j over 2m replicates; E_{rj} ← E_{rj} + sign(Δ_j)(|Δ_j| − 3·SE_j); commit at |E_{rj}| > Θ_r; probe only top flux-entropy reactions.
**Signal:** interventional contrasts (Pearl-causal); cost = 2m settling trajectories per contrast.
**Prior art / delta:** CRN theory (Feinberg), DNA strand displacement (Qian-Winfree ~2011) [high]; registry TEAM02A-30 learns rate constants on a FIXED network from a *correlational* flux-outcome signal; TEAM02B-29 is abstract causal discovery without a substrate. Delta: the computational structure itself is the learned object, written interventionally, executed natively by the substrate.
**Cost:** no backward pass; hidden: contrasts wasted below noise floor, O(n) bookkeeping, physical timescale/drift confounds.
**Falsification:** planted catalyst among 50 candidates; 200 contrasts must recover it at FDR < 5%; killed if a purely observational baseline matches (interventions add nothing).
**Risk:** combinatorial edge space; confounded contrasts from uncontrolled internal state; ODE stiffness in simulation.

### J-7. Correlation-Device Regret Mediator
**Axis:** population-based knowledge representation; game-theoretic formation.
**Interaction:** M internal predictor modules; a mediator holds a factored joint distribution σ over recommendation profiles. Per episode: sample profile, modules comply, outcome observed; each module is also re-queried under unchosen recommendations (explicit repeated forwards). Positive regrets meet σ; regret matching (Hart–Mas-Colell) updates σ toward a coarse correlated equilibrium. The stationary σ — which module-coalitions are jointly right — is the persistent knowledge; module parameters never move.
**State:** pairwise-marginal σ (or rank-4 tensor train); regret accumulators R_i ∈ R^|A_i|.
**Update:** R_i(a') ← R_i(a') + max(0, u_i(a') − u_i(a)); σ' ∝ [Σ_i R_i]^+ reprojected onto the factored family.
**Signal:** internal counterfactual payoffs; the re-query cost is the honest substitute for backprop (stated).
**Prior art / delta:** regret matching (Hart & Mas-Colell ~2000), CFR (Zinkevich ~2007), correlated equilibrium (Aumann 1974) [high]; registry TEAM02A-21 (fictitious play, per-step best-response optimization) and TEAM02A-20 (wealth market). Delta: no module ever optimizes; the retained object is the correlation structure itself. **Honest label: KNOWN_VARIANT — weakest novelty claim in my set.**
**Cost:** M + M(|A|−1) module evaluations per episode; hidden: factored-σ projection bias, biased counterfactual payoffs, only asymptotic convergence.
**Falsification:** XOR-credit task where only an alternating joint pattern is correct: σ must concentrate on the true CCE (TV distance → small); uniform σ = dead.
**Risk:** counterfactual payoff estimation is the Achilles heel; crowded family.

### J-8. Learned-Probe Volterra Identification
**Axis:** learned internal transformations; event-driven experimentation.
**Interaction:** the agent-environment loop is treated as a nonlinear system; the learner injects *designed* near-orthogonal probes (energy-budgeted, decorrelated from recent probes) into its own action/context channels and fits truncated Volterra kernels h1, h2 by RLS. The co-learned part is the probe-design policy — which excitation minimizes posterior kernel variance per unit energy. Kernel covariance C_h is the retention/confidence bookkeeping.
**State:** h1 ∈ R^T1; h2 compressed to r ≤ 32 modes; low-rank C_h; ≤ 8 probe-policy parameters.
**Update:** RLS gain K_t = C_hΦ^T(ΦC_hΦ^T + σ²I)^{-1}; rank-1 covariance correction; probe policy by ~4-trajectory finite differences (zeroth order, cost stated). No derivative through the environment ever.
**Signal:** responses to engineered excitation — identification, not activity-product correlation.
**Prior art / delta:** Volterra/Wiener identification [high]; adaptive input design (Fedorov ~1972) [medium-high]; registry TEAM06B-07 fits Koopman operators on PASSIVE data, TEAM10D-07 is the RLS substrate, TEAM02B-29 does causal-graph intervention design. Delta: co-learning of probe policy with kernel completion on the agent's own loop; "learning how to learn from experiments" is the mechanism.
**Cost:** O((T1+r)²) per probe + 4-trajectory policy steps. Hidden: probing may be unsafe (explicit budget), closed-loop bias.
**Falsification:** known quadratic plant: < 10% kernel error after 100 probes AND ≥ 30% variance-reduction-per-energy advantage over white noise; killed if passive data at equal budget suffices.
**Risk:** order-3+ nonlinearities invisible; truncation; identifiability under closed-loop probing.

### J-9. Craig-Interpolant Guard Refinement
**Axis:** discrete/logic learning; program-like knowledge.
**Interaction:** knowledge = guarded rules over symbolic features. On a misprediction of rule i, the solver proves UNSAT of A (success-firing summaries) ∧ B (failure features + current guard) and extracts a Craig interpolant I over the *shared vocabulary*; the guard is rewritten guard_i ← guard_i ∧ I. The shared-vocabulary restriction makes abstraction mathematically compelled — the interpolant cannot mention episode-specific identifiers, so it must generalize or fail to exist.
**State:** per-rule guard formulas (≤ 64 literals); bounded firing logs. No numeric parameters at all.
**Update:** guard_i' = simplify(guard_i ∧ Interp(A_t, B_t)); deterministic minimization; a small multiplicative-weights hedge chooses which feature windows to record.
**Signal:** solver-produced interpolants; error-driven, discrete; cost = 1–2 SMT calls per refinement (the honest bill; worst-case exponential, cheap on small guards).
**Prior art / delta:** Craig interpolation (1957), interpolation model checking (McMillan ~2003), CEGIS (Solar-Lezama ~2008), CDCL (Marques-Silva & Sakallah 1996) [high]; registry TEAM02A-17 learns conflict *clauses* (local refutation artifacts), TEAM02B-06 shrinks a global constraint set. Delta: interpolant-as-GUARD between success and failure regions — a minimal-generalization object with a semantic role. **Honest label: COMBINATION/KNOWN_VARIANT.**
**Cost:** cheap per event; hidden: feature engineering determines everything; guard fragmentation.
**Falsification:** at matched solver budget, interpolant-refined guards must beat CDCL-style lemma addition on held-out accuracy AND formula succinctness; else dead.
**Risk:** needs symbolic features (continuous perception requires a learned discretizer); trivial or enormous interpolants; rule explosion.

### J-10. Groupoid Composition Legality Learning
**Axis:** causal/relational learning; learned transfer.
**Interaction:** skills are morphisms f: A → B between internal context-objects with validity certificates; the free groupoid they generate is maintained. The learning signal is *composition outcomes*: (pair-features(f,g), outcome) meets a tiny monotone legality model L_φ under a count gate; on confident failures a repair morphism is fitted (Hungarian assignment on invariant mismatches). The acquired knowledge is WHERE ANALOGY CHAINS BREAK — invisible to single-mapping learners.
**State:** morphism store (codes + O(d) payload + certificate); L_φ ∈ R^24 (isotonic); outcome log.
**Update:** isotonic regression (PAV, closed form) on pair features; repair-morph birth O(n³) once; pruning on K consecutive low-L uses.
**Signal:** executed transfer outcomes; each composition costs one episode (stated); no gradients.
**Prior art / delta:** structure mapping (Gentner 1983; Falkenhainer-Forbus-Gentner 1989), CBR adaptation, options (Sutton-Precup-Singh 1999) [high]; registry TEAM09A-07 (one-shot matcher), TEAM09B-18 (conjugation transport — assumes transport exists), TEAM09B-08 (return-test admission). Delta: learning over COMPOSITION PAIRS (chain legality) rather than single mappings; partial/one-way analogy is first-class via the groupoid.
**Cost:** O(24) legality eval per episode; births O(n³). Hidden: unbounded analogy cache; pair-feature design hides all the intelligence.
**Falsification:** A→B→C battery with known break-points: chain-legality features must add ≥ 0.05 AUROC (target ≥ 0.7) over type-compatibility baseline on held-out compositions; else dead.
**Risk:** crowded mature family (second-weakest novelty); closure explosion; certificates only as good as the invariant set.

### J-11. Free-Cumulant Operator Knowledge Store
**Axis:** new mathematical formulation of generalization; information-efficient knowledge.
**Interaction:** the system stores not matrices but the spectral TYPE of internal operators as free cumulants (κ_1..κ_N, N ≤ 8; R-transform additive, S-transform multiplicative). Hutchinson-style probes estimate low moments of involved operator pairs; moments meet the cumulant state under an SE gate; the non-crossing-partition recursion refits cumulants in closed form. Predicting a NEW composite (sum/product of known operators) is free convolution of stored transforms — O(N) instead of O(n³) diagonalization. Knowledge = "what kinds of operators compose well," dimension-free.
**State:** per-class cumulants (≤ 8 floats), composed-class cache, transient probes. No eigenvectors, no matrices retained.
**Update:** m_k = (1/s)Σ v_i^T P_k(M) v_i, s ~ 20; κ_n = m_n − Σ_{π ∈ NC(n)} Π_{B∈π} κ_{|B|}; R_{A+B} = R_A + R_B; S_{AB} = S_A·S_B under freeness; class split when predicted composite moments miss probed by > 3 SE — the only structural event.
**Signal:** spectral moment probes (self-observation, no labels, no backprop); honest price: probes need an executable operator form, partially defeating dimension-freeness — stated.
**Prior art / delta:** free probability (Voiculescu ~1991) [high]; free-probability analysis of deep nets (Pennington & Wingate ~2017) [medium-high]; Hutchinson (1990) [high]; registry TEAM08B-24 needs gradients and learns step scales, TEAM04B-09 stores actual eigenvectors. Delta: composition of knowledge by algebraic identities on spectral types, with class splitting as the only structural learning event. **Honest label: POTENTIALLY_DISTINCT, uncertain until a search for "learned free-cumulant composition" is done.**
**Cost:** probes s·O(nnz); composite prediction O(N). Hidden: moment error grows combinatorially with order (SE gate caps N); only distributional questions answerable; freeness often violated for correlated internal operators.
**Falsification:** predict spectral quantiles of A·B from stored cumulants via the S-transform vs actual eigenvalues at n = 10^4: < 5% error at the 90th percentile supports it; correlated A,B (non-free) is the expected kill.
**Risk:** THE freeness assumption — internal operators in any trained system are correlated; "learning" is class-level refitting (may be judged too shallow for Type A).

---

## 3. Exclusion self-test summary

| # | Candidate | Hebbian test | Other exclusions | Verdict |
|---|-----------|--------------|------------------|---------|
| J-1 | Beta-Function Scale-Flow Learner | scale-contrast regression (error-shaped) | blocking family partially hand-designed — flagged, mitigated | CLEAN |
| J-2 | Interpreter Self-Specialization Residuals | compiler-transform write | table-collapse caveat — perturbation test as guard | CLEAN (flagged caveat) |
| J-3 | Dimensionless-Group Scaling Learner | closed-form algebraic fits | none; family-closeness to symbolic regression noted | CLEAN |
| J-4 | Algebraic-Extension Unit Birth | certificate-and-adjoin | degenerate = polynomial features, stated | CLEAN (flagged caveat) |
| J-5 | Rateless Fountain Consolidation | hedge on decode-failure attribution | decoding ≈ reconstruction — FLAG, defended via post-decode composition | FLAG (borderline lookup) |
| J-6 | Catalysis-Contrast Stoichiometry Growth | interventional difference-statistic gate | none | CLEAN |
| J-7 | Correlation-Device Regret Mediator | regret = payoff differences (error-shaped) | none | CLEAN |
| J-8 | Learned-Probe Volterra Identification | designed-excitation LS (identification) | probing cost explicitly accounted | CLEAN |
| J-9 | Craig-Interpolant Guard Refinement | discrete logic writes | none | CLEAN |
| J-10 | Groupoid Composition Legality Learning | outcome-driven isotonic fit | none | CLEAN |
| J-11 | Free-Cumulant Operator Knowledge Store | moment/cumulant algebra | freeness assumption must be defended or predictions are decorative | CLEAN (flagged caveat) |

Per the screening spec's Hebbian test ("if either factor encodes an error/surprise/target-vs-actual difference, the update is not Hebbian in the forbidden sense"): every central write in this set is gated by a difference/certificate/contrast statistic or by designed excitation; none is a co-activity product. The one exclusion-borderline case (J-5) is flagged rather than hidden, with the demotion path stated.

---

## 4. Which candidates deserve a formal registry proposal next phase

**Priority 1 — J-1 Beta-Function Scale-Flow Learner.** Strongest combination of (a) mathematical coherence (the update is a closed-form regression; the generalization claim — universality basins — is a precise, testable statement), (b) signal accessibility (scale contrasts are fully self-generated), (c) cost honesty (no hidden backward passes), and (d) registry non-collision (the three nearest entries lack the flow-equation object entirely). It also fills a genuinely empty niche: no registry entry treats *abstraction as a learned dynamical system on summary statistics*. Cheapest to falsify of the eleven.

**Priority 2 — J-2 Interpreter Self-Specialization Residuals.** The only candidate whose knowledge-write operation has a correctness guarantee independent of learning quality (partial evaluation is semantics-preserving by construction). That inverts the usual risk profile: the learned component (static/dynamic splitter) can be wrong without corrupting knowledge. Concrete engineering path, sharp perturbation-based falsifier, and a cost story (amortized bursts vs per-example gradients) that is genuinely different from backprop rather than a cheaper approximation of it. Its main documented danger — degeneration into lookup — is exactly what the falsifier tests.

**Priority 3 — J-11 Free-Cumulant Operator Knowledge Store.** Highest variance, highest ceiling. It proposes a knowledge algebra in which composition of learned operators is an O(N) algebraic identity instead of an O(n³) computation — a form of "generalization as universality of spectral types" that nothing in the registry or in mainstream prior art does as a *learning mechanism* (Pennington–Wingate use free probability analytically, not as an adaptive store). It must clear one decisive math hurdle first (behavior under correlated, non-free internal operators), which is precisely why the falsification experiment targets it. Proposal should be conditional on that probe experiment passing.

Not prioritized, with reasons: J-4 (beautiful math, but the unsolvability certificate is numerically ill-defined on real data — needs foundational work before it is investigable); J-3 and J-9 (solid but honestly COMBINATION-level claims; they would pass review but add less new mechanism mass); J-6 and J-8 (strong mechanisms whose novelty is a substrate/instantiation argument — better suited to a substrate-focused pass); J-5 (Type-B leaning); J-7 and J-10 (weakest novelty deltas against both prior art and the registry).

---

## 5. Self-assessment

- **Strongest:** J-1 Beta-Function Scale-Flow Learner — coherent math, accessible self-generated signal, sharp falsifier, empty registry niche, and a generalization story (universality basins) that is mathematically substantive rather than metaphorical. Runner-up: J-2, which has the most credible engineering path and the only guaranteed-correct write.
- **Weakest:** J-7 Correlation-Device Regret Mediator — the mechanism is solid (it is regret matching, which provably converges to CCE) but that is exactly the problem: its core interaction is a known method applied to internal modules, and its counterfactual payoff estimation either works via re-querying (making it expensive) or requires a model (making it model-based RL). I include it as the honest game-theoretic representative, not as a novelty claim.
- **Most exclusion-borderline:** J-5 (lookup/reconstruction risk) — flagged in place, with a stated demotion path.
- **Most likely to surprise either way:** J-11 — if the freeness probe passes even on mildly correlated operators, the O(N)-composition claim is a real prize; if it fails, the candidate dies cleanly and cheaply.

## 6. Honesty statement

All 11 candidates were designed against the registry catalog and the ~40 nearest full entries read individually; collision checks were done by name+mechanism, and every candidate names its nearest registry neighbors by prov_id. Prior-art confidence tags are attached to every named method; I am confident of the existence of all named methods (Futamura projections, LT/Raptor codes, regret matching/CFR, Craig interpolation/McMillan, Volterra identification, free probability, Pennington–Wingate, Koch-Janusz–Ringel, Buckingham π, AI-Feynman/AI-Poincaré, cascade-correlation, structure mapping, Qian–Winfree), with year confidence marked medium where I am less sure of dates. Nothing was implemented; all cost figures are hypotheses. No registry file, clone file, or other team's file was modified.
