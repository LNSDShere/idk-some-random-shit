# HARDWARE_AND_SCALING_METRICS

**Document class:** Measurement protocol + hardware profile template (Task E of the Master Research Directive, Part 5).
**Created:** 2026-12-01, work unit `research_charter_20261201`.
**Binding rule:** the owner's laptop capabilities are **unknown** until §6 is executed on that machine. No document, memo or claim may state its CPU model, core count, clock, cache sizes, or memory bandwidth. All laptop-related numbers below are *fields to be measured*, never assumed.

---

## 1. The metric vector (measured for every training/eval run)

The directive's metric table is operationalized as follows (units fixed; counting methods fixed; both inherited from the Stage 2.6 accounting taxonomy, spec §E.3):

| Metric | Symbol | Unit | Method |
|---|---|---|---|
| Matrix operations | `mm_mac` | MACs/token (MAC = 1 multiply + 1 add) | exact count from op-counting instrumentation, category `mm_mac` |
| Total arithmetic | `total_ops` | ops/token (MACs + elementwise mul/add, div, nonlinearity, control) | exact count, categories `r1_mul_add`, `ew_mul_add`, `div`, `nonlin`, `ctl`, `rank1_add`, loss reductions |
| Actual wall-clock time | `t_wall` | s | `perf_counter` around train/eval phases, separately |
| Peak RAM | `peak_rss` | MB | OS resource measurement (`resource.getrusage` max RSS or `/proc` sampling), method declared per run |
| Memory traffic | `traffic` | KB/token | estimated from tensor shapes × dtype bytes × declared access pattern (labeled ESTIMATED), or measured via hardware counters when available (labeled MEASURED) |
| Parameters/state | `P` | count + bytes (dtype-declared) | static inventory + runtime persistent-state inventory (fast state, queues, snapshots counted) |
| Training throughput | `tps` | tokens/s | trained tokens / `t_wall_train` |
| Time to target quality | `ttq` | s (and tokens) | first eval row reaching the pre-declared target |
| Held-out performance | `q_held` | task metric (acc65, BPB, EM…) | frozen evaluation schedule, held-out split only |

**Reporting rule:** a row without its full vector is not a comparison row; it is a pilot row and is labeled as such.

## 2. Memory accounting details

1. **Persistent model footprint:** parameters + optimizer state + fast state + event queues + snapshots (all declared per system; EGC's VP snapshot bound in spec §E.2a is the existing precedent for declaring worst-case auxiliary memory).
2. **Transient training memory:** activation/trajectory storage measured or declared-by-formula; formula entries are labeled `[P-formula]`, measured entries `[P-emp]`.
3. **Peak RSS** is the binding number for the 4 GB question; it subsumes interpreter overhead — the overhead itself is measured once per environment and recorded in the run record.
4. **Memory traffic (DDR3):** estimated as bytes moved per token between DRAM and compute units using declared access patterns; on the target machine (§6) the estimate is calibrated against a measured bandwidth benchmark, and the calibration factor is reported with it.

## 3. Quality and generalization metrics

- Task metrics and their frozen ceilings come from `STAGE1_EXPERIMENTAL_PROTOCOL.md` §1–§3 (uniform chance, 3× chance, constant-symbol ceiling 0.125, clear marker 0.5 for the Copy-64 family; analytic ceilings declared per new task pre-run).
- Generalization: held-out splits only; unseen-combination instruments (E8) reported separately from in-distribution metrics; no single blended score.
- Reliability: variance across seeds (sd) and worst-seed value are reported next to means.

## 4. Scaling measurement method

1. **Scales:** at least two model scales (e.g., hidden 128→256, state ×2) and at least two task-horizon scales (e.g., delay 64→128, corpus ≤2 MB→≤10 MB).
2. **Scaling fit:** for each metric vs scale factor s, fit log(metric) = a + b·log(s) on measured points; report b with residuals; extrapolation beyond measured s is labeled "extrapolation, unvalidated" and visually distinct in any plot.
3. **Economics scaling:** the claimed advantage ratio (candidate/B) is re-computed at each scale; the Stage-1 claim requires the ratio to not regress beyond its fit's uncertainty (protocol E10).
4. **Data-scaling law:** quality vs tokens at fixed compute (Chinchilla-style trade curve at toy scale, cf. arXiv 2309.10668 for the compression-perspective connection) is measured once per surviving system on E9a.

## 5. Local-execution measurement protocol (Stage 3; defined now, executed only at Stage 3)

| # | Test | What is recorded |
|---|---|---|
| L1 | Offline startup | cold-start wall-clock from power-on state with networking disabled; success/failure |
| L2 | Local storage | on-disk bytes of model + all state; read time |
| L3 | Local inference | tokens/s on the fixed prompt suite; peak RSS |
| L4 | Memory compliance | peak RSS ≤ declared budget (4 GB minus OS allowance measured in §6) |
| L5 | Stability soak | ≥60 min continuous generation; errors, memory drift, thermal notes (owner-observed) |
| L6 | Sustained generation | tokens/s over the soak; degradation curve |
| L7 | Understanding/reasoning/retention | same independent task suite as Stage 2 frontier comparisons; raw scores |
| L8 | Disk-backed option (if used) | measured latency per access class (key lookup, stream read); practicality verdict |

**Separation rule restated:** L-tests = inference feasibility. A from-scratch *training* run on the laptop (its own logged run with the §1 vector on the laptop's §6 profile) is a separate deliverable. Neither implies the other.

## 6. Hardware profile template — owner's 4 GB DDR3 laptop

To be filled by the owner (or by a script the owner runs) **on the laptop**. Fields stay empty until measured; no value in this document is a claim about the laptop.

```
HARDWARE_PROFILE (owner laptop) — date of measurement: ________
Measured by: ________ (owner / script output attached)

[CPU]
  vendor / model string           : ________   (from lscpu or /proc/cpuinfo "model name")
  architecture                    : ________
  cores / threads                 : ________
  base clock                      : ________   (as reported)
  flags of interest               : ________   (e.g., AVX2 present? SSE4? report as-is)
  cache L1d/L1i/L2/L3             : ________   (lscpu --caches or sysfs)

[MEMORY]
  total physical RAM              : ________ MB (must be ~4096; record exact)
  OS-visible MemAvailable at boot : ________ MB (/proc/meminfo)
  OS + desktop allowance (measured idle RSS of system processes) : ________ MB
  usable budget for experiments   : ________ MB (derived: MemAvailable_idle − experiment guard)
  memory technology               : DDR3 (owner-declared; no bandwidth assumed)

[MEASURED PERFORMANCE BENCHMARKS — run on the laptop, results pasted verbatim]
  B1 scalar add loop (MB/s)       : ________   (script scripts/hw_probe.py section 1)
  B2 stream triad (MB/s)          : ________   (script scripts/hw_probe.py section 2)
  B3 numpy float64 GEMM (GFLOP/s) : ________   (d=512 matmul, 20 reps)
  B4 numpy float64 GEMV (GB/s)    : ________
  B5 python op overhead           : ________   (µs per 1e6 small ops)

[STORAGE]
  disk type / free space          : ________
  sequential read (MB/s)          : ________

[ENVIRONMENT]
  OS, Python, NumPy versions      : ________
  thermal/power notes (owner)     : ________
```

The probe script (`scripts/hw_probe.py`, to be written as its own work unit when approved) must be pure NumPy/stdlib, single-file, offline, and print machine-readable JSON so results can be attached to checkpoints unchanged.

**Filled example — NOT the laptop.** This session's build sandbox, recorded for provenance of the artifacts produced here (it is a cloud sandbox with 2 vCPU; the coincidence of ~4 GB RAM is noted and carries no laptop inference):

```
HARDWARE_PROFILE (build sandbox, NOT the target laptop) — 2026-12-01
  CPU: Intel(R) Xeon(R) Processor, x86_64, 2 threads; kernel 5.10.134-013.15.kangaroo.al8.x86_64
  MemTotal: 4,259,396 kB (~4.06 GB) — coincidental similarity to the target, NOT transferable
  Python 3.12.16; environment recorded in 99_evidence_20261201/environment_report.txt
```

## 7. Environment provenance per run (mandatory)

Every experimental run record carries: machine profile ID (sandbox profiles are labeled SANDBOX-*, the laptop is LAPTOP-* after §6 is executed), OS, Python/NumPy versions, process pinning notes, and the source SHA-256 of every code file used — the Stage 2.6 pilot's `expected_source_sha256` discipline (`f0157c0b…` bound to its run) is the standard all future runs inherit.

## 8. Units and honesty conventions

- MACs are multiply-accumulate pairs; FLOPs (2/MAC) are reported separately when claimed — never silently interchanged (the project's own history had a FLOPs double-count defect in Stage 2.5.1; the taxonomy now prevents it).
- ESTIMATED vs MEASURED labels are mandatory on traffic and RSS-derived quantities.
- No number may move between documents without its source (file + SHA-256 in the activity log).
- Wall-clock numbers are never averaged across different machines; cross-machine rows are forbidden in comparison tables.
