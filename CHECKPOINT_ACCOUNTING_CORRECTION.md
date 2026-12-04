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


## Issue E — WU3 public-upload and manifest reconciliation (verified 2026-12-03)

A later upload changed the public repository state after the original local checkpoint was built. This section distinguishes what was pushed from what remains local.

- WU3 payload-upload commit on public `main`: `a1aaf2513c8c425c2ca67f8191e2253912c394c2` (parent `a85c505981466f547ce5323a119bab671731f847`). Six documentation refresh commits subsequently updated the status board, repository-state record, this accounting record, final report, adversarial cost summary, and decision log; they did not repair the 21 missing paths or publish the ZIP.
- The commit added 100 files: 98 WU3 payload files plus `MANIFEST.sha256` and `MANIFEST_META.json`.
- The public manifest lists 119 paths. A recursive tree comparison found 98 of those paths present and **21 absent**:
  `scripts_team_f2/team_h_cost_analysis.py`;
  `work_A/build_records.py`;
  `work_A/chunk1.txt`, `work_A/chunk1_records.py`;
  `work_A/chunk2.txt`, `work_A/chunk2_records.py`;
  `work_A/chunk3.txt`, `work_A/chunk3_records.py`;
  `work_A/chunk4.txt`, `work_A/chunk4_records.py`;
  `work_A/chunk5.txt`, `work_A/chunk5_records.py`;
  `work_A/chunk6.txt`, `work_A/chunk6_records.py`;
  `work_A/chunk7.txt`, `work_A/chunk7_records.py`;
  `work_A/chunk8.txt`, `work_A/chunk8_records.py`;
  `work_A/chunk9.txt`, `work_A/dump.py`;
  `work_dev2a/build_dev2a.py`.
- The public GitHub tree contains no `.zip` file. `CHECKPOINT_VERIFICATION.txt` is absent and returns 404.
- `MANIFEST_META.json` still records `file_count: 119`, `created_ist: 2026-12-03 02:01:27 IST`, `git_head: a85c505...`, and `push_status: LOCAL ONLY — NOT PUSHED`. These fields describe the original local checkpoint build; they are not evidence that the ZIP was uploaded with the later source-file commit.
- The local work-unit report claims a fresh-extraction ZIP verification. That claim cannot be independently reproduced from GitHub because neither the ZIP nor `CHECKPOINT_VERIFICATION.txt` is public. It must be described as **reported locally**, not as a publicly verified artifact.
- Corrected accounting: **the WU3 extracted documentation/payload is partially pushed; the 119-entry checkpoint is not fully represented in the public tree; the ZIP remains local-only and is not publicly verifiable.**

### Required repair for a fully reproducible public checkpoint

Either (a) publish the 21 missing manifest paths and the ZIP plus verification report, then recompute/verify the manifest from a fresh clone; or (b) create a separate public-upload manifest that covers exactly the files actually published, with a distinct filename and metadata clearly identifying its scope. Do not silently delete or rewrite the original local manifest or metadata. Preserve prior checkpoint artifacts.


## Issue F — Browser upload batch limit clarified (2026-12-04)

The owner clarified that the 100-file upload was made through GitHub's browser uploader. GitHub's official documentation confirms a maximum of 100 files per browser upload batch. The WU3 upload commit contains exactly 100 files total: 98 payload files plus `MANIFEST.sha256` and `MANIFEST_META.json`. This is consistent with the browser batch cap explaining the 21 absent manifest paths.

The limit applies per upload batch, not to the repository as a whole. The 21 missing manifest paths can be added in a second batch. A ZIP is one uploaded file regardless of how many files it contains; the browser's separate per-file size limit is 25 MiB. GitHub documents command-line uploads up to 100 MiB per file and Git LFS for larger files.

Recommended recovery: (1) upload the 21 missing paths in a second browser batch; (2) upload the ZIP as one file if it fits the browser size limit, otherwise use the documented large-file route; (3) add `CHECKPOINT_VERIFICATION.txt`; (4) clone the repository afresh and verify every manifest entry against file bytes and test the ZIP integrity. These actions are not yet recorded as completed.

Official reference: https://docs.github.com/en/repositories/working-with-files/managing-files/adding-a-file-to-a-repository


## Issue G — Published WU3 archive integrity verification (2026-12-04)

The archive is now present on public `main`, and its bytes were retrieved from GitHub and verified.

- Archive: `wu3_checkpoint_ckpt_20261202_213658_ist_full_audit_screening.zip`.
- Size: **3,599,006 bytes**.
- SHA-256: `a3a2455b4eb8ff78cf4efc99c357004a88f905259a66fdfc3ba638e518f36b7f`.
- GitHub blob SHA: `97f02443d5e698a2e5d3ca68ef7abfe2a221de74`.
- ZIP structure: 133 central-directory entries; 12 directories; 121 file entries. The file entries consist of the 119 payload paths in `MANIFEST.sha256` plus the two documented control files, `MANIFEST.sha256` and `MANIFEST_META.json`.
- All **121/121** file entries were decompressed. Their uncompressed sizes and CRC-32 values matched the ZIP central directory.
- All **119/119** payload files had SHA-256 values matching the corresponding `MANIFEST.sha256` entries. Both control files passed CRC checks and matched the repository copies fetched at verification time.
- The 119 payload files total **12,481,619 uncompressed bytes**, matching the checkpoint metadata. There were no duplicate names, missing manifest entries, or unexpected archive file members.
- Verification report: `CHECKPOINT_VERIFICATION.txt`.
- Root `MANIFEST_META.json` updated with `push_status: PUSHED`, archive identity, and a verification status of `PASS`. The metadata copy inside the ZIP remains the original build-time record; it is not rewritten in place.
- Status: **PUBLICATION COMPLETE; ARCHIVE INTEGRITY PASS**. Historical Issues E/F remain as dated records of the incomplete first upload and its resolution.

