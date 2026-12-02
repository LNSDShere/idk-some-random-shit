# TEAM-05 REPORT — Prediction-Based Learning (primary_category=5)

**Agent:** TEAM-05 (salvage pass, TASK-5A2)
**Output:** `agents_raw/team_05.jsonl` — 48 lines, TEAM05-01 .. TEAM05-48, all `origin_agent: TEAM-05`, all `primary_category: 5`.

## Provenance and salvage disclosure (honest note)

TEAM-05 originally crashed after writing parts 1–3 of 4. Ideas **TEAM05-01 through TEAM05-36 were salvaged from that earlier crashed session**: `team_05_part1.jsonl`, `team_05_part2.jsonl`, `team_05_part3.jsonl` already existed, were validated line-by-line at salvage time, and were **not modified** in this pass. This pass **authored TEAM05-37 through TEAM05-48** (written as `team_05_part4.jsonl`), performed the concatenation into `team_05.jsonl`, re-validated every line of all 48, and — only after validation passed — deleted the four part files. This report covers all 48 ideas; the methodology notes below state explicitly which claims come from the salvaged batch (I report their self-declared metadata faithfully, without re-deriving their reasoning) and which are mine.

**Salvage caveat:** the crashed session apparently worked from a slightly different sub-theme lettering than the menu used in this pass (its notes cite e.g. "sub-theme (f)" for op-masking). The coverage map below therefore describes parts 1–3 **by content**, and uses the current menu's letters only for 37–48. Reviewers should not trust the letter labels inside salvaged notes; trust the mechanism descriptions.

## Methodology

- **Central question addressed:** what fundamentally different mechanism could make prediction itself the vehicle for knowledge acquisition, representation, retention, or computation — at lower cost than conventional training.
- **Parts 1–3 (salvaged, ideas 01–36):** prediction as learning signal at many levels of description — predictive-coding variants (01, 02), successor/spectral structure (03, 04), temporal-difference on features (05, 06), latent world models (07, 08), contrastive prediction (09, 10), masked prediction on ops/modules (11, 12), state/belrev revision (13, 14), uncertainty-gated plasticity (15), active-inference locality (16), curiosity (17), learning progress (18, 19), hindsight (20), intervention/counterfactual (21), causal induction (22, 23), amortization (24), prequential compression (25), memory-write gating (26), wavelet/spectral prediction (27, 28), operator learning (29), self-distillation (30, 31), predictive clustering (32), predictive routing (33), surprise-gated plasticity (34, 35), failure prediction (36).
- **Part 4 (this pass, ideas 37–48):** I first extracted all 36 covered mechanisms (prov_id, name, tags, core insight) and mapped them against the assigned sub-theme menu (a)–(x). Items already covered were skipped (a, j, k, l, n, o, p, q, r, s, t, u, v, w, x are all covered by 01–36). I wrote 12 new mechanisms prioritizing the uncovered or genuinely-differentiable bullets: (b), (d), (e), (f), (g), (h), (i), plus four mechanisms adjacent to the program's central question that no existing bullet captured (transformation-level prediction, order-free set prediction, symmetry-as-target, what/when factorization, adversarial near-miss futures).
- Every 37–48 entry has: explicit symbolic `mathematical_sketch`, a concrete cheap falsification test, real prior art with confidence tags, at least 2 concrete failure modes, and a `notes` field naming its menu bullet and self-flagged adjacencies.
- No WebSearch was used; all prior-art identifications are from agent knowledge, with citation-confidence tags carrying the uncertainty (per spec §4).

## Coverage map (menu bullet → ideas)

| Menu bullet (this pass) | Covered by | Status in part 4 |
|---|---|---|
| (a) masked ops/modules | 05-11, 05-12 | skipped (covered) |
| (b) multi-horizon temporal contrastive (TS2Vec family) | — | **TEAM05-37** (horizon-chain consistency, bootstrapped from short horizons) |
| (c)/(r) interventions, counterfactuals | 05-21, 05-22 | skipped (covered) |
| (d) planning-by-prediction | — | **TEAM05-38** (whole-plan outcome distributions, no dynamics model) |
| (e) distributional/quantile prediction as representation | — | **TEAM05-39** (quantile ladder IS the code; crossing drives plasticity) |
| (f) physics-informed, learned constraints (PINN marked) | — | **TEAM05-40** (constraint library learned online, authority management) |
| (g) learned measurement/sensor models | — | **TEAM05-41** (learned sensor model + residual attribution gate) |
| (h) hierarchical prediction machines | 05-14, 05-27 partially | **TEAM05-42** (abstract levels observation-free, mutual consistency only) |
| (i) cross-modal prediction as grounding | — | **TEAM05-43** (anchor hierarchy + autonomy graduation criterion) |
| (j) compression = learning | 05-25 | skipped (covered) |
| (k) own-failure prediction | 05-36 | skipped (covered) |
| (l) predictive routing | 05-33 | skipped (covered) |
| (m) multi-step return predictions | 05-03 partially | skipped (would duplicate successor-feature mechanism) |
| (n) wavelet/spectral (FNO-marked family) | 05-27, 05-28 | skipped (covered) |
| (o) operator learning (DeepONet) | 05-29 | skipped; adjacent new mechanism added as 05-44 |
| (p) amortized prediction | 05-24 | skipped (covered) |
| (q) causal world-model induction | 05-22, 05-23 | skipped (covered) |
| (s) hindsight relabeling (HER marked) | 05-20 | skipped (covered) |
| (t) learning progress (Oudeyer, Schmidhuber) | 05-18, 05-19 | skipped (covered) |
| (u) curiosity via prediction error (ICM/RND) | 05-17 | skipped (covered) |
| (v) expected free energy (active inference) | 05-16 | skipped (covered) |
| (w) uncertainty-gated updates | 05-15 | skipped (covered) |
| (x) predictive clustering / surprise gating / routing variants | 05-32..35 | skipped (covered) |
| (no bullet) transformation-level prediction | — | **TEAM05-44** (operator-code stream, Koopman-marked) |
| (no bullet) order-free set prediction | — | **TEAM05-45** (OT-matched future sets, what/when decoupled) |
| (no bullet) symmetry as prediction target | — | **TEAM05-46** (predicted equivariance, two-sided loss) |
| (no bullet) content/timing factorization | — | **TEAM05-47** (WHAT head + hazard WHEN head, disjoint supervision) |
| (no bullet) adversarial near-miss futures | — | **TEAM05-48** (co-trained future generator as curriculum) |

## Counts

- **Raw count:** 48 (12 in part 4 authored this pass; 36 salvaged, unmodified).
- **Type A (mechanism hypotheses):** 44 (32 salvaged + 12 this pass). **Type B (supporting components):** 4 (05-03, 05-04, 05-27, 05-29, all salvaged). **Type A share: 91.7%** (≥75% gate met).
- **Status:** all 48 `candidate`. **Exclusion flags:** all `["none"]` — no central mechanism sits on an excluded axis (Hebbian-only, lookup, retrieval, pretrained weights, transformer compression, cloud).
- **Confidence distribution (subjective):** medium-high 2, medium 22, medium-low 17, low 7 (across all 48; the two medium-high entries are both in the salvaged batch 01–36). Part 4 specifically: medium 2 (39, 45), medium-low 7 (37, 38, 40, 41, 43, 44, 47), low 3 (42, 46, 48). Part 4 ideas skew lower-confidence than 01–36 — they are the more speculative frontier mechanisms; I chose honesty over inflation.
- **Validation:** concatenated file passes: every line `json.loads`-valid; all 26 schema keys present in canonical order; no empty required fields; every sketch contains an explicit symbolic equation; prov_id sequence exact (01–48); all names unique within the team; all core_insights ≤ 60 words; no placeholder text.

## Self-flagged near-duplicate risks (for reviewer dedup)

Within-team adjacencies explicitly flagged in `notes` fields:

- **TEAM05-37 ↔ TEAM05-09** — both touch multi-lag contrastive prediction. Claimed distinction: 05-09 allocates contrast budget across lags; 05-37 bootstraps long horizons from short ones with sparse anchoring and no per-lag contrast.
- **TEAM05-38 ↔ TEAM05-07/05-08** — world-model family. Claimed distinction: 38 predicts whole-plan outcome distributions only; no state-level model exists.
- **TEAM05-41 ↔ TEAM05-13** — both involve a predictor supervised around a filter/model. Claimed distinction: 41 splits every residual between two learned models (world vs sensor) via an attribution gate.
- **TEAM05-42 ↔ TEAM05-14** — both cross-scale. Claimed distinction: 42 makes abstract levels observation-free with aggregate-up/decompose-down consistency; 14 routes error credit between scales.
- **TEAM05-44 ↔ TEAM05-29** — both operator-learning adjacent. Claimed distinction: 44 predicts a sparse code over a temporal transformation dictionary (Koopman family); 29 grows a DeepONet-style branch-trunk basis.
- **TEAM05-45 ↔ TEAM05-32** — both predict aggregate futures. Claimed distinction: 45 predicts a matched multi-item set plus a separate ordering head; 32 predicts a single future-cluster identity.
- **TEAM05-48 ↔ TEAM05-10** — deliberate opposite sides: 10 removes negatives (positive-only codebook), 48 generates maximally hard negatives. Both aim at contrastive signal quality — reviewer should check the pair stays complementary.
- **TEAM05-19's salvaged note** references a planned "TEAM05-48" from the crashed session; the current 48 (adversarial futures) does not collide with 19's prequential bit-savings mechanism.
- Cross-team: all other registered teams (01A/01B/02A/02B/03A/03B/04A/04B/07) contributed **zero** category-5 ideas, so no cross-team core-mechanism collision was found by name/mechanism scan.

## Prior-art uncertainties (honest list)

- **TEAM05-37:** TS2Vec (Yue et al., 2022) tagged [medium] — author list/year from memory; CPC (van den Oord et al., 2018) [high].
- **TEAM05-39:** noncrossing quantile regression (Bondell et al.) tagged [low] — exact citation unverified.
- **TEAM05-40:** AI Poincaré (Liu & Tegmark, 2021) [medium] — venue/year unverified; PINN (Raissi et al., 2019) and Lagrangian Neural Networks (Cranmer et al., 2020) reasonably confident.
- **TEAM05-41:** sensor FDI literature cited at family level [medium-low] — no specific paper named to avoid fabrication.
- **TEAM05-44:** Koopman/DMD chain (Schmid 2010 [high]; Rowley et al. 2009, Lusch et al. 2018 [medium]) — venue details from memory.
- **TEAM05-46:** Dehmamy et al. symmetry discovery [medium-low] — title/year uncertain; Cohen & Welling 2016 [high].
- **TEAM05-47:** time-aware recommendation cited at family level only.
- All mandatory prior-art list items were checked against my mechanisms: Koopman/DMD (44), predictive coding + HTM (42), generative models (48's GAN lineage) are explicitly named. No mechanism's central claim is presented as newly invented where a famous method covers it.

## Disagreements with program framing

- The menu's "(m) multi-step return predictions as features" is effectively the successor-feature mechanism already claimed by 05-03; forcing a 49th distinct variant would have produced a renamed duplicate, which the spec forbids. Skipped honestly.
- Several menu bullets were already saturated by 01–36; the 75%-Type-A target plus the no-duplicate constraint pushed part 4 toward mechanisms adjacent to, but outside, the literal menu. I believe this is the right trade under "never pad with renamed duplicates."

## Honest shortfalls

1. **0 WebSearch queries used** — prior-art verification is memory-based; confidence tags are the honesty mechanism, not verification. Reviewer agents should spot-check the [medium]/[low] citations above.
2. **Part 4 confidence is lower on average** than parts 1–3 (no idea above `medium`). The riskiest mechanisms (42 observation-free hierarchy, 46 predicted equivariance, 48 adversarial futures) are marked `low` and could plausibly fail their falsification tests.
3. **Two part-4 ideas (44, 45) have heavier compute profiles** than the program's long-term 4 GB DDR3 CPU-only aspiration suggests; their computational_hypothesis fields say so plainly rather than shrinking the idea to fake feasibility.
4. **TEAM05-38 depends on a non-learned proposer**; if reviewers consider the proposer part of the mechanism, the idea becomes a supporting component (Type B) rather than a full mechanism hypothesis.
5. **TEAM05-45's multiplicity handling** (repeated items in future sets) is acknowledged as unsolved in failure_modes; the mechanism as written may need unbalanced OT to work at all.
6. Ideas 01–36 were salvaged, not re-derived; their internal reasoning, sub-theme labels, and any doubts they contain are reported as-found and were not independently re-validated beyond the schema/quality gates.

**Final artifact:** `agents_raw/team_05.jsonl` (48 ideas, validated). Part files deleted after validation passed. This report and the merged file are TEAM-05's two assigned outputs; no other files were modified.
