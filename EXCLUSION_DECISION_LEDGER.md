# EXCLUSION DECISION LEDGER — WU3 (ckpt_20261202_213658_ist_wu3_full_audit_screening)

Directive §4.D and §5.B. Compiled 2026-12-02 (IST evening session). Sources: five screening-team per-entry verdicts (`FULL_588_ENTRY_AUDIT.jsonl`, fields `exclusion_verdict`/`exclusion_notes` — preserved unchanged), TEAM-I-a disputed-case rulings (`data/exclusion_verdicts_disputed.json`), TEAM-I-b recheck + sweep (`data/exclusion_verdicts_sweep.json`). The team fields are untouched; final status is recorded in the appended field `exclusion_final`.

## 1. Final exclusion state (all 588)

| Final state | Count | Meaning |
|---|---:|---|
| CLEAN | 564 | no central dependence on a forbidden mechanism |
| FLAG | 4 | unresolved partial dependence — barred from Top 100 until resolved |
| EXCLUDED | 20 | central dependence proven — barred permanently |

`FLAG` includes the two registry `lookup-based` self-flags that TEAM-I confirmed as EXCLUDED (IDEA-0119, IDEA-0353 — listed under EXCLUDED below), so the four standing FLAGs are IDEA-0200, IDEA-0208, IDEA-0422, IDEA-0455.

## 2. Disputed cases (Directive §5.B) — TEAM-I-a rulings: 6/6 EXCLUDED

| ID | Name | Test applied | Mathematical core of the ruling | Confidence |
|---|---|---|---|---|
| IDEA-0119 | Generalized-Episode Transform Store | lookup-replaces-learning | Every output begins with an archive argmax: ŷ = μ(argmax_i sketch_sim(x, s_i)); μ validates only on stored co-occurring pairs. Deleting the store emptens the argmax domain and ŷ is undefined — no learner remains. Registry flag confirmed. | high |
| IDEA-0353 | Elite-Grid Training Archive | lookup-replaces-learning | ŷ(x) = Σ_{c∈N(x)} K(d_b(x,c))·g(A[c],x)/ΣK is kernel-kNN over stored parameter vectors; the learned bandwidth b_φ has no path to ŷ without the archive; training is replace-if-better substitution. "The archive IS the model" (entry's own words). | high |
| IDEA-0269 | Phase-Lock Gated Memory Writes | hebbian-activity-product | Δw_ij = η·s_ij·x_i·x_j − λw_ij with s_ij = max(0, cos(φ_i−φ_j)): both product factors x_i, x_j are local activities and the gate is derived from the phases of the same two units — no error/surprise factor exists anywhere in the write. Setting s_ij ≡ 1 recovers textbook decayed Hebbian exactly; the gate is a plasticity scalar, not a learning signal. REVIEW-C's flag upheld with the four-step proof in `AGENT_REPORTS/TEAM_I_A_DISPUTED_CASES.md`. | high |
| IDEA-0333 | Guessing-Order Acquisition | lookup-replaces-learning | pos(c) ← max(1, pos(c) − Δ·1[correct] + δ·1[wrong]) genuinely learns (sign-only error signal), but the learned object IS the lookup structure: "no continuous parameters", list order is the entire model, inference walks the list from the top. Deletion test removes 100% of capacity. Salvage note: re-scoping with a parametrized ordering function could produce an eligible descendant. | high |
| IDEA-0430 | Clonal Detector Population Memory | lookup-replaces-learning | m(x) = argmin_i dist(x, key_i) routes inference (kNN patch blending) AND selects the clone parent at acquisition — retrieval is both the deployment and the learning mechanism; stored residual edits fit no function. Verdict explicitly extends to RD partner TEAM10B-01 (= IDEA-0438). | high |
| IDEA-0241 | Predictive-Value Memory Writes | retrieval-replaces-learning | The acquisition label A(i) := err(x,R) − err(x,R∖{i}) is a retrieval functional. Dilemma: if retrieval is truly optional, ŷ(x;R) ≡ ŷ(x;R∖{i}) ⇒ A(i) ≡ 0 ⇒ the mechanism is inert; if retrieval is essential, retrieval is central. No escape horn; entry's own "retention IS the mechanism's output" concedes the point. Salvage note: a retrieval-free label generator would escape. | high |

No UNRESOLVED cases. REVIEW-C's four exclusion-flag disagreements (IDEA-0269, IDEA-0333, IDEA-0430, IDEA-0241) are all upheld with explicit mathematics.

## 3. TEAM-I-b recheck of the 24 team FLAG/VIOLATION records — 14 ESCALATE, 4 CONFIRM, 1 DOWNGRADE (+ IDEA-0438 extension)

### 3.1 ESCALATE — team FLAG raised to EXCLUDED (14)

All share one structure: the persistent write is an activity-product (or outer-product) whose error-driven component never enters the write value — it trains only a scheduler/gate/mask around the write.

| ID | Write as recorded | Why escalated |
|---|---|---|
| IDEA-0009 | w += η·m·e over pre×post eligibility trace | trace is pre×post activity product; m is a raw broadcast reward, not a target-vs-actual difference |
| IDEA-0011 | activity-product trace × allocated raw reward m | causal probe updates budgets, never writes the connection strengths |
| IDEA-0119 | ŷ = μ(argmax sim(x, s_i)) | deletion test fails — already EXCLUDED above (both verdicts recorded) |
| IDEA-0122 | budget × pre×post trace write | error trains the scheduler, not the persistent state |
| IDEA-0123 | BCM-form pre×post content write | §4.4(a) names BCM explicitly; error only in the metaplastic threshold |
| IDEA-0127 | persistent M += v·q^T | error-trained erase gate only subtracts; content write is pure activity product |
| IDEA-0128 | S_t = pure outer-product accumulation | error trains the decay policy only |
| IDEA-0135 | M += v′k′^H | contrastive phases never enter the write value |
| IDEA-0139 | η·diag(m_w)·v·k^T | error-driven masks scale the write — modulation, not content |
| IDEA-0145 | attractor M = outer-product storage | error trains the generator only |
| IDEA-0474 | amplitude product × coherence gate | detuning (the only error-like quantity) never enters the write |
| IDEA-0480 | STDP-family coincidence pairing | outcome valence never enters the write — no error magnitude (also INCOHERENT: routing undefined) |
| IDEA-0484 | running max of log-space activity products | tropical Hebbian; idempotence is not an exemption |
| SUR-0005 | ΔW = η·μ_i·h_j/(σ²+c) | target-VALUE × activity — neither factor is a difference signal; σ² gate is not an error magnitude |

### 3.2 CONFIRM — FLAG stands (4, barred from Top 100 until resolved)

| ID | Reason FLAG stands |
|---|---|
| IDEA-0200 | activity-product magnitude with binary outcome gate — the literal FLAG example of spec §4.4 |
| IDEA-0208 | deletion test passes for the dense mode, but the localist table(pointer) mode is a designed co-equal path |
| IDEA-0422 | §4.4 exemption hinges on undefined e_j; as written reduces to use-strengthening (also INCOHERENT) |
| IDEA-0455 | growth = activity-product excess over a fixed setpoint; binary gate carries no error magnitude |

### 3.3 DOWNGRADE — released to CLEAN (1)

| ID | Reason |
|---|---|
| IDEA-0306 | pointwise transfer entropy is a log predictive-gain (surprise-family) factor; no activity product in the update. Caveat logged: window-averaged TE estimator cost must be accounted. (Also carried REVIEW-B uncertain-case lineage: Toyoizumi et al. PNAS 2005 — see PRIOR_ART_VERIFICATION_EXPANSION.md.) |

### 3.4 Extension

IDEA-0438 (TEAM10B-01, confirmed renamed-duplicate partner of IDEA-0430): CLEAN verdict in the screening audit is SUPERSEDED to EXCLUDED — the clonal mechanism matches (nearest-anchor over keyed clone table + best-match routing).

## 4. Sweep corroboration

TEAM-I-b's bounded pattern scan (37 hits) found no undisclosed violations: the 8 non-CLEAN hits are all inside the recheck scope or already EXCLUDED; the six most suspicious CLEAN hits were deep-read and upheld CLEAN (IDEA-0030 error×eligibility, IDEA-0035 probe-contrasted reward, IDEA-0150/0232 residual-in-write, IDEA-0246 meta-surprise signal, IDEA-0263 two-phase contrast). This keeps the ruling line sharp: **products whose factors include a genuine error/surprise/residual term are CLEAN; products of bare activities with error only in surrounding machinery are EXCLUDED.**

## 5. Preserved disagreements

- TEAM-D partially disagreed with REVIEW-C on IDEA-0333 (rank-update learning is genuine → not a violation of rule (d)); TEAM-I's deletion-test ruling supersedes to EXCLUDED — both positions preserved here.
- TEAM-C independently escalated IDEA-0269 to VIOLATION before TEAM-I-a's proof — positions agree.
- REVIEW-C's original four exclusion disputes are upheld; REVIEW-A's cluster-12 annotation (IDEA-0009/TEAM01B-06) is strengthened beyond "annotate" by the escalations.
- TEAM-A flagged SUR-0005 as borderline Hebbian; TEAM-I-b escalated to EXCLUDED with the target-value×activity proof.

## 6. Consequence for selection

Top 100 eligibility requires `exclusion_final == CLEAN`. The 20 EXCLUDED and 4 FLAG entries remain in the database with full records (nothing deleted), but cannot enter the Top 100 or Top 30. Any future re-scoping of an excluded candidate must be a NEW candidate ID with documented lineage (Directive §5.C).
