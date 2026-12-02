# TEAM-07 REPORT — Information-theoretic Learning (primary_category = 7)

**Task ID:** TASK-5C2 | **Agent:** TEAM-07 (report pass) | **Source file:** `agents_raw/team_07.jsonl`

---

## 0. Authorship note (mandatory honesty statement)

The TEAM-07 idea file `agents_raw/team_07.jsonl` was **completed and concatenated by an earlier session that crashed before it could write its report**. I (the current TEAM-07 report pass) **did not author these 48 ideas**. This report is therefore an **honest content-based analysis** of the file as it stands: I read the full JSONL, re-validated its structure, and derived every claim below from the file's own contents (fields, notes, and self-flagged duplicate risks written by the original author session). I make no claims about the original author's intentions beyond what the file records.

---

## 1. Validation re-check (content-based pass)

Re-ran structural validation independently on the final file:

| Check | Result |
|---|---|
| Lines parse as JSON | 48/48, zero errors |
| All 24 schema keys present & non-empty | 48/48 |
| `prov_id` sequence TEAM07-01..48, in order | ✔ exact match |
| `name` uniqueness | ✔ no duplicate names |
| `mathematical_sketch` contains explicit symbols | ✔ 48/48 pass regex check (=, <-, argmin, etc.) |
| `knowledge_acquisition` / `retention` concreteness (≥5 words) | ✔ 48/48 pass |
| Placeholder text (TODO/TBD/XXX/"to be filled") | ✔ none found |
| `status` | candidate × 48 (no incomplete/rejected) |
| `exclusion_flags` | `["none"]` × 48 (no self-declared exclusions) |

The file passed the spec's mechanical gates at merge time.

---

## 2. Counts and confidence distribution

- **Total ideas: 48** (prov_ids TEAM07-01 … TEAM07-48)
- **Type A (mechanism hypotheses): 42 (87.5%)** — exceeds the ≥75% Type A gate
- **Type B (supporting components): 6** — TEAM07-26 (Fisher estimator), 28 (entropy trust region), 39 (information-mass particles), 45 (structure-function selector), 46 (bottleneck write gate), 47 (bottleneck-gated attention)
- **primary_category: 7 for all 48** (Information-theoretic learning); wide `secondary_tags` spread (≈100 distinct tags)

**Confidence distribution (subjective research confidence, per spec — not experimental evidence):**

| confidence | count | ids |
|---|---|---|
| high | 0 | — |
| medium-high | 0 | — |
| medium | 16 | 01, 03, 10, 11, 12, 14, 19, 20, 23, 24, 25, 26, 27, 38, 40, 41 |
| medium-low | 22 | 02, 04, 05, 06, 09, 13, 16, 18, 21, 22, 29, 30, 31, 32, 33, 39, 42, 43, 44, 46, 47, 48 |
| low | 10 | 07, 08, 15, 17, 28, 34, 35, 36, 37, 45 |

(Both sets verified programmatically; 16 medium + 22 medium-low + 10 low = 48.)

**Observation:** the author session used a deliberately conservative ceiling — **zero entries at high or medium-high**. This is consistent with the honesty rules (information-theoretic learning rules are largely unproven as acquisition mechanisms) but means the registry should not interpret "medium" as strong endorsement. All 48 are `candidate` status with no self-rejections; whether any should be downgraded to `incomplete`/`rejected` is left to reviewers.

---

## 3. Coverage map — which information-theoretic sub-themes got how many ideas

Assigning each idea to exactly one dominant sub-theme (48 total):

| # | Sub-theme | Ideas | Count |
|---|---|---|---|
| 1 | **Bottleneck variants & channel-capacity economics** (non-variational IB modules, DPI-sufficiency pursuit, per-edge capacity contracts, VoI gating, do-calculus pruning, saturation stopping, online Blahut-Arimoto, learner-as-channel duality) | 01, 02, 03, 04, 05, 18, 19, 43 | **8** |
| 2 | **MDL / compression / codelength economics** (codelength curriculum, MDL structure growth, two-part bit budgets, prequential-only training, code→weight crystallization, multi-task codelength equalization, guessing-order acquisition) | 10, 12, 13, 14, 15, 38, 44 | **7** |
| 3 | **Surprise / EIG scheduling & update gating** (typical-set gating, BALD-style EIG scheduler, realized-gain compute reinvestment, Bayesian-surprise-only updates) | 11, 23, 24, 25 | **4** |
| 4 | **Rate-distortion & learned distortion** (learned-distortion RD, counterfactual-probe distortion discovery, successive-refinement code curriculum) | 20, 21, 40 | **3** |
| 5 | **Cross-entropy-free objectives** (Csiszar I-projection steps, information-radius centering, growing-constraint max-ent) | 36, 37, 41 | **3** |
| 6 | **Algorithmic information & compression similarity** (learned NCD, K-complexity-change gradients, Kolmogorov structure-function selector) | 16, 35, 45 | **3** |
| 7 | **MI-estimator contracts / contrast (MINE–InfoNCE family)** (minimal-pair contrast, non-adversarial MI co-training, MI floor contracts) | 29, 30, 31 | **3** |
| 8 | **Memory & substrate components** (Type B-heavy: information-mass particles, bottleneck write gate, bottleneck-gated attention) | 39, 46, 47 | **3** |
| 9 | **Transfer entropy & information-flow credit** (synaptic TE rule, TE credit routing without backprop) | 06, 07 | **2** |
| 10 | **Natural gradient / Fisher** (exponential-family cheap estimator, Fisher-scaled local plasticity) | 26, 27 | **2** |
| 11 | **Thermodynamic-information links** (entropy-production learning rates, Landauer-priced forgetting) | 17, 42 | **2** |
| 12 | **Information decomposition / IIT** (integrated-information ascent, synergy-fraction objective) | 08, 09 | **2** |
| 13 | Singles: game-theoretic info pricing (22), entropy trust region (28), CI-discovery learning (32), information laundering (33), syntax-semantic split (34), supervision-channel entropy trust (48) | — | **6** |

**Interpretation:** coverage is broad but uneven. The core is bottleneck/economics (8) and MDL/codelength (7) — the two clusters the author explicitly claimed ownership of ("IB family owned by TEAM-07", "owns MDL family"). Transfer entropy, Fisher/natural-gradient, thermodynamics, and PID/IIT each get only 2 ideas — enough to register the sub-theme, thin as a research line. Several sub-themes (thermodynamic links, IIT, K-complexity) sit on metaphorical or incomputable quantities (see §6).

---

## 4. Self-flagged near-duplicates (pairs/triples, with one-line distinctions or verdicts)

The author session left explicit self-dedup flags in `notes`. Re-verified against mechanisms:

| Cluster | Distinction as recorded / my verdict |
|---|---|
| **01 vs 02** | Bottleneck trade-off (compress-with-β) vs DPI sufficiency residual (I(S;X)=I(S;Y) fixed point). **Distinct** — author-flagged; trade-off vs equality. |
| **03 / 18 / 47** (channel meter triple) | 03 = bilateral capacity *negotiation*; 18 = saturation *stopping/redirect* rule; 47 = attention *knapsack* selection. Same MI-vs-capacity quantity, three different functions. **Distinct but weakest pair is 03/18** — reviewers should check they don't collapse into "edge MI budget used twice." |
| **10 vs 12 vs 13 vs 14 vs 38 vs 44** (codelength family) | Shared substrate (prequential codelength), different learning variables: 10 = curriculum sort key; 12 = structure growth/reversion; 13 = bit allocation across modules; 14 = the loss protocol itself; 38 = task-level compute budgets; 44 = list ordering as stored knowledge. **Verdict: all distinct in mechanism; heavy shared vocabulary.** Merge reviewers should treat them as one family with six heads, not six independent ideas. |
| **14 → 15** | 15 explicitly *extends* 14 (commit mechanism on top of the prequential base protocol); author self-flagged. **Verdict: extension, not duplicate — but 15 is not standalone.** |
| **11 vs 25** (gating pair) | 11 gates by input-entropy typicality band; 25 gates by posterior-KL Bayesian surprise. **Closest true duplicate risk in the file** — same role (gate update strength by an information statistic with adaptive threshold), different gate statistic. Recommend reviewer merge-check. |
| **23 vs 24** | Expected EIG (item-level, BALD) vs realized post-update KL gain (source-level, multiplicative-weights reinvestment). **Distinct** — author-flagged siblings. |
| **30 vs 31** | Non-adversarial MI as co-training objective vs MI floor as hard accept-reject precondition. **Distinct** (objective vs gate), same estimator family. |
| **08 vs 09** | Maximize whole-system integration (Φ proxy) vs maximize synergistic share (PID proxy). **Distinct target quantity**, both flagged speculative-estimator risk; author self-flagged for merge review. |
| **20 vs 21** | Distortion regressed from reward deltas vs discrete precision layout grown from counterfactual probes. **Distinct** — author-flagged siblings. |
| **06 vs 07** | TE as local synaptic plasticity rule vs TE as network-level credit assignment. **Distinct scale/mechanism**; both estimator-heavy. |
| **36 vs 37 vs 41** | Projection *step*, information-ball *objective*, constraint-*admission* ledger. Author self-flagged as a family; **mechanisms distinct** (step granularity vs objective vs model-class growth). |
| **39 vs 42 vs 46 vs 15** (memory-economics lifecycle) | 39 = population birth/death; 42 = audited *deletion*; 46 = marginal-information *write gate*; 15 = *commit* event. **Distinct lifecycle stages**, author-flagged adjacencies. |
| **40 vs 10** | 40 = the code's refinement structure *is* the curriculum; 10 = example-level codelength scheduling. **Distinct.** |
| **43 vs 18 vs 24** | Allocation variable: learner-side per-regime capacity vs per-edge headroom vs source-side realized gain. **Distinct** (author notes on 43). |

No two ideas share the same core mechanism by my reading; the file's own `notes` are unusually disciplined about self-dedup (gate 4 satisfied with explicit receipts).

---

## 5. Prior-art uncertainties

**Famous-method credit (all correctly identified, not passed off as new):** Tishby IB (01, 03, 05, 18, 43, 47), Strouse-Schwab DIB (01), Amari natural gradient (26, 27), K-FAC (17, 26), Rissanen MDL (10, 12, 13, 14, 35, 38), Dawid prequential (14), Cilibrasi-Vitányi NCD (16), Blahut-Arimoto (19), Shannon RD/capacity (20, 43), BALD (23, 24), Itti-Baldi Bayesian surprise (11, 25), EWC (27, 42), TRPO/ES/CMA-ES (28), InfoNCE (29, 31, 47), MINE/NWJ (30), PC algorithm/GCM (32), DP-SGD/PATE (33), Schmidhuber compression progress (35), Csiszar/Kullback (36), Jaynes max-ent (41), Landauer (17, 42), Kanerva SDM (39, 46), NTM (46), Longformer (47). Citation-confidence tags are used honestly throughout.

**Entries with low/medium citation confidence worth reviewer attention:**

1. **TEAM07-27 (Fisher-scaled local plasticity) — strongest missing-prior-art concern.** It cites EWC, Adam, and Amari, but its "continuously updated per-parameter Fisher as plasticity controller" is very close to **Synaptic Intelligence (Zenke, Poole & Ganguli, 2017)** and MAS-style online importance weighting, which are *not* cited. The "drift-triggered anchoring without task identity" is the claimed differentiator; reviewers should verify it survives against SI.
2. **TEAM07-05 (do-calculus bottleneck flow)** — the author explicitly states they **could not confirm a canonical published causal-IB training rule from memory** and left it for reviewer verification. Causal information-bottleneck literature does exist in some form; collision risk is real and unresolved.
3. **TEAM07-33 (information laundering)** — the author **dropped an uncertain "privacy funnel" citation rather than risk fabrication** (their own note). The privacy-funnel / adversarial information-removal literature should be checked; DP-SGD/PATE are credited but may not be the nearest neighbor.
4. **TEAM07-22 (information-asymmetry bargaining)** — author flagged for novelty check against the emergent-communication literature (bandwidth-limited / priced-channel variants of Lewis signaling games). Lewis, Kamenica-Gentzkow and Foerster et al. are cited at medium confidence.
5. **TEAM07-19 (online Blahut-Arimoto)** — the "BA as live learning dynamics" claim rests on the BA↔IB connection cited only at medium confidence (Slonim & Tishby); whether an online-BA-as-acquisition method already exists is unverified.
6. **TEAM07-47 (bottleneck-gated attention)** — rate-constrained / information-theoretic attention variants exist in the literature; only Longformer + VIB are cited. Uncertain nearest neighbor.
7. **TEAM07-45 (structure-function selector)** — leans on Vereshchagin-Vitányi at medium confidence; the true K* is incomputable, only an empirical frontier is used (author honesty note present).
8. **TEAM07-34 (syntax-semantic split)** — Carnap-Bar-Hillel (1952) cited at medium; the author admits its use as a *learning objective* is their own extrapolation.
9. **TEAM07-29 (minimal-pair contrast)** — the phonology "minimal pairs" citation is a *method tradition*, not a paper (medium confidence, honestly labeled).
10. **TEAM07-40** — Equitz & Cover (1991) year given at medium confidence; EZW and curriculum learning credited.

**Exclusion-vocabulary adjacencies (all currently flagged `["none"]`):** 06 deliberately checks Hebbian adjacency (conditional MI with lag, not co-activity — plausibly safe, author-requested reviewer scrutiny); 44 self-notes "not lookup-based" (ordering-as-knowledge format) and asks for exclusion review; 28 borders the ES family; 39/46/47 border TEAM-04/TEAM-03 territory with coordination notes written in-file.

---

## 6. Honest shortfalls and weakest entries

1. **Zero high/medium-high confidence.** Defensible honesty, but the team offers no "ready to defend strongly" entries; every idea carries an estimator or proxy caveat.
2. **Universal MI-estimation dependence.** At least 12 ideas (03, 06, 07, 11, 18, 23, 24, 25, 30, 31, 46, 48) hinge on cheap, low-bias MI/TE estimates from critics, histograms or probe steps. Estimator bias is the single most common failure mode named in `failure_modes`, and it is unaddressed in the aggregate — a fleet-level weakness.
3. **Incomputable/marginal-quantity ideas:** 08 (IIT Φ proxy — author marks SPECULATIVE; Φ approximations contested), 35 (K-complexity of parameter diffs — incomputable in principle, proxy honesty flagged), 45 (structure function — same issue), 17 (entropy production as step size — author admits "thermodynamic flavor is metaphor-adjacent"), 42 (Landauer flavor explicitly metaphorical, no physical claim). These are recorded per spec's "record concerns, do not self-censor" rule, but they are the weakest science.
4. **Weakest entries (my ranking):** TEAM07-08 (speculative IIT-as-training-rule, low confidence, contested proxy); TEAM07-34 (speculative two-stream split, medium-confidence-only philosophical citation); TEAM07-28 (entropy trust region — the author themselves doubts "whether the entropy-constraint twist is enough" vs ES/CMA-ES); TEAM07-37 (information-radius objective — low confidence, arguably a distribution-fitting variant); TEAM07-17 (metaphor-adjacent optimizer scaling). TEAM07-07 is ambitious (TE-based credit without backprop) and honestly low-confidence for estimator reasons.
5. **Dependency:** TEAM07-15 is not standalone (extends 14's protocol); if 14 is challenged, 15 falls with it.
6. **Cross-team collisions deferred, not resolved:** in-file coordination notes reference TEAM-03 (memory substrate, 46), TEAM-04 (representations, 39/16/47), TEAM-05 (prequential framing, 10/14), TEAM-08 (optimizers, 17/26). These are flagged but unadjudicated — exactly what the merge audit must settle.
7. **Not done here:** no experimental claims exist anywhere in the file (consistent with honesty rules); falsification tests are concrete but uniformly unrun, as expected at this stage.

---

*Report written by TEAM-07 report pass (TASK-5C2). No files other than `AGENT_REPORTS/TEAM_07_report.md` were created or modified; `agents_raw/team_07.jsonl` was read-only for this pass.*
