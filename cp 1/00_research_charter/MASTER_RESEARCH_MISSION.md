# MASTER_RESEARCH_MISSION — The Low-Compute Intelligence Project

**Document class:** Research charter (top-level project direction).
**Created:** 2026-12-01, work unit `research_charter_20261201`.
**Author:** GLM (collaborator), under the owner's Master Research Directive of 2026-12-01.
**Status:** ACTIVE charter. Governs all future work units. Does not supersede or modify any frozen artifact (see §9).
**Repository:** https://github.com/LNSDShere/randomseet — HEAD verified this session: `b5a72435581eaafb4420d5d8a6edfa3c31bdc1e2`.

---

## §1 Why this project exists

Conventional learning — gradient descent on differentiable parameterized networks — carries a fixed computational tax at every scale: dense matrix arithmetic on every token, global credit assignment (backpropagation through time) that stores entire activation trajectories, and optimizer overhead that at small scale can exceed the forward pass (Research Memo 01 §1.1 measured forward = 11.8% of GRU+BPTT+Adam training cost at d=128; Adam elementwise updates were 64% of that system's training cost).

The owner's laptop — 4 GB DDR3, CPU-only, no GPU, no cloud — cannot train or host a frontier-scale model built this way, and no amount of engineering on the *existing* recipe changes that by the required orders of magnitude. Research Memo 01 §1.1 states the honest bound: a mechanism that only removes the backward pass saves at most ~2–3× at fixed quality; order-of-magnitude claims must come from a combination of backward-pass elimination, optimizer elimination, event-gated parameter touching, better convergence per data pass, and better representation per operation — *if* such a combination exists. The same memo records the memory-side asymmetry that motivates the search: BPTT activation storage grows as O(T·L·H) (≈16 GB at d=4096, L=80, T=2048) while streaming mechanisms need O(P) — **memory, not FLOPs, is where order-of-magnitude claims are defensible**.

Therefore the project's purpose is **discovery, not engineering**: find out whether a *different mechanism of learning* — not a compressed or cleverly scheduled version of the current one — can make acquiring, retaining, organizing and applying knowledge dramatically cheaper in computation and memory, and whether that mechanism scales far enough to matter.

The intended end state is stated in the directive and preserved here verbatim as an *aspiration*, not a claim:

> A model with capability comparable to frontier assistants, trained and run entirely offline on the owner's 4 GB DDR3 CPU-only laptop, with no pretrained weights, no external APIs, no external retrieval, and no runtime internet.

Nothing in this charter asserts this is achievable. Stage 1 exists precisely to find out.

## §2 The fundamental research question

> Can the *mechanism* of learning itself — not the architecture, not the inference engine, not the compression of an existing model — be redesigned so that acquiring, retaining, organizing and applying knowledge requires dramatically less computation and memory than conventional neural-network training?

Three boundary conditions delimit the question:

1. **Not compression of an existing model.** Quantizing, pruning, distilling, or otherwise shrinking a pretrained Transformer changes inference economics, not learning economics. The final system must learn from scratch (no pretrained weights of any kind).
2. **Not retrieval.** External lookup, search, or memory services may not substitute for learned knowledge. Learned internal state is the substrate.
3. **Not hand-written rules.** Symbolic rules may appear only as *learned* structures if the mechanism itself discovers them; no rule engine encodes knowledge the learning system should have acquired.

Existing mathematics and prior art are legitimate **components** (attention is prior art; the delta-rule is prior art; Adam is a component). What must be explicitly defined, justified and experimentally demonstrated is the **central learning mechanism** and its claimed advantage.

## §3 The computational assumptions under challenge

Every candidate mechanism must identify which of these standing assumptions of the conventional recipe it attacks, and why the attack could survive scaling (Research Memo 01 §1.1; Stage 2.6 spec §E.3; Stage 2.5.1 measured tables):

| # | Assumption | Question to ask | Where the cost is measured |
|---|---|---|---|
| A1 | Every token triggers a full dense forward pass | Must adaptation be synchronous and dense, or can it be event-driven and sparse? | forward mm_mac/token |
| A2 | Credit assignment requires a global backward pass over a stored trajectory | Is trajectory storage necessary, or is local/forward-time/iterative credit sufficient? | backward mm_mac/token, O(T·L·H) activation memory |
| A3 | Parameters are the memory | Must knowledge live in slow-to-write dense weight matrices, or in a cheaper fast state? | parameter bytes, write cost |
| A4 | Optimizer state is a fixed per-parameter tax | Can updates be applied without per-parameter moment accumulators, or only where events demand? | update elementwise ops/token |
| A5 | Learning happens only during a training phase | Can useful learning continue at test time inside the forward pass? | test-time adaptation cost |
| A6 | Every training example is revisited many times | Is multi-epoch revisitation necessary, or can one-pass learning be exact enough? | total arithmetic per quality level |
| A7 | Representation is dense and float-wide | Must all state be float32/64 dense, or can superposition/quantized/structured state carry the same information? | memory traffic, RAM |
| A8 | Structure is fixed before training | Can the network build its own structure (grow, consolidate, prune) instead of paying for a fixed worst-case shape? | wasted compute, parameter efficiency |

A candidate that does not clearly name its attacked assumptions is not a candidate; it is a rename. (Novelty discipline: Research Memo 07 §7 — a new name for an existing algorithm is not a new mechanism.)

## §4 The three stages

The mission has exactly three stages. They are separated in planning, experiments, evaluation and reporting. Detailed roadmaps live in `THREE_STAGE_ROADMAP.md`; the definitions here are binding.

### Stage 1 — Discover a reliable computational foundation

**Objective:** solve the *computational economics of learning*, not build a frontier model.

Requirements: every proposed mechanism gets explicit mathematics, a declared learning objective, a complete update procedure, memory and computational complexity, stability analysis, known weaknesses, a falsifiable hypothesis, a reproducible implementation, and independent matched baselines (the frozen GRU+BPTT system of Stage 2.6 is retained wherever applicable). Test small first. Measure separately: matrix operations, total arithmetic, wall-clock, peak RAM, memory traffic, persistent parameters/state, training throughput, time-to-target quality, and held-out performance. Never claim speedup with incomplete accounting; never claim improvement without comparable quality (Stage 2.5's own history is the cautionary example: EGC measured 0.358× MACs but lost on every quality metric — Research Memo 07 §6).

**Pass conditions (all ten required):**
1. A mathematically specified learning mechanism.
2. A reproducible implementation.
3. Independent correctness tests (finite-difference/analytic references where applicable).
4. Evidence of actual learning (above the task's declared trivial-policy ceiling, per the frozen reference taxonomy: uniform-chance, 3× chance, constant-symbol policy, clear marker — spec v1.3.5 §G.4).
5. Evidence of generalization (held-out data, unseen combinations).
6. Evidence of compute-economics improvement at comparable quality (full accounting table, ≥3 seeds).
7. Evidence the improvement persists as model and task complexity increase.
8. Measured RAM and runtime requirements.
9. A scaling model supported by measurements, not extrapolated by hope.
10. A credible mechanistic explanation of why the foundation could support substantially larger systems.

**Failure conditions (any one ends the mechanism's candidacy):** cannot learn the Stage-1 task ladder at matched budgets; its advantage exists only at one scale and inverts at the next; its accounting omits a cost class; its implementation cannot be made reproducible; or its claimed novelty collapses into renamed prior art *and* that prior art is already known to fail the same tasks (documented, then rejected with citation).

### Stage 2 — Build intelligence through milestones

**Objective:** grow the validated foundation into increasingly capable general intelligence through an explicit milestone ladder (language foundations → conceptual learning → reasoning → memory and continual learning → general capabilities → frontier capability development). Every milestone has a written specification, a defined dataset, training requirements, independent evaluation, quantitative acceptance criteria, failure analysis, and a verified checkpoint ZIP. Training remains from scratch. Data quality, density, diversity, curriculum, deduplication and coverage become first-class research constraints, with compute economics re-measured at every rung. Advancement requires held-out capability improvement, never impressive demonstrations. Scores are kept separately for reasoning, language, memory, coding, generalization and reliability.

### Stage 3 — Run the result entirely on the owner's laptop

**Objective:** a locally usable general-purpose model on 4 GB DDR3, CPU-only, offline, no API, no retrieval, no internet at runtime. Demonstrate offline startup, local storage and inference, bounded memory, stable sustained generation, language understanding, multi-step reasoning, long-term retention, and useful general-purpose performance — measured against the same independent task suite used for frontier comparisons, with actual numbers. Disk-backed storage may be investigated only with measured latency. **Training feasibility and inference feasibility are reported separately at all times.** A model that runs on the laptop but cannot be *trained* there is a Stage 3 inference result, not a solved objective.

## §5 Hardware constraints (binding on all stages)

- Target (Stage 3 only): the owner's 4 GB DDR3 CPU-only laptop. **Its CPU model, core count, cache hierarchy and memory bandwidth are NOT known to this project and must never be invented** — the measurement template in `HARDWARE_AND_SCALING_METRICS.md` must be executed on the machine before any Stage 3 claim.
- Development machines (including this sandbox) are NOT the target; no laptop feasibility claim may cite them (continuity rule already in force: the Stage 2.6 pilot summary explicitly notes the sandbox is not the target, spec §G.7).
- Interim experimental constraint inherited from Stage 2.5/2.6: NumPy-class CPU dependencies, single machine, exact operation counting, memory accounting by declared method.

## §6 Scientific standards (binding)

1. **Four distinctions, always reported separately** (master context §2): correct mathematics ≠ correct implementation ≠ demonstrated learning ≠ demonstrated efficiency. Passing one never licenses claiming the next.
2. **Pre-registration.** Thresholds, budgets, seeds and metrics are fixed before runs; results are never used to redefine their own success.
3. **Full accounting.** Every efficiency claim carries: matrix ops, total arithmetic, wall-clock, peak RAM, memory traffic, parameters/state, throughput, time-to-target, held-out quality. Wall-clock and traffic are never dropped.
4. **Multiple seeds, held-out evaluation, matched baselines.** Equal data, equal token budgets, equal or explicitly accounted compute. The GRU+BPTT Stage 2.6 system (spec v1.3.5, Gate 0 PASS 30/30, pilot G1-B) is the retained conventional baseline wherever the task definition applies.
5. **Preservation.** Historical evidence, negative results, frozen specifications and earlier checkpoints are preserved byte-for-byte. Negative results are first-class deliverables.
6. **Novelty discipline.** No mechanism is called novel without a documented prior-art search (memo 07 §7 model: name the exact overlap, then claim only what remains). The architecture comparison table in `CANDIDATE_MECHANISMS_COMPARISON.md` is the living record.
7. **No manufactured success.** Benchmarks are never tuned to the mechanism; memorizing benchmark answers is not evidence; a mechanism that cannot learn the task is reported as failing, not as efficient.
8. **Checkpoint protocol.** Every completed work unit ends in a verified ZIP checkpoint per Part 6 of the directive (dated directory, manifest with self-exclusion, integrity test, fresh-extraction verification, full report). `WIP`/`INCOMPLETE` marks for unfinished units. Never overwrite prior checkpoints.
9. **Owner decisions.** Unresolved owner decisions (O-1, O-2, O-3, O-6, O-9, O-11) remain pending; this charter does not approve or execute any of them. The directive authorizes the broader mission and this planning work unit; it does **not** authorize altering frozen specifications or executing previously blocked EGC work.

## §7 How EGC fits the broader mission

EGC (Event-Gated Consolidation) is **retained as one candidate among several**, not as the presumed answer:

- It is a *hypothesis* with a mechanism that attacks A1/A2/A4 (event-gated touching, delayed local updates, no global backward pass). Its Stage 2.5/2.5.1 empirical record is negative on quality at equal budgets (Copy-64 near uniform chance 0.015–0.017 acc65; NTP and Shakespeare losses above BPTT's; memo 07 §6: "at 0.358× MACs, EGC is worse on every quality metric measured").
- Its Stage 2.6 GRU formulation (spec §D: statistical surprise gating, version-pinned exactness via emission snapshots, credit-span analysis K_min=65) is mathematically specified but **unimplemented**; EGC-A and EGC-VP have no Stage 2.6 implementation, no correctness gate pass, and no learning-capability result.
- Its remaining novelty candidates are narrow (memo 07 §7): (a) statistical gating on the tail quantile of normalized surprise with a per-channel budget, (b) version-pinned exactness for lag-k local updates with measured copy-on-write cost, (c) end-to-end accounting discipline. These are variations with measurable cost/benefit, not a new learning paradigm.
- The broader mission therefore compares EGC against mechanisms with stronger external evidence (test-time-trained state models, predictive-coding family, forward-forward family, associative-memory cores; see `CANDIDATE_MECHANISMS_COMPARISON.md`) under the same falsification protocol, on the same task ladder, against the same baselines. EGC is protected from premature dismissal *and* from premature adoption: no EGC implementation or experiment is started while O-1/O-2/O-3/O-6/O-9/O-11 remain pending and O-6 remains on HOLD pending the exact-formula document and owner approval.

## §8 What counts as evidence of success

| Claim | Minimum admissible evidence |
|---|---|
| "The mechanism learns" | Held-out metric above the declared trivial-policy ceiling for the task, ≥3 seeds, frozen references (e.g., Copy-64: constant-symbol 0.125, clear marker 0.5) |
| "It generalizes" | Held-out/unseen-combination performance with pre-declared split, no benchmark-tuning |
| "It is more compute-economical" | Full-accounting table vs matched baseline at equal or explicitly accounted compute, equal data/tokens, comparable quality, ≥3 seeds, wall-clock and RAM included |
| "The advantage scales" | Same advantage re-measured at ≥2 larger model/task scales, with a fitted scaling model and its fit quality |
| "It is novel" | Prior-art table entry naming the closest work and the exact residual difference |
| "It runs on the laptop" | Measurement on the owner's machine from the hardware template; wall-clock, RAM, stability; never a sandbox claim |
| "It is trained on the laptop" | A complete from-scratch training run on the owner's machine, logged; separate from inference feasibility |

Anything less is hypothesis, recorded as hypothesis.

## §9 Frozen artifacts this charter must not touch

Spec `stage26_gru_spec_v1.3.5_revised.md` (SHA-256 `d931d3a16a68f1ea…`, full hash verified in this session; see CURRENT_PROJECT_STATE.md), the GRU+BPTT implementation (`egc_nn260.py`, SHA-256 `f0157c0b…`), BPTT Gate 0 evidence, the Copy-64 pilot evidence, all Stage 2.5/2.5.1 archives and memos, all change logs, and all nine preserved checkpoint ZIPs in the repository root. This charter adds direction; it modifies nothing frozen.

## §10 Deliverable map of this work unit

1. `00_research_charter/MASTER_RESEARCH_MISSION.md` — this charter.
2. `00_research_charter/THREE_STAGE_ROADMAP.md` — stage/milestone structure with acceptance gates.
3. `00_research_charter/COMPUTATIONAL_FOUNDATIONS_REVIEW.md` — prior-art review of the mathematical landscape (Task C), including negative findings.
4. `00_research_charter/CANDIDATE_MECHANISMS_COMPARISON.md` — candidate shortlist with decision criteria (Task D); EGC is one candidate.
5. `00_research_charter/STAGE1_EXPERIMENTAL_PROTOCOL.md` — ordered experiments, pre-registered thresholds, invalidation criteria (Task F).
6. `00_research_charter/HARDWARE_AND_SCALING_METRICS.md` — measurement protocol, metrics, laptop hardware template (Task E).
7. `CURRENT_PROJECT_STATE.md` — Task A state reconstruction and audit.
8. `README.md`, `ACTIVITY_LOG.md` — root orientation and chronological log.
9. Checkpoint ZIP `research_charter_checkpoint_20261201.zip` — verified per protocol, plus evidence directory `99_evidence_20261201/`.

This is a research-and-planning work unit. It contains no new learning mechanism, no new implementation, and no experimental run.
