# STAGE1_EXPERIMENTAL_PROTOCOL

**Document class:** Experimental protocol (Task F of the Master Research Directive, Part 5).
**Created:** 2026-12-01, work unit `research_charter_20261201`.
**Status:** PRE-REGISTERED — thresholds, budgets, seeds and metrics below are fixed **before** any experiment runs. Post-hoc changes require an owner decision and a documented protocol revision. Execution of this protocol requires owner approval of this document (roadmap S1-P0 exit).

---

## 1. Pre-registration discipline

Every experiment below declares, before running: purpose, systems compared, data, budgets, seeds, metrics, **pass thresholds**, and **invalidation conditions**. Results may not redefine their own success. The frozen references of Stage 2.6 (spec v1.3.5 §G.4) are reused verbatim wherever the Copy-64 family or its derivatives appear:

- uniform-65 chance `acc65 = 0.015385`; 3× chance `0.046154`;
- **constant-symbol policy ceiling `0.125`** — values at or below are *not* evidence of delayed recall;
- **clear delayed-recall marker `0.5`**;
- baseline context: prototype GRU+BPTT Copy-64 0.127±0.006 acc65 (Stage 2.5.1, 3 seeds); Stage 2.6 pilot seed-1 band G1-B μ₃=0.129948 (single seed — pilot only, not a comparison result).

New tasks introduced below get their chance/trivial ceilings defined analytically in their own subsections, before any run.

## 2. Systems and baselines

- **B (baseline):** GRU+BPTT, spec v1.3.5 configuration semantics (two-layer GRU, H=128, frozen-leaf TBPTT, Adam, T_w=256) — retained from Stage 2.6 wherever the task matches. For new tasks the same cell/backbone is re-instantiated with only the task head/mask changed, and the change is documented.
- **C2:** fast-state model (TTT/DeltaNet-family instantiation; exact equations declared in its own spec before implementation).
- **C3:** predictive-coding/Z-IL recurrent instantiation.
- **C4:** equilibrium-propagation alternate (entered only if C3 fails its settling-stability gate).
- **C6/C7/C10:** component micro-benches (no full-system claims).
- **C8/C9:** declared cheap baselines for prediction tasks.
- **C1 (EGC):** excluded from scheduling entirely (owner decisions pending). It re-enters through this protocol's E-experiments unchanged when unblocked.

All systems on a given experiment share: identical data, identical token budget, identical evaluation schedule, identical held-out splits. Compute is compared under the equal-budget rule of §5.

## 3. Experiment ladder (ordered: smallest discriminating first)

### E0 — Correctness gate pattern (mandatory before any learning run of a new system)

The Stage 2.6 Gate-0 pattern is the project standard: **registered == executed == passed, refusals are failures, no silent skips**. Each new system ships an independent correctness reference (finite-difference or closed-form) for at least: forward values, one gradient class, one memory-accounting invariant, one operation-count invariant. No learning experiment may start until the system's E0 passes.

- **Invalidation:** any unverifiable count or gradient ⇒ system frozen until fixed.

### E1 — Higher-order sequence prediction (discriminates cheap learners from the baseline; cheap)

Task: generated k-th order Markov chains over 16 symbols, k ∈ {1, 2, 4}; train 60k tokens; test on held-out chains from the same generator with different seeds. Metric: next-symbol accuracy and BPB on held-out. Analytic ceilings: uniform 1/16 = 0.0625; empirical-transition table (computed from train data, declared per run) is the reference line.
- **Pass (learning):** held-out accuracy > empirical-transition line + 2 sd across 3 seeds.
- **Invalidates:** C8/C9 as more than baselines if they fail; any candidate that cannot beat a counted transition table at equal budget is flagged *P1-inadequate* and proceeds to E2 only to measure its failure curve.
- Seeds: 3. Budget: 60k tokens each.

### E2 — Memory task ladder (the primary discriminator: C2 vs C3 vs C1-family vs B)

Four sub-tasks, one codebase, growing horizon:
- **E2a Copy-64** (frozen definitions, spec v1.3.5): identical budget (120k tokens), T_w=256, seed set {1,2,3} (pilot's single seed is upgraded to 3 for all comparisons).
- **E2b Delayed recall, variable delay:** delayed recall with delay D ∈ {8, 16, 32, 64} interleaved within episodes; content uniform over 64 symbols; same trivial-policy ceilings as Copy-64. Metric: acc65 overall and per-delay bucket.
- **E2c Associative recall:** episodes present (key_i, value_i) pairs, i=1..12 (16 keys, 16 values, resampled), then query one presented key; output its value. Ceilings: uniform 1/16 = 0.0625; majority-value policy ceiling computed and declared from the generator (expected near 0.0625; fixed pre-run). **Pass (recall):** accuracy ≥ 0.5 (clear-marker discipline transplanted); **learning signal:** accuracy ≥ 0.25 (>4× uniform) on held-out episodes.
- **E2d Long-range dependency:** synthetic "count-then-emit" task — count occurrences of token X in a 256-token prefix, emit count category after a marker; horizon ≫ T_w-window credit. Metric: category accuracy; ceiling = majority-category (declared pre-run from generator statistics).
- **Invalidation conditions (pre-registered):**
  - C2 is invalidated *for the memory-role* if it cannot exceed 0.145 acc65 on E2a at 120k tokens with ≥3 seeds (i.e., constant-symbol 0.125 + ~3 sd of the prototype baseline) — the exact bar the prototype GRU+BPTT already cleared (0.127≈ceiling; Stage 2.6 pilot G1-B trend reported only).
  - C3 is invalidated if, to learn E2a at all, its K_infer ≥ 16 and its (wall-clock × peak-RAM) product exceeds B's at equal quality — the DDR3 trade must actually pay.
  - Any system scoring ≤0.125 on E2a/E2b is reported as *not demonstrating delayed recall* — no euphemisms.
- **Pass conditions:** any candidate reaching the clear marker (≥0.5) on E2a or E2b advances as the memory-capable line for E8–E10.

### E3 — Settling-cost economics for C3/C4 (runs only if E2 shows learning)

Measure K_infer ∈ {1,2,4,8,16,32} sweep on E2a: learning quality, wall-clock, peak RSS, memory traffic per token. Fit quality-vs-K and cost-vs-K curves.
- **Invalidates C3:** if no K yields (quality ≥ B − 0.05 BPB-equivalent on the same task) at (cost ≤ B). Otherwise produces the first measured PC-on-CPU cost curve (a deliverable regardless of outcome).

### E4 — Layer-local falsification (C5; cheap kill-or-corner)

Non-temporal adaptation only: supervised mapping with 2 hidden layers on synthetic data; FF/PEPITA vs BPTT at equal budget.
- **Invalidates C5 as a central mechanism** (expected): if no sequence formulation is proposed that beats E2's ceilings. C5 then remains a head/readout component candidate, recorded, not funded further.

### E5 — Associative-store capacity micro-bench (C6 component)

Store m ∈ {16, 64, 256, 1024} random (key,value) pairs at d=256 in a modern-Hopfield layer and an SDM-style store; measure one-step recall error vs m and under 10% corruption; compare learned vs random-projection encodings.
- **Invalidates C6 for Stage-1 core:** if random encodings ≥ learned encodings on held-out recall at equal memory (i.e., nothing to learn); if interference dominates at m ≥ 64. If it survives, C6 becomes the memory-subsystem proposal for the surviving full-system candidate.

### E6 — Constructive-training economics (C7 component)

Cascade-correlation-style growth vs fixed-size B on E1: parameters used, total arithmetic to target quality.
- **Outcome:** economics datapoint; invalidates C7 only as *whole-system* (expected) — greedy trapping documented.

### E7 — MDL / structure probe (C10 component)

Sequitur-style incremental grammar induction on the E1 streams and on a 1 MB text sample: report description-length savings and rule counts (learned, not hand-written). **Purpose:** (a) structure-discovery component evidence; (b) an MDL yardstick for later "knowledge per stored bit" claims. No mechanism claims.

### E8 — Compositional generalization (only for E2 survivors)

Two instruments, tiny and controlled:
- **E8a SCAN-like split:** 20 commands, 4 primitives, held-out composition split (SCAN construction, Lake & Baroni 2018); metric: exact-match on held-out compositions; ceiling: 0 by construction (no chance line — report absolute).
- **E8b Group-composition task:** functions as group elements (Z_12 ⋉ Z_12 analog, following the Chomsky-ladder methodology of arXiv 2207.02098 scaled down); train on all pairs (g₁, g₂) with g₁ from a restricted set, test on held-out compositions; systematicity quantified.
- **Invalidates:** a survivor that wins E2 by memorization will fail E8a/E8b at held-out composition — this is the designed "benchmark-memorization trap"; both instruments are new constructions the systems have never seen.

### E9 — Small language models (after E2/E8 survivors exist)

- **E9a char-level LM** on a ≤2 MB corpus (e.g., tiny Shakespeare held-out tail per the frozen Stage 2.5.1 vocabulary policy A): metrics BPB on held-out tail; baselines: uniform, empirical-transition, and B at equal budget.
- **E9b word/subword-level** on ≤10 MB after E9a.
- **Pass (capability):** survivor's BPB within 0.15 of B's at equal budget. **Pass (efficiency claim):** full §5 accounting table with advantage ≥ 1.5× on *any single* metric (arithmetic, RAM, or traffic) at quality within 0.15 BPB, ≥3 seeds. Smaller ratios are reported honestly as "no advantage demonstrated".

### E10 — Scale-up replication (Stage-1 exit evidence)

Best surviving system re-run at ≥2 scales (e.g., E2a@H=256/state×2; E9a@2× budget; E8b@larger groups). The claimed advantage (per metric) is re-measured; a fitted scaling model (log-log fit, reported with residuals) is delivered.
- **Invalidates the Stage-1 claim for that system:** advantage inverts or vanishes with fit showing ≥2× regression at the larger scale.

## 4. Runs, seeds, reporting

- Seeds: {1, 2, 3} minimum for every comparison row; mean ± sd reported; single-seed rows are marked "pilot — not a comparison".
- Every run logs the §5 metric vector; every experiment group ends in a checkpoint ZIP with raw JSONs + aggregator output + environment record (the Stage 2.6 pilot JSON schema is the template).
- Negative results are reported with the same structure as positives and preserved.

## 5. Equal-budget accounting rule (binding)

Primary comparison axis: **equal trained tokens and equal data**; compute compared by the full vector (mm-MACs, total arithmetic, wall-clock, peak RSS, memory traffic, persistent state). A candidate may additionally declare a *compute-matched* variant (cap total arithmetic at B's) — if both axes are run, both are reported; **never a single-metric claim**. Wall-clock is always reported even when the claim is arithmetic-based. Memory traffic is estimated by the declared method from the spec's accounting taxonomy (mm_mac, elementwise, control classes) and labeled as *estimated* unless measured by hardware counters.

## 6. Stage-1 pass-condition checklist (the ten gate items, mapped to evidence)

| # | Condition | Evidence source |
|---|---|---|
| 1 | Mathematical specification | candidate's spec document (pre-implementation) |
| 2 | Reproducible implementation | repo + seeds + environment records |
| 3 | Independent correctness tests | E0 gate report |
| 4 | Evidence of learning | E1/E2 pass thresholds cleared |
| 5 | Evidence of generalization | held-out splits + E8 |
| 6 | Compute-economics improvement at comparable quality | E9/E3 accounting tables |
| 7 | Improvement persists with complexity | E10 |
| 8 | Measured RAM and runtime | §5 vector in every run record |
| 9 | Scaling model from measurements | E10 fit |
| 10 | Credible scale-up explanation | written analysis in the Stage-1 report, reviewed |

All ten must hold for the Stage-1 exit; partial passes are reported as partial.

## 7. What this protocol deliberately does not do

- It does not schedule any EGC run (blocked; O-items pending).
- It does not pre-judge C2/C3/C4 as winners; their invalidation conditions are explicit above.
- It does not permit threshold changes after results are seen; a failed threshold may be re-negotiated only by an owner-approved protocol revision that preserves the original result row untouched.
- It does not use development-sandbox wall-clock for any hardware claim beyond "measured on the sandbox machine" (sandbox environment recorded per run; the laptop template in HARDWARE_AND_SCALING_METRICS.md §6 is the only laptop evidence path).
