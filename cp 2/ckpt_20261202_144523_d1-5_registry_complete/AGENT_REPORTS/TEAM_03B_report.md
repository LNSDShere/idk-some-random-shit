# TEAM-03B Report — Memory as an Actively Managed Subsystem

**Task:** TASK-4F, 500-Idea Intelligence Discovery Program
**Agent:** TEAM-03B
**Assignment:** primary_category = 3 (Memory and knowledge acquisition), 28 raw ideas
**Output:** `agents_raw/team_03b.jsonl` (28 lines, validated), parts deleted after validation
**Peer output skimmed for dedup:** `agents_raw/team_03a.jsonl` (28 ideas, all names and core insights reviewed)

---

## 1. Methodology

1. Read AGENT_SPEC.md fully; matched the schema exactly as instantiated by TEAM-03A (26 keys — the spec prose says "24 keys" but the schema block lists 26 and the sibling agent's validated file uses all 26; I followed the schema block).
2. Extracted TEAM-03A's full name/core-insight/prior-art/notes inventory and built an explicit avoidance map before generating. Their noted boundary ("TEAM-03B owns store/buffer policies", TEAM03A-07 notes) was treated as scope confirmation.
3. Generated one or more ideas per assigned sub-theme bullet (a)–(y), forcing at least one per bullet, then filling the quota with second ideas on bullets where the domain definition ("written, merged, compressed, migrated, deleted — all policies LEARNED") had the most distinct mechanisms left (g, u, x).
4. Every idea was required to state: what enters the store, what changes, what migrates/merges/erases, the trigger being learned (not a fixed threshold), a symbolic sketch, a concrete falsification test, and honest prior art. Types were assigned conservatively: pure representation/substrate/policy components typed B.
5. No WebSearch was used; prior-art calls are from knowledge, with confidence tags lowered where unsure (per honesty rules).

## 2. Coverage map (sub-theme → prov_ids)

| Sub-theme | Ideas |
|---|---|
| (a) predictive-replacement | 01 |
| (b) exemplar condensation (coresets) | 02 |
| (c) drifting prototypes + residue | 03 |
| (d) temporal pooling by stability | 04 |
| (e) episodic→semantic migration | 05 |
| (f) schema formation over replay | 06 |
| (g) interleave schedules + offline reorganization (both marked) | 07, 08 |
| (h) error-correcting write codes | 09 |
| (i) learned write admission control | 10 |
| (j) importance = downstream usefulness | 11 |
| (k) learned key deformation (retrieval-free) | 12 |
| (l) write-conflict resolution / dedup | 13 |
| (m) multi-granularity time-indexed store | 14 |
| (n) temporal/positional ordering codes (marked) | 15 |
| (o) content-addressed forgetting/merging | 16 |
| (p) topology growth (marked) | 17 |
| (q) graph semantic memory, learned edges | 18 |
| (r) property-inheritance / defaults | 19 |
| (s) probabilistic memory | 20 |
| (t) memory-to-parameter distillation (marked) | 21 |
| (u) write-time orthogonalization | 22, 27 |
| (v) redundancy-managed replication | 23 |
| (w) memory pricing / cost model | 24 |
| (x) forgetting as a feature | 25, 28 |
| (y) lifetime-indexed store | 26 |

All 25 bullets covered; 3 bullets carry two ideas. 28 total.

## 3. Counts and quality gates

- **Raw count:** 28 (full quota, no padding).
- **Type A:** 24 (85.7%) — meets ≥75% target.
- **Type B:** 4 (14.3%) — 09 (learned write codec), 15 (ordering representation), 20 (belief-slot structure), 23 (replication policy). Each B-typed idea states its component nature honestly in `notes`.
- **Validation:** all 28 lines `json.loads`-valid; all 26 keys present and non-empty (except `notes` allowed empty — all have substantive notes anyway); 28 unique names; every `mathematical_sketch` contains an explicit symbolic equation/transition; no placeholders; `primary_category=3`; `origin_agent="TEAM-03B"`; exclusion flags all `["none"]` with self-check reasoning recorded in notes where relevant (12: not lookup; 19: not hand-rules).
- **Confidence distribution:** medium 13, medium-low 12, low 3. No `high` ratings — deliberate, since nothing here has been implemented or tested.

## 4. Self-flagged near-duplicate risks (for merge review)

| Idea | Risk | Claimed distinction |
|---|---|---|
| TEAM03B-07 (interleave scheduler) | **TEAM03A-05** (conflict-controlled replay dosage) — strongest overlap risk in my set | Control target differs: store-level re-encoding drift vs parameter-gradient conflict; budget learned from store probes |
| TEAM03B-09 (parity-coded writes) | **TEAM03A-28** (basin-optimized write codes) | Learned channel code matched to measured flip noise + iterative decode, vs basin-separation geometry |
| TEAM03B-01 (predictor-covered retirement) | TEAM03A-19 (reuse-fit decay curves) | Deletion on predictor coverage vs shrinking traces along curves |
| TEAM03B-11 (ablation utility) | TEAM03A-24, TEAM03A-27 | Interventional (mask-and-measure) vs correlational hindsight signals |
| TEAM03B-13 (conflict adjudication) | TEAM03A-07, 03A-09, 03A-12 | Learned choice among structurally distinct resolutions vs gates/collision merges |
| TEAM03B-16 (similarity fusion) | TEAM03A-10, TEAM03A-19 | Regional event-based fusion with learned economics vs global rank split / decay curves |
| TEAM03B-26 (hazard lifetimes) | **Settles & Meeder 2016 HLR** (external prior art), TEAM03A-19 | Self-contained memory, internal renewal by measured downstream effect, re-encode-or-delete outcome |
| TEAM03B-05 (coactivation migration) | TEAM03A-25, TEAM03A-26 | Per-item coactivation trigger + source deletion vs global controller / retrieval-time reconsolidation |
| TEAM03B-22 / 27 | TEAM03A-20; also each other | Decomposition at write time vs gradient-subspace protection; avoidance vs active cancellation (kept separate deliberately) |
| TEAM03B-10 (admission broker) | TEAM03A-09, 03A-14 | Capacity-aware, counterfactual-regret-trained, 4 structural actions vs immediate-signal gates |
| TEAM03B-03, 04, 14, 24, 25, 28 | various 03A + external families | Distinctions stated in `potential_distinction` fields |

## 5. Prior-art uncertainties

- Idea 04 (temporal pooling): Numenta temporal pooling cited at **low** confidence (whitepaper-level, uncertain details); Hawkins & Ahmad 2016 at medium.
- Idea 15 (fractional ranks): Dietz & Sleator 1987 order-maintenance cited at medium confidence on details; the novelty claim against this family is the weakest in my set.
- Idea 22 (orthogonalization): cited the orthogonal-projection continual-learning family generically ("OWM and successors") at medium confidence rather than risk a misattributed citation.
- Idea 28: Dohare et al. 2024 (loss of plasticity / continual backprop) cited at medium; details from memory.
- Idea 09: Nachmani et al. 2018 neural decoders at medium confidence on venue/year.
- All mandatory-list adjacencies (Hopfield/SDM, fast weights, TTT, DreamCoder, HTM, neural gas, cascade-correlation, VSA family) named where touched, none claimed as new.

## 6. Disagreements / friction with the program framing

- The spec prose says "all 24 keys" while the schema block lists 26; I followed the schema block (and TEAM-03A precedent). Merge scripts checking exactly 24 keys should still pass since the 24 are a subset.
- Some management policies (admission, ledger, replication) sit close to the B/A boundary; I typed the most component-like ones B and argued for A where a learned acquisition/retention decision is the mechanism. Reviewers may shift 1–2 either way without harming the quota.
- Framing tension worth recording: several of these ideas (11, 24, 10) depend on interventional probes whose cost and confounds are the core honesty risk; I flagged this in failure modes rather than hiding it behind "cheap" claims.

## 7. Honest shortfalls

- Ideas 15, 23, 28 carry `low` confidence — plausible directions but I could not fully convince myself of the mechanism's stability; kept as candidates with concrete falsification tests rather than rejected or padded.
- No idea includes a worked numerical example or simulation; all mathematical sketches are symbolic only. Every falsification test is specified to be runnable on small stores/streaming benchmarks, but none has been run.
- Weakest novelty: 15 (order-maintenance structures are classic), 24 (cache-policy adjacency), 26 (spaced-repetition adjacency) — all flagged in-notes for reviewer scrutiny.
- Two ideas (22, 27) are close cousins on purpose (avoidance vs cancellation of interference); if reviewers consider them too similar, 27 should be the merge candidate.

— TEAM-03B, agent report. Files written: `agents_raw/team_03b.jsonl` (final), this report. No other files modified.
