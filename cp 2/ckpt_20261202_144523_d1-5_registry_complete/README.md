# 500-Idea Intelligence Discovery Program — Workspace

**Mission:** discover a fundamentally different learning mechanism — a new computational foundation for learning able, eventually, to support frontier-level intelligence trained and run entirely offline on a 4 GB DDR3 CPU-only laptop. Not making GPT smaller; redesigning the mechanism of learning itself.

**Charter:** directive of 2026-12-02, hard deadline 2026-12-28 23:59 Asia/Kolkata. This directory is the dedicated workspace for the 500-idea expansion. It does not touch `cp 1/`, the `randomseet` history, frozen v1.3.5, or any earlier checkpoint. Historical authority remains the `randomseet` repository; charter repo is `LNSDShere/idk-some-random-shit`.

## Status board (deliverables of the 28-day program)

| # | Deliverable | Phase | Status |
|---|---|---|---|
| 1 | 500_IDEA_REGISTRY.jsonl | Days 1–5 | DONE — 500 entries (442 Type A / 58 Type B), IDEA-0001…0500, full provenance, 63 audit-flagged entries | 
| 2 | 500_IDEA_REGISTRY.md | Days 1–5 | DONE — human-readable edition + appendices (archive, surplus, audit flags) | 
| 3 | AGENT_REPORTS/ | Days 1–5 | DONE — 21 team reports + REVIEW-C math/cost audit | 
| 4 | DUPLICATE_AND_NOVELTY_AUDIT.md | Days 1–5 | DONE (INITIAL) — 50 clusters adjudicated; ≈486/500 entry-level distinct | 
| 5 | PRIOR_ART_AND_NOVELTY_AUDIT.md | Days 1–5 | DONE (INITIAL) — 110-entry stratified audit; 0 fabricated citations; 5 missing-credit flags |
| 6 | TOP_100_SCREENING.md | Days 6–9 | NOT STARTED |
| 7 | TOP_30_MATHEMATICAL_DEVELOPMENT.md | Days 6–9 | NOT STARTED |
| 8 | TOP_10_MECHANISM_SPECIFICATIONS.md | Days 10–14 | NOT STARTED |
| 9 | PROTOTYPE_IMPLEMENTATIONS/ | Days 15–21 | NOT STARTED |
| 10 | CORRECTNESS_TEST_REPORTS/ | Days 15–21 | NOT STARTED |
| 11 | EXPERIMENTAL_RESULTS/ | Days 15–21 | NOT STARTED |
| 12 | COMPUTATIONAL_COMPARISON.md | Days 15–21 | NOT STARTED |
| 13 | FINALISTS_ADVERSARIAL_REVIEW.md | Days 22–25 | NOT STARTED |
| 14 | 28_DAY_FINAL_RESEARCH_VERDICT.md | Days 26–28 | NOT STARTED |
| 15 | README (this file) | continuous | ACTIVE |
| 16 | ACTIVITY_LOG.md (append-only) | continuous | ACTIVE |
| 17 | Checkpoint ZIPs | per work unit | checkpoints/ |

## Phase status (Days 1–5, executed 2026-12-02)

- 21 independent discovery agents (15 planned teams + salvage/reconfiguration passes) produced **588 raw ideas**, all schema-valid.
- Scripted dedup + per-domain target selection → **500 registry entries** (deficits: none) + **88 surplus distinct candidates preserved** + 0 invalid entries.
- 3 independent reviewer agents audited the registry (duplicate/novelty, prior art, math/cost). All findings preserved as machine-readable flags (`audits/AUDIT_FLAGS.json`); registry statuses unchanged by design — flags feed the Days 6–9 screening funnel.
- Honest accounting: REVIEW-A estimates ≈486/500 distinct at entry level and ≈415 ± 20 at "fundamentally different mechanism" granularity. The mechanism-granularity number is the one that matters for the mission and is reported without inflation.

## Directory map

```
500idea_program/
  AGENT_SPEC.md                  contract for all research agents
  AGENT_ORCHESTRATION_PLAN.md    roster, quotas, coordination, pipeline
  REPO_STATUS.md                 what was found in both GitHub repos
  ACTIVITY_LOG.md                append-only log (Asia/Kolkata timestamps)
  decisions/                     decision records (DEC-*)
  agents_raw/                    per-agent JSONL (provisional IDs, preserved as-is)
  AGENT_REPORTS/                 individual agent + reviewer reports
  registry/                      merged, deduplicated, ID-assigned registry + archive
  audits/                        duplicate/novelty + prior-art audits
  checkpoints/                   checkpoint dirs + ZIPs (never overwritten)
```

## Rules honored

- 500 is a target, not a quota to fabricate: if fewer genuinely distinct candidates exist, the actual number is reported.
- Type A (mechanism hypotheses) vs Type B (supporting components) are classified separately.
- Every entry carries `origin_agent` + provisional ID for full traceability.
- Rejected/duplicate/incomplete entries are preserved, never silently deleted.
- Checkpoints: `LOCAL ONLY — NOT PUSHED` until explicitly pushed by the owner.
- EGC: parked. No implementation. No implicit owner approval (see decisions/DEC-2026-12-02.md).
