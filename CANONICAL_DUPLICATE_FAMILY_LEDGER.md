# CANONICAL DUPLICATE FAMILY LEDGER — WU3 (ckpt_20261202_213658_ist_wu3_full_audit_screening)

Directive §5.A and §7. Compiled from: `AUDIT_FLAGS.json` (Days 1–5 machine flags), REVIEW-A narrative (`DUPLICATE_AND_NOVELTY_AUDIT.md`, 50 adjudicated clusters), and the duplicate pairs the five WU3 screening teams found inside their slices (TEAM reports §3). All 588 original entries are preserved — nothing is deleted anywhere; "merged out" applies only to Top-100 slot competition.

## 1. Tally reconciliation (the §5.A discrepancy)

| Count | Source | Value | Reconciliation |
|---|---|---:|---|
| Borderline pairs (machine) | `AUDIT_FLAGS.json:borderline_pairs` | **19 pairs** (38 entries) | Narrative "20 borderline" = these 19 pairs + cluster 40 (behavioral-equivalence family), which the JSON carries as a separate 4-entry group (`behavioral_equivalence_family`), not as a borderline pair. 19 + 1 = 20. **Reconciled.** |
| RD confirmed (machine vs narrative) | `renamed_duplicates_confirmed` vs REVIEW-A §3 | 4 = 4 | consistent |
| RD probable | `renamed_duplicate_probable` vs narrative | 1 = 1 | consistent |
| Disguised renaming | `disguised_renaming` | 3 | consistent (TEAM10D-07 leaky-RLS restatement; TEAM05-24 CNP-class; TEAM06B-03 verbatim MRAC) |
| Entries with audit flags | `REGISTRY_STATS.json` claims **63** | machine recount of unique entries referenced by `AUDIT_FLAGS.json` = **69** | The 6-entry delta (hidden-cost group 3 + exclusion-dispute group 4 minus overlaps) is not reproducible from the registry artifacts: the registry JSONL/MD carry no per-entry flag annotations (codepoint inspection: `exclusion_flags` populated only on 2 lookup-flagged entries; no flag markers in `notes`). **Finding: the flags live only in the flags JSON; per-entry attachment was claimed but not persisted. The flags JSON (69 unique referenced entries) is treated as the authoritative machine record; the registry is NOT modified (historical evidence).** Corrective practice adopted this work unit: flags are attached per-entry in `FULL_588_ENTRY_AUDIT.jsonl` (`prior_flags` field). |
| REVIEW-A distinctness estimates | narrative | ≈486/500 entry-level; ≈415 ± 20 mechanism-level | preserved as reviewer judgments, not ground truth |

## 2. Confirmed renamed-duplicate pairs (merged out of Top-100 competition; best member kept)

| Family | Members (IDEA ids) | Shared mechanism | WU3 disposition |
|---|---|---|---|
| RD-1 | IDEA-0136 ↔ IDEA-0131 (TEAM02A-34 ↔ TEAM02B-28) | online behavioral-equivalence quotienting of a transition model as the learning event | kept: higher weighted score; partner remains in database |
| RD-2 | TEAM03A-06 ↔ TEAM03A-28 pair | associative-memory encoding trained from retrieval/readout error | same rule |
| RD-3 | TEAM10A-10 ↔ TEAM10B-01 (IDEA-0430 ↔ IDEA-0438) | error-triggered clonal expansion of the responsible population member | BOTH now EXCLUDED (lookup-replaces-learning, see EXCLUSION_DECISION_LEDGER §2) |
| RD-4 | TEAM07-11 ↔ TEAM07-25 (IDEA-0309 ↔ IDEA-0321) | per-example adaptive information statistic scales/triggers the identical update θ ← θ + η·g(x)·grad | kept: higher score; family tagged |
| RDP-1 (probable) | TEAM02A-24 ↔ TEAM07-12 (IDEA-0310 ↔ IDEA-0347) | structural events admitted by description-length accounting | treated as one family for slot competition; both records kept |

## 3. Behavioral-equivalence family (cluster 1/40)

Members: TEAM02A-34, TEAM02B-28, TEAM10E-03 (IDEA-0486), TEAM09A-21 (IDEA-0397). REVIEW-A: "at most 3 distinct mechanisms at mechanism granularity." Disposition: one family; slot competition keeps the best member; the other three remain eligible in principle but are marked family-represented. TEAM-E2 proposed extending the family with SUR-0071/SUR-0062 — recorded as an annotation for the next phase, not applied (both are SUPPORTING_POOL and outside the Top-100 boundary).

## 4. Borderline pairs (19) — disposition

All 19 machine-flagged borderline pairs were re-adjudicated by the owning screening team during the full audit (see team reports §4): verdicts recorded per entry as prior_flags engagement. Disposition summary: **no additional confirmed merges** beyond the flags; families annotated. Notable explicit dispositions: cluster 49 (IDEA-0263 ↔ IDEA-0278) — TEAM-C sides with REVIEW-A against TEAM-06A's preferred merge (different computational regime: converging clamp vs learned truncation horizon) — both kept; cluster 33 (IDEA-0036 ↔ SUR-0010) — TEAM-A2 keeps BORDERLINE, not merged (learned CEM proposals vs island ES differ in plastic object); cluster 28 (IDEA-0341 ↔ IDEA-0342) — TEAM-D confirms, notes 0342 additionally collapses to per-neuron exponentiated gradient.

## 5. New duplicate/family findings by WU3 screening teams (REVIEW-A misses)

| Family | Members | Found by | Disposition |
|---|---|---|---|
| Learned selective erasure pair | SUR-0020 ↔ SUR-0022 | TEAM-B2 | merged out of slot competition (best kept) |
| Co-evolving future-vocabulary pair | IDEA-0227 ↔ IDEA-0244 | TEAM-C | borderline merged out of slot competition |
| Learned-Bregman pair | IDEA-0345 ↔ IDEA-0360 | TEAM-D | merged out of slot competition |
| CFR parameter-play pair | IDEA-0346 ↔ SUR-0053 | TEAM-D | both CANNOT_LEARN/REJECTED anyway |
| Curvature-without-matrices family | IDEA-0379, IDEA-0380, SUR-0058 | TEAM-D | family tag |
| MW/dual resource-allocator family | IDEA-0311, 0319, 0320, 0328, 0331, 0332 | TEAM-D | family tag (6 members) |
| Gated-plasticity quartet | IDEA-0222, 0232, 0246, 0247 | TEAM-C | family tag — one signal×gate surface, four gate statistics |
| Learned-forgetting family | IDEA-0128, IDEA-0136, SUR-0020, SUR-0022 | TEAM-B2 | family tag (overlaps REVIEW-A `family:learned-forgetting`) |
| RTRL-compaction pair | SUR-0007 ↔ SUR-0009 | TEAM-A2 | merged out of slot competition |
| Operator-certification pair | SUR-0015 ↔ SUR-0016 | TEAM-A2 | both HOLD (undefined certification math) — family tag |
| Layer-graph message pair | SUR-0004 ↔ SUR-0005 | TEAM-A2 | family tag (SUR-0005 later EXCLUDED) |
| Structure-transfer pair | SUR-0063 ↔ SUR-0064 | TEAM-E2 | merged out of slot competition |
| Agreement-admission pair | SUR-0061 ↔ SUR-0065 | TEAM-E2 | merged out of slot competition |

7 duplicate-family merge-outs were applied to the Top-100 slot competition (kept-member rule = highest weighted score): RD-1, RD-2, RD-4, RDP-1 where both eligible, plus TEAM-NEW pairs 1–3 and 6–7 among eligible members — 7 records merged out in total (see `data/lead_ranking_internal.json`).

## 6. Horizontal family tags (annotation, not merges)

Carried from REVIEW-A and confirmed by WU3 teams: `family:mdl-codelength`, `family:write-gating`, `family:selectionist-population`, `family:learned-forgetting`, `family:behavioral-equivalence`, `family:eqprop-implicit-depth`, `family:annealing`, `family:probe-bandit-credit`, `family:contraction-metric`, `family:memory-coding`, `family:ordinal-only`, plus WU3 additions: `family:gated-plasticity` (0222/0232/0246/0247), `family:mw-dual-allocation` (0311…0332), `family:curvature-free` (0379/0380/SUR-0058), `future-vocabulary` (0227/0244).

## 7. Rules

1. Original entries are never deleted or rewritten; merge-out affects only slot competition.
2. Where duplicates are merged out of the eligible shortlist, replacement comes from the best eligible candidates (surplus included) by weighted score — 7 merge-outs were absorbed without needing deficit replacement because the eligible pool (408) exceeds 100.
3. Every family decision above is attributable: REVIEW-A (Days 1–5), TEAM-A/B/C/D/E reports (full audit), TEAM-I (exclusion extensions). Confidence: RD pairs high (two independent review generations agree); team-new pairs medium (single-team finding, awaiting next-phase cross-check).
