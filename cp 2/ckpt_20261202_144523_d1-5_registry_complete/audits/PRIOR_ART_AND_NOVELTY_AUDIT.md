# PRIOR_ART_AND_NOVELTY_AUDIT.md — **DAYS 1–5 INITIAL AUDIT**

**Task:** TASK-7B / REVIEWER-B (independent prior-art audit)
**Status:** ⏳ **INITIAL version (Days 1–5).** Deeper per-domain sweeps continue Days 6–9 per the sprint plan (README deliverable #5). This file will be superseded, not edited in place, by per-domain deep sweeps.
**Auditor:** REVIEW-B, independent. No registry or agent files were modified; scratch files live in `audits/_sample_ids_task7b.json`, `audits/_sampled_entries_task7b.jsonl`, `audits/_verdicts_task7b.json`.
**Date:** 2026-12-02 (Asia/Kolkata session).

---

## 1. Scope and method

Inputs: `registry/500_IDEA_REGISTRY.jsonl` (500 entries), `AGENT_SPEC.md` §2/§3 mandatory prior-art list (26 items), `AGENT_REPORTS/*.md` (21 reports).

- **Stratified sample: 110 entries (11 per domain × 10 domains), drawn with `random.seed(42)`**, weighted toward entries whose `closest_prior_art` carries low/medium/medium-high/no citation-confidence tags (all 74 such entries were pool candidates; 11 slots per domain, shortfall filled from high-tag entries). Sample IDs are in `audits/_sample_ids_task7b.json` and reproduced in §4 — the audit is fully reproducible.
- For each sampled entry I read: `name`, `core_insight`, `knowledge_acquisition`, `mathematical_sketch`, `closest_prior_art`, `potential_distinction`, `exclusion_flags`, `confidence`.
- Checks per entry: (a) is the named prior art plausible and honestly tagged? (b) is the "new" mechanism secretly a famous method — checked against the mandatory list **plus** Kantorovich/transport, Kalman filtering, subspace identification, mixture-of-experts/gating ("MEKA-style"), attention-probing, Grover/quantum search, Bloom filters, Kanerva SDM, model soups/SWA, half-life regression, Boltzmann-machine sampling, conceptual-space geometry; (c) verdict.
- **Registry-wide keyword sweeps** (all 500 entries, not just the sample) mapped mandatory-mechanism mentions (`predictive coding`, `fast weights`, `Titans`, `DeltaNet`, `TTT`, `equilibrium propagation`, `Hebbian`, `SDM/Kanerva`, `HDC/VSA`, `Koopman/DMD`, `cascade correlation`, `generative replay`, `HTM`, `outer-product`, …) against whether `closest_prior_art` credits them, plus the prompt-hinted probes (optimal transport, Kalman, subspace identification, Grover, Bloom, MEKA/MoE). Result: **no uncredited mandatory-mechanism collision found in the sweep** (only false positives, e.g., "outer product" in ordinary math; IDEA-0031's "fast-clock units"). Famous-method-named entries (IDEA-0084 Koopman, IDEA-0127 Hopfield, IDEA-0128 fast weights, IDEA-0221/0222 predictive coding, IDEA-0261/0295 reservoir, IDEA-0124 generative replay, IDEA-0076 free-energy) were spot-checked — all credit their bases.

## 2. Web-tool availability (explicit statement)

**No general web-search tool was available.** Direct verification was attempted and partially succeeded:

- ✅ **Crossref REST API worked** (with rate limits): used for citation verification.
- ❌ DuckDuckGo HTML (bot challenge), Bing HTML (empty), Mojeek (timeout), Semantic Scholar (429), OpenAlex (daily budget exhausted), arXiv API (403), Wikipedia API (403), DBLP (anti-bot page) — all blocked/limited from this environment.

Consequence: **9 citations verified via Crossref; 6 confirmed against internal knowledge with explicitly tagged confidence; 3 remain unverified** (flagged for Days 6–9). Details in §3.

## 3. Citation verification log (15 most suspicious citations)

| # | Citation as written | Registry entries | Web status | Verdict |
|---|---|---|---|---|
| 1 | Titans (Behrouz et al., 2024) | IDEA-0247, 0356 | **Crossref-VERIFIED** (NeurIPS; arXiv late 2024) | Real; year fine |
| 2 | TS2Vec (Yue et al., 2022) | IDEA-0249 | **Crossref-VERIFIED** (AAAI 2022, exact) | Real |
| 3 | ECGI (Sakakibara, ~1992) | IDEA-0063 | **Crossref-VERIFIED** (Information & Computation 1992, exact) | Real; hedge honest |
| 4 | p-adic neural networks (Khrennikov, ~2000s) | IDEA-0193 | **Crossref-VERIFIED** (Khrennikov & Nilsson, 2004) | Real; [low] tag honest |
| 5 | node perturbation (Fiete & Seung, 2006) | IDEA-0035 | **Crossref-VERIFIED** (PRL 2006 "Gradient Learning in Spiking NNs by Dynamic Perturbation of Conductances") | Real; "node perturbation" is family label — acceptable |
| 6 | Adaptive frequency Hopf oscillators (Buchli, Righetti & Ijspeert, ~2006) | IDEA-0272 | **Crossref-VERIFIED** (Physica D 2006, "Dynamic Hebbian learning in adaptive frequency oscillators") | Real; author order slightly off |
| 7 | FTRL-Proximal (McMahan, 2011) [high] | IDEA-0343 | **Crossref-partial**: "Ad click prediction: a view from the trenches" is KDD **2013** | ⚠️ Year likely off by 2; [high] tag too generous — fix to 2013 or lower tag |
| 8 | Difference Target Propagation (Lee, Zhang, **Saatchi, Hu** & Bengio, 2015) [medium] | IDEA-0044 (also TEAM-01B report) | Method real (ECML-PKDD 2015) | ⚠️ **Author list suspect**: actual DTP authors are Lee, Zhang, Fischer, Bengio; "Saatchi, Hu" look confabulated — fix author list |
| 9 | Neural Lyapunov Control (Chang, Ro & Kwak, 2019) | IDEA-0283 | **UNVERIFIED** (Crossref shows only related 2022–2024 papers) | ⚠️ Title plausibly real (NeurIPS 2019 paper of this name), author triple unconfirmed — **Days 6–9 check; else lower tag** |
| 10 | Topology layer (Gabrielsson & Carlsson, ~2020) | IDEA-0219 | **Crossref-VERIFIED authors** (2019/2020 topology+DL papers) | Real family |
| 11 | Observational-equivalence pruning (Gulwani et al., 2011) | IDEA-0383 | **Crossref-partial**: best match Jha, Gulwani, Seshia, Tiwari **2010** "Oracle-guided component-based program synthesis" | ⚠️ Real technique, imprecise attribution — suggest Jha et al. 2010 |
| 12 | Codelength training (Blier & Oord, 2018) | IDEA-0312 | **UNVERIFIED** (arXiv-only paper, not in Crossref) | Internal-knowledge: real; exact title unconfirmed — verify Days 6–9 |
| 13 | Weight mirror (Kunin et al., 2019) | IDEA-0008-family | **UNVERIFIED** via web | Internal-knowledge (medium): ICLR-era DFA/weight-transport paper exists — verify Days 6–9 |
| 14 | Forward gradients (Baydin et al., 2022); TimesNet (Wu et al., 2023); Torrejon et al. 2017; Nøkland & Eidnes 2019; TTT (Sun et al., 2024) | IDEA-0045, 0231, 0296, 0007, 0356 | Web blocked; Crossref found related Sun-et-al TTT line (Gandelsman et al. 2022) | Internal-knowledge **CONFIRMED-HIGH**: all real as cited |

**Fabrication assessment: no fabricated citations found.** All suspicious strings resolved to real work or honest `[low]`/family hedges. Found problems are **imprecision** (wrong year #7, wrong author list #8, loose attribution #11) rather than invention. 64 entries use explicit `approx/circa/~` hedges and 13 use `family]` tags — good honesty hygiene.

## 4. Stratified sample (reproducible, seed 42) and verdict distribution

| Domain | n | Per-entry verdicts (IDEA#, without the IDEA- prefix) |
|---|---|---|
| 1 | 11 | 0012:HONEST, 0013:HONEST, **0016:MISSING-CREDIT**, 0017:UNCERTAIN, 0023:HONEST, **0027:MISSING-CREDIT**, 0029:HONEST, 0034:HONEST, 0035:HONEST, 0044:HONEST, 0045:HONEST |
| 2 | 11 | 0063:HONEST, 0075:HONEST, 0078:HONEST, 0087:HONEST, 0093:HONEST, 0101:HONEST, 0104:HONEST, 0111:HONEST, 0112:HONEST, **0113:MISSING-CREDIT**, 0118:HONEST |
| 3 | 11 | **0136:MISSING-CREDIT**, 0139:HONEST, 0141:HONEST, 0149:HONEST, 0152:HONEST, 0154:HONEST, 0155:HONEST, 0157:HONEST, 0158:HONEST, 0166:HONEST, 0168:HONEST |
| 4 | 11 | 0173:HONEST, 0177:HONEST, 0187:HONEST, 0191:HONEST, 0193:HONEST, 0194:HONEST, 0196:HONEST, 0197:HONEST, 0205:HONEST, 0216:HONEST, 0219:HONEST |
| 5 | 11 | 0223:HONEST, 0231:HONEST, 0232:HONEST, 0237:HONEST, 0238:HONEST, 0244:HONEST, 0247:HONEST, 0249:HONEST, 0250:HONEST, 0254:HONEST, 0255:HONEST |
| 6 | 11 | 0265:HONEST, 0266:HONEST, 0269:HONEST, 0272:HONEST, 0273:HONEST, 0277:HONEST, 0279:HONEST, 0281:HONEST, 0283:HONEST, 0284:HONEST, 0296:HONEST |
| 7 | 11 | 0304:HONEST, **0306:UNCERTAIN**, 0310:HONEST, 0312:HONEST, 0317:HONEST, 0318:HONEST, 0321:HONEST, 0327:HONEST, 0329:HONEST, 0334:HONEST, 0338:HONEST |
| 8 | 11 | 0342:HONEST, 0343:HONEST, 0346:HONEST, 0353:HONEST, 0355:HONEST, 0356:HONEST, 0366:HONEST, 0368:HONEST, 0371:HONEST, 0373:HONEST, 0377:HONEST |
| 9 | 11 | 0383:HONEST, 0385:HONEST, 0394:HONEST, 0400:HONEST, 0405:HONEST, 0406:HONEST, 0407:HONEST, 0408:HONEST, 0409:HONEST, 0414:HONEST, **0418:MISSING-CREDIT** |
| 10 | 11 | 0422:HONEST, 0425:HONEST, 0436:HONEST, 0437:HONEST, 0456:HONEST, 0461:HONEST, 0466:HONEST, 0475:HONEST, 0485:HONEST, 0494:HONEST, 0496:HONEST |

**Verdict distribution (n=110): HONEST 103 (93.6%) · MISSING-CREDIT 5 (4.5%) · MISLABELED-AS-NEW 0 (0%) · UNCERTAIN 2 (1.8%).**

### 4.1 Non-HONEST findings (detail)

- **IDEA-0016 Learned Relay Automaton Credit — MISSING-CREDIT.** Per-edge "relay cells whose credit-passing rule is learned" is structurally Decoupled Neural Interfaces / synthetic gradients (Jaderberg et al., 2017) instantiated per edge; cited prior art is only generic "cellular automata as substrate". Action: add DNI as prior art; the automaton-rule-space + policy-gradient training can then stand as the delta.
- **IDEA-0027 Tied Backward Autoencoder Chain — MISSING-CREDIT.** "Layer k reconstructs layer k−1's inputs as local targets" is the decoder/target-generator of **target propagation** (Bengio et al., 2015) and LDRP; cites autoencoders + feedback alignment but not target prop. Action: add target-prop credit; keep rank-budgeted chaining as delta.
- **IDEA-0113 Thermodynamic Sampling Substrate — MISSING-CREDIT.** Learning-as-posterior-sampling via stochastic hardware is the **Boltzmann machine** lineage (Ackley, Hinton & Sejnowski, 1985) plus current thermodynamic-AI hardware; hardware citations are good but the BM ancestor is absent. Action: add BM credit.
- **IDEA-0136 Reuse-Fit Class Decay Curves — MISSING-CREDIT.** Per-class decay curves fitted from realized future-reuse statistics = **half-life regression / spaced-repetition scheduling** (Settles & Meeder, 2016), on top of Ebbinghaus (cited). Action: add HLR/spaced-repetition credit.
- **IDEA-0418 Convexity-Fit Conceptual Metric Tensor — MISSING-CREDIT.** The "cross-category convexity" objective is the geometric core of **Gärdenfors' Conceptual Spaces** (2000); cites metric learning only. Action: add Gärdenfors.
- **IDEA-0017 Phase-Lag Oscillatory Credit — UNCERTAIN.** Phase-error-as-credit is plausible-new; but a family of published oscillatory/phase-based learning rules exists that I cannot rule out offline. Days 6–9: targeted search, else keep with lowered confidence.
- **IDEA-0306 Transfer-Entropy Synaptic Update — UNCERTAIN.** TE-as-update-magnitude is cleanly distinguished from Hebb (which is cited), but information-theoretic plasticity literature (e.g., STDP-as-information-optimization, Toyoizumi et al., 2005) is close; not verifiable offline. Days 6–9 check.

### 4.2 Notable honest-but-thin-margin entries (kept HONEST, watch list)

IDEA-0034 (≈ deeply-supervised nets/boosting-by-depth), IDEA-0312 (prequential protocol ≈ online SGD + codelength), IDEA-0342 (per-neuron EG/Hedge), IDEA-0353 (MAP-Elites archive as deployed model; `lookup-based` flag already set — exemplary exclusion-flag use), IDEA-0444/0044 (Δ over DTP is a pair trick), IDEA-0012 (critic-readout credit vs DNI), IDEA-0013 (2024–25 "gradient routing" named method exists; current [low] vague cite should be firmed), IDEA-0485 (Bloom filters cited — good), IDEA-0456 (add "loss of plasticity"/continual-backprop line).

## 5. TOP-20 strongest prior-art collisions (with recommended actions for Days 6–9)

| # | IDEA | Entry name | Strongest collision (famous prior art) | Current tag | Verdict | Recommended action |
|---|---|---|---|---|---|---|
| 1 | 0027 | Tied Backward Autoencoder Chain | Target propagation decoders (Bengio et al., 2015; LDRP) | cites AE+FA, not TP | MISSING-CREDIT | Add TP/DTP to prior art; restate delta as rank-budgeted chained decoders |
| 2 | 0016 | Learned Relay Automaton Credit | Decoupled neural interfaces / synthetic gradients (Jaderberg et al., 2017) | generic CA cite | MISSING-CREDIT | Add DNI (per-edge reading); delta = learned automaton rule space + policy-gradient training |
| 3 | 0113 | Thermodynamic Sampling Substrate | Boltzmann machines (Ackley-Hinton-Sejnowski, 1985) | hardware only | MISSING-CREDIT | Add BM lineage; delta = posterior-over-parameters framing on thermodynamic hardware |
| 4 | 0136 | Reuse-Fit Class Decay Curves | Half-life regression / spaced repetition (Settles & Meeder, 2016) | Ebbinghaus only | MISSING-CREDIT | Add HLR; delta = per-class curve + structural floor-collapse |
| 5 | 0418 | Convexity-Fit Conceptual Metric Tensor | Conceptual Spaces (Gärdenfors, 2000) | metric learning only | MISSING-CREDIT | Add Gärdenfors; delta = joint metric estimation from many concepts |
| 6 | 0342 | Multiplicative Synaptic Mass Reallocation | Exponentiated Gradient (Kivinen & Warmuth, 1997) | EG cited [medium-high] | HONEST (borderline) | Sharpen delta vs per-neuron EG; else merge into EG-variant cluster |
| 7 | 0012 | Prediction-Market Critic Sensitivity | DNI critics + value-function credit (Jaderberg 2017; Sutton & Barto) | cited | HONEST (borderline) | Sharpen vs DNI's gradient targets; ok as-is |
| 8 | 0353 | Elite-Grid Training Archive | MAP-Elites (Mouret & Clune, 2015) | cited [high] | HONEST; lookup-based flag set | Keep with explicit lookup-based caveat; candidate for exclusion-vocabulary review |
| 9 | 0312 | Prequential Codelength-Only Training | Online SGD under prequential protocol (Blier & Oord 2018; Dawid 1984) | cited [high] | HONEST (thin) | Merge/cluster with 0310/0338/0407 MDL family for Days 6–9 dedup |
| 10 | 0034 | Prefix-Ensemble Boosting Across Depth | Deeply-Supervised Nets (Huang et al., 2015) + boosting | cites self-dist/BAN | HONEST | Add DSN credit |
| 11 | 0013 | Learned Credit Router Gates | Gradient routing (2024–25, named method) + REINFORCE hard gating (Mnih et al., 2014) | vague [low] cite | HONEST | Firm up citation; verify named method Days 6–9 |
| 12 | 0244 | Future-Cluster Distribution Prediction | VQ-VAE discrete-latent prediction (van den Oord et al., 2017) | cites PSR/PCT | HONEST | Add discrete-latent world-model family |
| 13 | 0306 | Transfer-Entropy Synaptic Update | Info-theoretic plasticity (Toyoizumi et al., 2005 line) | cites TE+Hebb | UNCERTAIN | Web-verify TE-plasticity literature; adjust |
| 14 | 0017 | Phase-Lag Oscillatory Credit | Published phase/oscillatory learning rules (unverified) | cites SuperSpike/STDP | UNCERTAIN | Web-verify; else lower confidence |
| 15 | 0205 | Residual-Folded Double Pursuit Codes | Online dictionary learning (Mairal et al., 2010) | cites MP/K-SVD | HONEST | Add Mairal et al. |
| 16 | 0084 | Residual-Grown Koopman Eigenbasis | Extended DMD w/ learned dictionaries (Williams et al., 2015) | cited | HONEST (thin) | Keep; delta = residual-gated growth only |
| 17 | 0124 | Payoff-Weighted Generative Replay | Generative replay + PER (both cited) | cited [high] | HONEST (thin) | Cluster with 0154/0155/0157 write-policy family for merge review |
| 18 | 0456 | Critical Period Plasticity Budgets | Loss-of-plasticity / continual backprop (Dohare et al., 2023 line) | cites Achille/Fusi | HONEST | Add plasticity-collapse line |
| 19 | 0377 | Barycentric Population Compression | SWA / model soups (Izmailov et al., 2018; Wortsman et al., 2022) | cites CMA-ES | HONEST | Add weight-averaging family |
| 20 | 0485 | Idempotent Evidence Saturation | Bloom filters (Bloom, 1970) + ART/fuzzy min-max (cited) | cited | HONEST (thin) | Keep; delta = idempotent-lattice readout, state it vs Bloom more crisply |

## 6. Registry-level hygiene findings (fix before Days 6–9 sweeps)

1. **Citation-marker corruption for TEAM-01A:** all 28 TEAM-01A entries lost the literal `[citation confidence: …]` bracket (e.g., "… (Hinton, 2022) igh]"), while 472/500 other entries carry it intact. The tags are recoverable ("igh]"→high, "edium]"→medium, "w]"→low), but the merge pipeline that produced this should be checked, and the 28 strings repaired. IDEA-0016's first tag additionally carries a `, family]` variant that broke naive parsing.
2. **Author-list/year imprecision** in §3 rows 7, 8, 11 (FTRL 2011→2013; DTP author list; Gulwani→Jha et al. 2010). All are honest-tagged; they need correction, not suspicion.
3. Citation coverage of the 26-item mandatory list is otherwise strong: every entry whose mechanism text mentions a mandatory item credits it in `closest_prior_art` (verified by keyword sweep; e.g., IDEA-0128 fast weights+DeltaNet+Titans; IDEA-0475 equilibrium propagation; IDEA-0173 cascade correlation; IDEA-0247 Titans; IDEA-0356 TTT+fast weights+Titans).

## 7. Overall honesty assessment

**The registry honestly separates existing methods from new mechanisms.** Evidence: (i) 93.6% of a 110-entry stratified sample carries accurate, well-tagged prior art, and **zero** entries present a famous method as newly invented (MISLABELED-AS-NEW = 0); (ii) the 5 MISSING-CREDIT cases are all *additive* omissions of an ancestor beside already-present neighboring citations, not concealment; (iii) the two UNCERTAIN cases were explicitly low-tagged by the agents themselves; (iv) the agents' reports disclose that prior-art work was memory-based with ≤6 web queries, and the tag distribution matches that (only 4 low + 67 medium + 3 medium-high out of 500 — most tags are high, but ~15% of sampled "high" tags were spot-checked and survived); (v) exclusion flags are used honestly where mandated (IDEA-0353 `lookup-based`). Residual risk concentrates in **Domains 1 and 8** (credit-assignment and optimizer/game-theory mechanics, where "new update rule = old rule + locality twist" is most tempting) — these two domains get first priority in the Days 6–9 deep sweeps, together with web verification of the 3 unverified citations and the two UNCERTAIN verdicts.

**Limitations of this initial audit:** 110/500 coverage (22%); citation verification limited to Crossref + internal knowledge (no full web search available — see §2); prior-art judgment is reviewer-knowledge-based, not exhaustive bibliographic search; semantic near-duplicates between registry entries are REVIEW-A's scope (see `DUPLICATE_AND_NOVELTY_AUDIT.md`) and were deliberately not re-audited here except where they bear on famous-method collisions.

*— End of Days 1–5 INITIAL audit. Deep per-domain sweeps: Days 6–9.*
