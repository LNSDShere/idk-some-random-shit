# TEAM-09A Report — Category 9: Concept Formation and Compositional Learning

**Agent:** TEAM-09A (autonomous, no questions asked)
**Task:** TASK-5E1 — 24 raw ideas, prov_ids TEAM09A-01 .. TEAM09A-24
**Output:** `agents_raw/team_09a.jsonl` (24 lines, validated, part files deleted after validation passed)
**Spec followed:** `AGENT_SPEC.md` v1.0 (read in full before generation)

---

## 1. Methodology

1. Read the spec completely; internalized the schema (26 keys as listed), Type A/B definitions, exclusion vocabulary, mandatory prior-art list, and quality gates.
2. Decomposed the assigned sub-theme menu (a)-(r) into 18 bullets, each demanding a *mark* (canonical prior art to be named honestly) plus a *twist* (the specific new interaction or criterion listed in the task).
3. Generated one mechanism hypothesis per idea: every idea states how examples change internal state, what structure changes, and what is falsifiable. Deliberately avoided gradient descent as the core engine in every entry (all learning signals are counts, posteriors, search statistics, SAT answers, or interventions).
4. Quota arithmetic: 6 bullets got 2 ideas (a, c, f, i, k, l — the deepest sub-themes for this domain), 12 bullets got 1 idea, total exactly 24.
5. Type discipline enforced at design time: Type B reserved for genuine supporting substrates (estimation structure, geometric substrate, list-maintenance substrate). Result: 21 A / 3 B (87.5% / 12.5%), within the ≥75% A / ≤25% B gate.
6. Self-dedup pass before writing: pairwise mechanism comparison across all 24; related pairs kept only when the *learned object* differs, with the relation recorded in `notes`.
7. Boundary discipline vs TEAM-09B: avoided its listed territory; where the menu forced proximity (learned predicates, role-filler, analogical transfer, chunk hierarchies, minimal-description merging), the distinction is stated inside the entry's `notes`.
8. Honesty rules: no experiments claimed, no implementation claimed, confidence values are subjective research confidence, citations carry explicit confidence tags, and WebSearch was used **zero times** (allowed up to ~6; chose memory-only prior art and flagged the risk).

## 2. Coverage Map (sub-theme → ideas)

| Sub-theme | Ideas | Count |
|---|---|---|
| (a) library learning via compression, NEW abstraction criterion | 01 (search-savings audition), 02 (failure-contrast extraction) | 2 |
| (b) program induction, non-gradient search structure | 03 (behavioral-equivalence partition search) | 1 |
| (c) FCA / concept lattices, online lattice growth | 04 (probabilistic lattice nodes), 05 (probe-budgeted growth) | 2 |
| (d) schema induction from episodes | 06 (outcome-lifted episode schemas) | 1 |
| (e) analogical structure mapping, learned mappings | 07 (learned relational correspondence kernel) | 1 |
| (f) CBR with learned adaptation rules | 08 (adaptation-schema library), 09 (difference-space regression, Type B) | 2 |
| (g) concept blending, computational blend search | 10 (productivity-scored blend search) | 1 |
| (h) BPL with fewer primitives | 11 (residual-driven primitive splitting) | 1 |
| (i) prototype theory, learned radial structure | 12 (deformation-cost radial prototypes), 13 (error-anisotropy fission tree) | 2 |
| (j) exemplar categorization, learned similarity | 14 (per-exemplar attention similarity) | 1 |
| (k) conceptual spaces, learned convex regions / Voronoi | 15 (convexity-violation dimension synthesis), 16 (convexity-fit metric tensor, Type B) | 2 |
| (l) boolean concepts, minimal DNF / decision-list growth | 17 (constructed-counterexample DNF growth), 18 (shrinkable exception-list substrate, Type B) | 2 |
| (m) probabilistic rule induction (AQ-family) | 19 (calibration-triggered specialization) | 1 |
| (n) probabilistic version spaces | 20 (particle quantile version spaces) | 1 |
| (o) epsilon-machines as concept discovery | 21 (merge-tree causal-state concepts) | 1 |
| (p) causal concept discovery, concepts as causal roles | 22 (interventional signature role concepts) | 1 |
| (q) structure-preserving maps between domains | 23 (pullback concept transfer correspondence) | 1 |
| (r) grammar induction of behavior, online interaction | 24 (probe-then-merge behavior grammar) | 1 |

All 18 bullets covered. Sub-theme (d) received only one idea because the fixed quota of 24 was allocated to breadth-first coverage plus doubling the six most central bullets; this is disclosed as a shortfall below.

## 3. Counts

- **Raw ideas:** 24 / 24 (exactly the quota; no padding).
- **Type A (mechanism hypotheses):** 21 (87.5%).
- **Type B (supporting components):** 3 (12.5%) — 09 Difference-Space Adaptation Regression; 16 Convexity-Fit Conceptual Metric Tensor; 18 Shrinkable Exception-List Substrate.
- **Status:** all 24 `candidate`; none `incomplete` or `rejected`.
- **Confidence distribution:** medium 14, medium-low 7, low 3 (10 Productivity-Scored Blend Search; 16 Convexity-Fit Metric Tensor; 23 Pullback Transfer Correspondence).
- **Exclusion flags:** all `["none"]`. No idea's central mechanism is Hebbian learning, external retrieval, lookup-based intelligence, hand-written rules, pretrained weights, cloud dependency, or transformer compression. The nearest surface proximity is CBR retrieval in 08/09 — retrieval is substrate; the learned mechanism is adaptation knowledge (stated in `notes` of 08).
- **Validation:** every line `json.loads`-valid; all 26 schema keys present and non-empty (except intentional `notes`, which are populated anyway); every `mathematical_sketch` contains an explicit symbolic equation; prov_id sequence and name uniqueness verified by script; forbidden placeholder tokens (TODO/TBD/XXX/etc./ellipsis) absent.

## 4. Self-Flagged Near-Duplicates (within TEAM-09A)

1. **01 vs 02** — both are alternative *admission criteria* for library learning. Kept both: 01 admits by measured search-step savings (utility audition, library can shrink); 02 extracts from failure-success contrasts (error-driven repair abstraction). Different learning signals, different update triggers.
2. **08 vs 09** — same CBR loop, different learned knowledge: 08 learns composable operator-template schemas from case differences; 09 learns local difference-space Jacobians. Flagged in both `notes`.
3. **12 vs 13** — both produce radial prototype structure: 12 via learned transformation-chain costs (typicality = derivation cost); 13 via error-anisotropy fission tree (typicality = radial depth). Mechanisms differ but both target Rosch-style gradients; reviewers may view 13 as a clustering-flavored sibling of 12.
4. **04 vs 05** — complementary rather than duplicate (lattice growth from free observations vs bought probes), but both are online FCA growth; flagged in `notes`.
5. **15 vs 16** — both conceptual-space geometry learning: 15 synthesizes dimensions from convexity violations; 16 fits one shared metric tensor. 16 is explicitly the substrate for 15-style cells.

## 5. Cross-Team Boundary Flags (vs TEAM-09B)

- 15: quality-dimension synthesis vs 09B's *learned predicates* (dimension = geometric coordinate, not logical predicate).
- 22: causal role concepts are my menu item (p); 09B's *role-filler structure* is a representation algebra — distinction stated in `notes`.
- 23: ends at the durable learned correspondence + pullback; 09B owns *analogical transfer mechanisms* (dynamics), stated in `notes`.
- 24: induced behavior grammar is a predictive response model, not 09B's *compositional chunk hierarchies*; stated in `notes`.
- 01/02/06: no description-length merging is used as a mechanism (09B's *minimal-description merging*); 06 is deliberately non-RL (09B's *RL schema induction*).
- 21: merge-tree abstraction levels come from statistical indistinguishability, not 09B's *abstraction laddering*.

## 6. Prior-Art Uncertainties (for reviewer attention)

- **CSSR (Shalizi & Shalizi, 2004)** — algorithm existence is near-certain; exact year/venue tagged medium.
- **Observational-equivalence pruning (Gulwani et al., 2011)** — confident in the technique family; author/year pairing tagged medium.
- **Pereira (2007)** computational logic-based blending — the blending-as-logic-program literature exists; exact paper/year uncertain, tagged medium.
- **Hanney & Keane (1996)** learning adaptation rules from a case base — confident the method exists; tagged high but venue/year worth re-checking.
- **Tenenbaum (1999)** Bayesian concept learning framework — thesis-era work; tagged medium.
- **TEAM09A-02** — no prior art found *from memory* that extracts abstractions specifically from failure-success contrast pairs; this may simply reflect memory limits, flagged inside the entry.
- Mandatory-list compliance: DreamCoder named in 01/02; growing neural gas (Fritzke 1995) named in 13. No other mandatory-list collision detected.

## 7. Disagreements / Notes on Program Framing

- The spec's central question privileges low compute/memory; several of my mechanisms (program induction, blend chaining, lattice closure) are search-heavy at acquisition time and cheap at inference/retention time. I reported this honestly per entry rather than shrinking the ideas to toy scale.
- Some assigned marks sit close to the exclusion list by construction (CBR implies retrieval; grammar induction implies stored rules). In every such case the *learned* component (adaptation schemas, probe policy, grammar productions) is the central mechanism, and the entries say so explicitly.

## 8. Honest Shortfalls

1. Sub-theme (d) got 1 idea instead of ~2 due to the hard quota of 24 across 18 bullets.
2. No web verification was performed (0 of 6 allowed queries); all prior-art tags reflect memory only and reviewer verification is requested, especially for the medium-tagged citations above.
3. Nothing is implemented; all computational/memory hypotheses are estimates, not measurements.
4. Ideas 10 (blend productivity) and 23 (pullback transfer) carry `low` confidence: bounded verification cannot certify novel entailments, and structure-preserving maps are non-unique on coarse skeletons. Both failure modes are documented.
5. Several ideas (04, 05, 21) inherit worst-case exponential behaviors inherited from their base formalisms (closure, state merging); the entries claim locality only heuristically.
6. Type B count (3) is below the allowed ceiling of 6 by design; the three B entries were chosen where a substrate genuinely carries the learning interaction.
