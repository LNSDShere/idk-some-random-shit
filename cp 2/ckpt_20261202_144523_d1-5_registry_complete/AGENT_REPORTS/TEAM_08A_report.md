# TEAM-08A Report — Alternative Optimization Mechanisms (primary_category = 8)

**Task:** TASK-5D1 | Agent: TEAM-08A | 500-Idea Intelligence Discovery Program
**Output:** `agents_raw/team_08a.jsonl` (24 ideas, TEAM08A-01 .. TEAM08A-24, origin_agent TEAM-08A)
**Status:** complete, self-validated. Part files deleted after validation passed.

---

## 1. Methodology

I treated the assignment literally: the sub-theme menu (a)–(p) is a menu of *update laws*, and the novelty must sit in how parameters/representations/states get adapted — not in renaming an optimizer. For each menu bullet I asked one question: *what is the one object in this algorithm family that has never been made learned, inverted, or re-scoped as the learning substrate itself?* The candidate answers became the ideas:

- (a) MWU/Hedge → make the **parameter value** the aggregated expert (01) and make the **neuron** the mass-reallocating agent (02).
- (b) FTRL → optimism produced by a co-trained **loss forecaster** (03); accumulation-then-consolidation as a **memory theory** with additive cross-task accumulators (04).
- (c) mirror descent → the Bregman generator **learned online by regret** (05).
- (d) CFR-family → parameters as players of a repeated game over quantized actions (06); the regret table promoted to **the model file** with weights as a cache (07).
- (e) no-regret foundations → vertical composition with additive regret bound as the only cross-layer coordination (08).
- (f) zeroth-order → persistent **learned subspace** for all perturbations (09); deterministic Hadamard probe codes with deconvolution (10).
- (g) ES population compression → population as an amortized latent generator (11); population as barycentric coefficients over anchors (12).
- (h) Nelder-Mead at scale → hierarchical parent-child polytopes (13); CD with a **bandit-learned** coordinate sampler (14).
- (i) parameter-level bandit arms → hierarchical block/delta budget allocation with revert-if-worse (15).
- (j) SA → acceptance-trained proposal networks (16); basin-hopping with escape-success operator curricula (17).
- (k) QD → the MAP-Elites archive promoted to the deployed model (18); novelty search with a **learned behavior metric** (19).
- (l) PBT within one network → disjoint hyperparameter castes sharing one forward pass (20).
- (m) L2O → collapse optimizer and model into one recurrence; the optimizer state IS the knowledge (21).
- (n) hypergradient → per-coordinate gains that govern the forward pass, never frozen (22).
- (o) Frank-Wolfe → persistent co-evolving atom library under FW sparsity (23).
- (p) proximal → learned proximal map trained by fixed-point consistency; the regularizer never written down (24).

Pre-write dedup: I grepped the already-merged team files for collisions and found three real risks (TEAM01A-24 shared structured perturbations; TEAM01B-21 per-unit bandit gates; TEAM02A-03 learned annealing schedules). All three are self-flagged inside the JSONL `notes` fields with the specific distinction stated. I dropped one planned idea (an amortized Frank-Wolfe atom *selector*) because it collided with my own L2O entry (21); the quota was refilled inside sub-theme (d).

## 2. Coverage map (sub-theme → ideas)

| Sub-theme | Ideas | Count |
|---|---|---|
| (a) MWU/Hedge | 01, 02 | 2 |
| (b) FTRL | 03, 04 | 2 |
| (c) mirror descent, learned Bregman | 05 | 1 |
| (d) CFR/regret-matching | 06, 07 | 2 |
| (e) no-regret foundation | 08 | 1 |
| (f) zeroth-order/SPSA | 09, 10 | 2 |
| (g) ES population compression | 11, 12 | 2 |
| (h) Nelder-Mead / CD | 13, 14 | 2 |
| (i) parameter-level bandits | 15 | 1 |
| (j) SA proposals / basin-hopping | 16, 17 | 2 |
| (k) MAP-Elites / novelty search | 18, 19 | 2 |
| (l) intra-network PBT | 20 | 1 |
| (m) L2O | 21 | 1 |
| (n) hypergradient | 22 | 1 |
| (o) Frank-Wolfe | 23 | 1 |
| (p) proximal | 24 | 1 |

All 16 sub-themes covered; 9 get two ideas, 7 get one. Total 24.

## 3. Counts

- **Raw ideas:** 24 (quota met exactly).
- **Type A:** 22 (91.7%) — mechanism hypotheses. **Type B:** 2 (8.3%: 12 barycentric population representation, 24 learned proximal component). Within the ≥75% A / ≤25% B targets.
- **Confidence spread (subjective):** medium 6, medium-low 13, low 5, no high/medium-high. This is deliberate: speculative optimizer redesigns do not deserve high confidence without experiments.
- **Exclusion flags:** one idea (18 Elite-Grid Training Archive) carries `lookup-based` because inference interpolates over an archive; its central training mechanism is QD search, so I kept it flagged rather than clean.
- All 24 keys of the spec's JSON block are present per line (the spec prose says "24 keys" but its own schema block lists 26 fields — I include every listed field and validated against all 26; noted as a spec inconsistency for the orchestrator).

## 4. Self-flagged near-duplicates (in `notes` of the JSONL, summarized)

1. **TEAM08A-07 vs TEAM08A-06** — same regret-matching dynamics; 07 is kept solely for the state inversion (regret table as the checkpoint). Merge reviewer may fold them.
2. **TEAM08A-09 vs TEAM01A-24** (Shared Structured Perturbation Basis) — theirs regenerates a structured basis per step for cross-layer credit; mine persists and *learns* the low-dim subspace from probe outcomes as transferable landscape knowledge. Genuine but close.
3. **TEAM08A-15 vs TEAM01B-21** (Per-Unit Bandit Credit Gates) — theirs gates unit micro-updates for credit assignment; mine allocates update budget over blocks, gradient-free, with cross-task allocation priors.
4. **TEAM08A-16 / 17 vs TEAM02A-03** (Learned-Annealing Schedule Sampling) — they learn the temperature schedule; I learn the proposal distribution (16) and operator arms (17). Different learned objects, same family.
5. **TEAM08A-12 vs TEAM08A-18** — both archive-population representations; distinguished (transient population compression vs model-as-archive) but reviewer merge is plausible.
6. **TEAM08A-22 vs Adam-family** — the correlation surrogate may re-derive adaptive-gradient behavior; flagged as the honest failure verdict.

## 5. Boundary risks with TEAM-08B (avoided, flagged)

- 05 (learned Bregman potential) is my assigned bullet but borders 08B's "Bregman-divergence parameter-space geometry learning"; framed as the mirror-descent update law, flagged.
- 24 uses a learned prox but is proximal point, **not** ADMM (08B owns ADMM); flagged.
- 17 is not two-timescale escape dynamics; 12 is not population annealing; 10 is not Hutchinson trace estimation (descent directions, not traces). All noted in-file.

## 6. Prior-art uncertainties (honest)

- **05:** I could not name a specific published method that learns the Bregman potential itself online via regret; citation is family-level at low confidence. Reviewers should search for learned Bregman potentials / adaptive mirror descent with learned geometry before crediting novelty.
- **13:** block-decomposed Nelder-Mead with hierarchical polytopes — I found no specific prior at generation time (family-level, low confidence); NM folklore says it fails at scale and my own falsification test agrees.
- **10, 14, 16:** deterministic orthogonal probe designs, adaptive CD sampling, and learned-proposal MCMC each have adjacent literatures I know only at family level (medium-low confidence citations); exact-title verification deferred to reviewers.
- All years cited are ones I am confident of at the stated tag; none are fabricated.

## 7. Honest shortfalls

- Several ideas (01, 06, 07, 15) lean on counterfactual/sampling estimators whose cost or variance is the dominant risk; the sketches acknowledge this but no cost model is proven.
- 13 (Nelder-Mead at scale) and 15 (parameter-level bandits) are included because the menu demands them, with low confidence and cheap kill-tests; I expect both to fail their own falsification tests.
- Nothing is implemented; every mathematical sketch is pencil-math. 08's layer-local loss (the credit-assignment gap) is the weakest link in the whole set and I could not make it principled.
- Confidence is deliberately capped at medium: none of these mechanisms has supporting evidence beyond theory fragments.

## 8. Disagreement with program framing

The registry's Type A/B split underweights that most "optimizer" novelty is representational (what state exists: regret tables, generators, archives, gains). I classified accordingly (e.g., 24 as B) but reviewers merging optimizer-family ideas should dedup on *state definition*, not on update-rule surface similarity.
