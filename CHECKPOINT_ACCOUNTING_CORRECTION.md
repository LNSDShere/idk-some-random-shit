# CHECKPOINT ACCOUNTING CORRECTION — WU3 (ckpt_20261202_213658_ist_wu3_full_audit_screening)

Directive §3 (Issues A–D). Original files preserved; corrections added as records, history never rewritten.

## Issue A — Repository status record

Resolved by `CURRENT_REPOSITORY_STATE.md` in this directory: current HEAD `a85c505` (verified by ls-remote + clone + commit API), original HEAD `46512e7`, exact checkpoint directories, exact public file inventory (98 files), pushed/local classification, and the explicit finding that **no checkpoint ZIP exists anywhere in the public repository** despite the extracted `cp 2/` directory being pushed. The old `cp 2/REPO_STATUS.md` (HEAD `46512e7`) is preserved unmodified as historical evidence.

## Issue B — Checkpoint push status (four states reported separately)

1. **Extracted checkpoint directory pushed to GitHub:** YES — `cp 2/ckpt_20261202_144523_d1-5_registry_complete/` is fully present in commit `a85c505` (72 files enumerated from the clone).
2. **ZIP archive present locally:** CLAIMED by cp 2's own metadata (`push_status: "LOCAL ONLY — NOT PUSHED"`; the manifest self-exclusion scheme lists `*.zip` as a manifest-excluded artifact, implying a ZIP was created alongside the manifest). The original sandbox is not accessible from this session, so this state is recorded as **UNVERIFIED-HERE** — not asserted, not denied.
3. **ZIP archive independently verified:** **NOT DONE.** Per the directive: "Never pretend an absent archive was verified." No verification claim is made for the cp 2 ZIP. The old metadata is NOT edited to appear more complete.
4. **ZIP archive uploaded to GitHub:** **NO** — exhaustive `git ls-files` + filesystem walk of commit `a85c505` finds zero `.zip` files. The claim "the ZIP is uploaded because the extracted directory is uploaded" is explicitly false and is corrected here.

Additionally, the Days-1–5 metadata error pattern is documented for future checkpoints: cp 2's `git_head` field records `f8484b82cb660a8906df814fda956084b4d62f1d` — a local-workspace HEAD that never became a GitHub commit (the upload created `a85c505` instead). Future manifests record the served GitHub HEAD (or explicitly `NOT-A-GITHUB-COMMIT`).

## Issue C — Timestamp conversion bug

- cp 2's `MANIFEST_META.json` records `created_utc: 2026-12-02T14:45:23Z` and `created_ist: "2026-12-02 14:45:23 IST"`. The correct India time for 14:45:23Z is **2026-12-02 20:15:23 IST** (UTC+05:30).
- Root cause pinpointed in the preserved source, `cp 2/.../scripts/make_checkpoint.py`, line 83: `"created_ist": time.strftime("%Y-%m-%d %H:%M:%S IST", time.gmtime())` — the **UTC clock value is formatted and labelled as IST** (line 82 correctly uses `time.gmtime()` for UTC; line 83 reuses it unchanged).
- Original recorded metadata preserved byte-identical (cp 2 untouched). This correction record is the documentation of the fix.
- **Corrected timestamp logic** ships in this work unit: `scripts/checkpoint_tool.py` computes `created_ist` via `zoneinfo("Asia/Kolkata")` and asserts the offset equals exactly 19800 seconds before writing any metadata (`stamps()` function, assertion-protected). Cross-check this session: UTC 2026-12-02T16:06:58Z ↔ IST 2026-12-02 21:36:58 IST (offset sanity verified in-session).

## Issue D — Manifest verification (cp 2)

- The self-exclusion scheme was tested properly: the checkpoint directory contains 72 files; the manifest excludes exactly `MANIFEST.sha256` and `MANIFEST_META.json` (72 − 2 = 70 manifest entries) — consistent with the declared scheme (`MANIFEST_META.json` also lists `*.zip`, `.git/`, and external CHECKPOINT_REPORT files; none present in the tree).
- **SHA-256 recomputation from actual file bytes:** `sha256sum -c MANIFEST.sha256` executed inside a fresh clone extraction of commit `a85c505` on 2026-12-02: **70/70 entries OK, 0 failed, 0 missing.** Filenames and Git blob SHAs were NOT used — every digest was recomputed from file bytes.
- **Fresh-extraction ZIP test for cp 2: NOT EXECUTABLE** — the ZIP does not exist in the public repository (Issue B.4) and is not held locally. Recorded honestly as NOT DONE, with the extracted-directory byte verification above as the strongest available evidence.
- **Remediation performed instead (directive-sanctioned):** a NEW checkpoint for the CURRENT work unit was created with the corrected tool — including a real ZIP, a manifest built from file bytes, and a full fresh-extraction verification (ZIP SHA-256 recomputation + `testzip()` integrity test + per-entry manifest verification inside the extracted copy). Evidence: `CHECKPOINT_VERIFICATION.txt` (generated output, stored verbatim) and the `scripts/checkpoint_tool.py` source.

## Deliverables cross-reference

| Directive deliverable | Location |
|---|---|
| CURRENT_REPOSITORY_STATE.md | this directory |
| CHECKPOINT_ACCOUNTING_CORRECTION.md | this file |
| Corrected timestamp logic in the checkpoint tool | `scripts/checkpoint_tool.py` |
| Fresh checkpoint report | `CHECKPOINT_VERIFICATION.txt` + MANIFEST_META.json (generated by the corrected tool) |
| SHA-256 verification evidence | `CHECKPOINT_VERIFICATION.txt` (cp 2 directory verification 70/70 + WU3 ZIP fresh-extraction verification) |
