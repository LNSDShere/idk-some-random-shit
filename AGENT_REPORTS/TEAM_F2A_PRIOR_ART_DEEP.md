# TEAM-F2A — PRIOR-ART DEEP-DIVE, Records 1–15 (MASTER DIRECTIVE 2, Task 9-f2a)

Work unit: `ckpt_20261202_213658_ist_wu3_full_audit_screening`
Input: `data/top30_core.jsonl` records 1–15 (IDEA-0129, 0183, 0435, 0453, 0479, 0224, 0391, 0130, 0143, 0246, 0394, 0395, 0405, 0446, 0447).
Output: `data/prior_art_deep_a.json` (15 records, schema per directive).
Reviewer: TEAM-F2. Machine: WebSearch unavailable; all evidence retrieved via live `curl` against Crossref (`api.crossref.org/works`) and arXiv API (`export.arxiv.org/api/query`). Every cited source below was actually retrieved; queries that returned nothing are stated as such. **No NOVEL labels issued (forbidden).**

## LABEL DISTRIBUTION (15)

| Label | Count | Ideas |
|---|---|---|
| KNOWN_VARIANT | 7 | 0129, 0224, 0391, 0130, 0143, 0394, 0395 |
| COMBINATION | 7 | 0183, 0435, 0453, 0479, 0405, 0446, 0447 |
| POTENTIALLY_DISTINCT | 1 | 0246 |
| KNOWN | 0 | — |
| UNCERTAIN / NOVELTY_NOT_ESTABLISHED | 0 | — |

Deep-dive candidates (0129, 0435, 0246, 0453, 0479) got 4–7 sources each; the rest 3–4.

---

## Deep-dive candidates

### IDEA-0129 — Known-Item Suppressed Delta Writes — **KNOWN_VARIANT**
Searches (mechanism terms, not the name): Crossref "resource allocating network prediction error novelty"; "sparse access memory"; arXiv `"gated delta rule"`, `"novelty gate"+memory`.
1. **Closest mechanism:** Platt's Resource-Allocating Network (Neural Computation 1991) — commit plasticity/new capacity only when readout error exceeds a threshold (novelty criterion; probabilistic variant Roberts 1994; improved criterion McLachlan 1997). Also Gated Delta Networks (Yang, Kautz, Hatamizadeh, arXiv:2412.06464, 2024) gate the delta-rule update itself, and SAGE (arXiv:2605.30711, 2026) novelty-gates memory writes for agentic LLMs.
2. **Shared operation:** `||v − Mk||` compared to threshold θ; θ gates amplitude of `η·e·kᵀ`.
3. **Exact difference:** two-speed policy — known items still get a small γ-scaled consolidation refresh (not zero), and θ is an online-learned scalar driven by capacity load (`θ ← θ + ηt(load − capacity_target)`), i.e., a learned write budget. RAN allocates units; Gated DeltaNet gates by decay; SAGE has no capacity-load-adaptive threshold.
4. **Fundamental or variation:** variation of error-gated plasticity.
5. **Exact interaction in a paper:** threshold-gated delta writes — yes (RAN; SAGE). The two-speed refresh + load-adaptive threshold — not found.
6. **Unexplored:** write suppression in a pure outer-product matrix as a learned consolidation policy with capacity-adaptive budget.
7. **Sources:** Platt 1991 (10.1162/neco.1991.3.2.213); Roberts 1994 (10.1162/neco.1994.6.2.270); McLachlan 1997 (10.1049/cp:19970700); Yang et al. 2024 (arXiv:2412.06464); SAGE 2026 (arXiv:2605.30711).

### IDEA-0435 — Dormancy-Consolidation Memory States — **COMBINATION**
Searches: arXiv `"memory"+"dormancy"`, learned-forgetting-policy; Crossref CLS/McClelland, iCaRL exemplar compression, pattern completion.
1. **Closest mechanism:** Complementary Learning Systems (McClelland et al., Hippocampus 1996) — episodic traces become dormant as consolidation shifts knowledge; sleep-consolidation NN models (Walker 2004) compress/forget; class-incremental exemplar compression (Luo, CVPR 2023; iCaRL strategies, Varga 2024); learned adaptive memory management for agents (Jiang et al., arXiv:2607.13591, 2026); biology: seed-bank dormancy (Lennon 2020), cue-triggered pattern completion (Vieweg 2018).
2. **Shared operation:** per-item utility stats → compress/freeze transition; cue similarity → reactivation.
3. **Exact difference:** graded per-item dormancy level d with a learned per-item cue profile, cost `cost_i(d)=d²·bytes_active+(1−d)·bytes_dormant`, and a policy trained by *mistiming penalties from performance drops*; content-preserving revival of the same item (CLS consolidates into distributed reps; exemplar compression evicts).
4. **Fundamental or variation:** combination of utility-based memory management + compression consolidation + cue-triggered retrieval.
5. **Exact interaction in a paper:** each ingredient published; the dormancy-level-with-cue-profile interaction not found in any retrieved paper.
6. **Unexplored:** dormancy as a first-class learned state variable per item with reactivation cues trained from item-local futures.
7. **Sources:** McClelland 1996; Walker 2004 (10.1023/b:nepl.0000023445.96334.eb); Luo 2023 (10.1109/cvpr52729.2023.01094); Varga 2024 (10.1109/synasc65383.2024.00045); Jiang 2026 (arXiv:2607.13591); Lennon 2020 (arXiv:2012.00072); Vieweg 2018 (10.1002/hipo.23030).

### IDEA-0246 — Meta-Predicted Error Surprise — **POTENTIALLY_DISTINCT** (deepest search; label short of KNOWN_VARIANT deliberately)
Searches: Crossref "unexpected uncertainty Yu Dayan", Nassar adaptive learning rate; arXiv `"error"+"prediction"+"gating"+"plasticity"`, `"metaplasticity"`, `"hypergradient"`.
1. **Closest mechanism:** expected-vs-unexpected uncertainty gating plasticity (Dayan & Yu lineage; Dayan & Yu 2006, *Network* 10.1080/09548980601004024 — phasic NE as interrupt for unexpected events); uncertainty-adapted human learning rates (Ez-zizi 2022; Lee 2022 bioRxiv); metaplasticity frameworks (Frontiers Synaptic Neurosci. 2023); hypergradient learning-rate meta-adaptation (Baydin 2017 arXiv:1703.04782; MARTHE 2019 arXiv:1910.08525); "Surprise as a Signal for Plasticity and Metacognition" (Mouchon 2026, arXiv:2606.31495 — title-level nearest match; full text not inspected).
2. **Shared operation:** online model over error statistics; realized-vs-forecast deviation modulates plasticity — same shape as innovation-covariance adaptation and as RMSprop's second moment as a magnitude forecast.
3. **Exact difference:** per-unit meta-model forecasts the *error vector including sign pattern*; plasticity fires ∝ meta-residual `||e_t − ê_t||²`; predictable-but-large persistent errors (bias) stop teaching — magnitude gates and scalar uncertainty signals cannot do this.
4. **Fundamental or variation:** fundamental-adjacent (metaplasticity family) with a plausibly distinct interaction.
5. **Exact interaction in a paper:** not found in retrieved sources; nearest are adjacent, not identical. Caveat recorded: some adaptive-filtering or meta-plasticity paper may implement it; mark for TEAM-F2b / full-text pass on Mouchon 2026.
6. **Unexplored:** per-unit error-sign-pattern forecasting as the plasticity gate.
7. **Sources:** Dayan & Yu 2006; Ez-zizi 2022 (10.31234/osf.io/7uxvy); Lee 2022 (10.1101/2022.12.16.520751); Mouchon 2026; Baydin 2017; MARTHE 2019.

### IDEA-0453 — Combinatorial Patterning Code Growth — **COMBINATION**
Searches: arXiv `"progressive neural networks"`, `"dynamically expandable networks"`, `"Hox"+"patterning"+"neural"` (**NO_RESULTS** — informative negative); Crossref MoE (Jacobs 1991), PackNet.
1. **Closest mechanism:** adaptive mixtures of local experts (Jacobs, Jordan, Nowlan, Hinton — Neural Computation 1991) hard-gate inputs to modules; Dynamically Expandable Networks (Yoon 2017, arXiv:1708.01547) grow branches for new tasks; PackNet (Mallya & Lazebnik, arXiv:1711.05769) freezes old parameters; cPNN (2026) and gated low-rank experts (2026) continue this line.
2. **Shared operation:** gating partition `zone_i = ∏ₖ H(gₖrᵢ − bₖ)` ≈ MoE hard routing; growth for unmatched regimes; `Δθ = 0` freeze on consolidated zones.
3. **Exact difference:** zones are addressed by **conjunctions of a small global factor set along a collinear axis** (Hox-code semantics); new capacity opens by extending a factor's domain so an unused combination becomes a fresh zone (thresholds at `quantile₀.₉`); freezing tied to consolidation windows. MoE/DEN grow by utility/error criteria, not combinatorial address exhaustion.
4. **Fundamental or variation:** combination; the Hox-like combinatorial addressing rule is the variant kernel; arXiv has no Hox-patterning-in-neural-networks hit retrieved.
5. **Exact interaction in a paper:** ingredients published; factor-conjunction addressing as growth criterion not found.
6. **Unexplored:** combinatorial factor-domain exhaustion as the growth trigger/address scheme.
7. **Sources:** Jacobs 1991 (10.1162/neco.1991.3.1.79); Yoon 2017; Mallya 2017; Giannini 2026 (arXiv:2603.03040); Kushawaha 2026 (arXiv:2611.30667).

### IDEA-0479 — Log-Ratio Gear Skill Composition — **COMBINATION**
Searches: Crossref successor features (Barreto), OMP; arXiv `"composable skills"`, `"multiplicative"+"compositional"+"skills"`, `"logarithm"+"multiplication"+"quantization"` (→ power-of-two quantization).
1. **Closest mechanism:** successor-feature composition (Barreto et al. 2016, arXiv:1606.05312; adaptive SF composition, Garces 2026, 10.1109/tai.2025.3610392) composes skills additively; sparse approximation (OMP, Rath & Guillermot ICASSP 2009, 10.1109/icassp.2009.4960336) solves `log r ≈ Σ_{|S|≤k} log g` as a dictionary problem; Power-of-Two Quantization (Przewlocka-Rus 2022, arXiv:2203.05025) represents magnitudes as products of catalog elements (log-additions).
2. **Shared operation:** greedy/MP decomposition of `log r` over a ≤k-element dictionary; residual-expansion insertion (`G ∪ {exp(ρ)}`) when floor exceeded — online dictionary growth with a novelty criterion.
3. **Exact difference:** dictionary restricted to scalar multiplicative scale factors of task transformations; composition is **certified** (max residual ≤ floor after insertion); insertion gated by proof no existing product covers the example. No retrieved paper composes skills as products of scalar ratios with a coverage certificate.
4. **Fundamental or variation:** combination of log-domain sparse quantization + compositional skill learning; math is standard sparse quantization.
5. **Exact interaction in a paper:** additive skill composition (SF) and multiplicative-element quantization (PoT) published separately; certified gear-catalog coverage not found.
6. **Unexplored:** coverage-certified composition of learned transformations via a small multiplicative basis.
7. **Sources:** Barreto 2016; Garces 2026; Rath 2009; Przewlocka-Rus 2022; Gur 2022 (arXiv:2201.08896).

---

## Remaining 10 candidates

### IDEA-0183 — Prototype-Plus-Error-Archetype Codes — **COMBINATION**
Predictive residual vector quantization (Rizvi & Pearlman, IEEE TIP 1995, 10.1109/83.469930) is the exact math: prototype (first codebook) + residual codebook correction. Prototype-based concept learning (de la Maza 1991), residual-correction learning (Emami 2026 SSRN). Difference: archetypes carry success-rate promotion/demotion (`successesₖ/nₖ > τ`) and merge budgets — recurring residuals become second-level *concepts*; RVQ codebooks are static and frequency-blind. Unexplored: exception-to-concept promotion lifecycle.

### IDEA-0224 — Minimal-Correction World Models — **KNOWN_VARIANT** ⚠ collision-grade
Kalman filter (1960, 10.1115/1.3662552): predict by model, correct from observation via innovation — the candidate's exact update skeleton. Dreamer (Hafner 2019, arXiv:1912.01603): prior/posterior world model whose KL penalty (annealed β) forces the transition model to internalize observations so posterior corrections shrink. Rao & Ballard 1999 (10.1038/4580) propagates residuals only. Difference: explicit L1 correction code with upward-annealed λ as an acquisition signal. **PRIOR_ART_COLLISION (soft): the "corrections shrink as dynamics internalize" loop is Dreamer's prior/posterior KL loop in different clothes.**

### IDEA-0391 — Error-Anisotropy Prototype Fission Tree — **KNOWN_VARIANT**
Growing Cell Structures (Fritzke, Neural Networks 1994, 10.1016/0893-6080(94)90091-4) inserts units where error accumulates; split-and-merge EM (Li 2009, 10.1109/icnc.2009.625) splits along principal axes with eigenvalue criteria. Difference: trigger is anisotropy of *misclassification residual* second moments, and typicality = ancestry-path radial depth. Error-driven splitting yes; ancestry-based typicality not found.

### IDEA-0130 — Gist-Exception Online Splitter — **KNOWN_VARIANT** ⚠ collision-grade
Robust PCA low-rank+sparse (Candes 2010, 10.1109/sam.2010.5606734) and *online* RPCA (Vaswani 2016, arXiv:1601.07985; compressive online RPCA 2017, arXiv:1701.06852) implement the exact per-item routing: small residual → low-rank rank-1 update (RLS), large residual → sparse outlier. Difference: threshold trained from downstream readout utility; sparse side stores keyed exceptions with match-based readback (agent-memory semantics vs reconstruction objective).

### IDEA-0143 — Surprise-Bounded Reconsolidation — **KNOWN_VARIANT**
Reconsolidation is textbook: Nader, Schafe & LeDoux (Nature 2000, 10.1038/35021052) — retrieval destabilizes trace; Siegelmann 2010 gives a computational-learning treatment; Fusi, Drew & Abbott cascade models (Neuron 2005, 10.1016/j.neuron.2005.02.001) give per-trace labile/stable states with decaying plasticity. The candidate's PE-gated write + exp-decay window is the standard model. Difference: window length W and per-class rewrite budget are *learned*. Unexplored: learned stability budgets vs fixed physiology.

### IDEA-0394 — Constructed-Counterexample DNF Growth — **KNOWN_VARIANT**
Query-by-committee (Seung, Opper & Sompolinsky, COLT 1992, 10.1145/130385.130417; Freund 1997) queries at maximal committee disagreement — exactly "the assignment that most splits disagreement among consistent hypotheses." Angluin's membership queries (Machine Learning 1988) synthesize arbitrary queries; CEGIS synthesizes counterexamples as SAT (Chukharev 2020, 10.1109/access.2020.3037780). Difference: lazy minimal-DNF version space + Hamming-budget + cube-growth integration. Unexplored: cube-edit growth operators chosen to maximize family disagreement.

### IDEA-0395 — Calibration-Triggered Rule Specialization — **KNOWN_VARIANT**
CN2 (Clark & Niblett, Machine Learning 1989, 10.1023/a:1022641700528) gates rule acceptance by likelihood-ratio significance; Bayesian rule lists/sets put Beta posteriors on rules (Letham 2015, arXiv:1511.01644; Yang, Rudin & Seltzer 2016, arXiv:1602.08610); streaming rule learners (VFDR-type, 2015) use confidence bounds. Difference: the trigger is the rule's *own posterior-calibration drift* vs a running window, conditionally re-opening beam search; literal choice by expected posterior log-likelihood gain. Unexplored: continuous per-rule calibration monitor driving specialization.

### IDEA-0405 — Concept-Permanence Retention Operator — **COMBINATION**
Spaced repetition (Settles & Meeder, ACL 2016, 10.18653/v1/p16-1174) predicts recall probability as a function of the gap — the same P̂(C, a) curve. Learned forgetting gates (Baik 2019, arXiv:1906.05895; hypernetwork forgetting 2024, arXiv:2412.00761); utility-scored agent memory (Jiang 2026). Difference: promotion into permanent store iff `∫₀^∞ P̂(C,a)da − c_store > 0` and explicit revocation when post-absence utility collapses, with re-acquisition costs as negative signal. Unexplored: permanence promotion/revocation operator on the post-absence utility integral.

### IDEA-0446 — Anticipatory Apoptosis Viability Auction — **COMBINATION**
Optimal Brain Surgeon (Hassibi & Stork, IEEE ICNN 1993, 10.1109/icnn.1993.298572) and OBD-derivative pruning (Liu 2014, 10.21437/interspeech.2014-281) score units by the loss increase deletion *would* cause — anticipatory marginal utility. RL-learned pruning (Zhan 2019, arXiv:1912.02254; Yu 2021, arXiv:2102.03214); homeostatic structural plasticity (Butz & van Ooyen, BMC Neurosci. 2014) as the trophic/death analogy. Difference: viability network N_φ trained by **hindsight regression on measured random-ablation marginal utility** `y_i = F(model) − F(model−{i})` on a probe batch, under a fixed budget auction. Unexplored: hindsight-ablation-supervised viability predictor driving budgeted apoptosis *during training*.

### IDEA-0447 — Effector Class Switching Memory — **COMBINATION**
BlockDrop (Wu 2017, arXiv:1711.08393) learns a context-conditioned RL policy over execution paths with reward = accuracy − cost — the identical `π(c|ctx,s)`, REINFORCE update. Options framework (Sutton, Precup & Singh, AIJ 1999, 10.1016/s0004-3702(99)00052-1) gives closed mode sets with termination; learned agent memory management (Jiang 2026) switches memory operations. Difference: content/specificity is frozen while an **ordered, irreversible** effector-class switch (c_t ∈ Succ(c_{t−1})) changes execution mode. Unexplored: irreversible ordered mode commitment over fixed stored solutions.

---

## PRIOR_ART_COLLISION findings (escalate to Team I-A)

1. **IDEA-0224 vs Dreamer/PlaNet (Hafner 2019) + Kalman 1960** — the "latent rolls forward, observation generates correction, corrections shrink as dynamics internalize" loop is structurally Dreamer's prior-vs-posterior KL training (and Kalman's predict-correct). The L1 correction code + annealed budget is a regularization variation, not a new mechanism. Recommend the candidate be defended only as a *training-discipline variation*.
2. **IDEA-0130 vs Online RPCA (Vaswani 2016; Candes 2010)** — the per-item low-rank-update-vs-sparse-exception routing with the exact rank-1 RLS update is published mechanics. Only the utility-trained router is unclaimed.
3. **IDEA-0129 vs RAN novelty criterion (Platt 1991) / SAGE 2026** — threshold-on-readout-error gating of writes is standard; only the two-speed refresh + capacity-load-adaptive threshold is unclaimed.
4. **IDEA-0394 vs Query-by-Committee (Seung 1992)/CEGIS** — constructed maximally-splitting queries are the halving/QBC/CEGIS recipe; only the minimal-DNF lazy version-space + cube-growth operators are unclaimed.
5. **IDEA-0246 (POTENTIALLY_DISTINCT)** — nearest published (Dayan & Yu unexpected uncertainty; Mouchon 2026 surprise-plasticity) is adjacent but does not document the per-unit error-sign-pattern forecast gate. Needs a full-text check of arXiv:2606.31495 before any distinctness claim hardens.

## Process notes
- arXiv queries over plain `http://export.arxiv.org` returned empty bodies; switched to `https://export.arxiv.org` (works). Helper scripts: `/tmp/arxq.py`, `/tmp/crq.sh`; builder: `scripts_team_f2/build_f2a.py`.
- Informative negatives: arXiv `"Hox"+"patterning"+"neural"` → NO_RESULTS; `"memory"+"dormancy"` → no ML-memory-management hits (only biology/2026 bio-inspired reasoning paper arXiv:2603.24065, which is an LLM reasoning hierarchy, not item-level memory dormancy — noted, not cited as prior art for the mechanism).
- One query (Rao-Ballard via Crossref phrasing) needed a retry with the exact title; retrieved on second attempt.
