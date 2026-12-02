# Checkpoint report — research_charter_checkpoint_20261201

**Work unit:** `research_charter_20261201` — Master Research Directive deliverables (Tasks A–G): the research charter set, state audit, activity log, evidence, and provenance copies. A planning work unit: no experiments, no EGC work, no frozen artifact modified.
**Built (UTC):** 2026-12-01T13:47:55Z

## Contents

| Path in archive | What it is |
|---|---|
| `00_research_charter/` | The six charter documents (mission, three-stage roadmap, computational foundations review, candidate mechanisms comparison, Stage-1 experimental protocol, hardware & scaling metrics) |
| `CURRENT_PROJECT_STATE.md` | Task-A state reconstruction and audit (verified vs reported, decision register, inconsistencies) |
| `README.md` / `ACTIVITY_LOG.md` | Root orientation and chronological log |
| `99_evidence_20261201/` | Build-time verification artifacts: git HEAD verification, artifact SHA-256 audit (spec v1.3.5, egc_nn260.py, all nine preserved ZIPs), Appendix B verifier re-run output (`ALL ASSERTIONS PASSED`), environment report |
| `provenance/` | Byte-verified copies of the evidence this work unit rests on: frozen spec v1.3.5, CP6 v1.3.5 checkpoint README, Gate 0 report (txt+json), Copy-64 pilot (summary + raw JSON + aggregator), master project context, Research Memos 01 and 07, Stage 2.5.1 results |
| `MANIFEST.sha256` | SHA-256 of every file in this archive **except the manifest itself** (self-exclusion, explicitly documented here and in the builder script) |

## Verification performed at build time (by `scripts/build_checkpoint_20261201.py`)

1. Bundle directory `research_charter_checkpoint_20261201/` created fresh; no pre-existing path overwritten (builder refuses to overwrite).
2. All listed work/provenance files copied and hashed; missing-file refusal tested by construction.
3. Manifest generated covering every file in the archive except the manifest itself; entry count reported in the delivery message.
4. ZIP integrity test: `zipfile.testzip()` over all members — **PASS**.
5. Fresh-extraction verification: archive extracted to a clean directory; **every manifest entry re-hashed against the freshly extracted bytes — PASS**; file-count equality checked; the preserved bundle directory verified byte-equal to the fresh extraction.
6. The ZIP's own SHA-256, byte size and file count are necessarily external to the archive and are reported in the delivery message (project convention, unchanged).

## Preservation guarantees

- All nine earlier checkpoint archives remain **byte-identical** in the repository; fresh SHA-256 computed this session (`99_evidence_20261201/artifact_sha256_audit.txt`):
  - d931d3a16a68f1eac46eea347ee5ccdcbc70bc82efdd941d616b9b4e409422f6  CP6/04_spec_v1.3.5/stage26_gru_spec_v1.3.5_revised.md
  - d931d3a16a68f1eac46eea347ee5ccdcbc70bc82efdd941d616b9b4e409422f6  CP6/00_revision_v1.3.5/stage26_gru_spec_v1.3.5_revised.md
  - f0157c0b4697c83ce66a77a5468ebbd5759a26ec21e9ddd00047d0560e0a0789  CP6/01_implementation/egc_nn260.py
  - 0776949a94ee31c0488ed878aca6ec9bc4f61e35e9c9b8f16b899f51d87f6681  stage26_bptt_impl_checkpoint_20261130.zip
  - f47af4acf8a53bf33780f632338528b216ac66683a8a7001eb083fb544e5ad8c  stage26_revision_checkpoint_20261130.zip
  - 3f019bd69c73a7b9710d8a962859f43fb10726f1f0bdc3dbe405473fdc9e3f91  stage26_revision_v1.2_checkpoint_20261130.zip
  - 533cd368b4221c6a6f358a75b25a58d685d24a398f2a10422c677ec431aa7d40  stage26_revision_v1.3_checkpoint_20261130.zip
  - 33986c08593c3fccd5e081a24fcf2c832ed8257dc4a17fc1eed07bee420e36ae  stage26_revision_v1.3.1_checkpoint_20261130.zip
  - f2dd680036fb371155caba5e29e36247f53e57db8bc147989cb53d39adc84ed7  stage26_revision_v1.3.2_checkpoint_20261130.zip
  - 03cf1ec2fa86d2d85164eca5e23b9b62d2828dbc08b7b7e8b6fb3fa519b963a4  stage26_revision_v1.3.3_checkpoint_20261130.zip
  - 2a604c5b10b2c34310987767be5c6fd8d8c41ab1ac85350d3f65c25b9374ceba  stage26_revision_v1.3.4_checkpoint_20261130.zip
  - f4597554857c916ac6ffb491a0a6a381e70bca3846a229a5c14b2c0475bd1039  stage26_revision_v1.3.5_checkpoint_20261130.zip
- Frozen spec v1.3.5 and Gate 0/pilot artifacts untouched; their hashes re-verified this session against the values recorded in CP6's reports (see audit file).
- The Stage 2.5/2.5.1 archive ZIP was inspected via a read-only temp extraction; the archive file itself was not modified (its hash is in the audit file).

## Exclusions and reasons

- Full repository contents (revision-chain directories, restart bundle, remaining archives, `.git`): preserved **in the repository**; excluded from this archive to avoid duplicating preserved evidence — every excluded artifact's integrity hash is recorded in `99_evidence_20261201/artifact_sha256_audit.txt`, and the most load-bearing evidence is copied byte-verified into `provenance/`.
- Random seeds / raw training configs: N/A for this work unit (no runs launched; the pilot's raw JSON is included under provenance).
- The ZIP's own hash: external by definition.

## Status

- GitHub HEAD of the source repository: `b5a72435581eaafb4420d5d8a6edfa3c31bdc1e2` (verified before additions).
- Synchronization: **LOCAL ONLY — NOT PUSHED** (no push attempted; no credentials in this environment).
- Remaining gaps: owner approval of the charter set; pending decisions O-1/O-2/O-3/O-6/O-9/O-11 (O-6 on HOLD); Stage 2.5.2 source permanently absent (documented); laptop hardware measurements not yet taken (template delivered).
- Work-unit status: **COMPLETED** (planning scope only).
- Next action: owner review; on approval, S1-P1 micro-experiments may be scheduled per `STAGE1_EXPERIMENTAL_PROTOCOL.md`.
