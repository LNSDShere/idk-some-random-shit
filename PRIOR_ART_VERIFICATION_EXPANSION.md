# PRIOR-ART VERIFICATION EXPANSION — WU3 (ckpt_20261202_213658_ist_wu3_full_audit_screening)

Directive §6. Three layers of prior-art work this phase: (1) TEAM-F1 verified the five missing-credit cases and resolved REVIEW-B's unverified/uncertain citations; (2) TEAM-F2a/F2b ran the §6 seven-question investigation on all 30 Top-30 candidates with live-retrieved sources (87 records with URLs across the two halves); (3) TEAM-L adjudicated the resulting collision escalations under a uniform rule. No label `NOVEL` was issued anywhere in this work unit.

## 1. Missing prior-art credit (Directive §5.D) — TEAM-F1 verdicts

| ID | Flagged prior art | Verdict | Corrected attribution (abridged) |
|---|---|---|---|
| IDEA-0027 | Target-propagation decoders | VERIFIED_WITH_CORRECTION | Bengio, Lee, Lin, Zipser, "Towards Biologically Plausible Deep Learning" (arXiv:1502.04156, 2015); Lee, Zhang, Fischer, Bengio, "Difference Target Propagation" (ECML PKDD 2015, DOI 10.1007/978-3-319-23528-8_31; arXiv:1412.7525). REVIEW-B's author list was wrong ("Saatchi, Hu"); its "LDRP" acronym is unresolvable and was replaced by the exact papers. |
| IDEA-0016 | DNI / synthetic gradients | VERIFIED | Jaderberg et al., "Decoupled Neural Interfaces using Synthetic Gradients", ICML 2017 (PMLR v70; arXiv:1608.05343); 7 authors confirmed. Per-edge learned relay = DNI at edge granularity; delta = automaton rule-space + outcome reinforcement. |
| IDEA-0113 | Boltzmann-machine posterior sampling (1985) | VERIFIED | Ackley, Hinton & Sejnowski, "A Learning Algorithm for Boltzmann Machines", Cognitive Science 9(1):147–169, 1985, DOI 10.1016/S0364-0213(85)80012-4. |
| IDEA-0136 | Half-life regression / spaced repetition | VERIFIED | Settles & Meeder, "A Trainable Spaced Repetition Model for Language Learning", ACL 2016, DOI 10.18653/v1/P16-1174. Delta = floor-collapse-to-centroids compression. |
| IDEA-0418 | Gärdenfors Conceptual Spaces | VERIFIED | Gärdenfors, *Conceptual Spaces: The Geometry of Thought*, MIT Press 2000, DOI 10.7551/mitpress/2076.001.0001. Delta = fitting vs positing the geometry. |

The corrected attributions are recorded per-entry in `data/citation_verdicts.json`; original registry records unchanged (audited version = this file + the JSON).

## 2. REVIEW-B's three unverified citations — all resolved, each with an author fix

1. "Neural Lyapunov Control" → VERIFIED_WITH_CORRECTION: NeurIPS 2019; authors **Chang, Roohi & Gao** (registry's "Kwak" wrong; proceedings page + arXiv:2005.00611 retrieved).
2. "Codelength training (Blier & Oord, 2018)" → VERIFIED_WITH_CORRECTION: real arXiv-only preprint; authors are **Blier & Ollivier**, "The Description Length of Deep Learning Models" (arXiv:1802.07044). New error found that REVIEW-B missed: IDEA-0312 and IDEA-0240 carry "Blier & Oord" and one invents a title paraphrase.
3. "Weight mirror (Kunin et al., 2019)" → VERIFIED_WITH_CORRECTION: weight mirror introduced by **Akrout et al. 2019**, "Deep Learning without Weight Transport" (arXiv:1904.05391); Kunin et al. 2019 (arXiv:1901.08168) is a different real paper; IDEA-0008 must credit Akrout.

## 3. REVIEW-B's two uncertain cases — resolved

- IDEA-0017 (phase-lag credit): family confirmed — Hoppensteadt & Izhikevich (IEEE TNN 2000, DOI 10.1109/72.846744); Ahmadi 2026 "The Phase Is the Gradient" (arXiv:2604.10272) is the closest analog; exact composite rule not found verbatim → keep with lowered novelty.
- IDEA-0306 (TE synaptic update): Toyoizumi, Pfister, Aihara & Gerstner PNAS 2005 (DOI 10.1073/pnas.0500495102) verified as the info-max plasticity ancestor; exact "signed local TE as update magnitude" rule not found → keep, lower confidence.

Fabrication assessment: **no fabricated citations found** in the Days-1–5 audit; all failures were attribution imprecision, now corrected above.

## 4. Top-30 deep dive (TEAM-F2a/F2b, 30 candidates, 87 retrieved sources)

Label distribution (30): KNOWN_VARIANT 14 · COMBINATION 14 · POTENTIALLY_DISTINCT 2 · KNOWN 0 · UNCERTAIN 0 · NOVELTY_NOT_ESTABLISHED 0.

| ID | Label | Closest retrieved anchor |
|---|---|---|
| IDEA-0129 | KNOWN_VARIANT | Platt RAN novelty criterion (1991); Gated Delta Networks (2024) |
| IDEA-0183 | COMBINATION | prototype/error-archetype hybrid; promotion lifecycle unclaimed |
| IDEA-0435 | COMBINATION | CLS (McClelland 1996) + exemplar compression + learned memory management |
| IDEA-0453 | COMBINATION | informative negative: Hox-style combinatorial addressing kernel unpublished (arXiv NO_RESULTS) |
| IDEA-0479 | COMBINATION | successor features (Barreto 2016) + OMP + power-of-two quantization |
| IDEA-0224 | KNOWN_VARIANT | Kalman 1960 + Dreamer 2019 predict-correct skeleton |
| IDEA-0391 | KNOWN_VARIANT | growing neural gas / adaptive-tolerance tree lineage |
| IDEA-0130 | KNOWN_VARIANT | Online RPCA (Vaswani 2016; Candès 2010 decomposition) |
| IDEA-0143 | KNOWN_VARIANT | fast-weight writer + surprise-gated consolidation |
| IDEA-0246 | POTENTIALLY_DISTINCT | Dayan & Yu unexpected uncertainty (2006); Mouchon 2026 "Surprise as a Signal for Plasticity" (arXiv:2606.31495) — per-unit error-sign-pattern forecast gate not documented in retrieved sources |
| IDEA-0394 | KNOWN_VARIANT | Query-by-Committee (Seung 1992) / Angluin / CEGIS |
| IDEA-0395 | KNOWN_VARIANT | CN2/rule-specialization with calibration triggers |
| IDEA-0405 | COMBINATION | LRU/LFU + utility-based retention; concept-permanence operator unclaimed |
| IDEA-0446 | COMBINATION | viability/auction scheduling literature |
| IDEA-0447 | COMBINATION | class-switching/memory-allocation literature |
| IDEA-0469 | KNOWN_VARIANT | Miki 2003 parallel-SA adaptive per-subsystem temperatures; Whitelam 2024/25 thermodynamic training |
| IDEA-0197 | KNOWN_VARIANT | McCallum 1995 UTree splits |
| IDEA-0222 | KNOWN_VARIANT | Adaptive Conformal Inference (Gibbs & Candès 2021, arXiv:2106.00170) — equation-level twin of the τ recursion |
| IDEA-0449 | COMBINATION | Learning-to-Replay / AdaER |
| IDEA-0450 | KNOWN_VARIANT | Scaled Gradient Projection (Saha & Roy 2023, arXiv:2302.01386) — equation twin of the multiplicative gate |
| IDEA-0125 | COMBINATION | Learning-to-Replay / prioritized replay dosage |
| IDEA-0404 | COMBINATION | Wulfmeier RSS-2020 compositional HRL transfer |
| IDEA-0457 | KNOWN_VARIANT | Forti & Foresti 2006 Growing Hierarchical Tree SOM |
| SUR-0021 | POTENTIALLY_DISTINCT | no ML paper does write-bundle-with-cancellation; principle exists as digital pre-distortion in communications engineering → claim scoped "distinct within ML memory-write literature" |
| IDEA-0181 | COMBINATION | Time2Vec + RobustPeriod + RNS |
| IDEA-0194 | COMBINATION | Bradley 2009 p-adic classification; Menon 2019 online agglomerative clustering |
| IDEA-0274 | KNOWN_VARIANT | Rupe & Crutchfield 2018 local causal states at interfaces |
| IDEA-0454 | COMBINATION | Han et al. 2022 astromorphic self-repair + coverage control |
| IDEA-0402 | KNOWN_VARIANT | SymmetryGAN / latent-symmetry discovery |
| IDEA-0399 | COMBINATION | Angluin 1987/88 query learning + Kirsch & Gal 2022 BOED |

Full per-candidate seven-question answers with source URLs: `AGENT_REPORTS/TEAM_F2A_PRIOR_ART_DEEP.md`, `AGENT_REPORTS/TEAM_F2B_PRIOR_ART_DEEP.md`, `data/prior_art_deep_a.json`, `data/prior_art_deep_b.json`.

## 5. Collision adjudication (TEAM-L, NEW-INTERACTION RULE)

CONFIRM_COLLISION: IDEA-0224 (→ PRIOR_ART_COLLISION), IDEA-0129 (→ PRIOR_ART_COLLISION), IDEA-0394 (→ PRIOR_ART_COLLISION). DISTINCT_ENOUGH (mandatory credit recorded): IDEA-0130, IDEA-0222, IDEA-0450. Rationale table: TOP_30_ADVERSARIAL_REVIEW.md §3.

## 6. Open verification debt (honest ledger)

1. IDEA-0246's distinctness requires a full-text check of arXiv:2606.31495 (Mouchon 2026) before the claim hardens — F2a retrieved the abstract only.
2. SUR-0021 needs a targeted search for exact "write-time interference cancellation" prior art in ML venues before prototype investment (F2b's pre-distortion analogy is from communications engineering).
3. DBLP, Semantic Scholar, OpenAlex and general web HTML search were blocked/unavailable in this environment; verification relied on Crossref, arXiv API (https), PMLR, ACL Anthology, papers.nips.cc. A next-phase librarian pass should sweep the Top 100 (not only the Top 30) with those channels.
4. The label NOVEL remains unissued; POTENTIALLY_DISTINCT is the strongest label in use (2 cases), both carrying open-verification items.
