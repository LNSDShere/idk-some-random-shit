# TEAM-10C Agent Report — TASK-5F3 (500-Idea Intelligence Discovery Program)

**Agent:** TEAM-10C
**Assignment:** Primary category 10 — Unconventional and previously unexplored directions.
**Domain:** Developmental biology and neurobiology as learning mechanisms (growth, patterning, pruning, maturation schedules that learn WITHOUT gradient descent). No overlap attempted with TEAM-10A (ecological) or TEAM-10B (immunological).
**Output:** `/home/z/my-project/download/500idea_program/agents_raw/team_10c.jsonl` (20 records, prov_ids TEAM10C-01 … TEAM10C-20, origin_agent TEAM-10C).

---

## 1. Methodology

- Read AGENT_SPEC.md fully; treated the spec's 26-field example schema as the required key set (the prose says "24 keys" but enumerates 26; all 26 emitted, in spec order).
- Generated exactly one idea per assigned sub-theme bullet (20 bullets → 20 ideas), as instructed. No filler, no renames, no padding.
- Every idea was forced through the spec's lens: what changes on the learner's side when an example arrives, what is retained, what equation governs the change, and a concrete cheap falsification test. All central mechanisms are non-gradient: thresholded field dynamics, selection/elimination, budgeted turnover, entrained gating, discrete reorganization events.
- Type classification was decided honestly per mechanism, not to hit a quota: two sub-themes (14 cytokine messengers, 15 pheromone terrain) are genuinely supporting components and were declared Type B, as the assignment explicitly permits for (14) and I extended the same honesty to (15).
- Honesty controls: famous methods named as prior art (Edelman, SHY/Tononi–Cirelli, Turrigiano synaptic scaling, Turing/Wolpert, GNG, cascade-correlation, SDM, MAML, FedAvg, distillation, OBD, ACO, simulated annealing); uncertain citations carry low/medium confidence tags; contested biology (McConnell planaria memory transfer) flagged as contested in `notes`.
- No WebSearch was needed; citations are from established knowledge, all with explicit confidence tags.

## 2. Coverage map (sub-theme → prov_id)

| # | Sub-theme | prov_id | Type |
|---|---|---|---|
| 1 | Morphogen gradient patterning as representation formation | TEAM10C-01 | A |
| 2 | HOX-like combinatorial patterning codes | TEAM10C-02 | A |
| 3 | Wound-healing closure as error-correction | TEAM10C-03 | A |
| 4 | Bone remodeling (Wolff's law) structural adaptation | TEAM10C-04 | A |
| 5 | Developmental critical periods (marked) | TEAM10C-05 | A |
| 6 | Cell-differentiation lineage trees | TEAM10C-06 | A |
| 7 | Neural Darwinism modernized (Edelman credited) | TEAM10C-07 | A |
| 8 | Synaptic homeostasis / SHY downscaling (marked) | TEAM10C-08 | A |
| 9 | Circadian-entrained learning windows | TEAM10C-09 | A |
| 10 | Stress-triggered protected updates | TEAM10C-10 | A |
| 11 | Metamorphosis / discontinuous reorganization | TEAM10C-11 | A |
| 12 | Regenerative (planaria-like) memory regrowth | TEAM10C-12 | A |
| 13 | Distributed sleep-like consolidation (population) | TEAM10C-13 | A |
| 14 | Cytokine-like global messengers | TEAM10C-14 | B |
| 15 | Pheromone-map internal memory | TEAM10C-15 | B |
| 16 | Lamarckian–Darwinian hybrid inheritance | TEAM10C-16 | A |
| 17 | Neurogenesis schedules / stem niches | TEAM10C-17 | A |
| 18 | Activity-dependent pruning, novelty-gated (marked) | TEAM10C-18 | A |
| 19 | Trophic-factor competition / survival market | TEAM10C-19 | A |
| 20 | Developmental scaffolding, resorbed after use | TEAM10C-20 | A |

## 3. Counts

- Raw ideas: **20** (quota met exactly; TEAM10C-01…20, contiguous, no gaps).
- **Type A: 18 (90%)** — meets the ≥75% target.
- **Type B: 2 (10%)** — under the ≤25% ceiling (TEAM10C-14, TEAM10C-15).
- Status: all 20 `candidate`; all `exclusion_flags: ["none"]`; confidence range low→medium (no `high`; nothing here is experimentally supported — these are subjective research confidences only).
- Validation: 20/20 lines `json.loads`-valid, all 26 keys present and non-empty (except `notes` where allowed), every `mathematical_sketch` contains an explicit equation/state transition, all names unique, ID sequence verified programmatically. Part files deleted after validation passed.

## 4. Self-flagged near-duplicates (within TEAM-10C)

1. **TEAM10C-07 vs TEAM10C-19** — both are Darwinian population dynamics. Distinction maintained: 07 selects pre-generated group repertoires by cloning on consistency fitness with reentrance; 19 is a continuous zero-sum trophic budget reallocation with stochastic apoptosis. Flagged in 19's notes.
2. **TEAM10C-18 vs TEAM10C-19** — both eliminate units. 18 is a scheduled, novelty-tagged epoch pruning (magnitude-blind); 19 is a continuous survival market. Flagged in 19's notes.
3. **TEAM10C-08 vs TEAM10C-13** — both use multiplicative downscaling; 08 is intra-network consolidation (scaling = the memory-write operation), 13 is a population quorum filter that ends with downscaling. Flagged in 13's notes.
4. **TEAM10C-01 vs TEAM10C-12** — both rely on positional/field codes. 01 learns organization via error-modulated secretion; 12 uses redundancy + positional decoding for regeneration. Mild overlap, acceptable.
5. **TEAM10C-02 vs TEAM10C-17** — both grow structure for new data regimes. 02 re-patterns addresses of existing units (combinatorial zone opening); 17 adds new units by asymmetric division from local parents.
6. **TEAM10C-05 vs TEAM10C-09** — both gate plasticity in time; 05 by irreversible budget depletion per group, 09 by an entrained oscillator with reversible window legality.
7. **TEAM10C-04** — hebbian-adjacency risk: a reviewer could read Wolff's-law usage→strength as Hebbian in disguise. The dead-zone mechanostat, global budget and antagonistic dual processes are the claimed distinction; noted explicitly in the record.

## 5. Prior-art uncertainties

- Achille/Soatto "critical periods in deep learning" (TEAM10C-05): I am confident the work exists (2019-era) but not of exact author list/venue → tagged [medium], generalized authorship.
- Chechik, Meilijson & Ruppin synapse-elimination model (TEAM10C-18): fairly sure it is Neural Computation ~1998 → [medium].
- Gerstner et al. 2018 three-factor/neuromodulation (TEAM10C-09, -14): review exists; exact venue unsure → [medium].
- Izhikevich reward-modulated STDP 2007 (TEAM10C-14): sure of the method, unsure of venue → [medium].
- McConnell planarian memory-transfer (TEAM10C-12): historically contested, weak replication record → [low] and flagged in notes as loose analogy only.
- Mordvintsev et al. neural cellular automata (TEAM10C-01, -03): sure of the Distill-published work (~2020), less sure of exact citation format → [medium].
- Butz/Wörgötter/van Ooyen structural plasticity (TEAM10C-04): method family certain, exact year moderately confident → [medium].
- Jaderberg PBT / UNREAL auxiliary tasks (TEAM10C-07, -20): [medium] both.

## 6. Disagreements / framing concerns (recorded, not self-censored)

- Several developmental ideas inherently involve inheritance of previously acquired structure (TEAM10C-11, -16, -20). I kept all as `["none"]` because inheritance is intra-lineage (a descendant system bootstrapping from its own ancestor's compressed traces), never loading external pretrained weights. Reviewers may disagree; I pre-argued this inside the records.
- TEAM10C-15 will likely attract a "lookup-based" reviewer flag (payload readout at field peaks). The central mechanism (deposition/evaporation/diffusion field dynamics, ascent-based recall) is not table lookup, so I kept `["none"]` but stated the risk in `notes`.
- Population-based ideas (TEAM10C-11, -13, -19) multiply parameters honestly in `memory_hypothesis`; they tension with the 4 GB laptop end-goal. I did not shrink them to fake feasibility, per spec.
- The spec's "24 keys" vs 26 enumerated fields inconsistency: I emitted all 26; merge scripts should treat 26 as canonical.

## 7. Honest shortfalls

- Zero experiments; every claim is hypothesis-level. All `cheapest_falsification_test` entries are desktop-scale but unrun.
- Mathematical sketches are illustrative, not analyzed for stability/convergence (e.g., 01's field dynamics could oscillate; 19's market can monoculture — both stated as failure modes rather than resolved).
- TEAM10C-09 (circadian entrainment) is the weakest: the premise that input-stream periodicities carry usable entrainment signal in typical ML data is speculative → confidence `low`, admitted in `notes`.
- Biology→algorithm gaps remain in 03 (what exactly is the migration metric space) and 09 (periodogram estimation cost on long contexts); these are specified loosely and would need reviewer scrutiny.
- Type B count (2) is minimal by design; if reviewers want more components and fewer mechanisms, no swaps were held in reserve — the 18 Type A entries are the genuine output.

**File inventory written:** `agents_raw/team_10c.jsonl` (20 lines), this report. Nothing else modified.
