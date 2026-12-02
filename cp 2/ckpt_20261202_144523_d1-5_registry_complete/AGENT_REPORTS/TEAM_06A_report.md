# TEAM-06A Report — Dynamical Systems & Recurrent Learning (Category 6)

**Task ID:** TASK-5B1 | **Agent:** TEAM-06A | **Output:** `agents_raw/team_06a.jsonl` (24 ideas, TEAM06A-01..24)
**Spec followed:** `AGENT_SPEC.md` v1.0 (read in full). No files outside my two assigned outputs were modified.

---

## 1. Methodology

1. **Read the spec, then ran menu arithmetic first.** My menu has 16 bullets (a–p); "2 ideas per bullet" would yield 32, but the quota is exactly 24. Resolution: **all 16 bullets covered with at least one idea; 8 bullets doubled, 8 single** (doubles placed where I judged novelty strongest and mechanism distinctness provable). This is the only allocation consistent with "exactly 24" + full-coverage; I flag it as a spec tension below.
2. **Generation discipline:** each idea had to pass four internal bars before being written: (i) a *new learning interaction* (not a renamed algorithm); (ii) an honest `closest_prior_art` including the mandatory prior-art list; (iii) an explicit equation in `mathematical_sketch`; (iv) a *cheap falsification test with a concrete observable*. If an idea only satisfied (i) weakly, it was marked Type B or given medium-low/low confidence rather than inflated.
3. **Boundary discipline vs TEAM-06B:** I explicitly avoided monotone/port-Hamiltonian/passivity, MRAC, Lyapunov certificates, Koopman/DMD variants, wave/excitable media, attractor-symbol loops, stochastic resonance, SOC plasticity, dynamical gating, bifurcation-tree hierarchies, slow manifolds, and memory-in-dynamics as *central* mechanisms. Residual adjacency is self-flagged in `notes` on TEAM06A-07, -08, -10, -12, -21, -24 (details in §5).
4. **Honesty measures:** no WebSearch was used (allowed up to ~6; I judged family-level citations with lowered confidence tags sufficient and preferred flagging uncertainty over asserting details I could not verify). EqProp is cited as **Scellier & Bengio (2017)** — note the task brief spells "Scellier&Bengtsson", which appears to be a typo; I used the correct citation. No experimental claims anywhere; every `confidence` is labeled as subjective research confidence in spirit of §4.
5. **Output procedure executed exactly:** 2 part files of 12 → `cat` → `team_06a.jsonl` → python validation (JSON parse, all 26 schema keys present and non-empty, id sequence, category=6, name uniqueness, confidence/status/flag vocabularies, equation presence, no placeholders, ≥5-word acquisition/retention, core_insight ≤60 words) → parts deleted only after validation passed.

## 2. Coverage map (16 bullets, 24 ideas)

| Bullet | Theme | Ideas | Count |
|---|---|---|---|
| (a) | Adaptive reservoirs (RC/ESN/LSM marked) | 01 Surprise-Gated Reservoir Growth; 02 Manifold-Dimension Reservoir Matching | 2 |
| (b) | Learned delays / ESN structure learning | 03 Error-Correlation Delay Alignment (delays as structure) | 1 |
| (c) | Fixed-point learning, new relaxations/nudges | 04 Stochastic Internal-Clamp EqProp; 05 Solver-History Code DEQ | 2 |
| (d) | Bifurcation-engineered learning | 06 Bifurcation-Probing Sign Descent; 07 Hysteresis-Threshold Decision Sculpting | 2 |
| (e) | Edge-of-chaos self-tuning | 08 Susceptibility-Gated Plasticity Windows | 1 |
| (f) | Synchronization-based learning | 09 Synchrony-Error Credit Assignment; 10 Phase-Lock Gated Memory Writes | 2 |
| (g) | Kuramoto/oscillator learning + memory protocols | 11 Target-Lock Coupling Plasticity; 12 Phase-Imprint Verify-Rewrite Memory | 2 |
| (h) | CPG composition | 13 Phase-Resetting CPG Composition Learning; 14 PRC Shaping Learning | 2 |
| (i) | Learnable CA rule tables (interaction = novelty) | 15 Macro-Statistic Rule-Table Learning; 16 Interface-Front Rule Learning | 2 |
| (j) | LBM + reaction-diffusion (Turing marked) | 17 Conservation-Preserving Collision Learning; 18 Morphogenetic Parameter-Field Learning | 2 |
| (k) | Ising annealing with learned schedules | 19 Defect-Observing Learned Annealing (schedule + defect credit merged) | 1 |
| (l) | Coupled map lattice adaptation | 20 Parameter-Lattice Coupled Map Learning | 1 |
| (m) | Heteroclinic networks (Rabinovich marked) | 21 Heteroclinic Transit Learning | 1 |
| (n) | Learning in transients, not attractors | 22 Finite-Time Nudge Learning | 1 |
| (o) | Operator iteration, learned iteration behavior | 23 Contraction-Based Self-Terminating Iteration | 1 |
| (p) | Contraction mappings with learned metrics | 24 Learned-Metric Convergence-Guaranteed Learning | 1 |

## 3. Counts

- **Raw ideas:** 24 (TEAM06A-01 .. TEAM06A-24), all `status: candidate`, all `primary_category: 6`, all `origin_agent: TEAM-06A`.
- **Type A:** 20 (mechanism hypotheses) — **83.3%** (target ≥75% met).
- **Type B:** 4 — 02 (substrate structure adaptation), 12 (memory protocol), 17 (LBM substrate), 23 (compute-allocation component). Each B was classified B deliberately, not to pad A.
- **Confidence distribution:** medium ×10; medium-low ×12; low ×1 (18); high ×0 — deliberately no `high`, since nothing here has been tested.
- **Validation:** 24/24 lines parse; 24 unique names; prov_id sequence exact; all gates passed by script before part deletion.

## 4. Self-flagged near-duplicates (in-file `notes`)

- **04 / 05 / 22 cluster (EqProp–DEQ family):** all three satisfy bullet (c)/(n)'s demand for NEW interactions (stochastic internal clamps vs trained solver-history readout vs learned finite-time horizon). If reviewers judge the family too tight, my preferred merge is **22 into 04** (keep 05, whose mechanism is most distinct). Flagged in 22's notes.
- **13 vs 14 (CPG):** different learnable objects (composition graph vs PRC shape) — kept both, rationale recorded.
- **15 vs 16 (CA):** different learning signals (statistical macro-targets vs interface-local mismatch) — kept both.
- **10 vs 09:** 10 is a write-gate protocol, 09 is a credit-assignment scheme; disjoint roles, flagged only for shared synchronization vocabulary.

## 5. Boundary risks with TEAM-06B (self-declared, not hidden)

- **07** (hysteresis): knowledge stored in threshold *parameters*, not trajectories — flagged vs memory-in-dynamics.
- **08** (susceptibility gate): hebbian-adjacent product; "gating" vocabulary adjacency to 06B dynamical gating — flagged; SOC framing deliberately avoided.
- **10**: gate mechanism is central, Hebbian term is not; if reviewers disagree, `hebbian-only` flag applies (stated in notes).
- **12**: state-held phase memory; claimed novelty is the verify-rewrite protocol — flagged vs memory-in-dynamics.
- **21**: heteroclinic learning of connection stability, explicitly not attractor-symbol loops — flagged.
- **24**: operator unconstrained; only the metric is learned — flagged vs 06B monotone-operator territory.

## 6. Prior-art uncertainties (honest citations with reduced confidence)

- Trainable axonal delays in SNNs: I believe recent gradient-based delay-learning work exists (cited Hammouamri et al., ~2023, **[low]**; SpikeProp 2002 cited **[medium]** as delay-adjacent).
- Grow-When-Required author list (Marsland/Shapiro/Nehmzow 2002) **[medium]**.
- Rabinovich heteroclinic/winnerless-competition exact paper-year spread (2006–2008) **[medium]/[low]**.
- Buchli/Righetti/Ijspeert adaptive-frequency oscillators year (~2006) **[medium]**.
- Hysteretic device/circuit prior art (memristive family, Indiveri WTA) — family-level **[low]** by design.
- "Learned collision operators for LBM": I could not pin a specific provenance; cited as family **[low]** and flagged FNO (Li et al., 2020) as the strong adjacent prior art **[high]**.
- Hoppensteadt & Izhikevich (1997) as learning-in-oscillator-networks prior art **[medium]** — their adaptive-oscillator association rules are the closest relative to idea 11 and are credited as such.

## 7. Disagreements with the program framing

1. **Key-count inconsistency:** spec §3 says "all 24 keys" but its own schema enumerates **26 fields**. I included all 26 schema fields; a strict `len==24` checker would false-fail. Flagging for the merge script owners.
2. **Menu arithmetic:** "2 ideas per bullet for most bullets" is unsatisfiable at quota 24 with 16 bullets (32 > 24). I chose full coverage over per-bullet density.
3. **Framing note:** several of my strongest entries (19, 23, 24) are best understood as *learning about the learning dynamics itself* (schedules, halting, metrics). The spec's Type A/B split handles this imperfectly; I classified by whether a new acquisition mechanism is claimed.

## 8. Honest shortfalls

- **No implementation, no experiments, no synthetic results** — all falsification tests are proposals with concrete observables.
- Bullet (k) yielded **1** idea (schedule + defect credit merged into 19) rather than 2; same for (b), (e), (l)–(p) — the doubles went where mechanism distinctness was strongest.
- Ideas 18 (low) and 02, 05, 07, 12, 15, 16, 17, 20, 21, 22, 24, 06, 14 (medium-low) carry real risk of reviewer rejection on novelty or validity; I kept them rather than padding with safer renamings, per the honesty rule.
- The dimension→task-benefit link in 02 and the history-informativeness link in 05 are explicitly marked as the weakest causal claims in my set.
- Did not use WebSearch at all (allowed ≤6 queries); consequently some `closest_prior_art` entries are family-level with low confidence tags rather than precise citations. Exhaustive literature checking is deferred to reviewer agents, as the spec intends.
