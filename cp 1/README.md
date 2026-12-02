# randomseet — Low-Compute Intelligence Project

**Top-level direction:** `00_research_charter/MASTER_RESEARCH_MISSION.md` (created 2026-12-01; the governing charter — read it first).
**Repository HEAD at this work unit:** `b5a72435581eaafb4420d5d8a6edfa3c31bdc1e2` (verified 2026-12-01 by `git ls-remote` and fresh clone).
**Mission:** discover whether a *different mechanism of learning* can make intelligence dramatically cheaper to train and run — ultimately entirely offline on a 4 GB DDR3 CPU-only laptop. This is a research goal, not an achieved result. See the charter for what may and may not be claimed.

---

## Authoritative current state (2026-12-01)

- **Stage:** top of Stage 1 — foundation discovery. No candidate mechanism is validated. This is a research-and-planning phase; no learning mechanism has been demonstrated by this project.
- **Frozen specification:** Stage 2.6 GRU spec **v1.3.5** — `CP6/04_spec_v1.3.5/stage26_gru_spec_v1.3.5_revised.md`, SHA-256 `d931d3a16a68f1eac46eea347ee5ccdcbc70bc82efdd941d616b9b4e409422f6` (verified 2026-12-01). **Do not modify.**
- **GRU+BPTT baseline:** implemented (`CP6/01_implementation/egc_nn260.py`, SHA-256 `f0157c0b4697c83ce66a77a5468ebbd5759a26ec21e9ddd00047d0560e0a0789`); BPTT Gate 0 **PASS 30/30**; Copy-64 pilot seed 1 **band G1-B** (μ₃ = 0.129948 — genuine-learning evidence above the constant-symbol policy 0.125, below the clear marker 0.5; delayed recall NOT demonstrated). Pilot ran in a sandbox, not the target laptop.
- **EGC (event-gated consolidation):** a candidate hypothesis, NOT a demonstrated mechanism. Stage 2.5/2.5.1 negative results preserved (near-chance Copy-64; losses above BPTT on NTP/Shakespeare). Stage 2.6 EGC-A/EGC-VP unimplemented; correctness gate not passed. Owner decisions O-1, O-2, O-3, O-6, O-9, O-11 pending; **O-6 on HOLD**. No EGC implementation is authorized.
- **Stage 2.5.2:** source missing; recovery abandoned by owner decision (2026-11-30); continuity marked UNVERIFIABLE in spec §0.4. Not fabricated.

## Repository map

| Path | Contents |
|---|---|
| `00_research_charter/` | **The charter set (2026-12-01):** `MASTER_RESEARCH_MISSION.md`, `THREE_STAGE_ROADMAP.md`, `COMPUTATIONAL_FOUNDATIONS_REVIEW.md`, `CANDIDATE_MECHANISMS_COMPARISON.md`, `STAGE1_EXPERIMENTAL_PROTOCOL.md`, `HARDWARE_AND_SCALING_METRICS.md` |
| `CURRENT_PROJECT_STATE.md` | Task-A state reconstruction and audit (2026-12-01) |
| `ACTIVITY_LOG.md` | Chronological work log |
| `99_evidence_20261201/` | Verification artifacts for the 2026-12-01 audit (HEAD, SHA-256 audit, verifier re-run, environment) |
| `CP6/` | Stage 2.6 work: spec v1.3.5 revision chain, implementation, Gate 0 report, Copy-64 pilot evidence |
| `00_revision…00_revision_v1.3.4/` | Spec revision chain v1.0 → v1.3.4 (each with change log + verifier + output) |
| `01_restart_bundle/`, `02_previous_checkpoint/`, `01_previous_checkpoint_v1.1_preserved/` | Recovery bundle, master context, review corrections, preserved earlier checkpoints |
| `stage26_*_checkpoint_20261130.zip` (×9) | Checkpoint archive chain — **preserved byte-for-byte, never overwritten** (hashes in `99_evidence_20261201/artifact_sha256_audit.txt`) |
| `README_CHECKPOINT.md` | **Historical** checkpoint report of the v1.3.4 revision era (superseded as a status pointer by this README; left byte-identical by preservation rule) |
| `MANIFEST.sha256` | Manifest of the 2026-11-30 upload (historical) |

## Binding rules for any future work in this repo

1. Read the charter first; it governs scope, evidence standards and the three-stage gates.
2. Never modify frozen artifacts (spec v1.3.5, Gate 0/pilot evidence, memos, archives, prior checkpoints).
3. Every completed work unit ends with a verified ZIP checkpoint (dated, manifest with self-exclusion, fresh-extraction verification, full report). Never overwrite prior checkpoints.
4. Distinguish at all times: correct mathematics ≠ correct implementation ≠ demonstrated learning ≠ demonstrated efficiency; sandbox results are never laptop results; training feasibility ≠ inference feasibility.
5. Thresholds and budgets are pre-registered (`STAGE1_EXPERIMENTAL_PROTOCOL.md`); results never redefine their own success.
6. Unresolved owner decisions remain unresolved until the owner says otherwise.
