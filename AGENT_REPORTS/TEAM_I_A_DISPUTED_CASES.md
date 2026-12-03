# TEAM-I-a — Disputed Exclusion Cases: Verdict Report

**Work unit:** ckpt_20261202_213658_ist_wu3_full_audit_screening — MASTER DIRECTIVE 2, Task 6-i-a
**Analyst:** TEAM-I-a (disputed-exclusion-cases)
**Date:** 2026-12-02 (Asia/Kolkata program clock)
**Scope:** Six disputed entries only — IDEA-0119, IDEA-0353, IDEA-0269, IDEA-0333, IDEA-0430, IDEA-0241.
**Read-only compliance:** All registry/repository inputs were read-only. Sources: `registry/500_IDEA_REGISTRY.jsonl` (raw entries), `audits/AUDIT_FLAGS.json`, `audits/DUPLICATE_AND_NOVELTY_AUDIT.md`, `audits/PRIOR_ART_AND_NOVELTY_AUDIT.md`, `AGENT_REPORTS/REVIEW-C_MATH_COST_AUDIT.md`, `AGENT_SPEC.md` (exclusion vocabulary). No registry, agent, or audit file was modified. Machine-readable verdicts: `data/exclusion_verdicts_disputed.json`.

**Exclusion vocabulary applied (AGENT_SPEC.md line 29):** *"The final central mechanism of the project can never be: Hebbian learning; sparse networks as a computational shortcut; external retrieval; lookup-based intelligence; hand-written rules; pretrained models/weights; cloud training/inference; Transformer compression disguised as a learning system."* The operative question in every case below is the **central-mechanism test**: is the excluded pattern the *central* mechanism, or is there a genuinely learned abstraction that remains independently usable (deletion test: *remove the store — does a functional learner remain?*).

---

## 0. Summary of verdicts

| # | Idea | Name | Flag in registry | Exclusion test applied | Verdict | Confidence |
|---|------|------|------------------|------------------------|---------|------------|
| 1 | IDEA-0119 | Generalized-Episode Transform Store | `lookup-based` (registry-set) | lookup-replaces-learning | **EXCLUDED** | high |
| 2 | IDEA-0353 | Elite-Grid Training Archive | `lookup-based` (agent self-set) | lookup-replaces-learning | **EXCLUDED** | high |
| 3 | IDEA-0269 | Phase-Lock Gated Memory Writes | `["none"]` — disputed | hebbian-activity-product (`hebbian-only`) | **EXCLUDED** | high |
| 4 | IDEA-0333 | Guessing-Order Acquisition | `["none"]` — disputed | lookup-replaces-learning | **EXCLUDED** | high |
| 5 | IDEA-0430 | Clonal Detector Population Memory | `["none"]` — disputed; RD pair with TEAM10B-01 | lookup-replaces-learning | **EXCLUDED** | high |
| 6 | IDEA-0241 | Predictive-Value Memory Writes | `["none"]` — disputed | retrieval-replaces-learning | **EXCLUDED** | high |

Net result: **6 / 6 EXCLUDED**. All four of REVIEW-C's exclusion-flag disagreements (0269, 0333, 0430, 0241) are **upheld with explicit mathematics**; both pre-existing registry flags (0119, 0353) are **confirmed correct**. No verdict required UNRESOLVED — in every case the entry's own `mathematical_sketch` contained the decisive information.

---

## 1. IDEA-0119 — Generalized-Episode Transform Store (TEAM02B-25, TEAM-02B)

**Registry flag:** `lookup-based`. **Dispute:** do stored exemplars / archive lookup constitute the CENTRAL intelligence mechanism, or does a genuinely learned abstraction remain independently usable?

### (a) Update equations, verbatim from `mathematical_sketch`
> commit μ iff P(success | μ on co-occurring pairs) > p*; ŷ = μ(argmax_i sketch_sim(x, s_i)); store bound: |E_sketch| + |M| ≤ B

### (b) Factor roles
| Factor | Role |
|---|---|
| s_i (i over E_sketch) | stored episode sketches — **exemplar memory content** (lookup targets) |
| argmax_i sketch_sim(x, s_i) | similarity **retrieval** over the archive — selection operator; performs no output computation |
| μ (map library M) | validated inter-episode transform — learned-by-acceptance abstraction whose **input is always a retrieved anchor** |
| p* | acceptance threshold — validation **gate** on map commit |
| B | store budget — capacity gate |

### (c) Exclusion test applied
**lookup-replaces-learning** (deletion/central-mechanism form).

### (d) Mathematical argument
The inference equation is irreducibly retrieval-first: ŷ = μ(argmax_i sketch_sim(x, s_i)). The transform μ consumes the argmax-selected anchor; μ is undefined without an exemplar argument drawn from E_sketch. The commit rule validates maps only on **co-occurring pairs drawn from the store** — the supervision for map acceptance is itself a functional of the archive.

Deletion test: set E_sketch = ∅. Then (i) argmax_i has an empty domain → ŷ is undefined; (ii) there are no co-occurring pairs → no new maps can be validated → no learning continues. The map library M is a learned abstraction only in the weak sense of acceptance by a success-frequency gate (a selection rule over candidate transforms, not a parameter update); it is **never independently usable** because no output path exists that does not begin with an archive lookup. There is no head, no parameter vector, no function that produces a prediction without first retrieving an episode.

### (e) Verdict: **EXCLUDED** (lookup-based) — confidence **high**
The registry's flag is **CONFIRMED**. Corroboration from the entry itself: notes admit "anchor matching is retrieval-like"; `failure_modes` places "anchor matching … near exclusion territory."

---

## 2. IDEA-0353 — Elite-Grid Training Archive (TEAM08A-18, TEAM-08A)

**Registry flag:** `lookup-based` (agent self-flagged). **Dispute:** same lookup question. REVIEW-C called this entry an "Offender" (hidden-cost row 4: "Persistent O(C·d) = C full parameter copies… deployment = nearest-elite retrieval (lookup-flavored)"), and the prior-art audit (line 91) already calls the flag "exemplary exclusion-flag use."

### (a) Update equations, verbatim from `mathematical_sketch`
> A[c] ← x if c = b_φ(x) and q(x) > q(A[c]) (or c empty); parent sampling: c′ ~ N(b_φ(parent), σ_b); output: ŷ(x) = Σ_{c∈N(x)} K(d_b(x,c))·g(A[c], x) / Σ K

### (b) Factor roles
| Factor | Role |
|---|---|
| A[c] | elite parameter vector stored at descriptor cell c — **exemplar memory**; `memory_hypothesis` says verbatim "the archive IS the model" |
| b_φ | co-trained descriptor embedding — genuine learned parameters, but they emit **niche coordinates only, never predictions** |
| q(x) | quality/fitness evaluation — replace-if-better comparison signal, not an error gradient |
| K(d_b(x,c)) | kernel over descriptor distance — **retrieval weighting** |
| g(A[c], x) | forward computation of a retrieved frozen elite on x |
| N(x) | nearest-descriptor cell neighborhood — retrieval set |

### (c) Exclusion test applied
**lookup-replaces-learning**.

### (d) Mathematical argument
The output equation is **kernel k-nearest-neighbor regression over stored parameter vectors**: every factor of ŷ(x) = Σ_{c∈N(x)} K(d_b(x,c))·g(A[c],x)/ΣK is indexed by a retrieved archive cell. b_φ is genuinely learned, but it has **no path to the output** without A: delete the archive and b_φ still maps x to a descriptor coordinate where there is nothing to blend — ŷ is undefined. There is no output head outside the archive.

The training side is replace-if-better wholesale substitution A[c] ← x if q(x) > q(A[c]): no long-lived parameter ever changes as a computed function of the data; "learning" is population replacement inside a store. Elites change only through mutation ("no gradient step," per `adaptation`). The structural signature — **store-is-model + retrieval-at-inference + replace-at-training** — is exactly lookup-replaces-learning. The entry's own self-flag and memory_hypothesis sentence concede the point.

### (e) Verdict: **EXCLUDED** (lookup-based) — confidence **high**
Flag **CONFIRMED**; the entry remains what the prior-art audit called it: the exemplary, honestly-flagged instance of this exclusion class.

---

## 3. IDEA-0269 — Phase-Lock Gated Memory Writes (TEAM06A-10, TEAM-06A)

**Registry flag:** `["none"]`. **Dispute:** REVIEW-C (§7 item 1) says the hebbian-only flag applies; the agent pre-conceded the decision to reviewers ("if reviewers judge otherwise, the hebbian-only exclusion flag applies"). The directive requires the activity-product test applied RIGOROUSLY, without clearing unless the mathematics supports it. **The mathematics does not support clearing it.**

### (a) Update equation, verbatim from `mathematical_sketch`
> Δw_ij = η·s_ij·x_i·x_j − λ·w_ij , s_ij = max(0, cos(φ_i − φ_j)) ; recall threshold Θ_ij = Θ_0 / (1 + w_ij/w_0)

### (b) Factor roles
| Factor | Role |
|---|---|
| x_i | fast-circuit **ACTIVITY** of unit i — factor 1 of the plasticity product. **Not** an error/surprise/target-minus-actual signal |
| x_j | fast-circuit **ACTIVITY** of unit j — factor 2 of the product. **Not** an error/surprise/target-minus-actual signal |
| s_ij = max(0, cos(φ_i − φ_j)) | phase-lock **GATE** ∈ [0,1], computed from the oscillatory phases of the *same two units* — an **activity-derived** local plasticity modulator; not an error signal |
| η | learning-rate constant |
| λ·w_ij | weight **decay** (regularization; not a learning signal) |
| Θ_ij | read-out threshold, a function of stored w — recall-side, not learning-side |

### (c) Exclusion test applied
**hebbian-activity-product**, per the directive's strict form: *does any long-lived parameter change as a product of two locally-active signals where NEITHER factor is a derived error/surprise/target-minus-actual signal?*

### (d) Mathematical argument — the four steps of the rigorous test
1. **Longevity.** w_ij is long-lived by the entry's own retention field: "Binding weights are persistent slow weights … they survive idle periods proportional to tau_slow." ✓
2. **The product and its factors.** The driving term is η·s_ij·(x_i·x_j). The product is x_i·x_j — two locally-active signals. Factor roles: x_i = activity, x_j = activity. Neither is a derived error, surprise, or target-minus-actual signal. The entry confirms this structurally: "no labels are needed for binding formation"; "bindings form unsupervised"; the only label-trained component ("downstream heads train on whatever task labels exist") **never touches w_ij**. There is no third factor anywhere in the rule carrying error/reinforcement information. ✓
3. **Does the gate change the rule family?** s_ij = max(0, cos(φ_i − φ_j)) is computed from φ_i, φ_j — the phases of the same two activities — so even treating it as a third factor, it is activity-derived, not error-derived. Functionally it is a per-pair, per-time plasticity scalar: effective learning rate η_ij(t) = η·s_ij(t). Limit check: set s_ij ≡ 1 and the rule becomes **exactly** the textbook decayed Hebbian outer product Δw = η·x_i·x_j − λ·w. A time-varying local learning rate does not move a rule out of the Hebbian family (the same relation holds for trace rules and oscillatory-gated Hebbian variants). ✓
4. **Centrality.** The persistent memory IS the binding matrix w (representation: "Slow weights store a binding matrix of coherently-related feature pairs"), and recall runs through it (Θ_ij = Θ_0/(1 + w_ij/w_0)). Substituting any non-Hebbian write rule annihilates the mechanism; the gate only decides *when* the Hebbian write fires. So the Hebbian term is the central mechanism and the phase-lock gate is a modulator. ✓

### (e) Verdict: **EXCLUDED** (hebbian-only) — confidence **high**
The hebbian-activity-product test **fires** on all four steps. REVIEW-C's verdict is upheld; the agent's pre-concession is honored; flag `hebbian-only` is warranted. (Context note: DUPLICATE_AND_NOVELTY_AUDIT line 41 places IDEA-0269 in a >0.55 similarity cluster {0269, 0339} "gated writes" — consistent with the gate being a modulator shared across a family.)

---

## 4. IDEA-0333 — Guessing-Order Acquisition (TEAM07-44, TEAM-07)

**Registry flag:** `["none"]`. **REVIEW-C's exact objection (§7 item 3, verified verbatim):**
> "agent argues 'not lookup-based: the mechanism is the adaptive ordering rule.' REVIEW-C partially disagrees: acquisition is ordering learning, but inference is context-indexed list lookup; under the spec's central-mechanism test the entry should carry `lookup-based` for exclusion review."

(Row 149 adds: candidate generation for large vocabularies is undefined; #ctx×k storage grows with the stream.)

### (a) Update equations, verbatim from `mathematical_sketch`
> Code cost: L = Σ_t log2(rank_t + 1); update: pos(c) ← max(1, pos(c) − Δ·1[correct] + δ·1[wrong]) with Δ = 1/(pos(c)+1); rank-distribution entropy is the live loss

### (b) Factor roles
| Factor | Role |
|---|---|
| pos(c) | current list position of candidate c in its context's ordered list — **STATE** (stored content), not a parameter of any function |
| 1[correct] / 1[wrong] | binary outcome indicators (actual next event vs guessed candidate) — a **sign-only discrete error signal**; genuine outcome-driven learning |
| Δ = 1/(pos(c)+1) | rank-weighted step size — state-dependent learning rate of the move-to-front family |
| rank_t | rank at which the correct candidate was found — outcome of a list walk |
| L = Σ_t log2(rank_t+1) | codelength objective over the rank distribution |

### (c) Exclusion test applied
**lookup-replaces-learning** (central-mechanism form).

### (d) Mathematical argument
First, the honest nuance (the reason REVIEW-C wrote "partially"): the update rule *is* a learning rule — 1[correct] is an error indicator, and list positions genuinely change as a function of the data stream. Acquisition is ordering learning.

But the deletion test is decisive. The representation field states "**no continuous parameters**"; the adaptation field states "**list order is the entire model**." The only persistent learned content is the set of context-indexed ordered lists {L_ctx}. Inference is "walk the list from the top and emit the first confident candidate" — the output **is the head of a stored list**, i.e., a context-keyed table lookup. Generalization is "new contexts inherit list priors from similar context clusters" — nearest-cluster list copy, again retrieval from the store. The update rule reorders stored entries; it changes no parameter of any function that could emit a prediction without the lists.

Deletion test: remove the context-indexed lists → **100% of predictive capacity disappears** (there is nothing else in the system). The learning process and the lookup structure are the *same object*: what is learned is the content of the lookup table, and at deployment the lookup is the central mechanism. That is precisely what the spec's central-mechanism test excludes, and precisely REVIEW-C's position.

### (e) Verdict: **EXCLUDED** (lookup-based) — confidence **high**
REVIEW-C's objection **VERIFIED** against the raw entry; flag `lookup-based` warranted. (Residual nuance, recorded for fairness: the acquisition signal is genuinely outcome-driven, so a re-scoped variant in which the ordering rule is a parametrized function rather than the stored lists themselves could be eligible — but *as recorded*, the lists are the model.)

---

## 5. IDEA-0430 — Clonal Detector Population Memory (TEAM10A-10, TEAM-10A)

**Registry flag:** `["none"]`. **REVIEW-C's exact objection (§7 item 4, verified verbatim):**
> "agent flags cross-team dedup (vs TEAM10B-01) but not exclusion. REVIEW-C: nearest-key patch retrieval is the central mechanism → `lookup-based` flag warranted; also note TEAM-02B's own reading ('retrieval must not be the acquisition mechanism') — here acquisition *is* keyed retrieval of patches."

**Duplicate-pair context (verified):** AUDIT_FLAGS.json `renamed_duplicates_confirmed` lists **TEAM10A-10 vs TEAM10B-01 = RD** ("error-triggered clonal expansion of the responsible population member", REVIEW-A cluster 3). DUPLICATE_AND_NOVELTY_AUDIT.md §3 row 3: the maintained distinction (patches + lineage mortality vs clone-count recruitment) is "payload semantics, not a different learning mechanism," and §4 recommends archiving TEAM10B-01 and keeping 10A-10 (IDEA-0430) as the clonal-family representative.

### (a) Update equations, verbatim from `mathematical_sketch`
> m(x) = argmin_i dist(x, key_i); on error e: child = (key_i + σ·N(0,I), patch_i + η·e_local); v_i ← v_i + payoff_i − decay; if v_i < 0: cell dies; cap C by lottery

### (b) Factor roles
| Factor | Role |
|---|---|
| m(x) = argmin_i dist(x, key_i) | nearest-key match over stored keys — **RETRIEVAL operator**, used BOTH at inference and to select the clone parent at acquisition |
| e (prediction residual) | **ERROR signal** (target-minus-actual) — but its role is to **edit a stored patch** (patch_i + η·e_local): writes memory-slot content, updates no parameter of a learned function |
| σ·N(0,I) | mutation noise perturbing the stored key — memory-content perturbation |
| v_i ← v_i + payoff_i − decay | viability / demographic **selection** update (hit-rate payoff minus mortality) — selection over stored items, not parameter learning |
| death; cap C by lottery | population capacity control |

### (c) Exclusion test applied
**lookup-replaces-learning**.

### (d) Mathematical argument
Representation: "no central tensor exists"; adaptation: "no gradient and no global parameters." The **only** persistent knowledge is the (key, patch) population.

- **Inference is retrieval:** "find the k nearest keys and apply a weighted combination of their patches to the base predictor output" — kernel-weighted kNN routed by m(x) = argmin_i dist(x, key_i).
- **Acquisition is retrieval:** "On prediction error, the best-matching detector clones with mutation" — the clone parent is selected by the *same* argmin operator, and the child patch is initialized from the parent's stored patch plus the residual. Retrieval is therefore both the deployment mechanism and the acquisition mechanism, confirming both REVIEW-C and TEAM-02B's reading ("retrieval must not be the acquisition mechanism").
- **Deletion test:** remove the population → only the black-box base predictor remains — and the entry's own notes say "The base predictor remains a black box; only the memory mechanism is claimed," i.e., the entire claimed contribution *is* the keyed patch store. Nothing learned survives.
- **Does the error signal rescue it?** No. e enters only as patch-slot content (patch_i + η·e_local): error-triggered **memory insertion**, not error-driven parameter learning. There is no function being fit — patches are stored residual edits and "generalization" is metric interpolation over stored keys.

### (e) Verdict: **EXCLUDED** (lookup-based) — confidence **high**
REVIEW-C's objection **VERIFIED**; flag `lookup-based` warranted. The verdict applies to the whole confirmed clonal family: TEAM10B-01 shares the identical error-triggered clone-the-retrieved-member structure, and the duplicate audit already classifies the difference as payload semantics. If the family representative (10A-10) is excluded as lookup-based, the family's exclusion status follows; the keep-10A-10 representative designation becomes moot for screening purposes.

---

## 6. IDEA-0241 — Predictive-Value Memory Writes (TEAM05-26, TEAM-05)

**Registry flag:** `["none"]`. **REVIEW-C's exact objection (§7 item 5, verified verbatim):**
> "carries `["none"]`; retrieval is framed as 'an OPTION, not the core.' REVIEW-C: the value labels are computed via masked-retrieval ablations, so the learning signal is defined relative to a retrieval store → exclusion review (external-retrieval / lookup-based) should be opened."

(Row 124 adds the cost finding: "Retrospective labels require per-item counterfactual ablation … O(store) replay per item per training cycle … this is the *only* learning signal and scales with store×items.")

**Directive question:** is the learning signal defined by retrieval (which would make it retrieval-replacing-learning)?

### (a) Update equations, verbatim from `mathematical_sketch`
> Write item i iff V(i) > Q; V trained to predict Σ of future Δ² attributable to i (ablation proxy: error increase when i masked from retrieval context); Q ← Q + κ·(write_rate − target)

### (b) Factor roles
| Factor | Role |
|---|---|
| V(i) | meta-head's learned value estimate (expected future error reduction in bits) — the **WRITE SIGNAL**; genuine learned parameters over item features |
| Q | adaptive quota threshold — capacity/rate gate |
| Σ future Δ² attributable to i | V's regression **TARGET** — total squared error reduction attributable to retaining i |
| ablation proxy: err(x, R) − err(x, R∖{i}) | **LABEL GENERATOR** — counterfactual "error increase when i masked from retrieval context"; a **functional of the retrieval store** |
| κ·(write_rate − target) | quota rate control (target-minus-actual on write rate) — a control loop, not the item-learning signal |

### (c) Exclusion test applied
**retrieval-replaces-learning** (the directive's named test for this case).

### (d) Mathematical argument — the learning signal is retrieval-defined, provably
Define the ablation label exactly as the entry does:
  A(i) := err(pred | x, retrieval context R) − err(pred | x, R∖{i})  ("error increase when i masked from retrieval context"),
and note V is trained to predict A(i) (via the Σ future Δ² target, estimated by this proxy).

**Retrieval-removal limit.** Suppose retrieval is what the entry claims — "an OPTION, not the core" — so the predictor does not consult the store at inference. Then ŷ(x;R) ≡ ŷ(x;R∖{i}) for every item i, hence **A(i) ≡ 0 identically**, hence V's regression target is the zero function, hence V learns nothing but noise, hence the write rule V(i) > Q never fires meaningfully and the mechanism is inert. Equivalently: A(i) is a functional of the retrieval store; outside a functioning retrieval loop the supervision signal does not exist (not merely "is noisy" — it is *undefined/zero*).

This yields a **dilemma with no escape**:
- **Horn 1** (retrieval genuinely optional): supervision ≡ 0 ⇒ no learning at all ⇒ the mechanism cannot do what it claims.
- **Horn 2** (retrieval essential): retrieval is part of the central mechanism ⇒ lookup-based / external-retrieval exclusion.

The entry as recorded sits on **Horn 2 by its own words**: `retention` states "retention IS the mechanism's output — the store composition is the learned knowledge about what mattered" (the accumulated knowledge *is* retrieval-store content), and `inference_process` delivers the value through "the predictor consults the store for top-value items when uncertain." The meta-head V is a real learned component with persistent parameters and cross-task generalization claims — but its supervision is a retrieval functional and its purpose is retrieval curation. That combination is exactly retrieval-replacing-learning: the "learning" exists only in service of retrieval and is defined only relative to retrieval.

### (e) Verdict: **EXCLUDED** (retrieval-replaces-learning) — confidence **high**
REVIEW-C's exclusion-review recommendation **UPHELD and sharpened**: not merely a flag-vocabulary question (external-retrieval vs lookup-based), but the retrieval-replaces-learning pattern, established by the retrieval-removal limit above. Salvage note for future re-submission: a re-scoped variant whose labels are defined **without** retrieval (e.g., future-error-reduction under non-retrieval consolidation or replay) would escape this test; as recorded, the label generator is masked-retrieval ablation, so as recorded it is excluded. Corroborating cost finding: the ablation estimator is the *only* learning signal and scales O(store × items) replay per training cycle.

---

## 7. Cross-case observations

1. **The deletion test decided every case.** For all six, the raw `mathematical_sketch` contained enough to run "remove the store → what remains?" without further assumptions: 0119 (empty argmax domain), 0353 (no output path from b_φ alone), 0333 (no parameters outside the lists), 0430 (no central tensor by its own admission), 0269 (s_ij ≡ 1 limit recovers textbook Hebbian), 0241 (A(i) ≡ 0 limit). No UNRESOLVED verdicts were needed.
2. **REVIEW-C's four disagreements are all upheld**, each with the specific mechanism made explicit: 0269 = hebbian-activity-product (gate ≠ error factor); 0333 = lookup (learned ordering lives in the lookup structure); 0430 = lookup (retrieval is both acquisition and inference); 0241 = retrieval-defined supervision (labels ≡ 0 without retrieval).
3. **Pattern worth registry-wide scanning** (echoing REVIEW-C §8.2): entries where the learning signal or the inference path is a functional of a retrieval store. The three recurring shapes found here: (i) output = f(argmax over store) [0119, 0430, 0353]; (ii) store-is-model with "no continuous parameters" [0333]; (iii) supervision = store-ablation functional [0241].
4. **Dedup interaction:** IDEA-0430's exclusion covers its confirmed renamed-duplicate partner TEAM10B-01 (RD, REVIEW-A cluster 3); any downstream counting that keeps TEAM10B-01 alive should inherit this verdict.
5. **No verdict turned on prior art, cost, or confidence** — those are recorded in the source audits (MAP-Elites for 0353; AIS/Kanerva/GNG for 0430; PPM/MTF for 0333; binding-by-synchrony/Hebb for 0269; Titans for 0241) and do not affect exclusion eligibility under the spec's central-mechanism rule.

**Outputs of this task:** `data/exclusion_verdicts_disputed.json` (machine-readable, 6 objects, schema as directed) and this report. No other files created or modified.
