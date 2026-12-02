# TEAM-01B REPORT — Alternative Credit Assignment (30 ideas)

**Team:** TEAM-01B | **Category:** 1 (Alternative credit assignment)
**Output:** `agents_raw/team_01b.jsonl` (30 lines, prov_ids TEAM01B-01 .. TEAM01B-30)

## Salvage note (honest provenance)

An earlier TEAM-01B session crashed after writing parts 1–2 only. **Ideas 01–20 were salvaged from that crashed session and are used here exactly as validated — they were NOT modified or rewritten in this pass.** This pass authored only ideas **21–30** (10 new entries), chose them against the sub-theme menu to avoid re-covering what parts 1–2 already cover, validated the merged 30-line file (every line `json.loads`-parses, all 26 schema keys present and non-empty), and only then deleted the three part files.

## Methodology

1. Read AGENT_SPEC.md (schema, honesty rules, quality gates) and both surviving part files in full; extracted every idea's core mechanism, sketch and tags to build a coverage map and a taken-name list.
2. Mapped the 21-bullet sub-theme menu against the 20 salvaged ideas; identified nine fully uncovered bullets — (m) per-unit bandit credit, (n) evolutionary per-layer mutation with local selection, (o) cross-layer voting credit, (p) CKA-like representational-similarity drift, (q) adjacent-layer CCA credit, (r) cycle-consistency between forward and learned backward maps, (s) uncertainty/disagreement-gated credit, (t) learned delay lines with signed echoes, (u) storage-and-replay of local traces with offline local solves — and spent 9 of 10 slots on them.
3. Spent the 10th slot on bullet (a) (target propagation), which the menu explicitly invites for a *new target-construction interaction*: paired-difference propagation (cross-pair differences instead of DTP's single-input target-vs-state difference).
4. Self-dedup pass: every mechanism checked against all 20 salvaged cores plus the other 9 new ones; adjacencies recorded in `notes` rather than hidden.
5. Validation script: JSON parse, exact 26-key presence/order, non-empty fields, allowed values for `idea_type`/`confidence`/`status`, symbolic-equation check on sketches, banned-placeholder scan (TODO/TBD/XXX/"etc."/"..."), name-length and global uniqueness of prov_ids and names over all 30.

## Coverage map (30 ideas)

| Sub-theme (menu bullet) | Ideas |
|---|---|
| (a) Target propagation family | 01 Proposer-Improver Target Game; 02 Leave-One-Out Target Validation; 30 Paired-Difference Target Propagation (new interaction) |
| (b) Local block second-order, no cross-layer transport | 03 Counterfactual-Probe Block Gauss-Newton; 04 Structured-Noise Local Denoising Blocks |
| (c) Belief-propagation-style credit on layer graph | 05 Subspace Messages on Layer Graph; 06 Variance-Carrying Error Messages |
| (d) Locally learned backward maps | 07 Tied Backward Autoencoder Chain; 08 Context-Carrying Backward Maps |
| (e) Learned low-rank approximate transposes | 09 Error-Budgeted Rank-Growing Backward Maps; 10 Shared Backward Subspace Bank |
| (f) Credit through time without BPTT | 11 Staggered Segment Consistency Training; 12 Drift-Subspace Streamed Sensitivities; 13 Surprise-Checkpointed Sensitivity Store |
| (g) Eligibility traces from non-activity quantities | 14 Novelty-Gated Eligibility Traces; 15 Rank-Budgeted Subspace Traces; (13 = surprise-gated) |
| (h) Temporal hierarchical credit | 16 Cross-Clock Target Interpolation |
| (i) Meta-credit from cheap observable statistics | 17 Order-Statistics Credit Oracle |
| (j) Layerwise distillation targets from internal ensemble | 18 Committee-of-Paths Layer Targets |
| (k) Self-distillation across depth | 19 Prefix-Ensemble Boosting Across Depth |
| (l) Function-space coordinate descent on blocks | 20 Learned-Proposal Layer Swap Descent |
| (m) Per-unit bandit credit | 21 Per-Unit Bandit Credit Gates |
| (n) Evolutionary per-layer mutation, local selection | 22 Layer-Island Mutation Colonies |
| (o) Cross-layer voting / disagreement credit | 23 Cross-Layer Vote Disagreement Credit |
| (p) Representational-similarity drift as local objective | 24 Load-Bearing Drift Anchors (CKA marked) |
| (q) Adjacent-layer CCA as local credit | 25 Adjacent-Layer Canonical Rotation Credit |
| (r) Cycle-consistency forward↔backward credit | 26 Cycle Blame Splitting Between Maps |
| (s) Uncertainty-driven credit (target disagreement) | 27 Multi-Predictor Target Trust Masks |
| (t) Learned delay lines, signed echoes | 28 Signed Echo Delay-Line Routing |
| (u) Trace storage-and-replay with offline local solves | 29 Trace-Vault Offline Local Solves |

All 21 menu bullets receive at least one idea; no bullet is double-spent on the same mechanism.

## Counts

- **Raw count: 30** (exactly the quota; no padding, no renamed duplicates).
- **Type A: 29 / Type B: 1** (96.7% Type A; only TEAM01B-10, Shared Backward Subspace Bank, is a supporting memory substrate).
- Confidence distribution: medium ×6 (01, 02 implied medium family, 18, 21, 27, 29, 30); medium-low ×16; low ×1; medium-high ×3; the remaining are conservative medium-low — no "high" claims anywhere (subjective research confidence only, zero experimental evidence claimed).

## Self-flagged near-duplicates (in `notes`, for reviewer attention)

1. **22 ↔ 20** — both per-layer stochastic search; 20 = single greedy CEM-proposed swaps on end-to-end probe loss, 22 = populations with truncation selection on strictly *local* fitness + champion migration. Highest risk pair in this pass.
2. **27 ↔ 06** — both gate plasticity by a variance-like quantity; 06 fuses message variances on a factor graph, 27 masks target *coordinates* by disagreement among predictors over disjoint observables. Also adjacent to 02 (probe-validated whole-target selection).
3. **23 ↔ 18** — both "voting"; 18 constructs targets from truncated forward-path committees, 23 constructs no targets and only allocates plasticity.
4. **26 ↔ 07/08** — all three learn per-layer backward maps; 07 chains reconstructions into pseudo-input targets across depth, 26 diagnoses two cycle residuals and blame-routes updates within one layer, no chaining.
5. **25 ↔ 05** — both subspace-based; 05 passes error-covariance subspaces as messages, 25 co-adapts a layer pair through one shared CCA objective.
6. **30 ↔ 01/02** — all target-propagation, different interactions (learned generator / probe selection / analytic pair-difference construction).
7. **21 ↔ 01** — bandit vocabulary; per-unit micro-update gates vs per-layer generator rewards.
8. **29 ↔ 03** — ridge/Gauss-Newton local solves; live minibatch vs archived staleness-weighted traces.

## Prior-art honestly marked (selected)

Target propagation / DTP (Lee, Zhang, Saatchi, Hu & Bengio, 2015 — medium confidence on venue/year); RTRL (Williams & Zipser) and e-prop (Bellec et al., 2020 — medium on year); synthetic gradients / DNI (Jaderberg et al., 2017); feedback alignment family; ES/CMA-ES (Salimans et al., 2017; Hansen & Ostermeier, 2001); weight/node perturbation (Jabri & Flower, 1992; Fiete & Seung, 2006 — low-medium); CKA (Kornblith et al., 2019); CCA (Hotelling, 1936) and Deep CCA (Andrew et al., 2013 — medium); Barlow Twins (2021); CycleGAN cycle-consistency (Zhu et al., 2017); co-training (Blum & Mitchell, 1998); query-by-committee (Seung et al., 1992); deep ensembles (Lakshminarayanan et al., 2017); experience replay (Lin, 1992); greedy layerwise training (Hinton & Salakhutdinov, 2006; Bengio et al., 2007). Several citations are family-level with lowered confidence tags where I could not verify details; reviewer agents should treat author/year strings as unverified.

## Uncertainties and honest shortfalls

- **No WebSearch was used** (budget conserved; generation only). Citation details for Fiete & Seung (year), DTP venue, and Deep CCA author order are medium/low confidence and unverified.
- Ideas 21, 22, 23 carry the strongest noise/incentive-collapse risks (probe-reward variance, credit monopoly, oscillating allocations); their falsification tests are cheap but the mechanisms may simply be too noisy at scale — flagged as medium/medium-low.
- Idea 24's anchor ratchet depends on accurate downstream-reliance estimates that are expensive to make frequent; the rotation schedule is a compromise, not a solution.
- Idea 28's discrete delay grid is a real limitation vs continuous credit lags, acknowledged in failure modes.
- Parts 1–2 were authored by the crashed session; I verified their validity mechanically (parse + keys) but cannot vouch for their authoring process beyond what their internal quality shows.
- No idea in this set was rejected mid-pass; the 10 new slots were all written to candidate status after self-dedup. One earlier candidate for slot 27 (a factor-graph variance-fusion variant) was dropped pre-writing as too close to idea 06.

## Disagreement with program framing

None material. One note: the 26-key schema is described as "24 keys" in the spec text; I followed the actual schema (26 keys), matching parts 1–2.
