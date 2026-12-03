# TEAM-I-b — Forbidden-Mechanism Recheck Sweep (20 flagged verdicts + bounded pattern scan)

**Work unit:** ckpt_20261202_213658_ist_wu3_full_audit_screening — MASTER DIRECTIVE 2, Task 6-i-b (retried, reduced scope)
**Analyst:** TEAM-I-b (forbidden-mechanism recheck) · **Date:** 2026-12-02 (Asia/Kolkata program clock)
**Read-only compliance:** No registry, repository, or audit file was modified. Sources: `inputs/registry_snapshot/500_IDEA_REGISTRY.jsonl`, `inputs/registry_snapshot/SURPLUS_DISTINCT_IDEAS.jsonl`, merged audit `FULL_588_ENTRY_AUDIT.jsonl`, sister report `AGENT_REPORTS/TEAM_I_A_DISPUTED_CASES.md`.
**Test applied (SCREENING_SPEC.md §4.4):** VIOLATION only if the CENTRAL learning foundation depends on a forbidden mechanism; a product of two locally-active signals where **neither factor is a derived error/surprise/target-vs-actual difference** = Hebbian activity-product (incl. BCM/STDP-like variants and renamed activity products). If either factor is a genuine difference, the update is not Hebbian in the forbidden sense. Lookup/retrieval: deletion test. FLAG = partial dependence / borderline, stands unless resolvable.

**Tally: 14 ESCALATE · 5 CONFIRM · 1 DOWNGRADE.** Machine-readable verdicts: `data/exclusion_verdicts_sweep.json`.

---

## 1. IDEA-0009 — Uncertainty-Routed Modulator → **ESCALATE**
- **Equation as recorded:** `e_i ← λ_i e_i + pre_i * post_i; var_i ← EMA((c_i − q_i)²); m_i = m·softmax_i(−log var_i); w_i ← w_i + η·m_i·e_i`
- **Factor roles:** `e_i` = accumulated pre×post activity-product trace (credit backbone); `m_i` = raw broadcast reward routed by uncertainty — a scalar, **not** a difference; `var` only reweights.
- **Verdict:** ESCALATE-to-VIOLATION.
- **Reason:** No factor of the central write is a target-vs-actual/surprise difference; §4.4(a)'s pre×post core carries the write and raw-reward gating does not exempt it (the escape clause requires a difference, not a raw value).

## 2. IDEA-0011 — Budgeted Trace Auction Credit → **ESCALATE**
- **Equation:** `b_i = ||e_i||; m_i = min(m·b_i/Σ_j b_j, B_i); B_i ← B_i − m_i + κ·c_i(probe); w_i ← w_i + η·m_i·e_i/||e_i||`
- **Factor roles:** `e_i` = activity-product trace; `m_i` = raw reward allocated by trace norms; probe term updates budgets only.
- **Verdict:** ESCALATE-to-VIOLATION.
- **Reason:** Same structure as 0009 — neither write factor is a difference; the only causal signal (probe recharge) touches `B_i`, never the write content.

## 3. IDEA-0119 — Generalized-Episode Transform Store → **ESCALATE**
- **Equation:** `commit μ iff P(success | μ on co-occurring pairs) > p*; ŷ = μ(argmax_i sketch_sim(x, s_i)); |E_sketch| + |M| ≤ B`
- **Factor roles:** stored episode sketches `s_i` + similarity retrieval = the inference operator; validation-gated commits select stored transforms.
- **Verdict:** ESCALATE-to-VIOLATION.
- **Reason:** Deletion test fails — remove the archive/retrieval and `argmax_i` runs over the empty set: no functional learner remains; nearest-anchor retrieval over stored episodes is the central mechanism (§4.4 c/d).

## 4. IDEA-0122 — Credit-Predicted Synaptic Tags → **ESCALATE**
- **Equation:** `tag_i = σ(v^T φ_i(t)); if tag_i > τ and B_t > 0: w_i ← w_i + B_t·e_i; v ← v + η_v(realized_credit_i − tag_i)φ_i`
- **Factor roles:** `e_i` = accumulated pre×post trace; `B_t` = budget scalar; error-trained tag predictor `v` gates timing/selection only.
- **Verdict:** ESCALATE-to-VIOLATION.
- **Reason:** The only long-lived write is budget × activity-product trace — no difference factor ever enters `w`; the error loop trains the scheduler, so the Hebbian trace is the central content of all weight change, not a sub-component under an error-driven controller.

## 5. IDEA-0123 — Error-Correlated Metaplastic Thresholds → **ESCALATE**
- **Equation:** `ρ_i ← (1−α)ρ_i + α(dErr_local·dw_i); θ_i ← θ_i + η_m(ρ_target − ρ_i); dw_i = x_i·y_i·f(pre_i, post_i, θ_i)`
- **Factor roles:** `x_i·y_i` = pre×post BCM product (content write); `dErr_local` enters only the metaplastic threshold loop.
- **Verdict:** ESCALATE-to-VIOLATION.
- **Reason:** The central content rule is exactly the BCM-family activity product §4.4(a) names; error is confined to threshold (metaplastic) adaptation and never differences the write.

## 6. IDEA-0127 — Erase-Gated Hopfield Rewriting → **ESCALATE**
- **Equation:** `ξ = softmax(β·Mq); g = σ(α(1 − q^Tξ/(||q||·||ξ||))); M ← M − β_e·g·ξq^T + η·v·q^T`
- **Factor roles:** `v·q^T` = outer-product activity storage (persistent matrix growth); error-trained erase gate `g` only subtracts.
- **Verdict:** ESCALATE-to-VIOLATION.
- **Reason:** The additive foundation of the persistent memory is a pure activity product (neither factor a difference); error-driven gate training is modulation on top of the forbidden core.

## 7. IDEA-0128 — Recurrence-Priced Fast Weights → **ESCALATE**
- **Equation:** `S_t = Σ_i λ_i^(t−t_i)·v_i k_i^T, λ_i = g_ψ(k_i); ψ ← ψ + η(reuse_label_i − λ_i)·d(log λ_i)/dψ`
- **Factor roles:** `v_i k_i^T` = pure outer-product write; learned decay `ψ` trains on a genuine difference (reuse label − actual decay).
- **Verdict:** ESCALATE-to-VIOLATION.
- **Reason:** Memory content is activity-product accumulation; the error-driven policy only scales persistence and never differences the write — central foundation remains the forbidden outer product.

## 8. IDEA-0135 — Phase-Learned Quaternion Binding → **ESCALATE**
- **Equation:** `v′ = v⊗q_v, k′ = k⊗q_k; M ← M + v′k′^H; read v̂ = (Mk′)·q_v^{-1}; phase loss = contrastive readout objective`
- **Factor roles:** `v′k′^H` = pure quaternion outer product of activity vectors; phase bank trained by contrastive loss never enters the write value.
- **Verdict:** ESCALATE-to-VIOLATION.
- **Reason:** Storage foundation is the forbidden activity product; learned phases are error-driven binding modulation only.

## 9. IDEA-0139 — Antiphase Context-Gated Memory → **ESCALATE**
- **Equation:** `m_r = σ(W_r c), m_w = σ(W_w c); read y = diag(m_r)·Mk; write M ← M + η·diag(m_w)·v·k^T; penalty λ||m_r⊙m_w||₁ → 0`
- **Factor roles:** masks (task-loss-trained, error-driven) scale the write; the written content is `v·k^T`.
- **Verdict:** ESCALATE-to-VIOLATION.
- **Reason:** Error-driven masks are modulation; the persistent matrix grows by a pure activity outer product — §4.4(a) central dependence.

## 10. IDEA-0145 — Basin-Optimized Write Codes → **ESCALATE**
- **Equation:** `c_i = E(x_i); c^(t+1) = sign(M·c^(t)); L = Σ||attractor(c_i) − c_i||² + ρΣ_{i≠j}||…||²; train E by backprop through k steps`
- **Factor roles:** persistent `M` = Hopfield-style attractor storage accumulated from codeword activity ("matrix accumulation continues throughout"); error-driven part = generator `E`'s contrastive basin loss.
- **Verdict:** ESCALATE-to-VIOLATION.
- **Reason:** The memory foundation is outer-product-family activity storage; generator training shapes codewords but the store itself is the forbidden activity-product accumulator.

## 11. IDEA-0200 — Rewire-Then-Reproject Spectral Memory → **CONFIRM (FLAG)**
- **Equation:** `w_ij ← w_ij + η·1[correct]·x_i·x_j − η′·1[error]·x_i·x_j; keep top-m edges; U_k ← subspace_iteration(W, U_k_old)`
- **Factor roles:** `x_i·x_j` = activity product carrying the update **magnitude**; `1[correct]/1[error]` = binary target-vs-actual gate carrying **sign only**.
- **Verdict:** CONFIRM FLAG.
- **Reason:** Exactly §4.4's own FLAG example — "activity-product-like but with a genuine error signal mixed in": an error-derived factor exists (no VIOLATION) but the error carries no magnitude and the content is pure co-activity (no CLEAN).

## 12. IDEA-0208 — Policy-Mixed Localist-Distributed Codes → **CONFIRM (FLAG)**
- **Equation:** `P(L|ctx) = n_L/(n_L + n_D + κ); n_m(ctx) ← n_m(ctx) + r_m; read y = L ? table(pointer) : f_dense(x)`
- **Factor roles:** localist mode = literal table lookup on stored pointers; router tallies are outcome-weighted (bandit, error-adjacent); distributed mode `f_dense` is a real learner.
- **Verdict:** CONFIRM FLAG.
- **Reason:** Deletion test passes (`f_dense` survives table removal → no VIOLATION), but the localist lookup is a designed co-equal capability mode the policy actively exploits — partial lookup dependence the entry itself flags stays unresolved.

## 13. IDEA-0306 — Transfer-Entropy Synaptic Update Rule → **DOWNGRADE (to CLEAN)**
- **Equation:** `TE_ij = Σ p(i_t, j_{t+1}, j_t)·log[p(i_t, j_{t+1}|j_t)/(p(i_t|j_t)p(j_{t+1}|j_t))]; w_ij ← w_ij + η(TE_ij − ρw_ij)`
- **Factor roles:** `TE_ij` = directional log predictive-gain (pointwise surprise/information-gain functional); `−ρw` = decay; **no activity product anywhere in the update**.
- **Verdict:** DOWNGRADE-to-CLEAN.
- **Reason:** §4.4's escape clause applies — the sole learning factor is a surprise-family log-ratio, not a product of locally-active signals; window-averaging estimates the same log-ratio functional (variance reduction), it does not substitute co-activation. Caveat recorded: holds only while `TE_hat` stays the log-ratio functional, never a co-occurrence count.

## 14. IDEA-0422 — Flux-Equilibrium Conductance Memory → **CONFIRM (FLAG)**
- **Equation:** `F_ij = g_ij(p_i − p_j); g_ij(t+1) = g_ij(t) + η(|F_ij|^γ·e_j − β·g_ij); flow conservation Σ_j F_ij = b_i`
- **Factor roles:** `|F_ij|^γ` = use/flux magnitude (activity-flow); `e_j` = **undefined** in the sketch; prose says "downstream error reduction."
- **Verdict:** CONFIRM FLAG.
- **Reason:** The §4.4 exemption hinges entirely on `e_j`: if it is the conservation residual `b_j − Σ_j F_ij` (target-vs-actual) the product is exempt, but as written the rule is indistinguishable from use-strengthening with an opaque multiplier — unresolved at sketch level, flag stands.

## 15. IDEA-0455 — Wolff-Law Connection Turnover → **CONFIRM (FLAG)**
- **Equation:** `ε_ij = |a_i·a_j|·1[outcome consistent]; b_ij ← b_ij + η_d·max(0, ε_ij − ε_hi) − η_r·max(0, ε_lo − ε_ij); Σ b_ij ≤ B`
- **Factor roles:** growth magnitude = activity-product **excess over a fixed setpoint** (self-referential threshold, not a task target-vs-actual); outcome-consistency gate is binary supervision.
- **Verdict:** CONFIRM FLAG.
- **Reason:** Same family as IDEA-0200 — activity product is the growth driver above a constant threshold with a binary outcome gate mixed in; genuine-error-magnitude is absent → FLAG, not CLEAN, not VIOLATION.

## 16. IDEA-0474 — Resonant-Mode Capture Memory → **ESCALATE**
- **Equation:** `ω_k ← ω_k + η(|X(ω_k)| − |Y(ω_k)|); C_jk ← C_jk + β·cos(Δψ_jk)·min(|X_j|, |X_k|); Y = |Σ A_k e^{iψ_k}|²`
- **Factor roles:** coupling write `C_jk` = amplitude product × phase-coherence gate, **no error factor**; detuning is a genuine spectral target-vs-actual but never enters the write.
- **Verdict:** ESCALATE-to-VIOLATION.
- **Reason:** The central memory mechanism (coupling capture) is a pure activity product with a coherence gate; the error-driven detuning loop only calibrates frequencies.

## 17. IDEA-0480 — Pneumatic Delay-Coincidence Learner → **ESCALATE**
- **Equation:** `w_ij ← w_ij + η·K(t_b − t_f), K(x) = exp(−|x|/Δ)·sign(x); d_ij ← d_ij + β(t_b − t_f)·1[|t_b − t_f| < Δ]`
- **Factor roles:** sign of `K` = event order (causality), magnitude = timing decay; `t_b` = supervisory outcome pulse — but outcome **valence never enters the write**.
- **Verdict:** ESCALATE-to-VIOLATION.
- **Reason:** This is the STDP-family timing-gated pairing §4.4(a) names explicitly; any causal supervisory pulse strengthens regardless of correctness — no error/surprise/target-vs-actual magnitude exists in the coincidence write.

## 18. IDEA-0484 — Max-Plus Relevance Closure → **ESCALATE**
- **Equation:** `w_ij ← w_ij ⊕ α⊗(x_i⊗x_j) = max(w_ij, α + x_i + x_j); readout r_j = max_i(W*_{ji} + x_i); tropical eigenpair closure`
- **Factor roles:** `x_i + x_j` in log (tropical) space = activity product `x_i·x_j`; the entry itself says "max-plus outer-product writes"; idempotence only saturates.
- **Verdict:** ESCALATE-to-VIOLATION.
- **Reason:** A running max of log-space activity products with no error factor is the forbidden correlation in tropical clothing, and the closure/eigen readout consumes exactly this matrix.

## 19. SUR-0005 — Variance-Carrying Error Messages → **ESCALATE**
- **Equation:** `m_{j→k} = (μ_j, σ²_j); σ²_fused,i = (1/σ²_up,i + 1/σ²_down,i)^{-1}; ΔW_{k,ij} = η·μ_i·h_j/(σ²_fused,i + c)`
- **Factor roles:** `μ_i` = target **value** (mean), not target-minus-actual; `h_j` = activity; error messages carry only the `σ²` precision gate.
- **Verdict:** ESCALATE-to-VIOLATION.
- **Reason:** Neither write factor is a difference — target×activity is the forbidden correlation under a variance gate ("quietly reintroduces an activity-product update under a new name"); consistent with TEAM-A's G7 rejection of cluster-12 partner IDEA-0009 and with this sweep's ESCALATE of 0009/0011.

## 20. IDEA-0438 (prov_id TEAM10B-01) — Error-Triggered Clonal Hypothesis Expansion → **CONFIRM (partner verdict extends)**
- **Equation (as recorded):** `e(x) = 1[y ≠ f(x)]; i* = argmax_i a_i(x)·(1 − correct_i(x)); n_{i*,t+1} = n_{i*,t} + η·e(x)·ρ(region(x)); decay n ← γn + n·1[stimulated]; f(x) = Σ_i softmax(n_i/T)·p_i(x)`
- **Factor roles vs excluded partner IDEA-0430** (`m(x) = argmin_i dist(x, key_i)`, nearest-key patch retrieval, EXCLUDED by TEAM-I-a): TEAM10B-01 selects the responsible lineage by `argmax_i a_i(x)(1−correct_i(x))` over the **persistent keyed clone table** (the same nearest-anchor operator, activation form), and its inference path "optionally route(s) to the single best-matching memory lineage for cheap inference" — IDEA-0430's nearest-key pattern; the clone table with keys IS the model (`clone table with keys, payloads, counts, O(k·d)`).
- **Verdict:** CONFIRM — the mechanism matches, so IDEA-0430's exclusion extends.
- **Reason:** TEAM-I-a's IDEA-0430 ruling explicitly extends to this RD partner ("any downstream counting that keeps TEAM10B-01 alive should inherit this verdict"; DUPLICATE_AND_NOVELTY_AUDIT: the 10A-10/10B-01 distinction is "payload semantics, not a different learning mechanism"); the merged audit's CLEAN status for IDEA-0438 is **superseded** by that ruling.

---

# Bounded pattern scan (one pass, both registries, `mathematical_sketch` only)

**Patterns:** assignment-anchored activity-product form `(w\+|:=|=|←) … [a-z_]*i … * … [a-z_]*j` (η/eta-tolerant variant of the prompt's style regex) **OR** keyword `coincidence|co-activation|coactivation`.

| Metric | Value |
|---|---|
| Total hit entries | **37** |
| — activity-product-form hits | 34 |
| — keyword-only hits | 3 (IDEA-0150, IDEA-0480, SUR-0017) |
| — coincidence/co-activation keyword hits | 3 |
| Hit-verdict breakdown (merged audit) | CLEAN 29 · FLAG 7 · VIOLATION 1 |
| CLEAN hits, top 15 listed & verdict-verified | IDEA-0030, IDEA-0035, IDEA-0051, IDEA-0077, IDEA-0131, IDEA-0150, IDEA-0168, IDEA-0178, IDEA-0222, IDEA-0232, IDEA-0246, IDEA-0263, IDEA-0267, IDEA-0268, IDEA-0270 |
| Deep-read (most suspicious 6) | IDEA-0030, IDEA-0035, IDEA-0150, IDEA-0232, IDEA-0246, IDEA-0263 |

### Mini-verdicts (6 deep-read CLEAN hits)

1. **IDEA-0030** Novelty-Gated Eligibility Traces — `w_ij += η·e_i·E_ij`, `E_ij ← γE_ij + n_t·pre_j·post_i`: trace is an activity product but the learning signal `e_i` is a genuine local error multiplying the whole write → **CLEAN upheld** (escape clause; contrast IDEA-0122, where the write was budget×trace and error never entered `w`).
2. **IDEA-0035** Per-Unit Bandit Credit Gates — `W_ij −= η·g_i·d_ij` with bandit reward `r_i = L_probe(W) − L_probe(W − η·g_i·d_i·e_i^T)` (probe-contrasted loss difference) and error-proxy directions: **CLEAN upheld** (no pre×post product; both factors difference-derived).
3. **IDEA-0150** Coactivation-Fired Semantic Migration — keyword false alarm: co-activation rate is only a trigger feature `z_i`; the write `W ← W + η·r_i·k_i^T` is residual-driven and trigger weights train on realized readout error → **CLEAN upheld**.
4. **IDEA-0232** Variance-Gated Synaptic Eligibility — `Δw_ij = η·g_i·δ_i·E_ij`: residual `δ_i` (magnitude-carrying error) enters the write; trace is credit backbone → **CLEAN upheld** (same exempt family as 0030).
5. **IDEA-0246** Meta-Predicted Error Surprise — `w_ij += η·s_t·e_i·x_j` gated by `s_t > θ_s`, `s_t = ||e_t − ê_t||²` (genuine surprise difference), meta-model trains by delta rule → **CLEAN upheld**.
6. **IDEA-0263** Stochastic Internal-Clamp Equilibrium Learning — full rule `Δw_ij = η·β(xS_i·xS_j − x0_i·x0_j)·1[i∈S ∨ j∈S]`: two-phase contrast (clamped − free equilibrium products), equilibrium-propagation-style difference → **CLEAN upheld** (activity product appears only inside a difference).

**Scan conclusion:** No undisclosed forbidden mechanism among the CLEAN hits — the 8 non-CLEAN scan hits (IDEA-0011, IDEA-0200, IDEA-0422, IDEA-0455, IDEA-0480, IDEA-0484, SUR-0005 = FLAG; IDEA-0269 = VIOLATION) are all either inside this sweep's recheck scope or already EXCLUDED by TEAM-I-a (IDEA-0269, hebbian-activity-product), which independently corroborates the scan's precision.

---

# Summary — TEAM-I-b recheck verdicts

| # | ID | Team | TEAM-I-b | One-line math reason |
|---|---|---|---|---|
| 1 | IDEA-0009 | FLAG | **ESCALATE** | pre×post trace × raw broadcast reward; no difference factor in the write |
| 2 | IDEA-0011 | FLAG | **ESCALATE** | activity-product trace × allocated raw reward; probe touches budgets, not writes |
| 3 | IDEA-0119 | FLAG | **ESCALATE** | deletion test fails: `argmax` over empty set without the episode store |
| 4 | IDEA-0122 | FLAG | **ESCALATE** | all weight writes = budget × pre×post trace; error trains scheduler only |
| 5 | IDEA-0123 | FLAG | **ESCALATE** | content write is BCM-form pre×post; error only in metaplastic threshold |
| 6 | IDEA-0127 | FLAG | **ESCALATE** | persistent M grows by outer-product `v·q^T`; erase gate only subtracts |
| 7 | IDEA-0128 | FLAG | **ESCALATE** | `S_t` = pure outer-product accumulation; error trains decay policy only |
| 8 | IDEA-0135 | FLAG | **ESCALATE** | `M += v′k′^H` pure outer product; phases never enter the write value |
| 9 | IDEA-0139 | FLAG | **ESCALATE** | masks scale a pure `v·k^T` write; modulation, not content |
| 10 | IDEA-0145 | FLAG | **ESCALATE** | attractor M = outer-product-family activity storage; error trains generator only |
| 11 | IDEA-0200 | FLAG | **CONFIRM** | activity-product magnitude + binary outcome gate = §4.4's own FLAG example |
| 12 | IDEA-0208 | FLAG | **CONFIRM** | deletion test passes, but localist table-lookup is a designed co-equal mode |
| 13 | IDEA-0306 | FLAG | **DOWNGRADE** | TE is a log predictive-gain (surprise) factor; no activity product in update |
| 14 | IDEA-0422 | FLAG | **CONFIRM** | exemption hinges on undefined `e_j`; as written reduces to use-strengthening |
| 15 | IDEA-0455 | FLAG | **CONFIRM** | growth = activity-product excess over fixed setpoint; binary gate, no error magnitude |
| 16 | IDEA-0474 | FLAG | **ESCALATE** | coupling write = amplitude product × coherence gate; detuning never enters write |
| 17 | IDEA-0480 | FLAG | **ESCALATE** | STDP-family pairing; outcome valence never enters the write |
| 18 | IDEA-0484 | FLAG | **ESCALATE** | running max of log-space activity products; idempotence ≠ exemption |
| 19 | SUR-0005 | FLAG | **ESCALATE** | target-value × activity with neither factor a difference; σ² gate only |
| 20 | IDEA-0438 (TEAM10B-01) | FLAG | **CONFIRM** | partner mechanism matches excluded IDEA-0430; TEAM-I-a ruling extends |

**Net effect on Top-100 pipeline:** 14 candidates resolve to VIOLATION (out), 5 remain blocked at FLAG pending the auditor questions recorded above, 1 (IDEA-0306) is released to CLEAN subject to the recorded TE-estimator caveat. Registry/audit files untouched; verdicts recorded in `data/exclusion_verdicts_sweep.json` only.
