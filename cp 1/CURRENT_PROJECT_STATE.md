# CURRENT_PROJECT_STATE

**Document class:** State reconstruction and audit (Task A of the Master Research Directive, Part 5).
**Created:** 2026-12-01, work unit `research_charter_20261201`.
**Rule honored:** nothing below is claimed "verified" unless it was actually verified in this session against the repository bytes; everything else is labeled **reported** (from in-repo documents) and inherits that document's own verification status.

---

## 1. Repository identity — VERIFIED this session

| Item | Value | Verification |
|---|---|---|
| Remote HEAD | `b5a72435581eaafb4420d5d8a6edfa3c31bdc1e2` | `git ls-remote` before clone **and** `git rev-parse HEAD` after clone — both match the previously verified hash from the directive |
| Branch | `main` | `git ls-remote` |
| Clone | `/home/z/my-project/randomseet`, full history (10 commits listed, all "Add files via upload") | this session |
| Working tree | clean at audit time; this work unit adds files only, modifies none | `git status` after additions |

## 2. Architecture and implementations — VERIFIED present; status per in-repo evidence

| Artifact | Path | SHA-256 (verified this session) | Status |
|---|---|---|---|
| Stage 2.6 GRU spec v1.3.5 (frozen) | `CP6/04_spec_v1.3.5/stage26_gru_spec_v1.3.5_revised.md` (identical copy in `CP6/00_revision_v1.3.5/`) | `d931d3a16a68f1eac4…` — **full value matches the hash recorded in CP6's README: `d931d3a16a68f1eac46eea347ee5ccdcbc70bc82efdd941d616b9b4e409422f6`** | FROZEN — untouched by this work unit |
| Stage 2.6 GRU+BPTT implementation | `CP6/01_implementation/egc_nn260.py` | `f0157c0b4697c83c…` — matches the value recorded in the Gate 0 report and aggregator (`f0157c0b4697c83ce66a77a5468ebbd5759a26ec21e9ddd00047d0560e0a0789`) | Implemented, Gate 0 PASS |
| Supporting implementation files | `CP6/01_implementation/{test_stage260.py, run_stage260.py, aggregate_stage260.py, fd_reference260.py, SHA256SUMS, dev_artifacts/}` | present; SHA-256 list in `SHA256SUMS` (reported) | Present |
| Appendix B arithmetic verifier | `CP6/00_revision_v1.3.5/scripts/verify_stage26_counts.py` | re-executed this session; output ends `ALL ASSERTIONS PASSED` — see `99_evidence_20261201/verifier_v135_rerun_20261201.txt` | VERIFIED re-runnable |
| Stage 2.5/2.5.1 implementation & memos | `01_restart_bundle/stage26_restart_bundle_20261130/01_project_archive/stage25_project_files_original.zip` containing `egc_nn.py`, `egc_nn251.py`, `run_stage25*.py`, `aggregate_stage25*.py`, `test_stage251.py`, cost models v4/v5, `research_memo_01..07,071`, `stage251_results.md`, per-run JSONs | archive extracted read-only to a temp location this session for audit; original ZIP untouched | Present; negative results preserved |

Architecture summary (reported, consistent across spec and master context): two-layer 128-hidden GRU, five readouts (V1, V14, V2, V24, C), **231,363 parameters** under the joint-bias convention, reset-before candidate equations, frozen-leaf TBPTT windows (T_w=256), Adam. Shared parameter count applies to BPTT, EGC-A, EGC-VP designs. It is *not* parameter-matched to the old 115,907-param tanh prototype (documented difference).

## 3. Experimental evidence — VERIFIED as artifacts; results REPORTED by those artifacts

### 3.1 BPTT Gate 0 (spec §G.5 BPTT scope) — artifact verified, numbers as printed

- Report: `CP6/02_gate0/gate0_report.{json,txt}`; module bound to `egc_nn260.py` SHA `f0157c0b…`; spec bound to v1.3.5 SHA `d931d3a1…`.
- Result as printed: **registered=30, executed=30, passed=30, failed=0, refused=0 → GATE: PASS** (rule: registered == executed == passed AND refused == 0). Scope: §F.0.1-5, §F.1, §F.2 (incl. full-window FD), F4-MW-1, F6-ISO-1a/2/3, F7-MEM-1a/2/5/6a, F8-OPC-1/3/4/5, F9-CFG-1, F9-DRV-1, F9-AGG-1/2/3 (pilot scope).
- Note: this project cannot re-run Gate 0 cheaply in every audit; the report's internal hash bindings (module, spec) were re-verified against the files this session — the *binding* is verified, the *execution* is reported by the artifact (integrity distinction per master context §2).

### 3.2 Copy-64 pilot (§G.4, GRU+BPTT only, spec v1.3.5) — artifact verified, numbers as printed

- Report: `CP6/03_pilot/stage26_pilot_seed1.{json,summary}` + `aggregator_report.json` (aggregator `complete=true`, source hash ok, config ok, FLOPs ok).
- **Classification: G1-B** — μ₃ = 0.129948; final acc65 0.1296875; above the best trivial policy (constant-symbol 0.125), below the clear marker (0.5); trend reported (not rising over last three evals).
- Interpretation frozen in the artifact: **this is genuine-learning evidence, not delayed-recall demonstration.** The directive's summary "delayed recall has NOT been demonstrated" is consistent with the artifact.
- Run facts: seed 1, 120,000 trained tokens, T_w=256, 8 evaluations, 0 discarded windows; training wall-clock 83.9 s (1,429.9 tokens/s, train-only); environment declared a sandbox, not the target laptop (§E.5/§G.7 discipline honored).
- Single-seed status: pilot seed only; comparisons require ≥3 seeds per the new protocol.

### 3.3 Stage 2.5 / 2.5.1 (historical; negative results preserved) — reported by `stage251_results.md` and memos

- Architecture: 115,907-param two-layer tanh recurrent (hidden 128, 65-way output), NumPy CPU.
- Measured comparisons (3 seeds, equal budgets, held-out by construction):
  - NTP: BPTT 4.306±0.009 BPB; EGC-A 4.341±0.002; EGC-VP 4.336±0.002 (uniform-65 6.022; uniform-20 4.322; empirical-transition 3.170).
  - Copy-64: BPTT 0.127±0.006 acc65; **EGC-A 0.015±0.005; EGC-VP 0.015±0.005 — at uniform-65 chance (0.0154); not delayed recall.**
  - Shakespeare: reported in memo 07's results chain; vocabulary-policy confound documented; comparability broken between 2.5 and 2.5.1 (reported).
- EGC cost measurements: EGC-A ≈0.32× flops/token of BPTT (272,191 vs 845,957), peak RSS 57 MB — **efficiency without quality** (memo 07 §6: worse on every quality metric at 0.358× MACs).
- Stability defects found and documented (memo 07): float32 chain-norm overflow silently zeroing events; causal-schedule invariants otherwise held (0 deadline violations, 0 premature applications, exactly-once).
- Novelty discipline established (memo 07 §7): the project's novelty claims shrink to (a) statistical gating on surprise tail quantiles, (b) version-pinned exactness for lag-k updates, (c) end-to-end accounting discipline.

### 3.4 Stage 2.5.2 — reported, NOT re-verifiable (source gap, closed by owner decision)

Reported by memo 072 (in master context §3): 4 source files (`egc_nn252.py` etc.), 34 tests, 24 equal-budget runs + 4 diagnostics, NTP/Copy64/Shakespeare numbers. **The supplied archive does not contain those files.** Recovery was abandoned by owner decision (2026-11-30); all continuity questions are marked UNVERIFIABLE in spec §0.4. Status: **permanent gap, documented, not to be fabricated.**

## 4. Frozen specifications and decision register — VERIFIED text of §0.2 read this session

Pending owner decisions (spec §0.2, exact): **O-1, O-2, O-3, O-6, O-9, O-11** (EGC-only; O-6 = old adaptive-threshold/histogram/stability formulas — declared anew at implementation, cannot be transcribed — **HOLD pending the exact formula document and owner approval**) plus pilot-critical items the directive's handoff leaves to owner confirmation as recorded in §0.2 (O-4, O-5, O-7, O-10, O-12) and O-8 (frozen-leaf boundary objective — explicitly a new declared objective requiring approval; §0.2 states "UNVERIFIABLE continuity — explicit owner approval … required before implementation"). The directive's handoff states O-1, O-2, O-3, O-6, O-9, O-11 remain pending and does not approve any of them; this audit records both readings and confirms the directive explicitly withholds implementation authorization.

Resolved items (verified text): review corrections 1–8 closed across v1.1→v1.3.4 (§0.2 "Resolved by this revision…" through "**Resolved in v1.3.5**"), including the (C.5) n-path adjoint correction that triggered v1.3.5.

## 5. Checkpoint archives — PRESERVED (hash-verified this session)

Nine archives in repo root, byte-verified by fresh SHA-256 computation (full table in `99_evidence_20261201/artifact_sha256_audit.txt`):

| Archive | Size | SHA-256 (first 16) |
|---|---|---|
| stage26_bptt_impl_checkpoint_20261130.zip | 3,785,144 B | (see evidence file) |
| stage26_revision_checkpoint_20261130.zip | 876,074 B | … |
| stage26_revision_v1.2_checkpoint_20261130.zip | 953,562 B | … |
| stage26_revision_v1.3_checkpoint_20261130.zip | 1,041,504 B | … |
| stage26_revision_v1.3.1_checkpoint_20261130.zip | 1,146,692 B | … |
| stage26_revision_v1.3.2_checkpoint_20261130.zip | 1,252,083 B | … |
| stage26_revision_v1.3.3_checkpoint_20261130.zip | 1,358,517 B | … |
| stage26_revision_v1.3.4_checkpoint_20261130.zip | 1,470,457 B | … |
| stage26_revision_v1.3.5_checkpoint_20261130.zip | 1,583,825 B | … |

None modified by this work unit. The preservation chain claims inside CP6's README (v1.3.5 tree embeds v1.3.4 tree, recursively) are **reported** by those READMEs; the outermost archives' integrity is verified here by hash.

## 6. Documentation inconsistencies found by this audit

1. **Root `README_CHECKPOINT.md` describes v1.3.4 while CP6 documents v1.3.5** — confirmed: root README's title/status/target hashes are the v1.3.4 revision's; `CP6/README_CHECKPOINT.md` is the v1.3.5 work unit (adjoint correction). The root file is a stale pointer, not corrupt evidence — the archived v1.3.4 ZIP itself is intact and preserved. **Resolution (this work unit):** the new root `README.md` states the authoritative current chain (v1.3.5 frozen; implementation + Gate 0 + pilot in CP6) and marks `README_CHECKPOINT.md` as historical v1.3.4-era; the file itself is left byte-identical (preservation rule).
2. `CP6/MANIFEST - Copy.sha256` and `CP6/README_CHECKPOINT - Copy.md` — stray duplicate files inside CP6 (likely copy artifacts); flagged, not deleted (preservation rule).
3. The directive says "Research Memos 01–07" — the archive contains 01–07 **plus 071**; recorded.
4. Master context §1 lists "no Hebbian learning, no sparse networks" as long-term constraints; the directive refines these to "not the *central* solution". The charter (§2/§6) records the refined reading as governing; the historical sentence is left as-is in its own file.

## 7. Missing artifacts (known, by owner decisions — not searched for, not fabricated)

- Stage 2.5.2 source, tests, driver, aggregator, memo 072 raw JSONs — absent; recovery abandoned (owner, 2026-11-30).
- A standalone master-context master document (the numbered master file) — absent; `MASTER_PROJECT_CONTEXT.md` is the portable authority (reported).
- Owner's laptop hardware measurements — never taken; template delivered in `HARDWARE_AND_SCALING_METRICS.md` §6.
- EGC-GRU (Stage 2.6 §D) implementation, tests, correctness gate results, and any EGC learning-capability result — **do not exist**; the directive's state list is confirmed accurate.
- Target-laptop feasibility evidence of any kind — does not exist.

## 8. Current unapproved decisions (handoff to owner)

1. Approve/adjust this charter set (7 documents + README + activity log) — required before S1-P1 experiments.
2. Confirm protocol thresholds (or revise before any run).
3. Settle O-4/O-5/O-7/O-10/O-12/O-8 confirmations when implementation resumes; settle O-1/O-2/O-3/O-9/O-11 before any EGC work; O-6 stays on HOLD pending the exact-formula document.
4. Decide whether EGC competes inside Stage 1 as C1 (after unblocking) and whether the gated-write variant of C2 (review novelty risk (a)) gets a prior-art search work unit first.

## 9. Verification methods used in this session (reproducible)

- `git ls-remote https://github.com/LNSDShere/randomseet.git` → HEAD match.
- `git clone` → full tree; `git rev-parse HEAD` → match.
- `sha256sum` on spec v1.3.5 (both copies), `egc_nn260.py` → match CP6-recorded values.
- Read of `CP6/02_gate0/gate0_report.txt`, `CP6/03_pilot/stage26_pilot_seed1_summary.txt`, `CP6/03_pilot/aggregator_report.json` (aggregator `complete: true`; run-set check ok).
- Read of spec §0.1/§0.2/§0.4 headers and §D/§E/§F/§G section structure.
- Read of root `README_CHECKPOINT.md` (v1.3.4) vs `CP6/README_CHECKPOINT.md` (v1.3.5) → inconsistency §6.1.
- Extraction of `stage25_project_files_original.zip` to a temp dir (read-only audit; original untouched) → memos 01–07.1, results files, run JSONs confirmed present.
- Re-run of `CP6/00_revision_v1.3.5/scripts/verify_stage26_counts.py` → `ALL ASSERTIONS PASSED` (evidence file `99_evidence_20261201/verifier_v135_rerun_20261201.txt`).
- Fresh SHA-256 of all nine checkpoint ZIPs → `99_evidence_20261201/artifact_sha256_audit.txt`.
- Environment report → `99_evidence_20261201/environment_report.txt`.
