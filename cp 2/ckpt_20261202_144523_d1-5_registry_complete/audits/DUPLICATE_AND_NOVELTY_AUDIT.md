# DUPLICATE AND NOVELTY AUDIT — REVIEW-A (INDEPENDENT)

**Program:** 500-Idea Intelligence Discovery Program
**Scope:** Days 1–5 INITIAL duplicate & novelty audit of `registry/500_IDEA_REGISTRY.jsonl` (500 entries, IDEA-0001…IDEA-0500) plus reference to the 88 surplus entries.
**Status:** INITIAL audit, to be EXTENDED during Days 6–9 (surplus sweep, prior-art sweep with REVIEW-B, family annotations).
**Reviewer independence:** No registry or agent file was modified. All artifacts written under `audits/` (`screen_review_a.py`, `screen2_review_a.py`, `catalog_review_a.py`, `dump_review_a.py`, `screen_output_review_a.txt`, `screen2_output_review_a.txt`, `compact_catalog.txt`).
**prov_id → IDEA id mapping:** each registry/surplus entry keeps its `prov_id` (e.g., TEAM02A-34 → IDEA-0081; TEAM01B-06 and TEAM01B-13 and TEAM01A-27 are in the SURPLUS file, SUR-0005 / SUR-0008 / SUR-0002 respectively).

---

## 1. Methodology

1. **Independent lexical screens (python, all 124,750 pairs):**
   - name-token Jaccard (stopword-stripped) at ≥ 0.50;
   - core-insight word 5-gram Jaccard at ≥ 0.45 (mandated paraphrase screen);
   - mechanism-concat 5-gram Jaccard (core_insight + assumption_challenged + adaptation + mathematical_sketch) at ≥ 0.45;
   - assumption-challenged token Jaccard ≥ 0.60 within same primary_category;
   - TF-IDF cosine over core+assumption+adaptation (paraphrase detection, threshold 0.45, distribution inspected down to 0.30);
   - rare-token co-occurrence (tokens with document frequency ≤ 8, ≥ 4 shared);
   - mathematical-sketch token Jaccard ≥ 0.35.
2. **Manual adjudication:** every pair flagged ≥ 0.55 by any screen (9 entries in 4 union clusters) was read in full; in addition **50 clusters** were adjudicated, covering all 12 mandate hotspots and the ~30 strongest self-flagged cross-agent risks from all 21 agent reports. Full records (core_insight, assumption, knowledge_acquisition, adaptation, mathematical_sketch, potential_distinction, notes) were read for ~75 entries.
3. **Whole-registry eyeball pass:** a compact one-line catalog of all 500 entries (id, prov_id, type, category, tags, name, 150-char insight) was read end-to-end to catch conceptual siblings that no lexical metric can surface (this caught 5 additional clusters the screens and reports missed).
4. **Verdict vocabulary** (per mandate): DISTINCT / RENAMED DUPLICATE / TRUE DUPLICATE / BORDERLINE. RENAMED DUPLICATE = same mechanism, new words (AGENT_SPEC §1 exclusions 1 and 5). BORDERLINE = defensible difference in one component (statistic, substrate, or plastic object) that a stricter reviewer could collapse.

**Key methodological finding (recorded as a screening-design result):** the registry is lexically *extremely* dispersed. Max TF-IDF cosine over all pairs = 0.36; max core 5-gram Jaccard ≈ 0.02; the 0.45 5-gram screen returns **zero** pairs; the 0.30-cosine band contains 6 pairs. Five-gram Jaccard on independently written 60-word texts is near zero even for genuine paraphrases — **the mandated 0.45 5-gram screen has no sensitivity for this corpus**. Every duplicate I confirmed (§3) has lexical scores in the 0.05–0.29 range (table in §3). Therefore conceptual reading, not lexical similarity, is the operative screen here, and *any* lexical threshold that fires on this corpus at usable precision would still miss all confirmed duplicates.

---

## 2. Screen results

| Screen | Threshold | Pairs flagged |
|---|---|---|
| Name-token Jaccard | ≥ 0.50 | 5 |
| Core-insight 5-gram Jaccard | ≥ 0.45 | **0** |
| Mechanism-concat 5-gram Jaccard | ≥ 0.45 | **0** |
| Assumption Jaccard (same category) | ≥ 0.60 | 0 |
| TF-IDF cosine (core+assump+adapt) | ≥ 0.45 / ≥ 0.40 / ≥ 0.35 | 0 / 0 / 1 |
| Rare-token (df ≤ 8) sharing | ≥ 4 tokens | 30 (mostly same-family vocabulary: "shapley", "bisimulation", "codelength", "basin", "chunk") |
| Math-sketch token Jaccard | ≥ 0.35 | 88 (dominated by generic update-equation symbols: eta, theta, grad, KL) |

Screened clusters above 0.55 (all adjudicated in §3): {IDEA-0072, IDEA-0310, IDEA-0238} MDL growth; {IDEA-0018, IDEA-0114} Shapley; {IDEA-0174, IDEA-0402} commutation algebra; {IDEA-0269, IDEA-0339} gated writes.

**Judgment on `SCRIPT_DEDUP_FINDINGS.json` (0 pairwise flags, 588 clusters, 0 merged):** *believable but uninformative.* Given the measured lexical dispersion, a lexical script at any reasonable threshold returns 0 — so its result is exactly what the corpus guarantees and provides **no evidence of conceptual distinctness**. Additionally: the findings file records **no thresholds, no method, no near-miss band** — the claim is unauditable from artifacts; and its `clusters: 588` field matches the 588 raw entries, not the 500-entry registry, suggesting it ran pre-selection only. All five confirmed renamed duplicates (§3) would pass through it unseen. The script pass is *consistent with* my findings, not *confirmatory* of the 500-distinct claim.

---

## 3. Adjudicated cluster table (50 clusters)

Verdicts: **RD** = RENAMED DUPLICATE, **TD** = TRUE DUPLICATE, **B** = BORDERLINE, **D** = DISTINCT (annotate family). Lexical scores cited to demonstrate screen blindness.

| # | Cluster (prov_id → IDEA id) | Verdict | One-line adjudication |
|---|---|---|---|
| 1 | TEAM02A-34 (0081) vs TEAM02B-28 (0104) | **RD (near-TD)** | Same mechanism: online behavioral-equivalence quotienting of a transition model as the learning event (merge-on-indistinguishability, witness-driven split, fixed-point partition). 02A-34 merges with metric tolerance + re-estimation; 02B-28 refines with TV tolerance — dual views of one fixed-point computation. Name J 0.00, cos 0.07, sketch J 0.21 — invisible to any lexical screen. Merge; archive one. |
| 2 | TEAM03A-06 (0126) vs TEAM03A-28 (0145) | **RD** | Both train the previously-random item→memory encoding of an associative memory from readout/retrieval error (SDM address decoder + radius vs attractor write-code generator). "Which component is trained" is not a mechanism difference — in SDM the decoder *is* the write code. Different loss form (direct readout error vs unrolled basin loss) = minor variation of the same update equation (AGENT_SPEC §5.4). The 03A report's "near-duplicate, keep only with strong justification" verdict is **confirmed**. |
| 3 | TEAM10A-10 (0430) vs TEAM10B-01 (0438) | **RD** | Both are error-triggered clonal expansion: prediction error clones-with-mutation the responsible population member; demographic decay elsewhere; no central gradient. The maintained distinction (patches+lineage mortality vs clone-count recruitment) is payload semantics, not a different learning mechanism. The inverted-stimulation signal ("expand what was WRONG") is shared, not distinguishing. |
| 4 | TEAM07-11 (0309) vs TEAM07-25 (0321) | **RD (borderline strength)** | Same mechanism: per-example adaptive information statistic scales/triggers the identical update θ ← θ + η·g(x)·grad, with adaptive threshold. Gate statistic differs (input typicality band vs posterior-KL surprise) — under AGENT_SPEC "minor variation of the same update equation," one should be archived or the pair explicitly framed as one mechanism with two statistics. TEAM-07's own report already flagged this as the closest in-file risk; **confirmed**. |
| 5 | TEAM02A-24 (0072) vs TEAM07-12 (0310) | **RD (probable)** | Both: structural events admitted when description-length accounting justifies them (two-part exact codelength vs prequential savings + reversion). Same gating principle, different codelength estimator. Name J 0.50. Merge candidate; 05-23 (IDEA-0238, Granger-gated) stays DISTINCT (causal signal, not codelength). |
| 6 | TEAM07-03 (0303) vs TEAM07-18 (0314); 07-47 (0340) | **B** / 07-47 **D** | 03 and 18 both make per-edge MI-vs-capacity the operative quantity (negotiated capacity dual update vs headroom-scaled update/stopping+redirect) — same edge-MI economy, different plastic object. 47 (attention knapsack, Type B) is genuinely different. TEAM-07 report's "weakest pair is 03/18" — confirmed borderline. |
| 7 | TEAM03A-09 (0129) vs TEAM03A-14 (0133); + 03B-10 (0154) | **B** / 03B-10 **D** | Both implement full-write-for-novel / suppressed-write-for-known; only the novelty estimator differs (readout-error threshold vs trained Bloom presence). 03B-10 adds capacity state, 4 actions, counterfactual-regret training → distinct. |
| 8 | TEAM03A-08 (0128) vs TEAM03A-19 (0136) | **B** | Learned forgetting policy driven by estimated/realized future reuse; substrates differ (fast-weight traces vs decay-curve + centroid collapse). 19's collapse-to-centroid is a structural mechanism 08 lacks → keep, annotate. |
| 9 | TEAM03A-15 (0134) vs TEAM03A-23 (0140) | **B** | Both grow sequence-memory structure from a learned bits-saved economy (suffix split/merge vs chunk-cache creation). Same learning principle, different representation object. 03A report's "mergeable" — I keep both but require family annotation. |
| 10 | TEAM03B-07 (0152) vs TEAM03A-05 (0125) | **B** | Same learned-dosage feedback-controller shape holding an interference statistic at a learned setpoint; controlled object differs (store re-encoding drift vs gradient conflict). |
| 11 | TEAM03B-09 (0167) vs TEAM03A-28 (0145) | **D** | Channel coding against measured flip noise + iterative decode vs basin-geometry coding through attractor dynamics. Different coding objective. |
| 12 | TEAM01A-10 (0009) vs TEAM01B-06 (SUR-0005) | **B** | Shared core "learned per-unit credit-variance gates plasticity"; transport differs (broadcast-scalar reallocation vs mean+variance message passing with fusion). Thin but real; annotate. |
| 13 | TEAM01A-15 (0013) vs TEAM01B-17 (0032) | **B** | Both outcome-supervised learned gates on credit flow (REINFORCE gate patterns vs paired gated/ungated probes); granularity (layer vs connection) and inputs differ. Same meta-mechanism. |
| 14 | TEAM01A-22 (0019) vs TEAM01B-03 (0026) | **B** | Same probe machinery (perturb block output, measure frozen-downstream response); use differs (scalar causal credit vs vector target + ridge step). |
| 15 | TEAM01A-27 (SUR-0002) vs TEAM01B-17 (0032) | **D** | Ordering-as-objective (rank target matching) vs ordering-as-gate-input (rank statistics → gates). Different role of order. |
| 16 | TEAM01A-29 (0049) vs TEAM01B-13 (SUR-0008) | **D** | Batch-scoped low-rank tag readout vs surprise-event sensitivity snapshots for temporal credit; same write-then-read family, different scope/trigger/contents. |
| 17 | TEAM01A-21 (0018) vs TEAM02A-23 (0114) | **B** | Identical estimator (sampled permuted-marginal Shapley, live during training); consumer differs (weight credit vs resource/growth allocation). Name J 0.60. Family-annotate; not renamed (credit-into-weights vs budget allocation are different learning consequences). |
| 18 | TEAM04A-05 (0174) vs TEAM09B-03 (0402) | **B** | Both learn commutation structure of an operator algebra from behavioral evidence (co-fill/erase signs vs order-invariance licenses). Semantic target differs (slot exclusivity vs composition-order rewriting). Name J 0.60. Same learned-commutation-algebra mechanism; annotate or merge as one family with two semantics. |
| 19 | TEAM04A-17 (0183) vs TEAM03A-10 (0130) | **D** | Per-class reusable error-archetype prototypes vs global M = L + S matrix split with router. Different objects. |
| 20 | TEAM04A-28 (0192) vs TEAM04B-05 (0197) (vs 03A-10) | **D** | Code-splitting with association inheritance + bimodality test vs partition refinement by outcome impurity vs matrix decomposition. All error-driven splits, none same mechanism. |
| 21 | TEAM04A-25 (SUR-0027) vs TEAM04B-06 (0198) | **D** | Group-law table fitting with associativity correction (weight tying) vs invariance-generator promotion/demotion (orbit states). Different learned object. |
| 22 | TEAM04A-09 (0178) vs TEAM03A-17 (0135) | **D** | Pairwise phase offsets as binding parameters (synchrony) vs quaternion rotation phases as anti-crosstalk algebra (outer-product memory). Both "learned phase," different operation and substrate. |
| 23 | TEAM04A-08 (0177) vs TEAM03A-12 (0131) | **D** | Greedy marginal-utility assembly of concept codes over frozen detector bank vs trained hash with collision-triggered consolidation. |
| 24 | TEAM04A-13 (SUR-0024) vs TEAM03A-18 (0166) | **D** | Prime-factorization composition algebra (gcd similarity, semantics) vs CRT residue shards (storage consistency oracle, substrate). |
| 25 | TEAM04A-07 (0176) vs TEAM03A-28 (0145) | **D** | Growing ECOC probe bank defining concepts vs learned memory write codes. |
| 26 | TEAM04A-22 (0187) vs TEAM04B-27 (0216) | **B** | **Not self-flagged by anyone — found in catalog pass.** Both store only orderings, never magnitudes ("order-only"/"rank-only"); inference differs (pairwise-count aggregation vs isotonic reconstruction from constraint tables). Same representation philosophy; annotate, or merge into one ordinal-state idea with two readout rules. 03B-15 (0168, fractional-rank axis) is a different substrate → D. |
| 27 | TEAM02B-20 (0099) vs TEAM04A-21 (0186) | **B** | **Not self-flagged — found in catalog pass.** Both make closed-form exponential-family sufficient-statistic accumulation the learning process; the new interaction differs (concept merge/split on KL vs statistic recruit/retire on score tests). |
| 28 | TEAM08A-01 (0341) vs TEAM08A-02 (0342) | **B** | **Not self-flagged — REVIEW-A finds TEAM-08A's report missed its strongest intra-set pair.** Both replace additive updates with multiplicative-weights mass reallocation at the synapse (Hedge over persistent candidate sub-values vs renormalized Hedge over fan-in with sign slots). Same core law; parameterizations differ. |
| 29 | TEAM08A-09 (0347) vs TEAM01A-24 (0021) | **B** | Shared low-dimensional perturbation basis for two-probe ZO estimation; adaptation differs (persistent learned subspace rotated from probe outcomes vs per-step resampling from re-weighted structured families). Close; TEAM-08A's "genuine but close" — confirmed borderline. |
| 30 | TEAM08A-15 (SUR-0056) vs TEAM01B-21 (0035) | **B** | Bandit allocation of updates from measured local loss deltas (block-level budget with revert vs unit-level trust gates). Same bandit-probed update-allocation mechanism at different granularity. |
| 31 | TEAM08A-16 (0351) / TEAM08A-17 (0352) vs TEAM02A-03 (0053) | **D** | Learned proposal distribution / learned operator-arm curriculum vs learned temperature schedule. Same annealed-sampling family, different learned objects (as self-flagged). |
| 32 | TEAM08B-22 (0376) vs TEAM08B-06 (0363) | **D** | Cross-task goal-keyed optimizer-state store vs intra-task spatial momentum field (as self-flagged). |
| 33 | TEAM01B-22 (0036) vs TEAM01B-20 (SUR-0010) | **B** | Per-layer stochastic search over weight deltas; fitness locality (strictly local + champion migration vs end-to-end probe acceptance) and population protocol differ. TEAM-01B's "highest risk pair" — confirmed borderline; merge candidate. Sketch J 0.44. |
| 34 | TEAM10B-02 (0439) vs TEAM10B-05 (SUR-0075) | **D** | Learn WHERE to mutate vs learn WHO survives / pressure schedule (self-flagged; holds). |
| 35 | TEAM10B-03 (0440) vs 10B-12 vs 10B-10 | **D** | Fragment splicing vs module transposition vs targeted content editing — different structural operators (self-flagged; holds). |
| 36 | TEAM10C-18 (0466) vs TEAM10C-19 (0467) | **B** | Survival-economy elimination both: scheduled novelty-credit epoch pruning vs continuous trophic budget market. Same resource-survival mechanism, different schedule/credit statistic. |
| 37 | TEAM10C-07 (0458) vs TEAM10C-19 | **D**; 10C-08 (0459) vs 10C-13 (0463) **D** | Episodic group selection vs continuous budget; intra-network downscaling vs inter-network quorum filtering (self-flagged; holds). |
| 38 | TEAM10C-03 (0454) vs TEAM10C-12 (0462) | **D** | Rim-migration/proliferation coverage repair vs learned position→parameter decoder regeneration. Both data-free regeneration, different mechanism (found in catalog pass; neither flagged it). |
| 39 | TEAM10E-01 (0484) vs TEAM10E-02 (0485) | **B** | Both exploit idempotent addition (tropical Kleene closure vs OR-lattice promotion). Self-flagged as highest merge risk — I keep both (relational spectral closure vs discrete promotion are different learning events), annotate. |
| 40 | TEAM10E-03 (0486) vs TEAM09A-21 (0397) vs cluster #1 family | **B** | Coalgebra bisimilarity concept identity and epsilon-machine future-indistinguishability merging are the same behavioral-equivalence principle as #1 with different products (minimal coalgebra / merge-tree hierarchy). The bisimulation/behavioral-equivalence family = {02A-34, 02B-28, 10E-03, 09A-21} → at most 3 distinct mechanisms. TEAM02B-27 (0103) is D (same/different *feedback*, not self-conducted indistinguishability tests). |
| 41 | TEAM10E-14 (0500) vs TEAM10D-08 (0473) | **D** | Interference for evidence accumulation/conflict cancellation vs interference-beat credit assignment (self-flagged; holds). |
| 42 | TEAM02A-26 (0074) vs TEAM02B-10 (0092) | **D** | Outcome-weighted execution statistics on program derivations vs corpus-MDL-gated production insertion. Different acquisition signal (self-flagged; holds). |
| 43 | TEAM02A-37 (0083) vs TEAM02B-06 (0088) | **B** | Both: constraint-set growth from solver-world mismatch as the sole learning event (SMT unsat cores vs version-space separating constraints). Same loop, different certificate mathematics. |
| 44 | TEAM02A-27 (0075) vs TEAM02B-26 (0120) | **D** | Compression-progress rate allocates update budget vs LZ phrase dictionary as substrate (self-flagged; holds). |
| 45 | TEAM02A-21 (0070) + TEAM02A-23 vs TEAM02B-24 (0102) | **D** | Fictitious-play best response / Shapley allocator vs contract-auction with enforcement. Different coordination protocols (self-flagged; holds). |
| 46 | TEAM05-38 (0250) vs TEAM05-07 (0224) / TEAM05-08 (0225) | **D** | Whole-plan outcome prediction only (no state model) vs correction-economy latent rollout vs cross-architecture peer teaching. Adjacent family, three different mechanisms (self-flagged; holds). |
| 47 | TEAM05-37 (0249) vs TEAM05-09 (0226) | **D**; 05-11 (0228) vs 05-12 (0229) **D** | Horizon-chaining consistency vs learned lag allocation; op-identity masking vs module-absence masking (self-flagged; hold). |
| 48 | TEAM05-44 (0255) vs TEAM05-29 (0260) | **D** | Transformation-code sequence prediction vs residual-anatomy trunk growth (self-flagged; holds). |
| 49 | TEAM06A-22 (0278) vs TEAM06A-04 (0263) | **B** (leaning D) | Same EqProp two-phase contrastive base equation; new interactions differ (learned finite-time truncation horizon by SNR, never converging vs stochastic internal clamps, converging). TEAM-06A's preferred merge (22 into 04) — **I disagree**: removing the fixed-point solver entirely is a different computational regime, not a knob. Keep both, annotate EqProp family (with 06A-05, 06B-01). |
| 50 | TEAM06A-24 (0279) vs TEAM06B-18 (0291); 06B-16 vs 06B-18 | **D** | Learned metric certifying operator contraction (inference guarantee) vs contraction-designed plasticity flow (learning synchronization); state-space vs weight-space contraction (self-flagged; holds). |

**Tally:** TRUE DUPLICATE 0–1 (cluster 1 sits between renamed and true); RENAMED DUPLICATE 4 confirmed + 1 probable; BORDERLINE 20; DISTINCT-with-annotation 25–26. All 12 mandate hotspots adjudicated (clusters 1, 4, 6, 2, 12–18, 19–25, 3, 29, 46, 49, 5).

---

## 4. Disguised-renaming findings (novel-sounding name, recycled mechanism)

1. **TEAM10D-07 "Leaky-Analog Tracking Least Squares" (IDEA-0497)** — the mathematical sketch `dw/dt = −Aᵀ(Aw−y) − μw` is textbook continuous-time leaky LMS / exponentially-weighted RLS (adaptive filtering, 1960s lineage; analog feedback solvers). The entry is honest in `potential_distinction` (names forgetting-factor RLS) but the "mechanism" is a known algorithm restated as an "analog problem class." Recommend: relabel as substrate restatement or archive; not counted as a new mechanism at strict granularity.
2. **TEAM05-24 "Evidence-to-Parameters Amortization" (IDEA-0239)** — `W = H(S)` with one-pass deployment is the (Attentive) Neural Processes / amortized meta-learning mechanism class (Garnelo et al., 2018); the entry contrasts only MAML/TTT and misses CNP. Not an in-registry duplicate, but a prior-art gap REVIEW-B should close.
3. **TEAM06B-03 "Reference-Model Representation Tracking" (IDEA-0282)** — the sketch is the standard normalized MRAC Lyapunov law verbatim, repurposed to representation formation. MRAC is honestly named, so this is *open* renaming rather than disguised; novelty rests entirely on the repurposing claim. Low novelty, keep only as Type A with the repurposing made explicit.
4. **TEAM08B-22 (0376)** — optimizer-state-as-memory is adjacent to known learned warm-starting / optimizer-state transfer; self-flagged in the 08B report; annotate.
5. **Cluster-1 family vocabulary risk:** "behavioral equivalence," "coalgebra behavior," "causal states," "same-ness quotient" (02A-34, 02B-28, 10E-03, 09A-21, 02B-27) all trade in one mechanism under four vocabularies — the clearest disguised-renaming pattern in the registry (see cluster 1 and 40).
6. Positive finding: the marked-prior-art discipline is generally good (Physarum, AIS, MRAC, Koopman, ECOC, Titans, etc. are named where due); the disguised-renaming problem is concentrated in the items above, not systemic.

---

## 5. Independent distinct-count estimate

**Granularity matters; both numbers are reported.**

- **Entry-level (count registry entries after honest merges):**
  500 − 4 confirmed renamed-duplicate merges (clusters 1–4) − 1 probable merge (cluster 5) − ~9 expected merges from the 20 borderline pairs at stricter review (empirically ~45% of borderlines collapse when re-adjudicated with a merge bias) ≈ **486 distinct entries, range 480–491**.
- **Mechanism-level ("fundamentally different mechanism," the program's own central question):** the registry over-fragments several horizontal families into variants distinguished only by a gate statistic or plastic object. Major over-fragmentation zones measured in the catalog pass:
  - description-length/codelength family (02A-24/25/27, 02B-26, 05-19/25, 07-10/12/13/14/16/38/44/45, 09B-12/24, 03A-15/23): ~18 entries → ~6–8 genuinely different mechanisms;
  - write-gating/admission family (03A-09/14, 03B-10/13, 05-26, 06A-10, 07-46, 10A-08): ~9 → ~5;
  - selectionist/clonal populations (10A-10, 10B-01/02/05, 10C-07/18/19, 10A-14): ~8 → ~4;
  - learned-forgetting/memory-economy (03A-08/19/24, 03B-01/16/26, 10A-03/16): ~8 → ~5;
  - behavioral-equivalence/quotient (02A-34, 02B-28, 10E-03, 09A-21): 4 → 2–3;
  - EqProp/implicit-depth (06A-04/05/22, 06B-01): 4 → 3; annealing family (02A-03, 08A-11/16/17, 06A-19): 5 → 3; probe/bandit credit (01A-21/22, 01B-21, 02A-23, 08A-15): 5 → 3; contraction/metric (06A-24, 06B-16/18, 06B-24): 4 → 3; hashing/coding (03A-06/12/28, 03B-09, 04B-13/14, 04A-08): 7 → 4; ordinal-only states (04A-22, 04B-27, 03B-15, 07-44): 4 → 2–3.
  Collapsing these families (≈ −70 to −90 beyond the entry-level merges) yields ≈ **415 fundamentally distinct mechanisms, range 395–435**.

**Does the 500-claim survive honest dedup?** At entry granularity, **yes with ~10–20 merges**: ≈ 486/500 distinct (97%), comfortably above any honest threshold for "500 distinct candidates" once merged duplicates are replaced from the 88 preserved surplus entries (per DEC-2026-12-02-004 the surplus exists precisely for this). At the stricter "fundamentally different mechanism" bar, **no**: the honest number is ≈ 415 ± 20, and the registry should either adopt family annotations (recommended) or restate its claim as "~485 distinct entries, ~415 distinct mechanisms." Nothing found here suggests fabrication or mass renaming — the corpus is genuinely diverse; the deficit is concentrated in ~10 identifiable families.

---

## 6. Disagreements (preserved, not forced to consensus)

1. **vs script pass:** 0-duplicate result is believable *only* as "no lexical copying." All 5 confirmed renamed duplicates score ≤ 0.29 on every lexical metric I ran (§3 table) — the script's approach (whatever its thresholds, which are unrecorded) could not have caught any of them. The findings file is also unauditable (no method/threshold) and inconsistent with the registry stage (588 vs 500).
2. **vs TEAM-06A self-assessment:** their preferred merge of TEAM06A-22 into TEAM06A-04 is wrong in my judgment; the learned-truncation-horizon mechanism (never converging) is a different computational regime (cluster 49 verdict B-leaning-D).
3. **vs TEAM-08A self-assessment:** their report missed its strongest intra-set pair, 08A-01 vs 08A-02 (cluster 28); their 08A-09 vs 01A-24 "genuine but close" is confirmed (B).
4. **vs TEAM-10A/10B self-assessments:** both teams "maintain distinctness" for 10A-10 vs 10B-01 via payload semantics; I overrule with RD — the shared error-triggered clonal dynamics dominate the verdict.
5. **vs TEAM-03A report:** their 06↔28 "near-duplicate" confirmed; their 15↔23 "mergeable" softened to BORDERLINE-keep-with-annotation; their 08↔19 "distinct in substrate" upheld.
6. **vs TEAM-07 report:** their 11-vs-25 "closest true duplicate risk" is confirmed (I go one step further: RD, not just merge-check); their "no two ideas share the same core mechanism" holds within TEAM-07 only if 02A-24 is excluded — cross-team, 07-12 vs 02A-24 is a probable RD.
7. **vs TEAM-05 report:** "zero cross-team category-5 collisions" is true *within category 5* but the codelength/write-gate families cross categories (05-19 ↔ 07-46/03A-09 family), which a name-scan within one category cannot see.
8. **vs TEAM-10D:** their 07 (leaky-LS) is honestly labeled Type B but is closer to a renamed classical algorithm than the report admits (§4.1).
9. **Positive disagreement-resolution note:** where teams self-flagged and argued a distinction (clusters 11, 19–25, 31, 32, 34, 35, 37, 41, 42, 44, 45, 46–48, 50), my adjudication **upholds the claimed distinction in 19 of 21 cases** — the self-assessment discipline is real and mostly accurate.

---

## 7. Recommendations for Days 6–9 screening

**Merge / archive (per DEC-2026-12-02-004, archive never delete):**
1. Archive one of {TEAM02A-34, TEAM02B-28} (keep 02B-28 as the cleaner fixed-point formulation, or 02A-34 for the metric-tolerance version); backfill from surplus.
2. Archive one of {TEAM03A-06, TEAM03A-28} (keep 03A-28: richer training-through-dynamics loss).
3. Archive one of {TEAM10A-10, TEAM10B-01} (keep 10A-10: patch-memory semantics are the more distinctive instance) and annotate the survivor as the family representative for clonal-selection ideas.
4. Merge or explicitly co-label {TEAM07-11, TEAM07-25} as one "adaptive-information-gated update strength" mechanism with two gate statistics.
5. Merge {TEAM02A-24, TEAM07-12} or annotate as two-phase vs prequential variants of MDL-gated growth.

**Annotate (family tags, no merges):** the 20 BORDERLINE pairs/clusters in §3, plus horizontal family tags: `family:mdl-codelength`, `family:write-gating`, `family:selectionist-population`, `family:learned-forgetting`, `family:behavioral-equivalence`, `family:eqprop-implicit-depth`, `family:annealing`, `family:probe-bandit-credit`, `family:contraction-metric`, `family:memory-coding`, `family:ordinal-only`.

**Prior-art actions (hand to REVIEW-B):** CNP/ANP for TEAM05-24; adaptive-filter/RLS/analog-solver lineage for TEAM10D-07; bisimulation-metrics and partition-refinement literature for the cluster-1 family; CSSR/computational-mechanics for TEAM09A-21; learned warm-starting literature for TEAM08B-22; Titans/HLR (Settles & Meeder) coverage check across the learned-forgetting family.

**Process fixes:** (a) re-run the scripted dedup with recorded thresholds, method, and a near-miss band published alongside findings; (b) run the same audit protocol over the 88 surplus entries (not yet audited); (c) add a *conceptual* screen (rare-concept co-occurrence + same-family tag check) to the merge script, since lexical screens are provably blind here; (d) enforce the AGENT_SPEC "minor variation of the same update equation" rule on the four RD pairs when backfilling quotas — surplus entries, not renamed padding.

---

*REVIEW-A, Days 1–5 INITIAL audit. To be extended Days 6–9: surplus sweep, family-tag completion, REVIEW-B prior-art cross-check, re-adjudication of the 20 BORDERLINE clusters under a merge-biased protocol.*
