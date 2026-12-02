# TEAM-10D Report — 500-Idea Program (TASK-5F4)

**Agent:** TEAM-10D
**Category assigned:** 10 — Unconventional and previously unexplored directions
**Domain:** Physical substrates and physical principles as learning mechanisms, abstracted algorithmically (no hardware claims; substrate physics defines the ALGORITHM).
**Quota:** 20 raw ideas, prov_ids TEAM10D-01..TEAM10D-20.
**Output:** `agents_raw/team_10d.jsonl` (20 lines, validated; parts deleted after validation).

---

## 1. Methodology

1. Read AGENT_SPEC.md fully; treated the 26-key schema block as authoritative for validation (spec prose says "24 keys", schema lists 26 — all 26 present in every record).
2. Took the assigned 20-bullet sub-theme menu as the coverage contract: exactly one idea per bullet, in menu order, so the coverage map below is 1:1 with the assignment.
3. Honesty discipline applied per bullet: existing literature (thermodynamic computing, memristors, PCM synapses, analog least squares, mechanical computers, hippocampal cognitive maps, STDP, ART, eq-prop, DreamCoder, etc. families) is named in `closest_prior_art` with citation-confidence tags; the claimed novelty in each entry is scoped explicitly (usually "the learning protocol", not the physics).
4. Generation was knowledge-based; WebSearch was not needed (max ~6 allowed; 0 used). Literature review is left to reviewer agents; uncertainties are flagged below rather than hidden.
5. Self-dedup performed before finalizing: all 20 names unique, and mechanism-level overlaps inside my own set are flagged in `notes` of both entries (see §4).
6. Validation: every line `json.loads`-parsed; all 26 keys present and non-empty (except allowed-empty `notes`, which I filled anyway); names unique; `mathematical_sketch` contains explicit symbolic equations; no placeholder text; prov_id sequence exact; Type split enforced.

## 2. Coverage map (1 idea per assigned bullet, in order)

| Bullet | Sub-theme | prov_id | Name | Type |
|---|---|---|---|---|
| 1 | Thermodynamic computing + entropy budgets (marked) | TEAM10D-01 | Entropy-Budget Thermodynamic Learner | A |
| 2 | Maxwell-demon information engines | TEAM10D-02 | Maxwell-Demon Work-Bounded Learning | A |
| 3 | Szilard one-bit cycles composed into learners | TEAM10D-03 | Szilard Bit-Cycle Acquisition Cascade | A |
| 4 | Stochastic-thermodynamics inequalities as update rules (marked) | TEAM10D-04 | Thermodynamic-Uncertainty-Bound Update Rule | A |
| 5 | Memristive in-memory learning abstractions (marked) | TEAM10D-05 | History-Gated Memristive Plasticity | A |
| 6 | Phase-change material abstractions | TEAM10D-06 | Crystallization-Consolidated Dose Memory | B |
| 7 | Analog computing problem class (analog least squares marked) | TEAM10D-07 | Leaky-Analog Tracking Least Squares | B |
| 8 | Photonic interference, abstraction only | TEAM10D-08 | Interference-Field Credit Assignment | A |
| 9 | Acoustic resonator computing | TEAM10D-09 | Resonant-Mode Capture Memory | A |
| 10 | Fluid/hydraulic computation | TEAM10D-10 | Hydraulic Flux-Residual Learner | A |
| 11 | Origami folds as discrete operations | TEAM10D-11 | Crease-Pattern Program Synthesis | A |
| 12 | Tensegrity local-tension global-change | TEAM10D-12 | Tensegrity Rest-Length Learning | A |
| 13 | Granular jamming reconfigurable structure | TEAM10D-13 | Granular Jam-Map Memory | B |
| 14 | Magnetic-domain memory structures (my exclusive sub-theme) | TEAM10D-14 | Domain-Wall Concept Territory Memory | A |
| 15 | Clockwork/gear-ratio skill composition | TEAM10D-15 | Log-Ratio Gear Skill Composition | A |
| 16 | Mechanical linkage computation (novelty required) | TEAM10D-16 | Kempe-Linkage Curve Learner | A |
| 17 | Pneumatic logic / delay-line learning | TEAM10D-17 | Pneumatic Delay-Coincidence Learner | A |
| 18 | Mechanical resonance as receptive fields | TEAM10D-18 | Stiffness-Budget Eigenmode Receptive Fields | A |
| 19 | Harmony/consonance as representation objective | TEAM10D-19 | Consonance-Regularized Spectral Binding | A |
| 20 | Cognitive-map coding beyond grid cells (marked) | TEAM10D-20 | Combinatorial Subset Place Code | A |

## 3. Counts

- Raw ideas: **20** (quota met exactly; no padding, no renames).
- Type A (mechanism hypotheses): **17** = 85% (target ≥75% — met).
- Type B (supporting components, honestly labeled): **3** = 15% (target ≤25% — met): TEAM10D-06 (consolidation memory structure), TEAM10D-07 (analog problem-class/substrate claim), TEAM10D-13 (reconfigurable-stiffness memory structure).
- Exclusion flags: all 20 set to `["none"]`; one judgment call documented in §5 (TEAM10D-17).
- Status: all `candidate`. No `incomplete` entries: every record has concrete knowledge_acquisition and retention answers.

## 4. Self-flagged near-duplicates (intra-set)

- **TEAM10D-09 ↔ TEAM10D-18** (resonance family): 09 stores patterns *in* modal dynamics (modes as memory, detuning as addressing); 18 adapts eigenmode *shapes* as receptive fields under a conserved stiffness budget (feature learning). Different mechanism layer; both `notes` name the other; reviewer preference recorded: keep 18 if merged.
- **TEAM10D-01 ↔ TEAM10D-04** (thermodynamic family): 01 allocates a conserved entropy budget by measured information gain (temperature schedule learning); 04 bounds step acceptance by the TUR variance/dissipation inequality (optimizer gating). Same physics family, distinct update rules; both note the adjacency.
- **TEAM10D-02 ↔ TEAM10D-03** (information-engine family): 02 is work-bounded updates with priced erasure (forgetting = erasure); 03 is one-bit committed acquisition cycles (bit-budgeted learning). Distinct update semantics; family overlap noted in spirit of the menu, which assigned both bullets.
- **TEAM10D-06 ↔ TEAM10D-13** (threshold-on-accumulated-statistics pattern): 06 consolidates content snapshots via dose threshold (crystallization); 13 stores structural rigidity via stress top-k (jam map). Different stored object; both `notes` flag it.
- **TEAM10D-07 ↔ TEAM10D-10 ↔ TEAM10D-12** (relaxation/energy family): distinct problem classes claimed (streaming least squares vs. graph-Laplacian boundary-only supervision vs. geometric constraint learning); 12 explicitly notes eq-prop as nearest neighbor.

## 5. Judgment calls on exclusion flags

- TEAM10D-17 (pneumatic delay-coincidence): the write gate is arrival coincidence, which reviewers could classify as Hebbian/STDP-family. I kept `["none"]` because the central claimed mechanism is *learned delay configuration* (schedule acquisition), not co-activation; the STDP lineage is credited and the judgment call is documented in `notes`. If auditors disagree, the flag decision is theirs to overrule.
- TEAM10D-09 and TEAM10D-05 carry phase/coherence gates and history gates respectively; both are deliberately error- or residual-driven in direction, so not `hebbian-only`; lineage (ART, BCM) credited.

## 6. Prior-art uncertainties (honest)

- Citation confidence `medium` or lower where I could not verify details: Extropic/Normal Computing thermodynamic computing (~2022-2024, medium); Ingber adaptive simulated annealing (1989, medium); Mandal & Jarzynski demon models (~2012, medium); Nowak generalized binary search (~2011, medium); Lang TreeMaker (medium); Skelton & de Oliveira tensegrity (~2009, medium); Ingber cellular tensegrity (medium); fluidics literature (medium); soft pneumatic logic (~2019, medium, no specific paper asserted); spintronic domain-wall neuromorphic devices (medium); silicon cochlea (medium); Sethares tuning theory (medium); physics-based/analog linear-solver proposals (~2023, medium, no author asserted); Levai gear-train synthesis (1968, low); classical RC-relaxation solver family (medium, deliberately generalized — no specific title asserted rather than risk fabrication).
- TEAM10D-16 novelty claim is hedged with "to my knowledge"; Kempe universality (1876) itself is high-confidence, the *learning protocol* claim is unverified against the mechanism-synthesis literature.

## 7. Disagreements / notes on program framing

- The Type A/B boundary is blurry for substrate abstractions: several of my Type A entries (e.g., 07-adjacent relaxation ideas) could be argued as components. I applied the spec's definition strictly and labeled the three genuinely component-shaped entries as B.
- The program's central-question framing (learning as one mechanism) fits the physics family unusually well: entries 09/12/13/14 make memory, computation, and learning literally one process — noted as a strength of the assigned domain, not a personal claim.

## 8. Honest shortfalls

1. **No external verification pass.** All prior-art judgments are from internal knowledge; a reviewer literature sweep may find collisions I did not catch (highest risk: 04 — someone may have already used TURs as optimizer criteria; 08 — complex-gradient photonic training may already be framed exactly this way).
2. **Efficiency doubts on 3 of 20.** TEAM10D-03 (one-bit-per-example) is likely sample-inefficient by orders of magnitude; TEAM10D-16 (Kempe rigs) blows up combinatorially; TEAM10D-15 is 1-D and thin. All say so in their own `failure_modes`/`notes`.
3. **Mathematical sketches are formal but shallow.** Each contains explicit symbolic equations, but none are derived or proven (e.g., convergence of 12's local tension rule is unproven and flagged).
4. **Physical-fidelity gap.** The abstractions intentionally drop quantitative physics (real wall-velocity laws, real PCM kinetics); equations use generic gain forms. This is by design (algorithm-first) but means the "physics defines the algorithm" claim is qualitative, not calibrated.
5. **No inter-team dedup beyond TEAM-10B.** I checked the sibling TEAM-10B output (immunological/GRN directions — no overlap) and TEAM-06's assignment boundary (spin annealing excluded; my 14 is memory-structure only, as instructed), but cross-checking all 16+ existing team files was out of scope and left to merge-time audits.

## 9. File state

- `agents_raw/team_10d.jsonl` — 20 lines, 93,817 bytes, all lines parse, prov_id sequence TEAM10D-01..20 exact.
- Part files `team_10d_part1.jsonl`, `team_10d_part2.jsonl` — deleted after validation passed (per procedure).
- No files outside my assigned outputs were created or modified.
