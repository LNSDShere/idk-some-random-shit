# AGENT ORCHESTRATION PLAN — Days 1–5 (Broad Discovery)

**Issued:** 2026-12-02 (Asia/Kolkata) · **Sprint day:** 1 of 27 remaining · **Phase:** Days 1–5 of the 28-day sprint.

## 1. Principle

All discovery work is performed by real, independent subagent processes, each with its own context, its own file outputs and its own report. Nothing in the registry is authored silently by the lead without a traceable origin label. Lead-authored gap-fill entries (only if needed) are labeled `LEAD-FILL` as a research pass. Disagreement between agents is preserved, never forced into consensus.

## 2. Discovery roster (Wave 1 and Wave 2)

| Agent | Task ID | Primary category | Raw quota | Output JSONL |
|---|---|---|---:|---|
| TEAM-01A | TASK-4A | 1 Alternative credit assignment | 30 | team_01a.jsonl |
| TEAM-01B | TASK-4B | 1 Alternative credit assignment | 30 | team_01b.jsonl |
| TEAM-02A | TASK-4C | 2 Fundamentally different learning mechanisms | 38 | team_02a.jsonl |
| TEAM-02B | TASK-4D | 2 Fundamentally different learning mechanisms | 38 | team_02b.jsonl |
| TEAM-03A | TASK-4E | 3 Memory and knowledge acquisition | 28 | team_03a.jsonl |
| TEAM-03B | TASK-4F | 3 Memory and knowledge acquisition | 28 | team_03b.jsonl |
| TEAM-04A | TASK-4G | 4 Representation learning | 28 | team_04a.jsonl |
| TEAM-04B | TASK-4H | 4 Representation learning | 28 | team_04b.jsonl |
| TEAM-05 | TASK-5A | 5 Prediction-based learning | 48 | team_05.jsonl |
| TEAM-06 | TASK-5B | 6 Dynamical systems and recurrent learning | 48 | team_06.jsonl |
| TEAM-07 | TASK-5C | 7 Information-theoretic learning | 48 | team_07.jsonl |
| TEAM-08 | TASK-5D | 8 Alternative optimization mechanisms | 48 | team_08.jsonl |
| TEAM-09 | TASK-5E | 9 Concept formation and compositional learning | 48 | team_09.jsonl |
| TEAM-10A | TASK-5F | 10 Unconventional directions (biological/ecological half) | 46 | team_10a.jsonl |
| TEAM-10B | TASK-5G | 10 Unconventional directions (physical/mathematical half) | 46 | team_10b.jsonl |

Raw total: 580. Domain targets after dedup: 50/70/50/50/40/40/40/40/40/80 = **500**. Quotas carry ~10–20% surplus because cross-team duplication is expected and duplicates are archived, not hidden.

## 3. Cross-team coordination (anti-duplication assignments)

Single ownership: predictive coding → TEAM-05; equilibrium/fixed-point learning → TEAM-06; information bottleneck + natural gradient/Fisher geometry → TEAM-07; ADMM → TEAM-08; formal concept analysis/lattices/Galois → TEAM-09; ILP & program induction as foundations → TEAM-02A (TEAM-09 may only use rule growth for concepts, with a different interaction); tensor networks → TEAM-02A; binding/VSA/tensor-product representation & p-adic encodings → TEAM-04; associative memories (SDM/Hopfield/fast weights) → TEAM-03; Ising/spin annealing → TEAM-06 (magnetic domain memory → TEAM-10B); tropical/max-plus algebra → TEAM-10B; stigmergy/slime mold/immune systems → TEAM-10A; chunking as memory → TEAM-03 (compositional chunk structure → TEAM-09); Koopman/DMD → TEAM-06.

## 4. Review roster (Wave 3, independent reviewers)

| Reviewer | Task ID | Mandate | Output |
|---|---|---|---|
| REVIEW-A | TASK-7A | Duplicate & novelty audit of the merged registry | audits/DUPLICATE_AND_NOVELTY_AUDIT.md |
| REVIEW-B | TASK-7B | Prior-art collision audit (stratified sample, web verification) | audits/PRIOR_ART_AND_NOVELTY_AUDIT.md |
| REVIEW-C | TASK-7C | Mathematical validity, learnability, hidden-cost audit (stratified sample) | AGENT_REPORTS/REVIEW-C_MATH_COST_AUDIT.md |

Reviewers may not modify registry entries or agent outputs; they only write their own reports. Where they disagree, both positions are recorded.

## 5. Registry pipeline

1. Programmatic validation of all `agents_raw/*.jsonl` (schema, quality gates of AGENT_SPEC §5).
2. High-precision dedup: exact/normalized name match, name-token Jaccard ≥ 0.85, core-insight 5-gram Jaccard ≥ 0.7, identical (category + assumption) pairs. Duplicates are archived (never deleted).
3. Semantic dedup by REVIEW-A on top of the script pass.
4. ID assignment `IDEA-0001`… ordered by category, then Type A first, then provenance.
5. If distinct complete candidates exceed 500: keep the 500 strongest (Type A weighted, confidence weighted, fewer flags), surplus preserved in `registry/SURPLUS_DISTINCT_IDEAS.jsonl`. If fewer than 500: a `LEAD-FILL` research pass targets under-covered sub-areas; if still fewer, the actual number is reported — never manufactured.
6. Machine-readable JSONL + human-readable MD generated from the same source of truth.

## 6. Checkpoint plan

One unique checkpoint directory + ZIP per completed work unit (section 11 of the directive): SHA-256 manifest (self-excluding), integrity test by fresh extraction, verification of every entry, ZIP hash recomputation, full report including repository HEAD and explicit `LOCAL ONLY — NOT PUSHED` status. Previous checkpoints are never modified.
