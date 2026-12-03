# TEAM-B REPORT — FULL SCREENING AUDIT, DOMAINS 3+4 (112 ENTRIES)

Work unit: `ckpt_20261202_213658_ist_wu3_full_audit_screening` (MASTER DIRECTIVE 2, Task 5-b).
Records: `data/audit_team_B.jsonl` — 112 lines, one per slice entry, all `reviewer: "TEAM-B"`.

**Authorship split (stated up front):** the first 100 records (IDEA-0121…IDEA-0220, the domains-3/4 registry block) were audited by TEAM-B before its timeout; the final 12 records (SUR-0017…SUR-0028, the surplus tail of domains 3+4) were audited by the continuation agent TEAM-B2 and appended in the same format. TEAM-B's 100 records were NOT rewritten. All coverage numbers below are recomputed from the merged 112-record file after the append.

---

## 1. Coverage (all 112 records, recomputed from `audit_team_B.jsonl`)

| Decision | Count | Share |
|---|---|---|
| SUPPORTING_POOL | 78 | 69.6% |
| REJECTED | 27 | 24.1% |
| TOP100_CANDIDATE | 6 | 5.4% |
| HOLD | 1 | 0.9% |

| math_coherence | Count |
|---|---|
| NEEDS_DEVELOPMENT | 96 |
| COHERENT | 16 |
| INCOHERENT / CANNOT_LEARN | 0 |

| prior_art_label | Count |
|---|---|
| COMBINATION | 90 |
| KNOWN_VARIANT | 22 |
| (NOVEL is not permitted and was not used) | — |

| exclusion_verdict | Count |
|---|---|
| CLEAN | 103 |
| FLAG | 9 |
| VIOLATION | 0 |

Secondary fields (112): is_learning_mechanism YES 94 / PARTIAL 18 / NO 0; retention ADEQUATE 104 / WEAK 8; generalization PLAUSIBLE 90 / SPECULATIVE 22. False gates across all records: G4×18, G6×9, G7×9 (the 9 FLAG cases), G5×6, G3×4, G8×4, G1×2. Decision consistency holds: TOP100 ⇒ all 8 gates true and idea_type A; every gate-false entry is REJECTED or (once) HOLD with a stated question; no Type B entry is a TOP100 candidate.

Tail (12, by TEAM-B2): 6 SUPPORTING_POOL, 4 REJECTED, 1 TOP100_CANDIDATE (SUR-0021), 1 HOLD (SUR-0027); math NEEDS_DEVELOPMENT ×12 (all investigable, one with G1 false); prior_art COMBINATION ×11, KNOWN_VARIANT ×1; exclusion CLEAN ×12.

## 2. Top 15 (ordering: all TOP100 candidates, then the HOLD, then best SUPPORTING_POOL by score sum)

| # | ID | Name | One-line why |
|---|---|---|---|
| 1 | IDEA-0129 | Known-Item Suppressed Delta Writes | Cheapest honest write-gating instance: error-gated acquisition policy, coherent, sharply falsifiable; family-diluted but clean. |
| 2 | IDEA-0183 | Prototype-Plus-Error-Archetype Codes | Crisp, bounded, inspectable error-archetype taxonomy; coherent, cheap, sharply falsifiable; agree with REVIEW-C it is a strong small-scale candidate. |
| 3 | IDEA-0130 | Gist-Exception Online Splitter | Gist/exception split with learned router is a coherent, testable acquisition policy with honest cost caveats. |
| 4 | IDEA-0143 | Surprise-Bounded Reconsolidation | Distinct bounded-reconsolidation interaction: surprise-proportional windowed rewrite with learned budget; cheap, coherent, sharply falsifiable. |
| 5 | SUR-0021 | Interference Pre-Compensation Writes | Active write-time cancellation (paired corrective deltas) is a genuinely distinct interaction in the interference family — avoidance vs cancellation; investigable now, needs compensator rule and cascade bound. (TEAM-B2) |
| 6 | IDEA-0125 | Conflict-Controlled Replay Dosage | Clean, cheap, sharply falsifiable control loop; dosage control distinct from gradient surgery; gain-learning needs specification. |
| 7 | SUR-0027 | Group-Table Fitted Equivariance | HOLD — learned group LAW with associativity-error correction driving weight tying is the most distinctive domain-4 interaction; one question (where do candidate transitions come from) blocks acquisition. (TEAM-B2) |
| 8 | IDEA-0197 | Error-Driven Quotient Partition States | Coherent gradient-free quotient refinement; split/merge-on-prediction-difference is bisimulation-family aggregation, diluting novelty. |
| 9 | IDEA-0216 | Rank-Only Isotonic Reconstruction States | Rank-only state with on-demand isotonic reconstruction is coherent and well-tested; O(N²) growth and family dilution keep it supporting. |
| 10 | IDEA-0194 | p-Adic Carry Abstraction Events | Carry-as-abstraction is coherent, cheap and sharply tested; p-adic family dilution and spurious-carry risk keep it supporting. |
| 11 | IDEA-0187 | Order-Only Rank Profile States | Ordinal-only minimality is well-motivated and coherent; scope limited to order-determined tasks and O(n²) state. |
| 12 | IDEA-0181 | Learned-Period Residue Embeddings | Clean discrete period discovery with exact cyclic extrapolation; scope limited to cyclic features. |
| 13 | IDEA-0206 | Residual-Bisected Non-Negative Codes | Coherent online rank discovery on a known NMF base; over-splitting under noise is the main risk. |
| 14 | IDEA-0192 | Bimodal-Residual Code Splitting | Bimodality-triggered code splitting with association inheritance is coherent; vague merge criterion and split-storm risk cap it. |
| 15 | IDEA-0182 | Reuse-Migrated Hyperbolic Concept Trees | Generality-as-earned-by-use is a fresh growth rule; undefined sibling/confusion estimators keep it supporting. |

Six of the top seven are learning-signal innovations (error-gated writes, archetype error splits, surprise windows, drift-cancelled writes, associativity-violation corrections); the pool entries are competent but family-diluted.

## 3. Duplicate pairs / clusters noticed inside the slice

1. **SUR-0020 ↔ SUR-0022 (REVIEW-A missed this pair).** Both are learned selective erasure of memory content: a learned per-item score (specificity vs clog), erasure/blur operators, and a closed-loop budget fitted on a measured store-level signal (generalization gap vs absorption speed). Different motive, same mechanism skeleton. Annotate as one "learned selective erasure" idea with two objective signals, or merge. The origin agents half-flagged it ("Sub-theme (x) second idea") but REVIEW-A's table has no entry for the pair — its lexical screens cannot catch a shared skeleton with disjoint vocabulary, consistent with REVIEW-A's own methodology finding.
2. **Learned-forgetting family, 4 members program-wide:** IDEA-0128 (Recurrence-Priced Fast Weights), IDEA-0136 (Reuse-Fit Class Decay Curves), SUR-0020, SUR-0022. REVIEW-A cluster 8 covered only the registry pair (0128 vs 0136); the two surplus siblings extend the same family. SUR-0022 was rejected partly on this crowding.
3. **SUR-0019 ↔ SUR-0022 (weak pair).** Same decision skeleton: learned per-item score + closed-loop budget on a measured store statistic, then drop/erase the bottom. Different economics (priced value vs clog score); annotate, not merge.
4. **SUR-0017 ↔ SUR-0025 (family, distinct).** Both put learned relation geometry on embedded concepts with TransE-adjacent signals (co-activation/outcome co-occurrence). Different substrates (graph edge profiles vs tilted spherical arcs) and different error statistics (post-edit regret vs closure defects) — distinct, but a horizontal "learned relation geometry" family worth annotating.
5. **SUR-0023 ↔ SUR-0027 (family, distinct).** Both learn a discrete algebraic structure as a type/equivariance system (grade occupancy vs group multiplication table). Different algebra object and correction signal; both weak on base semantics (0023 rejected for that reason).
6. **REVIEW-A pairs 21 and 24 confirmed.** SUR-0027 vs IDEA-0198 (group law vs orbit states — different learned object) and SUR-0024 vs IDEA-0166 (concept semantics vs storage-consistency substrate): after independent full reads, I agree with both **D** verdicts.

## 4. Explicit disagreements with REVIEW-A/B/C

- **REVIEW-A:** no disagreement on my entries. Its only verdicts touching the tail are pairs 21 and 24, both adjudicated distinct — I independently confirm both after reading all involved records. My pair #1 above (SUR-0020/SUR-0022) is an addition to, not a disagreement with, its findings.
- **REVIEW-B:** no disagreement possible on the tail — its Days 1–5 sample covered registry IDEA ids only (reproducible list in its §2); none of SUR-0017…0028 was sampled, and no mandatory-mechanism collision it reported involves them. I verified the tail's own citations where checkable (TransE 2013, dropout 2014, Ash & Adams 2020, Rahimi & Recht 2007, Cohen & Welling 2016, Hoogeboom 2019 are all real and honestly tagged); SUR-0018 leaves COBWEB (Fisher 1987) uncited, and I added it as the closest dynamic relative.
- **REVIEW-C:** likewise sampled registry IDEA ids only — none of the 12 tail entries. No verdict of its own on my records to dispute.
- **Disagreements with origin agents (recorded in the tail records):** SUR-0024's "I found no representation-learning method using prime factorization" — the semantics reduce to standard set operations (multiply=union, gcd=intersection) with a naive-Bayes readout, so I labeled KNOWN_VARIANT against the origin's implied distinctness; SUR-0023's claim that grade acts as an emergent type system — the base "decode error" objective is undefined, so the typing layer sits on nothing; SUR-0020's "no backward pass required for the policy" — technically scoped but misleading, since the blur operators g_phi need gradients absent from the cost line.

**Flagged lookup cases (per assignment):** IDEA-0119 (Generalized-Episode Transform Store) and IDEA-0353 (Elite-Grid Training Archive) do NOT fall in this tail — the tail is exclusively SUR-0017…0028 (IDEA-0119 lies outside TEAM-B's IDEA-0121–0220 range; IDEA-0353 is domain 8, another team's slice). They could not be audited here. The equivalent concern was engaged where it actually arises in the tail, with rulings: SUR-0024 (self-flagged lookup borderline — CLEAN: prediction aggregates learned per-prime statistics, learning is central); SUR-0028 (argmax over lattice count matrices — CLEAN: count-based statistical estimation, n-gram-class learning, not lookup replacing learning; rejected on other grounds); SUR-0018 (self-flagged hand-written-rules adjacency — CLEAN: the hierarchy itself is learned from exception statistics and MDL, inheritance is structural storage).

## 5. Weak spots of the registry in domains 3–4

1. **One skeleton, many names (domain 3).** The dominant template is: learned per-item score → threshold-gated structural edit → budget fitted on a measured store statistic (regret / gap / absorption / drift / MDL delta). SUR-0017, 0018, 0019, 0020, 0022 and registry entries (IDEA-0155 ablation-utility, IDEA-0162 orthogonal-residual storage, the forgetting pair) all instantiate it. No lexical screen can see this; only a mechanism-level reading does. Recommend explicit family annotation.
2. **Learned forgetting is over-fragmented.** Four near-siblings (§3.2) with different motive stories (compression economics, reuse decay, generalization gap, acquisition bandwidth) but the same act: erase by learned rank.
3. **Discrete/exact substrates without semantics (domain 4).** p-adic codes, prime factorization, Clifford grades, group tables, integer shears, ordinal ranks: the substrate is often exact and elegant, but several entries never define what the symbols encode (SUR-0023's decode objective) or rest on degenerate similarity (SUR-0024's gcd), and generalization is asserted from the substrate rather than demonstrated.
4. **Type B components carried as full ideas.** Several representation entries (e.g., IDEA-0168 fractional-rank axis) have real component value but no learning story of their own; the SUPPORTING_POOL is the honest home, but the registry presents them at the same level as Type A mechanisms.
5. **Cost honesty is uneven in the tail.** "No backward pass" claims coexist with gradient-trained components (SUR-0020), and search dimensions are quietly dropped from cost lines (SUR-0028's d² index search, SUR-0026's post-mutation readout remapping). REVIEW-C's "is the learning signal computable?" gate is the right funnel filter for exactly these.

## 6. Honesty statement

All 112 entries in TEAM-B's slice were individually read and individually audited: 100 records by TEAM-B (before timeout), 12 records (SUR-0017…SUR-0028) by the continuation agent TEAM-B2. No entry was batched, skipped, or given a placeholder verdict; the 100 prior records were left untouched and not rewritten. Every `mechanism_quote` in all 112 records was programmatically verified as a verbatim contiguous 10–25-word span of that entry's `core_insight`, the ID set of the records matches `slice_team_B.jsonl` exactly, and the JSONL parses to exactly 112 valid schema-complete objects. No exceptions.
