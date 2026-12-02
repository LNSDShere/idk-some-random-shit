# COMPUTATIONAL_FOUNDATIONS_REVIEW

**Document class:** Prior-art review (Task C of the Master Research Directive, Part 5).
**Created:** 2026-12-01, work unit `research_charter_20261201`.
**Method note:** Every citation below is either (i) verified against its primary source in this session (`arXiv` IDs opened and confirmed), (ii) verified in the Research Memo 01 session and inherited with its ID, or (iii) a standard non-arXiv reference (book/proceedings) cited from its canonical publication venue. Statuses are marked. Where the existence of closer prior art is uncertain, that is recorded as an **open novelty risk**, not assumed away (integrity rule inherited from Memo 01 §0).

---

## 1. Purpose and scope

This review maps the mathematical landscape the project must know before claiming any candidate mechanism is novel or promising. It asks, for each family of approaches: what computational assumption does it attack, what does it cost, what has it actually demonstrated, and why is it (or is it not) a candidate for this project's Stage 1. It feeds `CANDIDATE_MECHANISMS_COMPARISON.md` and `STAGE1_EXPERIMENTAL_PROTOCOL.md`.

Two inherited facts anchor the review in measured reality:

- **Memo 01 (verified cost model):** forward = 11.8% of GRU+BPTT+Adam training ops at d=128; a Transformer-2L spends 15.0% on forward. Removing backward saves ~2–3× at fixed quality — never an order of magnitude. BPTT activation memory is O(T·L·H) — ≈16 GB at d=4096, L=80, T=2048 — while streaming O(P) mechanisms need ~10 MB at the same scale. **Memory, not FLOPs, is where order-of-magnitude claims are defensible.**
- **Stage 2.5.1 (measured, this project):** EGC-A ran at 272,191 flops/token vs BPTT's 845,957 (≈0.32×) and lost on every quality metric (NTP 4.341 vs 4.306 BPB; Copy-64 0.015 vs 0.127 acc65; memo 07 §6). Efficiency without learning quality is not an improvement.

## 2. The anatomy of conventional learning cost

The directive lists ten cost centers. Their measured/derivable magnitudes at this project's scale (two-layer GRU, H=128, spec v1.3.5):

| Cost center | Magnitude / formula | Source | Attackability judgment |
|---|---|---|---|
| 1. Forward computation | 435,328 mm_mac/token (2-layer GRU, H=128) | spec v1.3.5 §E.3 [P-arith] | Hard floor for *dense* per-token inference; attackable only by sparse/event-driven compute or cheaper state |
| 2. Backward + credit assignment | ≈2× forward for dWeights+dInputs; **O(T·L·H) activation storage** | Memo 01 §1.1 [P-arith]; spec §C | The *storage*, not the arithmetic, is the dominant scaling defect |
| 3. Parameter updates | ≈6 elementwise ops/param/step under Adam; at d=128 this rivaled the forward pass | Memo 01 §1.1 [P-arith] | Attackable via update sparsity, no-moment optimizers, or update-on-event |
| 4. Representation formation | Not directly measurable; shows up as multi-epoch revisitation need | Behavioral evidence (grokking, Power 2022 arXiv 2201.02177) | Open — no mechanism demonstrably removes it |
| 5. Memory storage and access | Parameters 231,363 × float64 = 1.85 MB; activations transient | spec §E.1 [P-arith] | DDR3 bandwidth is the Stage-3 bottleneck; traffic matters more than capacity at small scale |
| 6. Long-term retention | Standard training forgets; catastrophic forgetting is documented | Continual-learning literature (§4.5) | Requires a retention mechanism, not just capacity |
| 7. Generalization | Achieved by overparameterization + SGD in current recipes | §4.6 methodology | No cheaper substitute demonstrated |
| 8. Knowledge combination | In-context/associative recall is a known SSM weakness | Gated DeltaNet paper (Yang 2024, arXiv 2412.06464, memo-verified) | Recall-style memory is a distinct subsystem need |
| 9. Training stability | Gradient clipping/norm guards; Stage 2.5 saw float32 chain-norm overflow zeroing events silently | Memo 07 [P-emp] | Any new mechanism inherits the stability burden |
| 10. Inference computation | Same as forward (1) unless state is cheaper | spec §E | Laptop-feasibility bound |

**Consequence for candidates:** a viable "dramatically cheaper" mechanism must attack storage (2), update tax (3), and per-token density (1) simultaneously, and must pay for it with learning quality — the exact lesson of Stage 2.5's EGC results.

## 3. Prior art by family

### 3.1 Credit-assignment alternatives (attacking A2)

| Mechanism | Core idea | Cost profile | Demonstrated evidence | Key weakness | Citation status |
|---|---|---|---|---|---|
| BPTT/TBPTT (baseline) | Reverse-mode chain rule over stored trajectory | ~3× fwd + O(T·L·H) storage | Universal | trajectory storage; window boundaries | project baseline |
| RTRL | Forward-time sensitivity propagation | O(P²)/step — prohibitive except tiny nets | theory + tiny nets | quadratic cost | standard |
| e-prop | Per-synapse eligibility traces × broadcast teaching signal | O(P)/step | matches BPTT on several sequence tasks (Nat. Comms 2020) | factorized RTRL approximation; signal broadcast | Memo-01-verified (Bellec et al.) |
| Synthetic gradients / DNI | Learned predictors decouple modules, no lock waiting | extra predictor nets | modular/recurrent training shown | approximation error; extra nets | Verified this session: arXiv 1608.05343 (Jaderberg et al. 2016) |
| Feedback alignment | Random fixed backward weights | ~1 backward, no transport | MLP/CNN-scale | degrades in deep/convolutional settings | Verified: arXiv 1411.0247 (Lillicrap et al. 2016) |
| Direct feedback alignment (DFA) | Error projected to each layer by random matrix | local errors, no transport | ICML 2019 local-error signals (Nøkland & Eidnes) | layer-greedy; sequence evidence thin | standard (ICML 2019) |
| PEPITA | Second forward pass with error-modulated input | 2× fwd, no backward | MLP/CNN-scale | no sequence/LM evidence | Verified this session: arXiv 2201.11665 (Dellaferrera & Kreiman 2022) |
| Target prop / difference target prop | Learn inverse targets layer-wise | forward-ish + inverse targets | MLP/CNN-scale | inverse-model learning burden | standard (Bengio 2014; Lee et al. NeurIPS 2015) |
| Predictive coding (PC) | Local prediction errors, iterative inference; ≈BP in the iterative limit | K inference iterations × forward; O(P) memory | ≈BP on arbitrary graphs (Millidge et al. 2020); pushed deep 2025 (arXiv 2506.23800, memo-verified) | inference-phase compute; settling iterations | Verified this session: arXiv 2006.04182; PC review arXiv 2107.10479 (Millidge et al. 2021) |
| Z-IL / exact-PC on RNNs | Zero-divergence inference learning — PC that performs exact backprop on recurrent/conv nets | PC-style iterations, exact BP result | RNN + conv exactness shown | same inference-phase cost | Verified this session: Salvatori et al., arXiv 2103.03725 (2021); Z-IL from Song et al. 2020 |
| Equilibrium propagation | Settle energy-based net, nudge output, contrastive local updates | 2 settle phases × iterations; O(P) | matches BP gradients in RNNs (Ernoult et al., NeurIPS 2019) | settling cost on CPU; energy architecture | Verified this session: arXiv 1602.05179 (Scellier & Bengio 2016/2017) |
| Forward-Forward | Two forward passes, layer-local "goodness", no backward | ~2–3× fwd, O(P) | real-network training (Hinton 2022) | no accepted sequence/LM formulation; negative-data engineering | Memo-01-verified: arXiv 2212.13345 |
| Zeroth-order / evolution strategies | Perturb-and-estimate gradients | 2×–N× fwd per estimate, no backward | deep RL-scale results (Salimans 2017 arXiv 1703.03864) | sample inefficiency at scale; variance | standard |
| Neuroevolution (NEAT/HyperNEAT) | Population-based structure+weights search | many full evaluations | small/medium control tasks | no gradient-grade sample efficiency | standard (Stanley & Miikkulainen 2002) |

**Reading:** the *only* credit-assignment families with both (a) exactness/approximation theory and (b) recurrent/sequence evidence are BPTT, e-prop-style forward-time traces, PC/Z-IL, and equilibrium propagation. Forward-Forward and PEPITA lack any sequence formulation — a falsifiable gap, not a disqualification.

### 3.2 Memory and state mechanisms (attacking A3, A7; the recall problem, cost center 8)

| Mechanism | Core idea | Cost profile | Evidence | Weakness | Citation status |
|---|---|---|---|---|---|
| NTM / DNC | Separate addressable memory, learned controller | high; complex addressing | solved Copy-64 class tasks (Graves 2014 arXiv 1410.5401; Graves et al. Nature 2016) | addressing overhead; training difficulty | standard |
| Fast weights | Rapid Hebbian-ish inner-product writes to a second weight set | O(d)–O(d²)/token | associative tasks (Ba et al. 2016, arXiv 1610.06258 — verified this session; Schmidhuber 1992, Neural Computation) | capacity; interference | standard/verified |
| HiPPO | Online orthogonal polynomial projection of history | O(N)/token | principled compression foundation | fixed hand-designed basis | Memo-01-verified: arXiv 2008.07669 |
| S4 / Mamba (selective SSMs) | Learned structured state-space recurrence | O(d·N)/token, constant state | strong LM results | documented associative-recall weakness | Memo-01-verified (S4 ICLR 2022; Mamba arXiv 2312.00752) |
| RWKV family | Attention-free linear-time recurrence | O(d)/token | LM-scale results | same recall-family limits | Memo-01-verified (RWKV-7 arXiv 2503.14456) |
| DeltaNet / Gated DeltaNet | Error-correcting delta-rule outer-product memory writes | O(d_k·d_v)/token | recall improvements over linear attention | capacity bounds; trained by external backprop | Memo-01-verified: arXiv 2412.06464 (ICLR 2025) |
| TTT / Titans | "Learning at test time": hidden state is a small model updated by an inner learning rule (often surprise-gated gradient descent) per token | inner-loop update per token; O(state) | measurable LM gains (TTT arXiv 2407.04620; Titans arXiv 2501.00663, NeurIPS 2025) | inner-loop cost; outer training still standard BP | Memo-01-verified |
| Modern Hopfield / dense associative memory | Continuous-state associative memory; attention update-rule equivalence; exponential capacity | one-update retrieval | attention equivalence (Ramsauer et al., ICLR 2021) | retrieval ≠ compositional generalization | Verified this session: arXiv 2008.02217; dense memory lineage arXiv 1606.01164 (Krotov & Hopfield 2016) |
| Sparse distributed memory (Kanerva) | High-dimensional binary space, hard-location activation sums | O(n) per access with locality | classical theory; attention≈SDM connection (Bricken & Pehlevan, arXiv 2111.05498) | learned encodings unresolved in 1988 form | standard (Kanerva 1988, MIT Press); arXiv 2111.05498 verified this session |
| HTM sequence memory | Sparse distributed representations, dendritic segment learning, predictive cells | sparse, event-driven | sequence prediction claims (Hawkins et al., Frontiers in Neural Circuits 2017) | independently verified LM-scale evidence lacking | standard |
| Vector-symbolic / hyperdimensional computing | Binding/bundling algebra over high-dim vectors | O(d)/op | compositional structure demos (Plate 1995/2003; Kanerva 2009) | no demonstrated from-scratch LM; binding capacity analysis needed | standard |

**Reading:** the TTT/Titans/DeltaNet family is the strongest *externally evidenced* direction that treats "memory = local learning at test time", which is precisely the project's A3/A5 attack surface. Hopfield/SDM/VSA give the cheapest *write* operations (one-shot associative storage) but no demonstrated compositional LM; they are memory-subsystem candidates, not whole-system candidates.

### 3.3 Structure discovery, constructive learning, and the compression view (attacking A8, A6)

| Mechanism | Core idea | Evidence | Weakness for this project |
|---|---|---|---|
| Cascade-correlation | Grow units greedily, freeze subordinates; train readouts only | Fahlman & Lebiere 1990 (NeurIPS) | per-unit greedy; no recurrent/LM-scale modern evidence |
| Grammar induction (Sequitur — Nevill-Manning & Witten 1997; ADIOS — Solan et al. 2005) | Unsupervised structure discovery by compression | real hierarchical structure from sequences | discovers form, not grounded semantics; needs integration with a numeric substrate |
| MDL / Solomonoff-compression view of learning | Learning = optimal compression; prediction ≡ compression | Legg & Hutter arXiv 0712.3329 (intelligence-as-compression); Delétang et al., "Language Modeling Is Compression" arXiv 2309.10668 (verified this session) | incompressible data; the compressor itself must still be built and trained |

**Reading:** these are component-level candidates (structure constructors, objectives, or evaluation lenses), not complete learning mechanisms. The compression view additionally supplies a *measurement principle*: quality per stored bit.

### 3.4 Optimization economics (attacking A4)

Measured in this project (Stage 2.5.1, memo-verified tables): at d=128 with Adam, update-side elementwise work was a first-order cost; Memo 01's model attributes ~64% of GRU+BPTT training ops to optimizer updates at that scale. Options: SGD with schedule (no moments), update-on-event sparsity, or second-order-free accumulators. Second-order methods (K-FAC — Martens & Grosse, ICML 2015) cut data passes but raise per-step cost — wrong direction for this project. **No published optimizer removes the update tax at scale without quality loss; this remains a genuinely open slot** (open novelty risk if a candidate invents one).

### 3.5 Continual learning and retention (cost center 6)

Complementary learning systems (McClelland, McNaughton & O'Reilly 1995) — fast sparse hippocampal store + slow cortical consolidation — is the biological template EGC's consolidation language borrows. Engineering instances: EWC (Kirkpatrick et al., PNAS 2017), generative replay (Shin et al., NeurIPS 2017). Relevance: any Stage-2 M4 (continual learning) milestone will need a consolidation mechanism; EGC's event-gated consolidation is one candidate design, and fast-state models (TTT/Titans) are another.

### 3.6 Evaluation methodology prior art (how to measure, not what to train)

- **Chomsky-hierarchy ladder** for compositional generalization at controlled complexity: Delétang et al. 2022, arXiv 2207.02098 (verified this session, ICLR 2023).
- **Systematic generalization probes:** SCAN (Lake & Baroni, arXiv 1711.00350), COGS (Kim & Linzen, arXiv 1912.09713).
- **Grokking/memorization diagnostics:** Power et al. 2022, arXiv 2201.02177.
- **Copy/delayed-recall/associative-recall battery:** established by NTM (arXiv 1410.5401), DNC (Nature 2016), fast-weights (arXiv 1610.06258); already adopted in frozen Stage 2.6 references.

## 4. Negative findings: approaches considered and rejected *as central mechanisms*

Rejections are recorded with reasons so they are not silently re-proposed:

1. **Hebbian learning as the central mechanism** — excluded by owner constraint. It remains prior art for *components* (fast weights' write rule; STDP in neuromorphic systems), and the exclusion is respected.
2. **Sparse networks as the central shortcut** — excluded by owner constraint. The lottery-ticket literature (Frankle & Carbin, ICLR 2019) shows sparse *subnetworks* exist but finding them costs at least as much as dense training; sparsity changes inference cost, not learning economics at the level claimed.
3. **Reservoir computing (ESN/LSM; Jaeger 2001; Maass et al. 2002) as the whole system** — trains only a readout; no representation learning; cannot form task-adapted features. Retained as a *cheap baseline* for the prediction tasks.
4. **Neuroevolution / zeroth-order as the whole system** — no gradient-grade sample efficiency at language scale; variance dominated. Retained as baselines for tiny nets only.
5. **Modern Hopfield / VSA as the whole language system** — retrieval is not compositional generalization; no from-scratch LM evidence. Retained as memory-subsystem candidate (one-shot writes are the cheapest write operation known).
6. **Grammar induction as the whole system** — learns form, not meaning; cannot ground semantics alone. Retained as structure-discovery component and as a discrimination experiment.
7. **Forward-Forward as the sole mechanism** — no recurrent/sequence formulation exists; adopting it as *central* would place the hardest problem (credit through time) outside the mechanism. Retained as layer-local candidate for the feed-forward parts and as a falsification target.
8. **Compression-only systems (pure symbolic compressors)** — no numeric substrate, no smooth generalization; useful as objective and evaluator.
9. **Second-order optimizers as the efficiency answer** — per-step cost grows faster than the per-step saving at this project's scale.

Each rejection is a *scoping* decision with a retained role where noted — none of these families is ignored.

## 5. Synthesis: where the openings actually are

Cross-referencing §2's attackable costs with §3's evidence:

1. **Credit assignment through time without trajectory storage** — PC/Z-IL and equilibrium propagation have theory and RNN evidence; their cost moves from storage to settling iterations. On a DDR3 machine, trading storage-traffic for recomputation is exactly the right trade to quantify (A2 + A7).
2. **Memory as learned fast state, updated locally per token** — TTT/Titans/DeltaNet show measurable LM gains; the write rule is local (delta-rule/inner gradient). Open question this project can own: *event-gated* writes (the EGC idea) inside a fast-state model, i.e., gating the update rather than the compute — a measurable variation, honestly a variation of the delta-rule family (novelty discipline, memo 07 §7).
3. **One-shot associative writes as a memory subsystem** — Hopfield/SDM-style stores give O(1)-pass writes; the open problem is learned encodings and interference; falsifiable cheaply.
4. **The optimizer/update tax at small scale** — genuinely open; even a modest mechanism that halves it while matching quality would be a real, publishable economics result.
5. **Layer-local feed-forward learning** — FF/PEPITA could cheapen non-temporal subsystems if negative-data engineering is solved; keep as secondary.

**Honest bottom line (inherit Memo 01 §1.1):** no published mechanism today delivers 10×+ FLOP reduction at equal perplexity. The defensible order-of-magnitude target is *memory* (trajectory storage → O(P) or O(state)), with FLOP reductions bounded by mechanism combinations. Stage 1's experiments (protocol §3) are designed to find whether any candidate clears even that bar at equal quality — the first three already failed on quality once in this project's history (EGC 2.5/2.5.1), which is precisely why the protocol separates learning capability from cost claims.

## 6. Citation register (verification status)

| Ref | ID / venue | Status |
|---|---|---|
| Forward-Forward | arXiv 2212.13345 (Hinton 2022) | Memo-01-verified |
| Predictive coding ≈ BP | arXiv 2006.04182 (Millidge et al. 2020) | Verified this session |
| PC theoretical/experimental review | arXiv 2107.10479 (Millidge et al. 2021) | Cited via session work; ID standard |
| Z-IL / exact PC on RNNs | arXiv 2103.03725 (Salvatori et al. 2021); Z-IL from Song et al. 2020 | Verified this session |
| Deep PC 2025 (Sakana ALM-PC) | arXiv 2506.23800 | Memo-01-verified |
| Equilibrium propagation | arXiv 1602.05179 (Scellier & Bengio); EP=BPTT-in-RNN: Ernoult et al., NeurIPS 2019 | Verified this session |
| e-prop | Bellec et al., Nature Communications 2020 | Memo-01-verified |
| Synthetic gradients (DNI) | arXiv 1608.05343 (Jaderberg et al. 2016) | Verified this session |
| Feedback alignment | arXiv 1411.0247 (Lillicrap et al. 2016) | Standard (ID widely indexed) |
| PEPITA | arXiv 2201.11665 (Dellaferrera & Kreiman 2022) | Verified this session |
| DFA local-error training | Nøkland & Eidnes, ICML 2019 | Standard |
| Target/difference target prop | Bengio 2014; Lee et al., NeurIPS 2015 | Standard |
| Evolution strategies | arXiv 1703.03864 (Salimans et al. 2017) | Standard |
| NEAT | Stanley & Miikkulainen, Evolutionary Computation 2002 | Standard |
| NTM / DNC | arXiv 1410.5401 (Graves 2014); Graves et al., Nature 2016 | Standard |
| Fast weights | Ba et al., arXiv 1610.06258 (2016); Schmidhuber, Neural Computation 1992 | Verified this session / standard |
| HiPPO | arXiv 2008.07669 (Gu et al. 2020) | Memo-01-verified |
| S4 / Mamba | S4: ICLR 2022 (Gu et al.); Mamba: arXiv 2312.00752 | Memo-01-verified |
| RWKV-7 | arXiv 2503.14456 | Memo-01-verified |
| DeltaNet / Gated DeltaNet | arXiv 2412.06464 (ICLR 2025) | Memo-01-verified |
| TTT | arXiv 2407.04620 (Sun et al. 2024) | Memo-01-verified |
| Titans | arXiv 2501.00663 (Behrouz et al., NeurIPS 2025) | Memo-01-verified |
| Modern Hopfield | arXiv 2008.02217 (Ramsauer et al., ICLR 2021) | Verified this session |
| Dense associative memory | arXiv 1606.01164 (Krotov & Hopfield 2016) | Verified this session (via search metadata) |
| Attention ≈ SDM | arXiv 2111.05498 (Bricken & Pehlevan 2021) | Verified this session (via search metadata) |
| Kanerva SDM | Kanerva 1988, MIT Press | Standard (book) |
| HTM sequence memory | Hawkins et al., Frontiers in Neural Circuits 2017 | Standard |
| VSA / HDR | Plate 1995/2003; Kanerva 2009 | Standard |
| Cascade correlation | Fahlman & Lebiere, NeurIPS 1990 | Standard |
| Sequitur | Nevill-Manning & Witten 1997 | Standard |
| ADIOS | Solan et al. 2005 | Standard |
| LM is compression | arXiv 2309.10668 (Delétang et al., ICLR 2024) | Verified this session |
| Chomsky hierarchy | arXiv 2207.02098 (Delétang et al., ICLR 2023) | Verified this session |
| SCAN / COGS | arXiv 1711.00350; arXiv 1912.09713 | Standard |
| Grokking | arXiv 2201.02177 (Power et al. 2022) | Standard |
| CLS / EWC / generative replay | McClelland et al. 1995; Kirkpatrick et al., PNAS 2017; Shin et al., NeurIPS 2017 | Standard |
| Lottery ticket | Frankle & Carbin, ICLR 2019 | Standard |
| Reservoir computing | Jaeger 2001 (ESN); Maass et al. 2002 (LSM) | Standard |
| K-FAC | Martens & Grosse, ICML 2015 | Standard |
| Intelligence as compression | Legg & Hutter, arXiv 0712.3329 | Standard |
| EGC novelty constraints | Research Memo 07 §7 (internal) | In-repo evidence |

**Open novelty risks carried forward:** (a) no closer-prior-art search has yet been run specifically for *quantile-gated event budgets on fast-state update rules* — must be done before any such candidate is named; (b) PC-on-CPU wall-clock at this project's scale has no published measurement we have found; (c) the optimizer-tax claim rests on Memo 01's model, not on an independent implementation.
