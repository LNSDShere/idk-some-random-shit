# CURRENT REPOSITORY STATE — WU3 (record created 2026-12-02, evening IST session)

Directive Issue A. This is the new current-state record. The older `REPO_STATUS.md` inside `cp 2/` (recording HEAD `46512e7`) is historical evidence and was NOT modified.

## 1. LNSDShere/idk-some-random-shit (current research repository)

- URL: https://github.com/LNSDShere/idk-some-random-shit — public, default branch `main`.
- **Current main HEAD: `a85c505981466f547ce5323a119bab671731f847`** — verified twice independently this session: `git ls-remote` (clean match) and full clone + `git rev-parse HEAD` (clean match).
- Commit history relevant to the new work:
  - `46512e7` — "Add files via upload" — committed 2026-12-02T15:33:02+05:30 (= 2026-12-02T10:03:02Z). This is the ORIGINAL repository HEAD recorded in cp 2's `REPO_STATUS.md`.
  - `a85c505` — "Add files via upload" — committed 2026-12-02T20:44:12+05:30 (= 2026-12-02T15:14:12Z, confirmed by the GitHub commit API). Adds `cp 2/ckpt_20261202_144523_d1-5_registry_complete/`.
- **Observed API anomaly (recorded honestly):** the repo-object API reported `pushed_at = 2026-12-02T10:03:11Z`, which predates commit `a85c505`'s committer date (15:14:12Z). The commit API, `git ls-remote` and the clone all confirm `a85c505` is the served HEAD. The repo-level `pushed_at` field is therefore stale/cached at the time of inspection; git evidence is treated as authoritative for content identity. No claim beyond this observation is made.
- Original repository HEAD (for provenance): `46512e7`.
- Exact checkpoint directories in the tree: `cp 1/` (with `00_research_charter/`, `99_evidence_20261201/`, provenance, activity log, checkpoint report, manifest) and `cp 2/ckpt_20261202_144523_d1-5_registry_complete/` (72 files). Both preserved untouched.

## 2. Exact public files (98 files total, all pushed)

- `cp 1/`: 26 files (charter, evidence, provenance, MANIFEST.sha256, reports).
- `cp 2/ckpt_20261202_144523_d1-5_registry_complete/`: 72 files — registry/ (5: 500_IDEA_REGISTRY.jsonl, 500_IDEA_REGISTRY.md, REGISTRY_STATS.json, SCRIPT_DEDUP_FINDINGS.json, SURPLUS_DISTINCT_IDEAS.jsonl, plus empty `_duplicate_archive.jsonl`), audits/ (12), agents_raw/ (21), AGENT_REPORTS/ (22), decisions/ (1), scripts/ (2), plus 7 root files (ACTIVITY_LOG.md, AGENT_ORCHESTRATION_PLAN.md, AGENT_SPEC.md, MANIFEST.sha256, MANIFEST_META.json, README.md, REPO_STATUS.md).

## 3. Pushed vs local (Issue B + Directive Issue A "do not claim a ZIP is uploaded because its directory is uploaded")

| Item | State | Evidence |
|---|---|---|
| `cp 2` extracted checkpoint directory | **PUSHED** (in commit `a85c505`) | present in clone working tree; `git ls-files` lists all 72 files |
| `cp 2` ZIP archive present locally (original agent's sandbox) | Claimed by cp 2's own `MANIFEST_META.json` (`push_status: LOCAL ONLY — NOT PUSHED`, manifest self-exclusion lists `*.zip`) | **NOT verifiable from this sandbox** — the original workspace is not accessible here; recorded as UNVERIFIED-HERE |
| `cp 2` ZIP independently verified | **NOT DONE** — cannot verify an archive we do not hold | Directive-compliant: no verification claimed |
| `cp 2` ZIP uploaded to GitHub | **NO** | `git ls-files | grep -i zip` returns nothing; directory walk finds no `.zip` anywhere in the tree |
| Checkpoint ZIPs missing from GitHub | **ALL of this repository's checkpoint ZIPs**: `cp 2`'s ZIP (and any `cp 1`-era ZIP, if one was ever created — none is referenced in the tree) | the public repository contains zero `.zip` files |
| This WU3 work unit | **LOCAL ONLY — NOT PUSHED** | this sandbox holds no push credentials for the repository (DEC-2026-12-02-005 continuity); the fresh WU3 checkpoint ZIP exists only here |

Contrast: the HISTORICAL repository LNSDShere/randomseet DOES carry its ZIPs publicly — main HEAD `b5a72435581eaafb4420d5d8a6edfa3c31bdc1e2` (verified via `git ls-remote` this session), tree contains 9 checkpoint ZIPs including the frozen `stage26_revision_v1.3.5_checkpoint_20261130.zip` (1,583,825 bytes), `MANIFEST.sha256` (20,911 B) and `README_CHECKPOINT.md` (9,041 B), plus revision directories `00_revision`…`00_revision_v1.3.4` and preserved checkpoints (`01_previous_checkpoint_v1.1_preserved`, `01_restart_bundle`, `02_previous_checkpoint`, `CP6`). The frozen v1.3.5 specification and all historical artifacts remain untouched.

## 4. This work unit's provenance

- Work unit: `download/500idea_program/ckpt_20261202_213658_ist_wu3_full_audit_screening/` (this directory).
- Input snapshot: byte-identical copies of the three registry artifacts (500_IDEA_REGISTRY.jsonl, SURPLUS_DISTINCT_IDEAS.jsonl, AUDIT_FLAGS.json) taken from the verified clone of `a85c505`; SHA-256 values recorded in the checkpoint manifest and CHECKPOINT_VERIFICATION evidence.
- Registry input integrity: cp 2's own MANIFEST.sha256 re-verified from actual file bytes this session — 70/70 entries OK (see CHECKPOINT_ACCOUNTING_CORRECTION.md §4).
- Read-only discipline: `cp 1/`, `cp 2/`, `randomseet`, and the frozen GRF specification v1.3.5 were never modified; all new work lives in this directory and its ZIP.

## 5. EGC status (Directive §11 continuity)

EGC remains parked per DEC-2026-12-02-001: no implementation, no code, no EGC-derived experiments; pending owner decisions NOT treated as approved; frozen v1.3.5 untouched.
