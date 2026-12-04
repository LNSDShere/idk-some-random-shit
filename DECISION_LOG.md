# DECISION LOG — WU3 (ckpt_20261202_213658_ist_wu3_full_audit_screening)

All decisions taken in this work unit, in order. Carried-over rules from DEC-2026-12-02 remain in force (EGC parked; push honesty; prior-art standard; registry immutability).

## DEC-WU3-001 — Work unit creation and baseline
- Verified both GitHub HEADs (`a85c505` research repo; `b5a7243` historical repo) via git ls-remote; cloned the research repo read-only; verified cp 2 manifest from file bytes (70/70 OK); found no ZIP in the tree. Created this timestamped work unit (IST clock, corrected offset). Inputs snapshotted byte-identical.

## DEC-WU3-002 — Checkpoint accounting corrections (Issues A–D)
- Four-state push accounting recorded (extracted dir PUSHED; ZIP UNVERIFIED-HERE; ZIP verification NOT DONE; ZIP upload NO). Timestamp bug pinpointed (make_checkpoint.py:83) and fixed with asserted-offset logic in scripts/checkpoint_tool.py. Old metadata untouched. See CHECKPOINT_ACCOUNTING_CORRECTION.md.

## DEC-WU3-003 — Agent roster (independent processes, Task IDs)
- Executed: screening TEAMS A–E (Task 5-a…5-e; 588 entries) with continuation agents A2/B2/E2 after context timeouts (5-a2, 5-b2, 5-e2); TEAM-F1 citation verifier (6-f1); TEAM-J novel inventor (9-j); TEAM-I exclusion auditor — split after two timeouts into TEAM-I-a disputed cases (6-i-a) and TEAM-I-b sweep/recheck (6-i-b, one retry with reduced scope); TEAM-K independent ranker (8-k); DEV teams 1a/1b/2a/2b/3a/3b (9-dev*, three 10-candidate attempts replaced by six 5-candidate attempts after timeouts; DEV-1a retried once); TEAM-G math adversary (9-g); TEAM-H cost economist (9-h); TEAM-F2a/F2b prior-art deep dive (9-f2a/b); TEAM-L final adversarial reviewer (10-l). Total: 21 agent processes completed. Every agent report preserved verbatim in AGENT_REPORTS/. No parallel execution is claimed beyond what actually ran (batches of 2–8 concurrent Task processes).

## DEC-WU3-004 — Full-audit record format and integrity checks
- Per-entry audit schema with machine-verified verbatim mechanism quotes (10–25 words from core_insight), 8 boolean gates, 7 integer scores, 4-value decision. Validation script results: 588/588 records valid; 0 bad quotes; 0 schema failures. Coverage split by continuation agents is stated inside each team report (honesty statements).

## DEC-WU3-005 — Gate-based eligibility over team decision labels
- Finding: 416 Type A entries passed all 8 gates by the teams' own recorded gate objects, but only 18 were labeled TOP100_CANDIDATE (inconsistent label application across teams). Decision: eligibility follows the GATES (the directive's criterion); team decision labels are preserved unchanged in the audit records; the calibration artifact is disclosed in TOP_100_SCREENING.md method §6.

## DEC-WU3-006 — Exclusion resolutions applied
- TEAM-I-a: 6/6 disputed cases EXCLUDED with explicit mathematics (0119, 0353, 0269, 0333, 0430, 0241). TEAM-I-b: 14 team-FLAGs ESCALATED to EXCLUDED (activity-product writes where error never enters the write value), 4 FLAG confirmed (0200, 0208, 0422, 0455), 1 DOWNGRADE to CLEAN (0306), IDEA-0438 superseded to EXCLUDED (RD-partner extension). Final state: EXCLUDED 20, FLAG 4, CLEAN 564. Applied as the appended field exclusion_final; team verdict fields untouched. FLAG entries barred from Top 100 until resolved.

## DEC-WU3-007 — Duplicate-family merge-out rule
- Merge-out affects only slot competition; nothing deleted. Best member per family kept (highest weighted score). 7 records merged out. Tally reconciliation: narrative "20 borderline" = 19 machine pairs + BEQ family; flags JSON references 69 unique entries vs REGISTRY_STATS claim of 63 — delta documented as unreproducible-from-artifacts; flags JSON authoritative; registry unmodified.

## DEC-WU3-008 — Top 100 construction
- Pool: 416 gate-passers − IDEA-0438 (escalated) − 7 merged-out = 408; ranked by directive weights; cutoff 3.20. TEAM-K blind ranking (180-record subset, no lead order): overlap 11/30 on top-30; promotion flags all below cutoff (recorded, not applied); swap rule adopted 2 K-endorsed candidates into the Top 30 (IDEA-0402, IDEA-0454) and released 2 (IDEA-0387, IDEA-0384). K's weak-admit list confirmed absent from Top 30. K's membership-leak caveat documented (subset = lead-top-150 + 30 random; order never visible).

## DEC-WU3-009 — Top 30 selection and development
- 30 candidates developed in 12 sections each by 6 developer teams; G/H/F2 ran adversarially in parallel; TEAM-L adjudicated. Verdicts: READY 17, MRR 9, PRIOR_ART_COLLISION 3, REJECTED 1, EXCLUSION_CONFLICT 0. TEAM-L collision rule: NEW-INTERACTION test (what signal meets what learned state under what gate). CONFIRM_COLLISION: 0224, 0129, 0394. DISTINCT_ENOUGH with mandatory credit: 0130, 0222, 0450. Demotions confirmed: 0479 REJECTED; 0446 held from first-wave resources.

## DEC-WU3-010 — No silent repairs; no premature experiments
- All repairs carry [G-PATCH APPLIED] / [DEVELOPED] markers; voided claims recorded (0143, 0246 flagship claims inverted by patches). No scored experiments run; analytic derivation only (Directive §11). EGC untouched; v1.3.5 untouched.

## DEC-WU3-011 — TEAM-J advisory candidates
- 11 unconventional candidates recorded ADVISORY_ONLY (not added to the 588 registry; recommendations for the next discovery pass). J's top priorities: Beta-Function Scale-Flow Learner, Interpreter Self-Specialization Residuals, Free-Cumulant Operator Knowledge Store.

## DEC-WU3-012 — First experimental resources (next phase, pre-registration required)
- TEAM-L's 8 with abandonment evidence: IDEA-0274, IDEA-0194, IDEA-0181, SUR-0021, IDEA-0405, IDEA-0395, IDEA-0197, IDEA-0125. Queue next: IDEA-0130, IDEA-0222. Experiments start only after complete pre-registration (frozen specs, correctness gates, baselines, datasets, seeds, compute budgets, acceptance thresholds, reproducibility) per Directive §11.

## DEC-WU3-013 — Checkpoint and push status
- Fresh checkpoint ZIP built with the corrected tool; SHA-256 verified from fresh extraction (ZIP hash + testzip + per-entry manifest verification). Push status: LOCAL ONLY — NOT PUSHED (no credentials in this sandbox; owner must push). See CHECKPOINT_VERIFICATION.txt.


## DEC-WU3-014 — Public upload reconciliation (2026-12-03)
- Public `main` advanced from `a85c505` to `a1aaf2513c8c425c2ca67f8191e2253912c394c2`; the commit added 100 files (98 WU3 payload files plus manifest and metadata).
- The 119-entry WU3 manifest has 21 paths absent from the public tree. The ZIP and `CHECKPOINT_VERIFICATION.txt` are also absent.
- DEC-WU3-013 remains correct for the archive: the ZIP is local-only and was not pushed. Its reported local verification is not independently verifiable from the public repository.
- The documentation status now distinguishes the pushed payload from the unpublished and incomplete checkpoint archive. See `CURRENT_REPOSITORY_STATE.md` and `CHECKPOINT_ACCOUNTING_CORRECTION.md`.


## DEC-WU3-015 — Browser upload batch limit clarified (2026-12-04)
- Owner clarified that the WU3 upload was made through GitHub's browser uploader and stopped at 100 files.
- GitHub's official documentation confirms a maximum of 100 files per browser upload batch. The WU3 upload commit contains exactly 100 files total: 98 payload files plus `MANIFEST.sha256` and `MANIFEST_META.json`. This explains why the first upload has 21 manifest paths still missing; it is not a repository-wide 100-file limit.
- Recovery path: upload the 21 missing paths as a second browser batch; upload the ZIP as one file (subject to the browser's 25 MiB per-file limit); publish `CHECKPOINT_VERIFICATION.txt`; then verify the manifest and ZIP from a fresh clone. GitHub documents command-line uploads up to 100 MiB per file and Git LFS for larger files.
- None of the remaining recovery steps is claimed complete. Official reference: https://docs.github.com/en/repositories/working-with-files/managing-files/adding-a-file-to-a-repository


## DEC-WU3-016 — WU3 archive publication and integrity verification (2026-12-04)
- Published `CHECKPOINT_VERIFICATION.txt` and updated root `MANIFEST_META.json` to record archive publication and verification PASS.
- Archive: `wu3_checkpoint_ckpt_20261202_213658_ist_full_audit_screening.zip`; 3,599,006 bytes; SHA-256 `a3a2455b4eb8ff78cf4efc99c357004a88f905259a66fdfc3ba638e518f36b7f`.
- ZIP structure: 133 entries (12 directories, 121 files). All 121 file entries decompressed and passed size/CRC-32 checks. All 119 payload files matched `MANIFEST.sha256`; the two control files were checked separately and matched their repository copies at verification time. Uncompressed payload total: 12,481,619 bytes.
- All 119 manifest paths are present in public `main`; no duplicates or unexpected archive members found. Verification report and root metadata are now public.
- This establishes archive integrity and publication only. No research experiments or capability claims are implied.

