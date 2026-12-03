# TEAM-F1 — PRIOR-ART CITATION VERIFICATION (Task ID 6-f1, MASTER DIRECTIVE 2)

**Work unit:** ckpt_20261202_213658_ist_wu3_full_audit_screening
**Inputs (read-only):** `audits/PRIOR_ART_AND_NOVELTY_AUDIT.md` (REVIEW-B, Days 1–5 INITIAL) and `audits/AUDIT_FLAGS.json` under `cp 2/ckpt_20261202_144523_d1-5_registry_complete/`; registry entries in `inputs/registry_snapshot/500_IDEA_REGISTRY.jsonl` (read, not modified).
**Output record:** `data/citation_verdicts.json` (machine-readable verdicts; this file is the narrative).
**Method:** every verdict below comes from a source I actually opened in this session — arXiv abstract pages (`arxiv.org/abs/…`), the arXiv API, Crossref REST records (`doi.org`), the ACL Anthology page, PMLR proceedings page, the NeurIPS 2019 proceedings page, and (for two authorship questions) the arXiv **LaTeX sources** of citing papers (`arxiv.org/e-print/…`, `.bbl`/`.tex` inspected). DBLP (anti-bot), Semantic Scholar (429 throughout), OpenAlex (daily network budget exhausted — same block REVIEW-B hit), and DDG/Bing HTML were blocked; Crossref + arXiv + open proceedings pages were sufficient. No reference is cited that was not opened; **nothing is fabricated.**

---

## 1. The five MISSING-CREDIT cases (Directive §5.D) — all flagged prior art VERIFIED

| # | IDEA (prov) | Flagged prior art | Verdict |
|---|---|---|---|
| 1 | IDEA-0027 (TEAM01B-07) Tied Backward Autoencoder Chain | target-propagation decoders (Bengio 2015 / DTP) | **VERIFIED_WITH_CORRECTION** |
| 2 | IDEA-0016 (TEAM01A-18) Learned Relay Automaton Credit | per-edge learned credit = DNI/synthetic gradients (Jaderberg 2017) | **VERIFIED** |
| 3 | IDEA-0113 (TEAM02A-05) Thermodynamic Sampling Substrate | Boltzmann-machine posterior-sampling lineage (1985) | **VERIFIED** |
| 4 | IDEA-0136 (TEAM03A-19) Reuse-Fit Class Decay Curves | half-life regression / spaced repetition (Settles & Meeder 2016) | **VERIFIED** |
| 5 | IDEA-0418 (TEAM09A-16) Convexity-Fit Conceptual Metric Tensor | Gärdenfors Conceptual Spaces (2000) | **VERIFIED** |

REVIEW-B's mechanism-level judgment was right in **all five cases**; each flag survives verification, so the corrected attributions below are additive credits, not reversals. (Why IDEA-0027 carries WITH_CORRECTION is explained in §1.1.)

### 1.1 IDEA-0027 — target propagation (VERIFIED_WITH_CORRECTION)

Registry text: "layer k reconstructs layer k−1's inputs as local targets … chaining these reconstructions upward"; cites autoencoders + feedback alignment only.

- **Verified:** Bengio, Lee, Bornschein, Mesnard & Lin, *Towards Biologically Plausible Deep Learning*, arXiv:1502.04156 (2015) — target propagation proper. Lee, Zhang, Fischer & Bengio, *Difference Target Propagation*, ECML PKDD 2015, LNCS, DOI 10.1007/978-3-319-23528-8_31 (arXiv:1412.7525). Both opened directly; authors confirmed on the abs pages.
- **Correction applied:** REVIEW-B §3 row 8 said the registry/TEAM-01B author list "Saatchi, Hu" looks confabulated and proposed "Lee, Zhang, Fischer, Bengio" — my opening of both the Crossref record and the arXiv page **confirms REVIEW-B's correction exactly** (no Saatchi, no Hu). One refinement: "Saatchi" is plausibly a corruption of "Saizheng" (Zhang's given name), suggesting merge-pipeline corruption rather than invention — consistent with AUDIT_FLAGS.json's citation-repair note about TEAM-01A bracket corruption.
- **Unresolved label:** REVIEW-B's shorthand "LDRP" could not be expanded to any verifiable paper (arXiv title/abstract searches for LDRP + target propagation returned nothing). I replaced it with the two exact verified references above.
- **Corrected attribution (2–3 sentences):** Credited prior art: target propagation — layer-local inverse/generator maps that supply layer targets by reconstruction instead of transported gradients — Bengio et al. (arXiv:1502.04156, 2015) and Lee, Zhang, Fischer & Bengio (ECML PKDD 2015; arXiv:1412.7525); chained local reconstruction targets as the credit channel are therefore not new, and the correct DTP author list is Lee, Zhang, Fischer & Bengio. Potentially distinct: rank-budgeted backward fidelity (chained decoders with explicit rank budgets controlling the credit channel), which neither TP nor DTP has; the entry should rest its delta on that, not on chained reconstruction itself.

### 1.2 IDEA-0016 — DNI / synthetic gradients (VERIFIED)

Registry: per-edge "relay cells whose credit-passing rule is itself learned"; distinction text claims prior local rules fix the relay "as identity, transpose, or random."

- **Verified:** Jaderberg, Czarnecki, Osindero, Vinyals, Graves, Silver & Kavukcuoglu, *Decoupled Neural Interfaces using Synthetic Gradients* — arXiv:1608.05343 (2016) and ICML 2017, PMLR v70 (opened the PMLR page: all seven authors, publication date 2017-07-17).
- **Assessment:** DNI *is* a learned per-interface credit-passing rule (each interface learns a module that emits synthetic gradients locally), so a learned per-edge relay is DNI at edge granularity; the entry's "prior local rules fix the relay" claim is false as stated. The genuine residual is the *automaton* rule space (retain/transform state semantics) trained by outcome reinforcement rather than by gradient descent on synthetic-gradient losses — no policy-gradient-trained automaton relay found. Note this attribution fix does **not** overturn REVIEW-C's separate "math_cannot_learn" flag on IDEA-0016; both stand.
- **Corrected attribution:** Credited prior art: Jaderberg et al., *Decoupled Neural Interfaces using Synthetic Gradients* (ICML 2017; arXiv:1608.05343), which already learns, at every network interface, a local module that emits credit without backprop transport; a per-edge relay cell with a learned passing rule is DNI instantiated at edge granularity. Potentially distinct: the relay rule space is an explicit automaton trained by outcome reinforcement rather than gradient descent on synthetic-gradient losses; keep only that delta.

### 1.3 IDEA-0113 — Boltzmann machines (VERIFIED)

Registry: hardware Gibbs-sampling substrate as the learning mechanism; cites only thermodynamic-computing / quantum-annealing hardware (2022–2023, D-Wave 2011).

- **Verified:** Ackley, Hinton & Sejnowski, *A Learning Algorithm for Boltzmann Machines*, Cognitive Science 9(1):147–169, 1985 (Crossref records DOI 10.1016/S0364-0213(85)80012-4, and the reprint DOI 10.1207/s15516709cog0901_7). BM learning literally defines learning as posterior/Gibbs sampling over coupled stochastic units — the missing ancestor of "training as thermalization."
- **Corrected attribution:** Credited prior art: Ackley, Hinton & Sejnowski 1985, which defines learning as Gibbs/posterior sampling over a stochastic coupled-unit network; the hardware citations stand but the 1985 ancestor must be added. Potentially distinct: positioning the substrate as the posterior-over-**parameters** learner (data blocks sequentially re-biasing the stationary distribution over weights) rather than an optimizer or inference sampler.

### 1.4 IDEA-0136 — half-life regression (VERIFIED)

Registry: per-class decay curves "fitted from observed future-reuse statistics"; cites only Ebbinghaus 1885 / Wixted.

- **Verified:** Settles & Meeder, *A Trainable Spaced Repetition Model for Language Learning*, ACL 2016 (DOI 10.18653/v1/P16-1174; ACL Anthology P16-1174 page opened). Half-life regression fits parametric decay half-lives from realized recall statistics per item — i.e., "fitting decay-curve parameters from observed future reuse" is HLR's core move; per-class curves are HLR pooled to the class level.
- **Corrected attribution:** Credited prior art: Settles & Meeder 2016 (with Ebbinghaus already cited). Potentially distinct: the strength **floor that triggers structural compression into class centroids** (forgetting as lossy compression) — HLR schedules reviews but never collapses structure; keep that floor-collapse mechanism as the delta.

### 1.5 IDEA-0418 — Conceptual Spaces (VERIFIED)

Registry: optimize a PSD metric so "every labeled region is as convex as possible"; cites metric learning only (Xing et al. 2002; Weinberger & Saul 2009).

- **Verified:** Gärdenfors, *Conceptual Spaces: The Geometry of Thought*, MIT Press, 2000 (Crossref book record DOI 10.7551/mitpress/2076.001.0001; full title/publisher/year also confirmed by the 2001 Acta Psychologica book-review record, DOI 10.1016/S0001-6918(00)00067-6). Cross-category convexity of concept regions is precisely Gärdenfors' governing axiom.
- **Corrected attribution:** Credited prior art: Gärdenfors 2000; the convexity objective is the operationalization of his axiom, and metric learning supplies only the parameterization. Potentially distinct: jointly **estimating** a single reusable metric tensor from many concepts by optimizing convexity violations — Gärdenfors posits convexity but never fits the geometry from data; state the delta as estimation-not-axiom plus the one-shot new-concept payoff.

---

## 2. The three citations REVIEW-B left UNVERIFIED — all three resolved, each needing a correction

REVIEW-B §2 stated: 9 verified via Crossref, 6 by tagged internal knowledge, **3 unverified** (§3 rows 9, 12, 13). All three resolve to **real work** — but every one of them carries an attribution error that REVIEW-B's internal-knowledge pass did not catch. VERIFIED_WITH_CORRECTION in all three cases.

### 2.1 Row 9 — "Neural Lyapunov Control (Chang, Ro & Kwak, 2019)" → VERIFIED_WITH_CORRECTION

- Opened: NeurIPS 2019 proceedings page `papers.nips.cc/paper_files/paper/2019/hash/2647c1dba23bc0e0f9cdf75339e120d2-Abstract.html` (title + author string "Chien Chang, Nima Roohi, Sicun Gao") and arXiv:2005.00611 metadata.
- **Resolution:** paper is real, NeurIPS 2019 venue correct, so REVIEW-B's "Title plausibly real (NeurIPS 2019 paper of this name)" is confirmed. **Authors must be corrected to Chang, Roohi & Gao**: registry IDEA-0283 (TEAM06B-04) has "Chang, Ro & Kwak, 2019" — "Ro" is a truncation of Roohi, and "Kwak" is simply wrong (third author is Sicun Gao; no Kwak anywhere on the paper).
- Registry fix: IDEA-0283 `closest_prior_art` → "…(Berkenkamp, Turchetta, Schoellig & Krause, 2017; Chang, Roohi & Gao, 2019)".

### 2.2 Row 12 — "Codelength training (Blier & Oord, 2018)" → VERIFIED_WITH_CORRECTION (new author error found)

- Opened: arXiv:1802.07044 (*The Description Length of Deep Learning Models*; authors Léonard Blier, **Yann Ollivier**); arXiv author listing for Blier (no joint paper with van den Oord exists); and the LaTeX bibliography of a citing paper — Bornschein, Li & Hutter, *Sequential Learning of Neural Networks for Prequential MDL* (ICLR 2023; arXiv:2210.07931 source inspected): `\bibitem[Blier \& Ollivier(2018)] "The description length of deep learning models." February 2018.`
- **Resolution:** REVIEW-B's existence call ("internal-knowledge: real; exact title unconfirmed; arXiv-only, not in Crossref") was right on all counts — the paper is a real, arXiv-only preprint. **But the co-author is Ollivier, not (van den) Oord** — a misattribution REVIEW-B did not flag, present in registry IDEA-0312 (TEAM07-14) and IDEA-0240 (TEAM05-25) as "Blier & Oord, 2018" (IDEA-0240 also invents a descriptive title "Prequential coding dissection of neural language modeling"). Registry fix: "Blier & Ollivier, 2018 (The Description Length of Deep Learning Models, arXiv:1802.07044)". This also slightly weakens IDEA-0312/0240's deltas ("Blier & Oord use codelength mainly to evaluate/compare") — the mechanism content matches Blier & Ollivier's paper, so the deltas stand as written, just under the corrected name.

### 2.3 Row 13 — "Weight mirror (Kunin et al., 2019)" → VERIFIED_WITH_CORRECTION (method real, author wrong)

- Opened: arXiv:1904.05391 abstract (*Deep Learning without Weight Transport* — "a neural circuit called a **weight mirror**…"), and the arXiv source of Kunin et al., *Two Routes to Scalable Credit Assignment without Weight Symmetry* (NeurIPS 2020; arXiv:2003.01513), whose text states: "\citet{akrout_deep_2019} **introduced weight mirror (WM)**…" with the bibitem `Akrout, M., Wilson, C., Humphreys, P.C., Lillicrap, T., and Tweed, D. Deep Learning without Weight Transport. arXiv:1904.05391, April 2019.`
- **Resolution:** weight mirror is real but was introduced by **Akrout, Wilson, Humphreys, Lillicrap & Tweed (2019)**, not Kunin et al. Kunin et al.'s actual 2019 paper — *Loss Landscapes of Regularized Linear Autoencoders* (ICLR 2019, arXiv:1901.08168) — is the encoder-decoder weight-symmetry idea (Kunin et al. 2020 explicitly treat it as a concurrent, different approach). Registry IDEA-0008 (TEAM01A-09) fix: "weight mirror (Akrout et al., 2019, arXiv:1904.05391)"; Kunin et al. 2019 may remain as a separate adjacent citation. REVIEW-B's "ICLR-era DFA/weight-transport paper exists" call was directionally right; the attribution needed this fix.

---

## 3. The two UNCERTAIN cases — both resolved via targeted search

### 3.1 IDEA-0017 Phase-Lag Oscillatory Credit (TEAM01A-19) — RESOLVED: the family exists; novelty must be lowered

REVIEW-B could not rule out "a family of published oscillatory/phase-based learning rules" offline. Online verification found that family:

1. **Hoppensteadt & Izhikevich**, *Pattern recognition via synchronization in phase-locked loop neural networks*, IEEE Trans. Neural Networks 11(3), 2000 (DOI 10.1109/72.846744) — phase-locking-based learning/recognition in oscillator networks (with the *Weakly Connected Neural Networks* / associative-memory-of-oscillators line, ICNN'97, Springer 1997).
2. **Ahmadi**, *The Phase Is the Gradient: Equilibrium Propagation for Frequency Learning in Kuramoto Networks* (arXiv:2604.10272, 2026) — abstract opened: "the physical phase displacement under weak output nudging **is the gradient** of the loss" — i.e., phase difference literally serves as the credit/gradient signal; the closest single published analog to IDEA-0017's "error as phase shift consumed by local phase-difference rules."
3. **Karimian et al.** (arXiv:1902.06272, 2019) — synaptic plasticity/learning in Kuramoto phase-oscillator networks.
4. **Scarpetta, Giacco & de Candia** (arXiv:1106.2032, 2011) and **Giacco & Scarpetta** (arXiv:1210.6979, 2012) — plasticity rules that learn **phase-coded** spike patterns via oscillation-phase windows.

**Resolution:** the phase-as-credit idea is not unclaimed territory — verdict moves from UNCERTAIN to *prior art found; keep with lowered novelty/confidence*. IDEA-0017's specific composite (broadcast label-implied target phase φ\* + sign-symmetric sin(ψᵢ − ψ_ref) credit + slow reference recalibration) was **not found verbatim** in arXiv/Crossref/OpenReview-searchable corpora, so the entry can stand as distinct at the specific-rule level only. Action: add sources 1–4 (SuperSpike and STDP are already cited), lower confidence.

### 3.2 IDEA-0306 Transfer-Entropy Synaptic Update Rule (TEAM07-06) — RESOLVED: close family verified, exact rule not found

REVIEW-B suspected the information-theoretic-plasticity line (Toyoizumi et al., 2005) was close but couldn't verify offline.

- **Verified:** **Toyoizumi, Pfister, Aihara & Gerstner**, *Generalized Bienenstock–Cooper–Munro rule for spiking neurons that maximizes information transmission*, PNAS 102(14):5233–5238, 2005 (DOI 10.1073/pnas.0500495102) — a plasticity rule derived by maximizing information transmission (mutual information, not TE). REVIEW-B's hypothesized reference is real and is the correct ancestor to add.
- **Also verified:** **Moldovan, Cătaron & Andonie**, *Learning in Feedforward Neural Networks Accelerated by Transfer Entropy* (arXiv:2104.14616, 2021; extended CNN version arXiv:2404.02943, 2024) — abstracts opened: TE measured on feedback connections modulates a backprop-type training algorithm ("TE measures the relevance of a connection").
- **Not found:** any published rule in which a synapse's **update magnitude is a signed, locally-estimated transfer entropy** with time-lag conditioning (searched arXiv, Crossref, OpenReview search; DBLP blocked — caveat preserved).

**Resolution:** family confirmed close (info-max plasticity + TE-in-training both real); IDEA-0306's exact "signed local TE as the entire update magnitude" mechanism not found verbatim. Action: add Toyoizumi et al. 2005 and Moldovan et al. 2021/2024 to `closest_prior_art`, keep entry, lower confidence to low, retain the "no exhaustive search possible" caveat.

---

## 4. Corrections made to REVIEW-B's claims (summary)

1. **Row 8 (DTP authors) — CONFIRMED.** "Saatchi, Hu" are not DTP authors; Lee, Zhang, Fischer, Bengio verified. Refinement: "Saatchi" ≈ "Saizheng" corruption, not confabulation. (REVIEW-B was right.)
2. **Row 8 label "LDRP" — UNRESOLVED.** No verifiable paper behind the acronym; replaced by exact references in the corrected attributions. (New finding.)
3. **Row 9 — RESOLVED.** Neural Lyapunov Control is NeurIPS 2019, authors Chang, Roohi & **Gao**; registry's "Kwak" is wrong. (REVIEW-B suspected, now confirmed + author fixed.)
4. **Row 12 — RESOLVED + NEW AUTHOR ERROR.** Real arXiv-only preprint, but **Blier & Ollivier**, not "Blier & Oord"; exact title *The Description Length of Deep Learning Models* (arXiv:1802.07044). REVIEW-B did not flag the author problem; IDEA-0312 and IDEA-0240 must be corrected.
5. **Row 13 — RESOLVED + NEW ATTRIBUTION ERROR.** Weight mirror = Akrout et al. 2019 (arXiv:1904.05391), not "Kunin et al., 2019" (that is a different real paper, ICLR 2019 arXiv:1901.08168). IDEA-0008 must be corrected.
6. **Rows 7 & 11 spot-checks — CONFIRMED.** FTRL-Proximal as cited ("Ad click prediction: a view from the trenches") is KDD **2013** (DOI 10.1145/2487575.2488200, McMahan et al., Crossref record opened); "observational-equivalence pruning" best match is **Jha, Gulwani, Seshia & Tiwari, ICSE 2010** "Oracle-guided component-based program synthesis" (DOI 10.1145/1806799.1806833). Both of REVIEW-B's proposed fixes are correct as written.
7. **Fabrication assessment — unchanged:** no fabricated citations found; all three former UNVERIFIED rows resolve to real work whose problem is *imprecision* (wrong author/venue detail), consistent with REVIEW-B's overall finding.

## 5. Honesty of the tool trail

Every source above was opened this session; the retrieval log (queries and fetched pages, including the two e-print source inspections) is reproducible from the URLs recorded in `citation_verdicts.json`. Blocked channels (DBLP anti-bot, Semantic Scholar 429, OpenAlex daily-budget — the same block REVIEW-B reported, DuckDuckGo/Bing HTML) are disclosed rather than worked around with fabricated substitutes. The OpenReview v1 search endpoint was used for negative-result searches (no "weight mirror" or Blier-Oord title match), not as a positive evidence source.

**Bottom line for the screening funnel:** all five §5.D missing-credit flags stand and now have verified, precise citations + corrected attribution texts in `data/citation_verdicts.json`; all three REVIEW-B "Days 6–9" unverified citations are resolved (real, each with an author fix); both UNCERTAIN verdicts downgrade to "prior-art family verified, keep with lowered novelty/confidence + added citations." No registry file was modified.

*— TEAM-F1, 2026-12-02 session.*
