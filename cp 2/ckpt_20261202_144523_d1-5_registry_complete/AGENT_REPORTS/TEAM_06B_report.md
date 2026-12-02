# TEAM-06B AGENT REPORT — Category 6: Dynamical systems and recurrent learning

**Task:** TASK-5B2 · **Agent:** TEAM-06B · **Date:** 2026-12-02 · **Quota:** 24 raw ideas (TEAM06B-01 .. TEAM06B-24) — delivered: **24/24**
**Output file:** `agents_raw/team_06b.jsonl` (validated: 24/24 lines parse, all schema keys present, names unique, equations present).

---

## 1. Methodology

- Followed `AGENT_SPEC.md` exactly: schema order, honesty rules, Type A/B classification, mandatory prior-art recognition list, quality gates, output procedure (2 parts of 12 → `cat` → python validation → parts deleted only after validation passed).
- Domain definition adopted: **control-theoretic and geometric dynamics as the substrate of learning; learning as a certified, structured dynamical process.** Every idea states what the certificate/structure is (monotonicity, passivity, contraction, ISS, center manifold, normal form, Takens determinism…), how examples change internal state through it, and what could falsify it cheaply.
- I had **no working web search tool in this environment**, so no web verification was performed. All `closest_prior_art` entries come from internal knowledge, tagged high/medium/low per the spec's citation-confidence scheme; uncertain attributions were generalized to method families (e.g., "PHNN deep-learning family") rather than fabricated.
- TEAM-06A's output did **not exist** in `agents_raw/` at writing time, so cross-checking against 06A's actual content was impossible. Boundary rules from the task (06A owns reservoir/equilibrium/bifurcation/synchronization/oscillator/CA/lattice/Ising/heteroclinic/transient) were respected by construction and boundary notes are embedded in each entry's `notes` field.
- Cross-team ownership respected: predictive coding (05), Ising/spin (06A), associative memories/SDM/Hopfield-as-storage (03), information bottleneck + natural gradient/Fisher geometry (07), ADMM/optimizers (08), tensor networks (02A). Where my ideas sit near a border, the `notes` field flags it for reviewers.

### Menu coverage policy (important)
The task menu (a)–(x) has 24 bullets, but several bullets contain **two named sub-themes**, and the quota is exactly 24. A literal "2 ideas per bullet" would produce ~27–28 ideas and exceed quota, and padding was forbidden. Resolution: **1 idea per bullet**, with two bullets expanded to two ideas where sub-themes do not merge naturally, and four merges where sub-themes combine into one coherent mechanism:

- Bullet (e) → 2 ideas (05, 06): stable-manifold targeting and normal-form learning are distinct mechanisms.
- Bullets (b), (f), (g) → each merged into 1 idea covering both sub-themes (02: energy shaping + passivity-based adaptation — IDA-PBC practice already unites them; 07: sparse discovered observables + DMD-with-control — one pipeline; 08: wave computation in a learned *excitable* medium).
- Bullets (m) + (w) → merged into 1 idea (14): the center manifold is the formal object behind both slow-manifold representation and center-manifold abstraction.

All 24 menu bullets are covered; no bullet is skipped.

## 2. Coverage map

| Menu bullet | Idea(s) | Mechanism in one line |
|---|---|---|
| (a) monotone operator (mark monotone DEQ) | 01 | Knowledge = growing sum of monotone operators; acquisition = adding a certified proximal term |
| (b) port-Hamiltonian + energy shaping + passivity adaptation (marks) | 02 | Learner is port-Hamiltonian; adaptation is passivity-based energy shaping on an error port |
| (c) MRAC as representation foundation (mark) | 03 | Representation = internal states that track a designed reference model (MRAC law) |
| (d) Lyapunov certificate first | 04 | Learn certificate V first; all updates are projected descent flows of V |
| (e) stable-manifold targeting | 05 | Acquisition = shooting BVP steering parameters onto a concept's stable manifold |
| (e) normal-form learning | 06 | Learn Poincaré–Dulac transform; knowledge = sparse resonant coefficients |
| (f) Koopman/DMD (mark), sparse observables + DMDc | 07 | Residual-gated observable dictionary + per-regime sparse controlled operators |
| (g) wave computation + excitable media (mark) | 08 (Type B) | Learned excitability field in an excitable medium; inference = wavefront propagation |
| (h) population-coded attractor swapping | 09 | Symbols = attractors; operations = gated barrier escapes; strings = visitation sequences |
| (i) stochastic resonance (mark) | 10 | Noise-driven Kramers-rate transitions; knowledge = learned barrier landscape |
| (j) SOC plasticity schedule (mark) | 11 | Branching-ratio control law self-tunes plasticity to criticality |
| (k) dynamical gating as reasoning | 12 | Slow gate variables reshape a fast multi-well landscape; reasoning = gate trajectory |
| (l) bifurcation trees as class hierarchies | 13 | Class hierarchy = bifurcation diagram of one parameterized family |
| (m)+(w) slow/center manifold abstraction | 14 (Type B) | Representation = learned invariant graph + reduced flow; nuisance decays exponentially |
| (n) transient memory in dynamics | 15 | Episodic memory = limit cycles; recall = backward flow integration; no state store |
| (o) recurrent distance/contrast dynamics | 16 | Similarity = coalescence time of trajectory pairs under a learned contraction flow |
| (p) non-autonomous learned forcing | 17 | Forcing schedule is first-class knowledge, trained by adjoint through whole episodes |
| (q) contraction plasticity (mark Lohmiller&Slotine) | 18 | Plasticity designed as contracting weight-space flow; multi-learner merging guaranteed |
| (r) reset maps / hybrid events | 19 | Knowledge = learned (guard, reset) pairs over a continuous flow |
| (s) ISS memory (mark ISS) | 20 (Type B) | Memory modules organized by ISS certificates; forgetting = certified transient decay |
| (t) differential-geometric flow learning | 21 | Meta-learned non-gradient field on parameter manifold; learned metric; no loss needed |
| (u) Takens reconstruction (mark) | 22 | Reconstruction map learned first; coordinates added where determinism tests fail |
| (v) switched systems, learned mode logic | 23 | Modes = dynamical regimes; selector = learned finite automaton with hysteresis |
| (x) multi-scale nesting | 24 (Type B) | Nested singular perturbation; separation ratio learned under quasi-static validity check |

## 3. Counts

- **Raw ideas:** 24 (TEAM06B-01..24), all `status: candidate`, all with concrete failure modes and falsification tests.
- **Type split:** **A = 20 (83.3%)**, **B = 4 (16.7%)** — meets the ≥75% Type A gate. Type B entries are explicit substrates/structures: 08 (wave medium), 14 (center-manifold representation), 20 (ISS memory hierarchy), 24 (timescale nesting).
- **Confidence (subjective):** medium ×3 (02, 07, 22); medium-low ×16; low ×5 (05, 08, 12, 13, 15 — flagged as high-risk exploratory mechanisms).

## 4. Self-flagged near-duplicates (for REVIEW-A)

Within my set (adjacency noted in `notes` fields, mechanisms kept distinct):
1. **09 vs 12** — attractor-swap symbol manipulation vs gate-driven landscape reasoning (discrete swap grammar vs continuous gate reshaping).
2. **16 vs 18** — both use contraction; 16 contracts state pairs (similarity), 18 contracts weight trajectories (merging).
3. **19 vs 23** — hybrid events vs switched modes (reset maps on one flow vs regime automaton).
4. **02 vs 04** — both certificate-flavored; 02 is physical energy/passivity structure, 04 is certificate-as-sole-learning-signal ordering.
5. **05 vs 14** — manifold targeting (BVP) vs manifold reduction (representation).
6. **07 vs 22** — both state-space identification; 07 = observables+controlled operator library, 22 = reconstruction-from-partial-observation as the learning act.

Cross-team boundary risks (flagged in `notes`, dedup at merge time):
- **13** vs TEAM-06A bifurcation sub-theme; **15** vs TEAM-06A oscillator sub-theme; **09** vs TEAM-06A heteroclinic; **22** vs TEAM-06A reservoir/delay-embedding input.
- **09/15/20** vs TEAM-03 (associative stores) — attractors/cycles/ISS used for organization/computation, not storage.
- **21** vs TEAM-07 (natural gradient/Fisher) and TEAM-08 (optimizers); **17** vs TEAM-08; **24** vs TEAM-01 (credit assignment); **14** vs TEAM-04 (representation) and TEAM-07 (bottleneck).
- **01** vs TEAM-06A equilibrium-learning family (monotone DEQ fixed points; distinction = acquisition-by-term-addition).

## 5. Prior-art uncertainties (honest list)

- Port-Hamiltonian NNs: cited as a family (~2020–2022), medium confidence — I could not verify authorship/venue without web access.
- BZ/chemical wave computing (Steinbock & Showalter, 1990s; Adamatzky) and "winnerless competition" (Rabinovich et al.): family-level, medium confidence.
- Reversible RNNs (MacKay et al., 2018) and ring attractors (Seung 1996; Kim et al. 2017): medium confidence, years unverified.
- Clockwork RNN (2014), Chung HRNN (2017), Kokotović singular perturbation (1986): medium confidence on exact years.
- High-confidence anchors: SINDy/DMDc (Brunton/Proctor/Kutz 2016), Takens 1981, Sontag ISS 1989, Lohmiller & Slotine 1998, Bak SOC 1987, Benzi stochastic resonance 1981, Hopfield 1982, Morin & Bengio 2005, Amari 1998, Andrychowicz 2016, Winston & Kolter 2020, Bai DEQ 2019, Åström & Wittenmark 1994.

## 6. Honest shortfalls

1. **Five low-confidence ideas** (05, 08, 12, 13, 15) are genuinely speculative; kept because they explore distinct mechanisms, but each names its dominant failure mode (ill-conditioning, analog precision, stiff adjoint training, bifurcation placement feasibility, cycle crowding).
2. **Merges reduce bullet-level density:** (b), (f), (g), (m)/(w) each carry two menu sub-themes in one idea; a reviewer wanting finer granularity may prefer splitting 07 into two Koopman ideas and 14 into two.
3. **No web verification** (no web tool available); prior-art tags reflect memory only and should be treated as unverified where marked medium/low.
4. **No TEAM-06A cross-check possible** (06A output absent); my boundary notes are best-effort from the task's ownership list.
5. All ideas are **conceptual**; nothing was implemented and no numbers in falsification tests are results — they are pass/fail observables.

## 7. Disagreements with program framing

None blocking. Two notes: (i) the "certified dynamics" framing naturally yields a few structural (Type B) substrates; I held the A-share at 83% by ensuring each B entry still contains a learning mechanism. (ii) Menu granularity vs quota (see §1) forced merges; I chose full-bullet coverage over per-sub-theme duplication, and documented it rather than padding with near-duplicates.
