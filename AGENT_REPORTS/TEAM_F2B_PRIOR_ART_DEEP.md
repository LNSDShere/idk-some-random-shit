# TEAM-F2B — PRIOR-ART DEEP-DIVE (records 16–30), MASTER DIRECTIVE 2, Task 9-f2b

Work unit: `ckpt_20261202_213658_ist_wu3_full_audit_screening`
Input: `data/top30_core.jsonl` records 16–30 (15 candidates; records 11–15 = IDEA-0394/0395/0405/0446/0447 handled by sister agent F2a, skipped).
Method: per candidate 1–4 mechanism-keyword queries against **Crossref** (`api.crossref.org/works?query.bibliographic=…`) and **arXiv API** (`export.arxiv.org/api/query`, https). Only retrieved items are cited; every citation below has a URL recorded in `data/prior_art_deep_b.json`. Crossref returned HTTP 429 on two queries (rate limit) — those queries were re-run via arXiv or rephrased; no candidate is left without retrieved evidence.
Output: `data/prior_art_deep_b.json` (15 records, reviewer TEAM-F2).

**Label distribution (this batch): KNOWN_VARIANT ×7 · COMBINATION ×7 · POTENTIALLY_DISTINCT ×1 · KNOWN ×0 · UNCERTAIN ×0 · NOVELTY_NOT_ESTABLISHED ×0. NOVEL forbidden and not used. No hard PRIOR_ART_COLLISION (no candidate is a paper-for-paper match), but two equation-level near-collisions are flagged below (IDEA-0222, IDEA-0450).**

---

## 1. IDEA-0469 — Entropy-Budget Thermodynamic Learner — **KNOWN_VARIANT**

- **Closest mechanism (retrieved):** adaptive temperature schedules in parallel simulated annealing — Miki et al. 2003 (IEEE CEC) adapt per-subsystem temperatures via GA over schedules; SAMURAI (Catthoor et al. 1988) fully adapts annealing parameters. In the thermodynamic-computing line: Whitelam & Casert 2024 (nonlinear TC out of equilibrium), Whitelam 2025 (training thermodynamic computers by gradient descent), Lockwood et al. 2026 (differentiable continuous-variable TC blueprint), Wang & Deng 2026 (online local learning for generative TC). All use Langevin-type noise at a single or pre-set temperature.
- **Shared operation:** θ_i ← θ_i + √(2·T_i·γ)·ξ, with an outer loop adjusting temperature parameters from a performance signal. The candidate's reallocation T_i ← B·I_i/(ε+ΣI_j) is a re-weighting of noise scales.
- **Exact difference:** prior art adapts temperatures globally, monotonically, or by offline meta-optimization. Nobody retrieved imposes the **conserved** budget Σ_i T_i = B_tot reallocated online by measured per-subsystem information gain (KL), nor treats the temperature field as the legible certainty representation.
- **Verdict:** variation of adaptive-temperature annealing/Langevin; the conserved information-gain bookkeeping is the variation surface, not a new fundamental mechanism.
- **Sources:** 6 retrieved (2 Crossref, 4 arXiv).

## 2. IDEA-0197 — Error-Driven Quotient Partition States — **KNOWN_VARIANT**

- **Closest mechanism (retrieved):** McCallum, *Instance-Based Utile Distinctions for RL with Hidden State* (ICML 1995) — UTree **splits** leaves exactly when utility/predictive inconsistency is detected. Split-and-merge hierarchical clustering: Zhong/Miao/Fränti 2011 (MST split-and-merge), Boeva et al. 2019.
- **Shared operation:** partition refinement driven by predictive inconsistency; impurity/utility argmax split; per-class count tables.
- **Exact difference:** UTree is a tree over observation-history instances (POMDP utility), not an arbitrary equivalence relation with attribute-signature interval sets, KL-based **merge-back**, and zero per-example storage; split-merge clustering merges on input similarity, not jointly on outcome purity + signature compatibility. Reversible split history (undo bad splits) not found in retrieved art.
- **Verdict:** variation. The mechanism ("split on prediction error") is classic; signatures + guarded merges + undo are the variation.

## 3. IDEA-0222 — Contract-Widening Predictive Coding — **COMBINATION** *(near-collision flag)*

- **Closest mechanism (retrieved):** **Adaptive Conformal Inference (Gibbs & Candès 2021)** — the interval parameter is updated by a Robbins-Monro recursion to hold the violation/miscoverage rate at target θ. Equation-level twin of the candidate's band rule τ(t+1) = τ + κ·(1[|e|>τ] − θ). Also retrieved: Mouchon 2026 (*Surprise as a Signal for Plasticity and Metacognition*) — surprise-gated plasticity; Robbins & Monro 1951 (classical threshold stochastic approximation, via Crossref).
- **Shared operation:** stochastic approximation on a scalar threshold from a violation indicator; gated updates on threshold events.
- **Exact difference:** ACI self-calibrates interval width but never gates weight learning; surprise-gating uses fixed/magnitude thresholds without rate control. The candidate makes ONE variable — the tolerance half-width — simultaneously (i) rate-controlled and (ii) the plasticity gate (delta-rule fires only on violations). That coupling was not found in any retrieved paper.
- **⚠ PRIOR_ART_COLLISION-ADJACENT FINDING (equation-level):** the tolerance-band update **is** the ACI update applied to a fixed-width band; any novelty claim for the band update itself must cite ACI. The novelty claim must rest solely on the band-as-plasticity-gate interaction.
- **Verdict:** combination (ACI rate control + violation-gated delta rule).

## 4. IDEA-0449 — Lineage-Committed Memory Lifetimes — **COMBINATION**

- **Closest mechanism (retrieved):** *A Survey of Agent Memory in the Second Half: Self-Evolving and Long-Horizon Agents* (Huang et al. 2026) — self-evolving store/forget/consolidate policies across multiple stores; AdaER (Li/Tang/Li 2023) — adaptive experience replay for lifelong learning; state-based episodic memory for MARL (Ma & Li 2023). CLS (McClelland et al. 1995) is the canonical multi-store architecture (candidate CPA, not re-retrieved).
- **Shared operation:** learned policies decide what to store, when to consolidate/forget; multiple stores with different lifetimes.
- **Exact difference:** retrieved art fixes store types globally and learns what/when within them. The candidate commits each solved problem to one of three mechanically distinct lineages — decaying effector, dormant key-indexed memory, **continuously-secreting plasma channel** (always-on prediction injection traded against ongoing compute) — with learned migration between lineages trained from lifecycle outcomes. The plasma cost-profiled store and migration-as-commitment were not found in retrieved work.
- **Verdict:** combination (multi-store memory management + learned commitment/migration).

## 5. IDEA-0450 — Regulatory T-Cell Interference Suppression — **KNOWN_VARIANT** *(near-collision flag)*

- **Closest mechanism (retrieved):** **Scaled Gradient Projection (Saha & Roy 2023)** — modulates the gradient by learned per-direction scalars protecting old-task subspaces: functionally g′ = g·scale, the same form as the candidate's g′ = g·(1 − suppressor). Also: CODE-CL conception-based projection (Apolinario et al. 2024), Restricted Orthogonal Gradient Projection (Yang et al. 2023), MANGO meta-adaptive gradient optimization (Awasthi et al. 2026). EWC/GEM are the classical penalty/projection baselines (candidate CPA).
- **Shared operation:** multiplicative attenuation of update components along learned protected directions.
- **Exact difference:** retrieved protectors are learned from task statistics/covariance; the candidate grows a **population** of suppressors created by the interference events themselves (damage-direction prototypes, clonal expansion, dormancy shrinkage, consolidation by merging at cos > 0.95). Event-driven population dynamics of the protection mechanism is the variation.
- **⚠ PRIOR_ART_COLLISION-ADJACENT FINDING (equation-level):** multiplicative learned gradient scaling = SGP (2023). Novelty must rest on damage-event-created population dynamics, not on the gating equation.
- **Verdict:** variation.

## 6. IDEA-0125 — Conflict-Controlled Replay Dosage — **COMBINATION**

- **Closest mechanism (retrieved):** *Learning to Replay* (Yu et al., Pattern Recognition, DOI 10.1016/j.patcog.2026.114745) — meta-RL policy for replay in CL; AdaER (retrieved above); *Balancing Synthetic Data and Replay* (Spiegelhalter et al. 2025); *Non-Uniform Memory Sampling* (Krutsylo 2025). Conflict cosine is standard in multi-task/CL literature (PCGrad/GEM, candidate CPA).
- **Shared operation:** measure alignment between new-data and memory gradients; adapt replay contribution.
- **Exact difference:** retrieved methods learn WHAT to replay or tune mixes via meta-learning; GEM/PCGrad modify the gradient (QP/projection). The candidate treats replay **dosage** n_t as the controlled variable of a discrete feedback controller on the conflict cosine, with gains/setpoint learned from forgetting-event telemetry (meta-bandit), gradients untouched. The scalar-integrator dosage loop was not retrieved as such.
- **Verdict:** combination (conflict measurement + adaptive replay), distinct formulation from retrieved adaptive-replay art.

## 7. IDEA-0404 — Transfer-Criterion Schema Grammar Composition — **COMBINATION**

- **Closest mechanism (retrieved):** *Compositional Transfer in Hierarchical RL* (Wulfmeier et al., RSS 2020) — composes hierarchical policies across tasks for transfer; Laplacian option discovery (Machado et al. 2017); *Trackable Skill Library Lifecycle Management for Agentic RL* (Zhu et al. 2026). Options-with-initiation-sets is the classical frame (candidate CPA).
- **Shared operation:** build guarded compositions of options; validate by success statistics; reuse with count-based priors.
- **Exact difference:** retrieved composition/skill-library work admits skills by in-distribution return or lifecycle heuristics. The candidate's admission gate is an explicit **transfer test on held-out contexts K′ disjoint from acquisition set K** (composition must beat the best component there), and accepted productions are recursively composable grammar rules with success ledgers. Disjoint-context admission + grammar recursion not found in retrieved art.
- **Verdict:** combination.

## 8. IDEA-0457 — Cell-Lineage Differentiation Tree — **KNOWN_VARIANT**

- **Closest mechanism (retrieved):** *Growing Hierarchical Tree SOM* (Forti & Foresti 2006, Neural Networks) — unsupervised neural tree that splits nodes when error is high, children inheriting parent structure: division-by-error as a growth law. Mask-based specialization: KSM kernel-wise soft masks (Yang et al. 2020) / PackNet line. Cascade-Correlation (Fahlman & Lebiere 1990, candidate CPA) adds units on residual error with frozen inputs.
- **Shared operation:** split high-error units; children inherit parent parameters; restrict each child's adaptation (mask/freeze); grow tree.
- **Exact difference:** GHTS creates new weight vectors per child; mask methods impose masks sequentially on one network. The candidate divides **irreversibly** with **complementary masks m_L + m_R ≥ 1** over one shared program, triggered jointly by residual variance AND cluster silhouette, with the tree doubling as routing structure and taxonomy. Complementary-mask inheritance at division was not found in retrieved art.
- **Verdict:** variation of growing-tree + mask-based specialization.

## 9. SUR-0021 — Interference Pre-Compensation Writes — **POTENTIALLY_DISTINCT**

- **Closest mechanism (retrieved):** **digital pre-distortion (DPD)** in communications engineering (Berenguer et al. 2017; Seimiya et al. 2025) — adaptively learned compensation issued *with* the signal to cancel downstream distortion: the exact structural analog of "write the new memory together with corrective deltas". In ML, retrieved neighbors **avoid** interference instead: Gradient Projection Memory (Saha et al. 2021), VSA decoding/crosstalk handling (Kleyko et al. 2023). Kohonen delta-rule correction (candidate CPA) corrects after the fact.
- **Shared operation:** learned corrective term issued alongside the primary operation so downstream observables of stored content are preserved; compensator trained from measured residual error (DPD: transmit distortion; candidate: post-write readout drift).
- **Exact difference:** no retrieved ML paper issues a write as a **bundle** (new trace + per-entry compensation deltas holding entangled entries' readouts within tolerance) with the coupling model/compensator trained from realized post-write drift. DPD is established engineering practice, but the transplant to learned-memory write paths was not found.
- **Verdict:** POTENTIALLY_DISTINCT — strongest of the batch; caveat: DPD proves the *principle* is known outside ML, so the honest claim is "distinct within ML memory-write literature, pre-existing in communications engineering."

## 10. IDEA-0181 — Learned-Period Residue Embeddings — **COMBINATION**

- **Closest mechanism (retrieved):** Time2Vec (Kazemi et al. 2019) — learned periodic embeddings, but continuous frequencies/phases fit by gradient. RobustPeriod (Wen et al. 2020) and Robust Dominant Periodicity Detection (Wen et al. 2023) — discrete period-detection tests. Residue Number System neural nets (Liu & Mattina 2020) — residues as arithmetic representation, not semantic embedding.
- **Shared operation:** discover periodicity; represent values by position within cycles; per-bin statistics.
- **Exact difference:** candidate discovers **integer** periods by binned prediction-NLL threshold tests (adopt/retire events) and uses the residue tuple (x mod p_i) as the *entire* embedding with per-(period,residue) count tables — no continuous parameters, no phase regression anywhere. That interaction was not found in retrieved art.
- **Verdict:** combination (period discovery + count tables + residue coordinates).

## 11. IDEA-0194 — p-Adic Carry Abstraction Events — **KNOWN_VARIANT**

- **Closest mechanism (retrieved):** Online Hierarchical Clustering Approximations (Menon et al. 2019) — merge-driven abstraction with internal nodes aggregating descendant statistics; ART-family category formation (fuzzy ARTMAP streaming, Cairns et al. 2026; Grossberg 1976 candidate CPA). p-adic ML exists as metric/classification formalism: *On p-adic Classification* (Bradley 2009), *Critical Organization of p-Adic DNNs* (Zúñiga-Galindo 2026).
- **Shared operation:** merge statistically similar clusters online; transfer child counts to parent; hierarchical count tables updated on descendant match.
- **Exact difference:** the merge trigger is outcome-distribution **correlation between digit-level siblings**, and the parent is a **wildcarded p-adic code** (ball in Z_p) with count-mass transfer N(parent,o)=N(child1,o)+N(child2,o)−decay and cascading carries; parents persist independently of leaf churn. Carry semantics + p-adic ball matching not found in retrieved art; merge-driven abstraction and p-adic metrics individually are.
- **Verdict:** variation.

## 12. IDEA-0274 — Interface-Front Rule Learning — **KNOWN_VARIANT**

- **Closest mechanism (retrieved):** *Local causal states and discrete coherent structures* (Rupe & Crutchfield 2018, Chaos) — domains/walls/interfaces are exactly where the local causal structure of a CA differentiates: the conceptual basis of "fronts carry the signal". Shalizi & Crutchfield 1999 (computational mechanics formalism). Neural Cellular Automata (Mordvintsev et al. 2020 candidate CPA; *A Path to Universal NCA*, Béna et al. 2025) learn per-cell rules with error broadcast to all cells.
- **Shared operation:** adjust per-neighborhood-class rule entries from observed next-state error; confidence gating.
- **Exact difference:** retrieved CA learning applies the signal to all cells (NCA) or globally (GA-evolved rules); computational mechanics analyzes interfaces but is not an online learning algorithm. The candidate **structurally disables** learning at homogeneous interiors, weights updates by local front magnitude, and freezes bulk entries by confidence — sparsity of learning by mechanism. Not found as a learning rule in retrieved art.
- **Verdict:** variation (front-gated structural restriction on an otherwise known rule-learning substrate).

## 13. IDEA-0454 — Wound Closure Self-Repair — **COMBINATION**

- **Closest mechanism (retrieved):** *Astromorphic Self-Repair of Neuromorphic Hardware* (Han et al. 2022) and *Self-Repair Role of Astrocytes in STDP SNNs* (Rastogi et al. 2020) — functional restoration after unit damage; Growing Neural Gas variants (Quintana-Pacheco et al. 2014) — unit insertion by local quantization error; coverage control (Zheng & Zhai 2022 heat-equation coverage) — agents migrating along gap-density gradients (identical form to the candidate's rim-directed velocity).
- **Shared operation:** detect gap → move units along gap gradient → duplicate units → restore coverage field.
- **Exact difference:** GNG fits incoming data; coverage control maintains density continuously; astrocyte repair has no migration/coverage geometry. The candidate repairs **previously-competent** regions after damage with rim-organized chemotaxis, rim-crossing duplication with divergent offspring, consistency-based sloughing, and re-integration by **averaging survivors' summary statistics** (repaired function inherits distributional knowledge, not exact parameters). The full pipeline was not found as one mechanism; components are individually retrieved.
- **Verdict:** combination (GNG insertion + coverage dynamics + damage-triggered repair).

## 14. IDEA-0402 — Learned Commutation License Algebra — **KNOWN_VARIANT**

- **Closest mechanism (retrieved):** statistical symmetry discovery from data: SymmetryGAN (Desai et al. 2021) — adversarial test whether distributions are invariant under transformations; Latent Space Symmetry Discovery (Yang et al. 2023); Adaptive Symmetry Discovery for Dynamical Systems (Tahmasebi & Weber 2026). VSA binding algebra fixed by design (Schlegel et al. 2020 comparison). Knuth-Bendix (candidate CPA) derives exact rewrites from axioms.
- **Shared operation:** statistical test that outcome distributions are invariant under a candidate transformation (order swap); retain the invariance as usable structure.
- **Exact difference:** retrieved symmetry discovery operates on continuous data/latent distributions and discovers group actions. The candidate induces **pairwise, context-guarded commutation licenses between discrete concept-operators** from noisy behavioral outcomes, with evidence accumulation, **demotion on counterexamples**, and use of the license set as a rewrite system for composition. The discrete guarded-rewrite representation was not found; statistical order-invariance testing is established.
- **Verdict:** variation (representation change: global group symmetry → guarded pairwise rewrite licenses).

## 15. IDEA-0399 — Probe-Then-Merge Behavior Grammar — **COMBINATION**

- **Closest mechanism (retrieved):** Angluin 1987 *Learning regular sets from queries and counterexamples* and Angluin 1988 *Queries and Concept Learning* — grammar/language learning driven by designed queries; Sequitur-based inference over behavioral traces (Luh et al. 2017); active learning/BOED unification via information-theoretic quantities (Kirsch & Gal 2022).
- **Shared operation:** enumerate candidate merges; select actions maximizing expected information gain over candidates; update candidate posterior from outcomes; apply surviving merge.
- **Exact difference:** L* assumes a cooperative teacher oracle; Sequitur merges by passive digram frequency; BOED selects experiments over generic hypothesis sets. The candidate makes the **interactive environment the noisy oracle**: probes are actions predicted per merge candidate, selected by expected KL separation, triggered by **parse failures**, closing with posterior pruning + merge application. Not found in retrieved art.
- **Verdict:** combination (L*-style queries + Sequitur merging + BOED probing), with parse-failure-triggered interactive probing as the distinguishing interaction.

---

## Findings for the Coordinator

1. **Label distribution (this batch, 15):** KNOWN_VARIANT 7 (0469, 0197, 0450, 0457, 0194, 0274, 0402) · COMBINATION 7 (0222, 0449, 0125, 0404, 0181, 0454, 0399) · POTENTIALLY_DISTINCT 1 (SUR-0021). KNOWN 0, UNCERTAIN 0, NOVELTY_NOT_ESTABLISHED 0. The label NOVEL was not used anywhere.
2. **PRIOR_ART_COLLISION-ADJACENT (equation-level) — 2 flags:**
   - **IDEA-0222 vs Adaptive Conformal Inference (Gibbs & Candès 2021):** the candidate's tolerance-band update τ(t+1)=τ+κ(1[|e|>τ]−θ) is the ACI rate-control recursion in form. Downstream reviewers must not treat the band update as new; the defensible novelty is the band-as-plasticity-gate coupling only.
   - **IDEA-0450 vs Scaled Gradient Projection (Saha & Roy 2023):** g′=g·(1−suppressor) is functionally the SGP scaling form. Defensible novelty is the damage-event-created suppressor population dynamics only.
3. **No hard collision:** no candidate matched a single retrieved paper mechanism-for-mechanism. SUR-0021 (pre-compensation writes) is the only POTENTIALLY_DISTINCT case — its principle exists as digital pre-distortion in communications engineering, so a "distinct within ML" claim (not "no prior art") is required.
4. **Evidence base:** 15/15 candidates have ≥3 retrieved sources with URLs in `data/prior_art_deep_b.json`; queries spanned mechanism descriptions and equation forms, not candidate names. Crossref 429 rate limits were handled by spacing queries and using arXiv; no search collapsed to UNCERTAIN.
5. **Scope note:** classical anchors asserted in the candidates' own CPA fields (Welling & Teh 2011; Kirkpatrick 1983; Sutton/Precup/Singh 1999; EWC; GEM/PCGrad; McClelland 1995; Fritzke 1995; Fahlman 1990; Mordvintsev 2020; Knuth-Bendix; Grossberg 1976; Nevill-Manning & Witten 1997) were treated as candidate self-citations and only cited here where independently retrieved (e.g., McCallum 1995, Gibbs & Candès 2021, Saha et al. 2021, Angluin 1987/88).
