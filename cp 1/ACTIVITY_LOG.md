# ACTIVITY_LOG

Reverse-chronological. Each entry states the work unit, what changed, and the evidence path. Frozen/historical artifacts are never listed as "changed" — additions only.

---

## 2026-12-01 — work unit `research_charter_20261201` (planning; no experiments; no EGC work)

**Authorized by:** owner's Master Research Directive (2026-12-01) — research charter and Stage-1 planning only; explicitly NOT authorization for blocked EGC work or frozen-spec modification.

**Actions (all under the freshly cloned repository, HEAD `b5a72435581eaafb4420d5d8a6edfa3c31bdc1e2` verified before any addition):**

1. **Task A — state reconstruction.** Cloned the repository; verified remote HEAD == previously verified hash; audited `CP6` (spec v1.3.5 + implementation + Gate 0 + pilot), the restart bundle, the recovery checkpoint, and the Stage 2.5/2.5.1 archive (extracted read-only to a temp dir; original ZIP untouched); re-verified SHA-256 of spec v1.3.5 (both copies) and `egc_nn260.py` against the values recorded in CP6's reports; re-ran the Appendix B arithmetic verifier (PASS). Read spec §0.2 (decision register). Confirmed the root-README v1.3.4 vs CP6-v1.3.5 inconsistency. → `CURRENT_PROJECT_STATE.md`, `99_evidence_20261201/*`.
2. **Task B — research charter.** Wrote `00_research_charter/MASTER_RESEARCH_MISSION.md` (mission, challenged assumptions A1–A8, three stages, pass/fail conditions, hardware constraints, scientific standards, EGC's place, evidence definitions).
3. **Roadmap.** Wrote `00_research_charter/THREE_STAGE_ROADMAP.md` (stage gates S1-P0…S1-P4, milestone ladder M1–M6, Stage-3 demonstrations L1–L8, decision-dependency map).
4. **Task C — prior-art review.** Wrote `00_research_charter/COMPUTATIONAL_FOUNDATIONS_REVIEW.md`; citations verified against primary sources this session (arXiv 2006.04182, 2309.10668, 2207.02098, 1602.05179, 2008.02217, 1610.06258, 2201.11665, 1608.05343, 2103.03725 among them) plus memo-01-verified IDs inherited; negative findings recorded with reasons; three open novelty risks declared.
5. **Task D — candidate comparison.** Wrote `00_research_charter/CANDIDATE_MECHANISMS_COMPARISON.md`: master table + ten dossiers (C1 EGC blocked-but-preserved, C2 fast-state family, C3 predictive coding/Z-IL, C4 equilibrium propagation, C5 forward-forward, C6 associative-memory component, C7 constructive, C8 reservoir baseline, C9 ES baseline, C10 compression component); fixed decision criteria D1–D6 with weights; weighted ranking (C2 41.5, C3 35.0 — a prioritization of falsification effort, not a verdict); EGC re-entry rules.
6. **Task F — Stage-1 protocol.** Wrote `00_research_charter/STAGE1_EXPERIMENTAL_PROTOCOL.md`: pre-registered experiment ladder E0–E10 with pass thresholds and invalidation conditions fixed before any run; frozen reference taxonomy reused verbatim (uniform-65 0.015385 / 3× 0.046154 / constant-symbol 0.125 / clear marker 0.5); equal-budget accounting rule; Stage-1 ten-item checklist.
7. **Task E — metrics + hardware.** Wrote `00_research_charter/HARDWARE_AND_SCALING_METRICS.md`: metric vector definitions, memory accounting, scaling-fit method, Stage-3 local-execution tests L1–L8, and the laptop hardware profile template with **all fields blank** (laptop capabilities remain unknown by policy).
8. **Deliverables 7–8.** Wrote `README.md` (root orientation; marks `README_CHECKPOINT.md` as historical) and this log.
9. **Checkpoint.** Built and verified `research_charter_checkpoint_20261201.zip` per the mandatory protocol (see its checkpoint report). **LOCAL ONLY — NOT PUSHED** (no push attempted; no credentials in this environment).

**Quality control performed before reporting:** all generated documents grepped for placeholder artifacts (none found beyond one caught and fixed issue); every hash string cross-checked against freshly computed SHA-256 values (one wrong truncated spec-hash prefix in `CURRENT_PROJECT_STATE.md` §2 caught by this check and corrected to `d931d3a16a68f1eac4…` before the checkpoint was finalized). The checkpoint was rebuilt once during the work unit for this correction; no completed checkpoint was overwritten and no frozen artifact touched.

**Not done (deliberately):** no EGC implementation (O-items pending; O-6 on HOLD); no experiments (protocol awaits owner approval); no changes to spec v1.3.5, Gate 0/pilot artifacts, memos, or any archive; no laptop measurements (template delivered instead).

**Next actions (owner):** approve/adjust the charter set and protocol thresholds; confirm or re-sequence pending decisions; approve the S1-P1 start.
