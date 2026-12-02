# THREE_STAGE_ROADMAP

**Document class:** Roadmap (Task E of the Master Research Directive, Part 5).
**Created:** 2026-12-01, work unit `research_charter_20261201`.
**Parent:** `00_research_charter/MASTER_RESEARCH_MISSION.md` (§4 defines the stages; this document makes them operational).
**Status:** ACTIVE. Nothing here authorizes execution of blocked work: Stage 1 experiments start only after the owner approves this roadmap; EGC-only decisions (O-1, O-2, O-3, O-6, O-9, O-11) remain pending; frozen spec v1.3.5 is untouched.

---

## 0. Roadmap logic

The three stages are gated, sequential, and independently falsifiable:

- **Stage 1** asks *whether a different learning mechanism is worth building at all* (foundation).
- **Stage 2** asks *whether that foundation can carry real capabilities* (milestones).
- **Stage 3** asks *whether the result fits the owner's 4 GB DDR3 CPU-only laptop, offline* (deployment).

A stage may be entered only when its predecessor's exit gate is passed **and** the owner has approved the entry. No stage claims results of the next. Training feasibility and inference feasibility are always reported as separate quantities.

Current verified position on this map: **top of Stage 1** — no candidate mechanism has yet been validated; the project owns one specified-but-unimplemented candidate (EGC on the GRU backbone, spec v1.3.5) and one working conventional baseline (GRU+BPTT, Gate 0 PASS 30/30, Copy-64 pilot band G1-B).

---

## 1. STAGE 1 — Discover a reliable computational foundation

### 1.1 Objective

Establish, experimentally, whether a learning mechanism exists that improves the compute economics of learning at comparable quality — first on small models, then under scale-up. This is a *discovery and falsification* stage, not a capability stage.

### 1.2 Sub-phases

| Phase | Work | Exit criterion | Owner decision needed |
|---|---|---|---|
| S1-P0 | Ratify this charter, roadmap, review, candidate comparison, protocol, metrics (the present work unit) | Owner + reviewer sign-off on documents | Yes — approval of roadmap and protocol thresholds |
| S1-P1 | Discriminating micro-experiments (protocol §3 "Experiments E1–E4"): smallest runs that separate candidate mechanisms | At least one candidate survives its own falsification gate on the memory task ladder | Thresholds are pre-registered; no mid-run decisions |
| S1-P2 | Learning-capability runs for surviving candidates on the full task ladder (prediction, memory, composition, language) with matched GRU+BPTT baselines | Held-out learning above trivial-policy ceiling, ≥3 seeds, full accounting tables | Yes — before expanding compute budgets |
| S1-P3 | Compute-economics comparison at matched budgets (equal data, tokens, accounted compute) | Full-accounting table showing advantage at comparable quality, or rejection | Yes — before scale-up |
| S1-P4 | Scale-up replication (≥2 larger model/task scales; e.g., H=128→256, task ladder deepened) | Advantage persists; scaling model fitted and reported | Yes — Stage 1 exit and Stage 2 entry |

### 1.3 Stage 1 pass conditions

Exactly the ten conditions in `MASTER_RESEARCH_MISSION.md` §4 (repeated in the protocol §6 as a checklist). All ten are required; partial passes are reported as partial.

### 1.4 Stage 1 failure handling

- Any candidate failing its pre-registered invalidation condition is recorded as a **negative result** (kept, documented, cited) and does not consume further budget.
- If **all** candidates fail, Stage 1 reports that honestly with the strongest measured reasons, and the mission returns to S1-P0 with either new candidates or a revised (owner-approved) mission. A null result is a legitimate outcome; manufacturing a winner is not.

### 1.5 Standing constraint

The GRU+BPTT system remains the conventional baseline: spec v1.3.5, `egc_nn260.py` (SHA `f0157c0b…`), Gate 0 PASS 30/30, pilot seed-1 G1-B (μ₃ = 0.129948). Task references (uniform-65 chance 0.015385; 3× chance 0.046154; constant-symbol 0.125; clear marker 0.5) are frozen and reused everywhere Copy-64 or its derivatives appear.

---

## 2. STAGE 2 — Build intelligence through milestones

**Entry precondition:** Stage 1 exit gate passed (all ten conditions) AND owner approval of the entry AND a chosen foundation mechanism.

### 2.1 The milestone ladder

Each milestone has: written specification → defined dataset → training requirements → independent evaluation → quantitative acceptance criteria → failure analysis → verified checkpoint ZIP. Skipping is prohibited regardless of how impressive partial results look.

| M | Name | Capability target (examples of acceptance evidence) | Illustrative held-out evaluation instruments |
|---|---|---|---|
| M1 | Language foundations | Vocabulary acquisition, grammar, sentence structure, next-token prediction, basic semantics | Char-level and word/subword-level LMs on held-out corpora; bits-per-byte vs declared baselines (uniform, empirical-transition) |
| M2 | Conceptual learning | Abstract concepts, relations, contextual representations, transfer between domains | Held-out relational probes; transfer from trained to untrained concept pairs; systematic-combination tests (SCAN-style: Lake & Baroni 2018, arXiv 1711.00350) |
| M3 | Reasoning | Multi-step reasoning, mathematical problem-solving, logical consistency, causal understanding, novel problems | Multi-step synthetic task families; arithmetic/logic sets with held-out composition lengths (Chomsky-hierarchy ladder: Delétang et al. 2022, arXiv 2207.02098) |
| M4 | Memory and learning | Long-context retention, cross-context integration, continual learning, anti-forgetting, consolidation | Copy/delayed-recall/associative-recall ladder at growing lengths; continual-learning A/B/W metrics with explicit forgetting measurement |
| M5 | General capabilities | Science, mathematics, programming, reading comprehension, complex instructions, multi-domain reasoning | Curated from-scratch training corpora with held-out splits; separate score per capability |
| M6 | Frontier capability development | Advanced reasoning, complex coding, broad knowledge, reliable instruction following, strong generalization on unfamiliar tasks | The independent task suite defined for frontier comparisons (same suite reused in Stage 3) |

### 2.2 Data research track (parallel to M1–M6)

Research questions carried as first-class experiments, each with its own accounting: data quality scoring, information density (bits/target), diversity/coverage measures, curriculum ordering effects, deduplication effects, synthetic-data limits, and generalization-vs-memorization diagnostics (grokking-style held-out probes; Power et al. 2022, arXiv 2201.02177). Goal: maximize useful learning per unit of training information, measured in tokens-per-quality-point at fixed compute.

### 2.3 Stage 2 acceptance

- A milestone advances only on **held-out** capability improvement meeting its pre-declared quantitative criterion.
- Separate scores maintained for reasoning, language, memory, coding, generalization, reliability.
- Compute economics re-measured at every rung (protocol §5 metrics); a capability gain that arrives with an unaccounted compute blow-up fails the milestone's efficiency clause.
- No Stage 2 claim ever doubles as a Stage 3 feasibility claim.

---

## 3. STAGE 3 — Run the result entirely on the owner's laptop

**Entry precondition:** Stage 2 exit (frontier-comparable capability on the independent suite, per owner approval) AND owner approval of the entry.

### 3.1 Binding constraints

4 GB DDR3 RAM; CPU-only; no GPU; no cloud; no external API; no external retrieval; no internet at runtime. Disk-backed storage is permitted as an *investigated option* only with measured latency and practicality reported.

### 3.2 Required demonstrations (all measured, never asserted)

1. Offline startup; 2. Local model storage; 3. Local inference; 4. Memory usage within budget (measured peak RSS); 5. Stable execution (long-run soak test); 6. Sustained response generation (tokens/s sustained over N minutes); 7. Language understanding; 8. Multi-step reasoning; 9. Long-term knowledge retention; 10. Useful general-purpose performance — all scored on the **same independent task suite** used for frontier comparisons in Stage 2.

### 3.3 The separation rule

- **Training feasibility:** was the model trained from scratch on the laptop? Requires a complete logged training run on the target machine.
- **Inference feasibility:** does the trained model run acceptably on the laptop? Requires the soak tests above.
- Both are documented separately in the final Stage 3 report. A laptop-trained model and a laptop-executed model are different deliverables; neither implies the other.

### 3.4 Hardware truth discipline

Before any Stage 3 claim, the owner executes the hardware measurement template (`HARDWARE_AND_SCALING_METRICS.md` §6) on the actual machine; CPU model, cores, memory bandwidth and cache behavior are recorded from the machine, never assumed. Development sandbox results are never cited as laptop performance.

---

## 4. Cross-stage artifact flow

| Artifact | Produced in | Consumed in |
|---|---|---|
| Frozen references and reference taxonomy (chance, constant-symbol, clear marker) | Stage 2.6 spec (frozen) | All stages, all tasks of the same family |
| GRU+BPTT baseline + Gate 0 harness pattern (registered/executed/passed, no silent skips) | Stage 2.6 (frozen) | Stage 1 candidate gates (pattern reused for every mechanism) |
| Full-accounting metric set (protocol §5) | This roadmap work unit | Every experiment from S1-P1 onward |
| Hardware template | This roadmap work unit | Stage 3 (mandatory), later Stage 1 wall-clock context (optional) |
| Candidate comparison table | This roadmap work unit | Stage 1 candidate selection; updated at every S1 phase |
| Negative results (Stage 2.5/2.5.1; any future failures) | Past and future work units | Candidate rejection rationale; baseline calibration |

## 5. Decision dependency map (owner items)

| Roadmap point | Depends on | Status |
|---|---|---|
| Start of S1-P1 experiments | Owner approval of this roadmap + protocol thresholds | Pending (this work unit delivers the documents) |
| Any EGC implementation | O-1, O-2, O-3, O-9, O-11 confirmations | Pending — do not implement |
| EGC §D.8 threshold/histogram formulas | O-6 — exact-formula document + owner approval | Pending — HOLD |
| Stage 2 entry | Stage 1 pass conditions met + owner approval | Blocked by Stage 1 |
| Stage 3 entry | Stage 2 exit + owner approval + hardware template executed on the laptop | Blocked by Stage 2 |

## 6. What this roadmap explicitly does NOT promise

- It does not claim any mechanism will pass Stage 1.
- It does not promise frontier capability, laptop training, or laptop inference.
- It does not authorize EGC implementation, frozen-spec modification, or Stage 2/3 work.
- It does not treat the 2026-12-01 directive as approval of previously blocked items; the directive authorizes mission planning, and this roadmap is that planning.
