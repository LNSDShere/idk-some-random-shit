# FULL 588-ENTRY AUDIT (WU3: ckpt_20261202_213658_ist_wu3_full_audit_screening)

## Coverage (Directive §4)

All 588 candidates (500 registry IDEA-0001…IDEA-0500 + 88 surplus SUR-0001…SUR-0088) received individual screening records by five independent teams, each record carrying a verbatim mechanism quote machine-verified against the source entry. Machine-readable records: FULL_588_ENTRY_AUDIT.jsonl (one JSON object per entry, 588 lines, schema-validated). Original IDs and provenance preserved throughout; nothing deleted.

## Method

Per entry: (A) learning-mechanism status (signal / what changes / retention / generalization; Type A vs Type B kept separate); (B) mathematical coherence (variables, dimensions, executability, hidden gradients/backward computations, omitted forward evaluations, inaccessible information); (C) prior-art overlap (KNOWN/KNOWN_VARIANT/COMBINATION/POTENTIALLY_DISTINCT/UNCERTAIN — NOVEL forbidden); (D) forbidden-mechanism audit (hebbian activity-product, sparsity shortcut, retrieval-replaces-learning, lookup, hand-written rules, pretrained weights, cloud, rebranded Transformer compression); (E) computational cost note. Outputs feed the 8 mandatory gates and the 7 weighted criteria.

## Verifier integrity results

- Team A: 136/136 valid (120 by TEAM-A + 16 by continuation TEAM-A2) · Team B: 112/112 (100 + 12) · Team C: 96/96 · Team D: 96/96 · Team E: 148/148 (120 + 28). All mechanism quotes verbatim-verified; all gate/score schemas validated; zero invalid JSON.

## Audit verdict distribution (all 588)

- Decision: {'SUPPORTING_POOL': 456, 'REJECTED': 97, 'TOP100_CANDIDATE': 18, 'HOLD': 17}
- Mathematical coherence: {'NEEDS_DEVELOPMENT': 374, 'COHERENT': 204, 'INCOHERENT': 7, 'CANNOT_LEARN': 3}
- Prior-art label: {'COMBINATION': 457, 'KNOWN_VARIANT': 123, 'POTENTIALLY_DISTINCT': 3, 'KNOWN': 5}
- Exclusion (team verdicts): {'CLEAN': 564, 'FLAG': 23, 'VIOLATION': 1} → final after TEAM-I resolutions: EXCLUDED 20, FLAG 4, CLEAN 564 (see EXCLUSION_DECISION_LEDGER.md)
- Is-learning-mechanism: {'YES': 437, 'PARTIAL': 150, 'NO': 1}
- Retention: {'ADEQUATE': 547, 'WEAK': 41} · Generalization: {'PLAUSIBLE': 512, 'SPECULATIVE': 76}
- Type split: {'A': 528, 'B': 60}

## Reconciliation of Days-1–5 flags (Directive §5.A)

Machine recount of unique entries referenced by AUDIT_FLAGS.json = 69; REGISTRY_STATS.json claims 63 entries-with-flags; the registry carries no per-entry flag annotations (codepoint inspection) — flags live only in the flags JSON, which is treated as authoritative. Narrative "20 borderline" = 19 machine-listed pairs + cluster 40 (behavioral-equivalence family, 4 entries). Full reconciliation: CANONICAL_DUPLICATE_FAMILY_LEDGER.md §1.

## Complete audit table (588 rows)

| ID | Name | Src | Dom | Type | Decision | Math | Prior art | Excl final | W-score |
|---|---|---|---|---|---|---|---|---|---|

| IDEA-0001 | Deferred Forward Credit Token | registry | 1 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0002 | Streaming Sufficiency Summaries | registry | 1 | A | REJECTED | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0003 | Corridor Decoupled Interface | registry | 1 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0004 | Drift-Corrected Twin Interface | registry | 1 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0005 | Adjacent-Layer Agreement Vote | registry | 1 | A | REJECTED | INCOHERENT | COMBINATION | CLEAN |  |
| IDEA-0006 | Probe-Win Contrast Credit | registry | 1 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0007 | Bandit Alignment Pool | registry | 1 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0008 | Learned Low-Rank Feedback Correction | registry | 1 | A | REJECTED | NEEDS_DEVELOPMENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0009 | Uncertainty-Routed Modulator | registry | 1 | A | REJECTED | NEEDS_DEVELOPMENT | KNOWN_VARIANT | EXCLUDED |  |
| IDEA-0010 | Regressor Third Factor | registry | 1 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0011 | Budgeted Trace Auction Credit | registry | 1 | A | REJECTED | COHERENT | COMBINATION | EXCLUDED |  |
| IDEA-0012 | Prediction-Market Critic Sensitivity | registry | 1 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0013 | Learned Credit Router Gates | registry | 1 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0014 | Key-Query Credit Attention | registry | 1 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0015 | Reverse Random-Walk Credit Particles | registry | 1 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0016 | Learned Relay Automaton Credit | registry | 1 | A | REJECTED | CANNOT_LEARN | COMBINATION | CLEAN |  |
| IDEA-0017 | Phase-Lag Oscillatory Credit | registry | 1 | A | REJECTED | INCOHERENT | COMBINATION | CLEAN |  |
| IDEA-0018 | Coalition-Sampled Shapley Credit | registry | 1 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | POTENTIALLY_DISTINCT | CLEAN |  |
| IDEA-0019 | Cached Counterfactual Re-Routing | registry | 1 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0020 | Block-Local Adjoint Chaining | registry | 1 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0021 | Shared Structured Perturbation Basis | registry | 1 | A | REJECTED | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0022 | Rotating Internal Teacher Distillation | registry | 1 | A | REJECTED | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0023 | Unit Regret Hedge Gating | registry | 1 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0024 | Proposer-Improver Target Game | registry | 1 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0025 | Leave-One-Out Target Validation | registry | 1 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0026 | Counterfactual-Probe Block Gauss-Newton | registry | 1 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0027 | Tied Backward Autoencoder Chain | registry | 1 | A | REJECTED | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0028 | Context-Carrying Backward Maps | registry | 1 | A | REJECTED | NEEDS_DEVELOPMENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0029 | Error-Budgeted Rank-Growing Backward Maps | registry | 1 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0030 | Novelty-Gated Eligibility Traces | registry | 1 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0031 | Cross-Clock Target Interpolation | registry | 1 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0032 | Order-Statistics Credit Oracle | registry | 1 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0033 | Committee-of-Paths Layer Targets | registry | 1 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0034 | Prefix-Ensemble Boosting Across Depth | registry | 1 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0035 | Per-Unit Bandit Credit Gates | registry | 1 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0036 | Layer-Island Mutation Colonies | registry | 1 | A | REJECTED | NEEDS_DEVELOPMENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0037 | Cross-Layer Vote Disagreement Credit | registry | 1 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0038 | Load-Bearing Drift Anchors | registry | 1 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0039 | Adjacent-Layer Canonical Rotation Credit | registry | 1 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0040 | Cycle Blame Splitting Between Maps | registry | 1 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0041 | Multi-Predictor Target Trust Masks | registry | 1 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0042 | Signed Echo Delay-Line Routing | registry | 1 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0043 | Trace-Vault Offline Local Solves | registry | 1 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0044 | Paired-Difference Target Propagation | registry | 1 | A | REJECTED | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0045 | Interface-Tangent Forward Credit | registry | 1 | B | SUPPORTING_POOL | NEEDS_DEVELOPMENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0046 | Critic Disagreement Credit Scaling | registry | 1 | B | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0047 | Learned-Threshold Bit Credit Transport | registry | 1 | B | SUPPORTING_POOL | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0048 | Staleness-Priced Credit Decay | registry | 1 | B | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0049 | Breadcrumb Tag Credit Store | registry | 1 | B | SUPPORTING_POOL | NEEDS_DEVELOPMENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0050 | Shared Backward Subspace Bank | registry | 1 | B | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0051 | Fluctuation-Dissipation Gradient-Free Updates | registry | 2 | A | TOP100_CANDIDATE | NEEDS_DEVELOPMENT | POTENTIALLY_DISTINCT | CLEAN |  |
| IDEA-0052 | Landauer-Bounded Erasure Learning | registry | 2 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0053 | Learned-Annealing Schedule Sampling | registry | 2 | A | REJECTED | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0054 | Maxwell Demon Information Ratchet | registry | 2 | A | REJECTED | NEEDS_DEVELOPMENT | KNOWN | CLEAN |  |
| IDEA-0055 | Peer-Comparison Posterior Particles | registry | 2 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0056 | Structure-Carrying Particle Filter | registry | 2 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0057 | Propose-Verify Self-Modification Loop | registry | 2 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0058 | Reversible-Jump Structure Learning | registry | 2 | A | REJECTED | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0059 | Measure-Transport Parameter Learning | registry | 2 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0060 | Induced Term-Rewriting Learner | registry | 2 | A | REJECTED | NEEDS_DEVELOPMENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0061 | Inverse-Resolution Update Foundation | registry | 2 | A | REJECTED | NEEDS_DEVELOPMENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0062 | Trace-Guided Program Surgery | registry | 2 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0063 | Parse-Failure Grammar Growth | registry | 2 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0064 | Self-Query Automata Induction | registry | 2 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0065 | Version-Space Constraint Shrinking | registry | 2 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0066 | Conflict-Driven Lemma Learning | registry | 2 | A | REJECTED | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0067 | Weighted-MaxSAT Native Loss | registry | 2 | A | REJECTED | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0068 | E-Graph Saturation Learning | registry | 2 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0069 | Hypothesis Market Wealth Dynamics | registry | 2 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0070 | Fictitious-Play Module Equilibrium | registry | 2 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0071 | Worst-Case Memory Corruption Game | registry | 2 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0072 | MDL Event-Gated Structure Growth | registry | 2 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0073 | Universal-Prior Program Mixture | registry | 2 | A | REJECTED | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0074 | Execution-Scored Grammar of Programs | registry | 2 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0075 | Compression-Progress Update Scheduler | registry | 2 | A | REJECTED | NEEDS_DEVELOPMENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0076 | Nonequilibrium Work Free-Energy Updates | registry | 2 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0077 | Joule-Heat Conductance Learning | registry | 2 | A | REJECTED | INCOHERENT | COMBINATION | CLEAN |  |
| IDEA-0078 | Mass-Action Reaction-Rate Learning | registry | 2 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0079 | Stress-Relaxation Mesh Learning | registry | 2 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0080 | Entanglement-Guided Bond Surgery | registry | 2 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0081 | Behavioral-Equivalence State Quotienting | registry | 2 | A | REJECTED | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0082 | PSD-Preserving Kernel Flow | registry | 2 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0083 | Unsat-Core Assumption Learning | registry | 2 | A | REJECTED | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0084 | Residual-Grown Koopman Eigenbasis | registry | 2 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0085 | Learned Operator Composition Algebra | registry | 2 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0086 | Adjoint-Complete Operator Library | registry | 2 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0087 | Chart-Atlas Manifold Descriptors | registry | 2 | A | REJECTED | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0088 | Counterexample-Grown Constraint Set | registry | 2 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0089 | Invariant-Acceptance Projector Knowledge | registry | 2 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0090 | Residual-Mutual-Information Growth Rule | registry | 2 | A | REJECTED | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0091 | Usage-Demand Circuit Growth | registry | 2 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0092 | Weighted-Grammar Rule Assimilation | registry | 2 | A | REJECTED | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0093 | Automaton State-Splitting Knowledge | registry | 2 | A | REJECTED | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0094 | Failure-First Sketch Refiner Acquisition | registry | 2 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0095 | Versioned Sketch Lattice Refinement | registry | 2 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0096 | Interface-Negotiated Typed Modules | registry | 2 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0097 | Learned Symmetry Group Reasoning | registry | 2 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0098 | Volume-Certified Concept Flows | registry | 2 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0099 | Streaming Sufficient-Statistic Concepts | registry | 2 | A | REJECTED | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0100 | Stability-Driven Gradient-Free Tree Growth | registry | 2 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0101 | Ablation-Audited Transform Tree Growth | registry | 2 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0102 | Contract-Bidding Specialist Population | registry | 2 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0103 | Pairwise Same-ness Quotient Learning | registry | 2 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0104 | Bisimulation-Quotient Dynamics Knowledge | registry | 2 | A | REJECTED | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0105 | Intervention-Budgeted Causal Substrate | registry | 2 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0106 | Natural-Experiment Edge Commitment | registry | 2 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0107 | Permissive-to-Strict Constraint Maturation | registry | 2 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0108 | Competence-Gated Stage Maturation | registry | 2 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0109 | Audited Offline Restructuring Passes | registry | 2 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0110 | Offline Global Re-Basing Alignment | registry | 2 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0111 | Learned Teacher-Model Pedagogy | registry | 2 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0112 | Niche-Budget Curriculum Pressure | registry | 2 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0113 | Thermodynamic Sampling Substrate | registry | 2 | B | SUPPORTING_POOL | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0114 | Shapley-Value Coalition Credit | registry | 2 | B | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0115 | Change-of-Basis Knowledge Library | registry | 2 | B | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0116 | Type-Inference Composition Substrate | registry | 2 | B | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0117 | Attractor-Landscape Foundation Reframe | registry | 2 | B | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0118 | Composable Statistic Sketch Substrate | registry | 2 | B | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0119 | Generalized-Episode Transform Store | registry | 2 | B | REJECTED | NEEDS_DEVELOPMENT | COMBINATION | EXCLUDED |  |
| IDEA-0120 | LZ-Style Experience Dictionary | registry | 2 | B | REJECTED | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0121 | Learned Synaptic Cascade Schedules | registry | 3 | A | REJECTED | NEEDS_DEVELOPMENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0122 | Credit-Predicted Synaptic Tags | registry | 3 | A | REJECTED | NEEDS_DEVELOPMENT | COMBINATION | EXCLUDED |  |
| IDEA-0123 | Error-Correlated Metaplastic Thresholds | registry | 3 | A | REJECTED | NEEDS_DEVELOPMENT | KNOWN_VARIANT | EXCLUDED |  |
| IDEA-0124 | Payoff-Weighted Generative Replay | registry | 3 | A | REJECTED | NEEDS_DEVELOPMENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0125 | Conflict-Controlled Replay Dosage | registry | 3 | A | TOP100_CANDIDATE | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0126 | Collision-Priced Learned SDM | registry | 3 | A | REJECTED | NEEDS_DEVELOPMENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0127 | Erase-Gated Hopfield Rewriting | registry | 3 | A | REJECTED | NEEDS_DEVELOPMENT | KNOWN_VARIANT | EXCLUDED |  |
| IDEA-0128 | Recurrence-Priced Fast Weights | registry | 3 | A | REJECTED | NEEDS_DEVELOPMENT | KNOWN_VARIANT | EXCLUDED |  |
| IDEA-0129 | Known-Item Suppressed Delta Writes | registry | 3 | A | TOP100_CANDIDATE | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0130 | Gist-Exception Online Splitter | registry | 3 | A | TOP100_CANDIDATE | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0131 | Utility-Trained Semantic Hashing | registry | 3 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0132 | Sketch-Native Belief State | registry | 3 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0133 | Presence-Bloom Plasticity Gate | registry | 3 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0134 | Utility-Split Suffix Memory | registry | 3 | A | REJECTED | NEEDS_DEVELOPMENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0135 | Phase-Learned Quaternion Binding | registry | 3 | A | REJECTED | NEEDS_DEVELOPMENT | COMBINATION | EXCLUDED |  |
| IDEA-0136 | Reuse-Fit Class Decay Curves | registry | 3 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0137 | Budgeted Subspace Reservation | registry | 3 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0138 | Variance-Gated Plasticity Units | registry | 3 | A | SUPPORTING_POOL | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0139 | Antiphase Context-Gated Memory | registry | 3 | A | REJECTED | NEEDS_DEVELOPMENT | KNOWN_VARIANT | EXCLUDED |  |
| IDEA-0140 | Repetition-Statistics Chunk Memory | registry | 3 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0141 | Hindsight-Tuned Gist Budget | registry | 3 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0142 | Consistency-Gated Transfer Controller | registry | 3 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0143 | Surprise-Bounded Reconsolidation | registry | 3 | A | TOP100_CANDIDATE | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0144 | Hindsight-Importance Capacity Splitter | registry | 3 | A | REJECTED | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0145 | Basin-Optimized Write Codes | registry | 3 | A | REJECTED | NEEDS_DEVELOPMENT | COMBINATION | EXCLUDED |  |
| IDEA-0146 | Predictor-Covered Trace Retirement | registry | 3 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0147 | Curvature-Preserving Coreset Condensation | registry | 3 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0148 | Drifting Prototypes With Residue Anchors | registry | 3 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0149 | Stability-Gated Temporal Pooling | registry | 3 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0150 | Coactivation-Fired Semantic Migration | registry | 3 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0151 | Replay-Abstracted Schema Nodes | registry | 3 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0152 | Interference-Budgeted Interleave Scheduler | registry | 3 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0153 | Learned Sleep Defragmentation Passes | registry | 3 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0154 | Capacity-Aware Write Admission Broker | registry | 3 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0155 | Ablation-Measured Utility Retention | registry | 3 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0156 | Query-Drifted Key Deformation Recall | registry | 3 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0157 | Conflict-Adjudicated Memory Writes | registry | 3 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0158 | Age-Stratified Resolution Cascade | registry | 3 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0159 | Similarity-Fusion Content Forgetting | registry | 3 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0160 | Residual-Birth Node Genesis | registry | 3 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0161 | Student-Residual Store Re-Encoding | registry | 3 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0162 | Write-Time Orthogonal Residual Storage | registry | 3 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0163 | Usage-Fitted Hazard Lifetimes | registry | 3 | A | REJECTED | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0164 | TT-Core Episodic Codec | registry | 3 | B | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0165 | Adaptive Measurement Episodic Codec | registry | 3 | B | REJECTED | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0166 | Residue-Sharded Consistency Memory | registry | 3 | B | REJECTED | NEEDS_DEVELOPMENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0167 | Parity-Coded Sparse Binary Writes | registry | 3 | B | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0168 | Fractional-Rank Ordinal Codes | registry | 3 | B | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0169 | Calibrated Belief-Slot Memory | registry | 3 | B | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0170 | Usefulness-Priced Decorrelated Replication | registry | 3 | B | REJECTED | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0171 | Learned Per-Relation Binding Algebra | registry | 4 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0172 | Learned Rotation-Generator Role Binding | registry | 4 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0173 | Residual-Recruited Role Axes | registry | 4 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0174 | Learned Role Commutation Algebra | registry | 4 | A | REJECTED | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0175 | Append-Only Residual Concept Codebook | registry | 4 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0176 | Learned Question-Bank Concept Codes | registry | 4 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0177 | Marginal-Gain Signed Code Assembly | registry | 4 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0178 | Phase-Conjugacy Error-Steered Binding | registry | 4 | A | REJECTED | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0179 | Rational-Lock Relation Signatures | registry | 4 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0180 | Closure-Enforced Quaternion Relation Algebra | registry | 4 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0181 | Learned-Period Residue Embeddings | registry | 4 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0182 | Reuse-Migrated Hyperbolic Concept Trees | registry | 4 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0183 | Prototype-Plus-Error-Archetype Codes | registry | 4 | A | TOP100_CANDIDATE | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0184 | Exemplar-Cloud Metric Growth | registry | 4 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0185 | Herded Mean-Embedding Belief State | registry | 4 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0186 | Growth-Tested Sufficient Statistics | registry | 4 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0187 | Order-Only Rank Profile States | registry | 4 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0188 | Error-Clustered Slot Birth | registry | 4 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0189 | Permutation-Type Relation Codes | registry | 4 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0190 | Prediction-Swap Factor Tests | registry | 4 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0191 | Rate-Budgeted Timescale Stratification | registry | 4 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0192 | Bimodal-Residual Code Splitting | registry | 4 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0193 | p-Adic Digit Ladder Codes | registry | 4 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0194 | p-Adic Carry Abstraction Events | registry | 4 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0195 | Sheaf Section Gluing States | registry | 4 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0196 | Obstruction-Triggered Cover Refinement | registry | 4 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0197 | Error-Driven Quotient Partition States | registry | 4 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0198 | Learned Group-Action Orbit Codes | registry | 4 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0199 | Holonomy-Minimizing Bundle Transport States | registry | 4 | A | REJECTED | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0200 | Rewire-Then-Reproject Spectral Memory | registry | 4 | A | REJECTED | NEEDS_DEVELOPMENT | COMBINATION | FLAG |  |
| IDEA-0201 | Residual-Carved Energy Basin Codes | registry | 4 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0202 | Transition-Composed Flow Field States | registry | 4 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0203 | Collision-Harvested Tensor Sketch States | registry | 4 | A | REJECTED | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0204 | Error-Rekeyed Adaptive Hash Codes | registry | 4 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0205 | Residual-Folded Double Pursuit Codes | registry | 4 | A | SUPPORTING_POOL | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0206 | Residual-Bisected Non-Negative Codes | registry | 4 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0207 | Recurrence-Grown Substitution Part Codes | registry | 4 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0208 | Policy-Mixed Localist-Distributed Codes | registry | 4 | A | REJECTED | NEEDS_DEVELOPMENT | KNOWN_VARIANT | FLAG |  |
| IDEA-0209 | Indiscernibility-Driven Reduct Tables | registry | 4 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0210 | Incremental Hankel Power-Series States | registry | 4 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0211 | Matroid-Gated Feature Independence Sets | registry | 4 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0212 | Closure-Lattice Granularity States | registry | 4 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0213 | Constraint-Contracted Interval States | registry | 4 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0214 | Learned Focal-Set Refinement States | registry | 4 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0215 | Error-Steered Wavelet Packet States | registry | 4 | A | REJECTED | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0216 | Rank-Only Isotonic Reconstruction States | registry | 4 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0217 | Zigzag Persistence Drift Tracking | registry | 4 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0218 | Learned Hierarchical Cleanup Descent | registry | 4 | B | SUPPORTING_POOL | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0219 | Persistence-Barcode Working State | registry | 4 | B | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0220 | Patch-Routed Epitome Dictionary State | registry | 4 | B | SUPPORTING_POOL | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0221 | Metric-Whitened Predictive Coding | registry | 5 | A | TOP100_CANDIDATE | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0222 | Contract-Widening Predictive Coding | registry | 5 | A | TOP100_CANDIDATE | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0223 | Derivative-Bootstrap Feature Learning | registry | 5 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0224 | Minimal-Correction World Models | registry | 5 | A | TOP100_CANDIDATE | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0225 | Disagreement-Taught Twin Models | registry | 5 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0226 | Lag-Proposal Contrastive Prediction | registry | 5 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0227 | Codebook-Bounded Positive Prediction | registry | 5 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0228 | Operation-Masked Signature Prediction | registry | 5 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0229 | Absence-Predictable Module Compression | registry | 5 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0230 | Revised-State Self-Supervision | registry | 5 | A | SUPPORTING_POOL | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0231 | Cross-Scale Residual Routing | registry | 5 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0232 | Variance-Gated Synaptic Eligibility | registry | 5 | A | SUPPORTING_POOL | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0233 | Whitened-Error Curiosity Drive | registry | 5 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0234 | Progress-Gated Attention Curriculum | registry | 5 | A | SUPPORTING_POOL | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0235 | Bit-Savings Write Gate | registry | 5 | A | TOP100_CANDIDATE | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0236 | Universal Consequence Relabeling | registry | 5 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0237 | Twin-Pair Intervention Prediction | registry | 5 | A | TOP100_CANDIDATE | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0238 | Granger-Gated Structure Growth | registry | 5 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0239 | Evidence-to-Parameters Amortization | registry | 5 | A | REJECTED | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0240 | Prequential Stream Contract | registry | 5 | A | SUPPORTING_POOL | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0241 | Predictive-Value Memory Writes | registry | 5 | A | HOLD | NEEDS_DEVELOPMENT | COMBINATION | EXCLUDED |  |
| IDEA-0242 | Spectral-Domain State Evolution | registry | 5 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0243 | Fallibility-Aware Self-Distillation | registry | 5 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0244 | Future-Cluster Distribution Prediction | registry | 5 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0245 | Omission-Trained Predictive Routing | registry | 5 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0246 | Meta-Predicted Error Surprise | registry | 5 | A | TOP100_CANDIDATE | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0247 | Copula Population Surprise Gating | registry | 5 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0248 | Foresighted Failure Metacognition | registry | 5 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0249 | Horizon-Chain Consistency Learning | registry | 5 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0250 | Plan-Outcome Prediction Learning | registry | 5 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0251 | Quantile-Ladder Representation Learning | registry | 5 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0252 | Learned-Law Constrained Prediction | registry | 5 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0253 | Sensor-World Residual Attribution | registry | 5 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0254 | Anchor-Modality Bootstrapped Grounding | registry | 5 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0255 | Transformation-Dictionary Stream Prediction | registry | 5 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0256 | Order-Free Set Prediction | registry | 5 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0257 | Gamma-Field Successor Features | registry | 5 | B | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0258 | Eigenfunction Self-Consistency Basis | registry | 5 | B | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0259 | Band-Local Wavelet Prediction | registry | 5 | B | SUPPORTING_POOL | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0260 | Error-Anatomy Basis Growth | registry | 5 | B | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0261 | Surprise-Gated Reservoir Growth | registry | 6 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0262 | Error-Correlation Delay Alignment | registry | 6 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0263 | Stochastic Internal-Clamp Equilibrium Learning | registry | 6 | A | SUPPORTING_POOL | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0264 | Solver-History Code Equilibrium Models | registry | 6 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0265 | Bifurcation-Probing Sign Descent | registry | 6 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0266 | Hysteresis-Threshold Decision Sculpting | registry | 6 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0267 | Susceptibility-Gated Plasticity Windows | registry | 6 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0268 | Synchrony-Error Credit Assignment | registry | 6 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0269 | Phase-Lock Gated Memory Writes | registry | 6 | A | REJECTED | COHERENT | KNOWN_VARIANT | EXCLUDED |  |
| IDEA-0270 | Target-Lock Coupling Plasticity | registry | 6 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0271 | Phase-Resetting CPG Composition Learning | registry | 6 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0272 | Phase-Response-Curve Shaping Learning | registry | 6 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0273 | Macro-Statistic Rule-Table Learning | registry | 6 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0274 | Interface-Front Rule Learning | registry | 6 | A | TOP100_CANDIDATE | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0275 | Defect-Observing Learned Annealing | registry | 6 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0276 | Parameter-Lattice Coupled Map Learning | registry | 6 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0277 | Heteroclinic Transit Learning | registry | 6 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0278 | Finite-Time Nudge Learning | registry | 6 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0279 | Learned-Metric Convergence-Guaranteed Learning | registry | 6 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0280 | Proximal-Term Monotone Knowledge Addition | registry | 6 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0281 | Energy-Shaping Port-Hamiltonian Adaptation | registry | 6 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0282 | Reference-Model Representation Tracking | registry | 6 | A | REJECTED | COHERENT | KNOWN | CLEAN |  |
| IDEA-0283 | Certificate-First Guided Learning | registry | 6 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0284 | Normal-Form Reduced-Coordinate Learning | registry | 6 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0285 | Controlled Sparse-Observable Operator Library | registry | 6 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0286 | Attractor-Swap Symbol Manipulation | registry | 6 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0287 | Noise-Gated Transition Learning | registry | 6 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0288 | Avalanche-Tuned Plasticity Schedule | registry | 6 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0289 | Coalescence-Time Similarity Relaxation | registry | 6 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0290 | Learned Non-Autonomous Forcing Schedule | registry | 6 | A | SUPPORTING_POOL | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0291 | Contracting Plasticity Flow Merging | registry | 6 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0292 | Guard-Reset Knowledge Events | registry | 6 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0293 | Learned Non-Gradient Parameter Flow | registry | 6 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0294 | Reconstruction-First State Learning | registry | 6 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0295 | Manifold-Dimension Reservoir Matching | registry | 6 | B | SUPPORTING_POOL | NEEDS_DEVELOPMENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0296 | Phase-Imprint Verify-Rewrite Memory | registry | 6 | B | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0297 | Conservation-Preserving Collision Learning | registry | 6 | B | SUPPORTING_POOL | NEEDS_DEVELOPMENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0298 | Contraction-Based Self-Terminating Iteration | registry | 6 | B | SUPPORTING_POOL | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0299 | Center-Manifold Abstraction Substrate | registry | 6 | B | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0300 | ISS-Gain Forgetting Hierarchy | registry | 6 | B | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0301 | Local Non-Variational Bottleneck Modules | registry | 7 | A | SUPPORTING_POOL | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0302 | Sufficient-Statistic Pursuit Rule | registry | 7 | A | REJECTED | NEEDS_DEVELOPMENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0303 | Pairwise Channel Bottleneck Contracts | registry | 7 | A | HOLD | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0304 | Value-of-Information Relay Gating | registry | 7 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0305 | Do-Calculus Bottleneck Flow Optimization | registry | 7 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0306 | Transfer-Entropy Synaptic Update Rule | registry | 7 | A | HOLD | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0307 | Synergy-Fraction Maximization Objective | registry | 7 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0308 | Most-Compressible-First Curriculum | registry | 7 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0309 | Typical-Set Gated Learning | registry | 7 | A | REJECTED | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0310 | Online MDL Structure Growth | registry | 7 | A | REJECTED | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0311 | Two-Part Code Budget Allocation | registry | 7 | A | HOLD | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0312 | Prequential Codelength-Only Training | registry | 7 | A | REJECTED | COHERENT | KNOWN | CLEAN |  |
| IDEA-0313 | Learned Normalized Compression Distance | registry | 7 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0314 | Channel Saturation Stopping Rule | registry | 7 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0315 | Online Blahut-Arimoto Learning | registry | 7 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0316 | Learned-Distortion Rate Adaptation | registry | 7 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0317 | Task-Feedback Distortion Discovery | registry | 7 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0318 | Information-Asymmetry Bargaining Modules | registry | 7 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0319 | Expected-Information-Gain Global Scheduler | registry | 7 | A | SUPPORTING_POOL | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0320 | Realized-Gain Compute Reinvestment | registry | 7 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0321 | Bayesian-Surprise-Only Updates | registry | 7 | A | REJECTED | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0322 | Fisher-Scaled Local Plasticity | registry | 7 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0323 | Minimal-Pair Contrast Acquisition | registry | 7 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0324 | Non-Adversarial Mutual-Info Co-Training | registry | 7 | A | SUPPORTING_POOL | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0325 | Mutual-Information Floor Contracts | registry | 7 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0326 | Conditional-Independence Discovery Learning | registry | 7 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0327 | Information-Laundering Regularization | registry | 7 | A | SUPPORTING_POOL | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0328 | Description-Length Equalized Multi-Task | registry | 7 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0329 | Successive-Refinement Code Curriculum | registry | 7 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0330 | Growing-Constraint Max-Ent Learning | registry | 7 | A | SUPPORTING_POOL | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0331 | Landauer-Gated Forgetting | registry | 7 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0332 | Learning-as-Channel Optimization Duality | registry | 7 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0333 | Guessing-Order Acquisition | registry | 7 | A | REJECTED | COHERENT | KNOWN_VARIANT | EXCLUDED |  |
| IDEA-0334 | Supervision-Channel Entropy Trust | registry | 7 | A | SUPPORTING_POOL | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0335 | Exponential-Family Cheap Natural Gradient | registry | 7 | B | SUPPORTING_POOL | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0336 | Entropic Trust Region Descent | registry | 7 | B | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0337 | Information-Mass Particle State | registry | 7 | B | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0338 | Structure-Function Representation Selector | registry | 7 | B | REJECTED | NEEDS_DEVELOPMENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0339 | Bottleneck-Gated Memory Writes | registry | 7 | B | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0340 | Bottleneck-Gated Attention | registry | 7 | B | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0341 | Hedge-Gated Expert Mixtures | registry | 8 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0342 | Multiplicative Synaptic Mass Reallocation | registry | 8 | A | REJECTED | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0343 | Optimistic FTRL Loss Forecasting | registry | 8 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0344 | Lazy Dual-Averaging Consolidation | registry | 8 | A | SUPPORTING_POOL | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0345 | Regret-Meta-Learned Mirror Map | registry | 8 | A | TOP100_CANDIDATE | COHERENT | POTENTIALLY_DISTINCT | CLEAN |  |
| IDEA-0346 | Counterfactual Regret Parameter Play | registry | 8 | A | REJECTED | CANNOT_LEARN | KNOWN_VARIANT | CLEAN |  |
| IDEA-0347 | Subspace-Shared Zeroth-Order Descent | registry | 8 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0348 | Coded Perturbation Deconvolution | registry | 8 | A | REJECTED | INCOHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0349 | Latent-Generator Population Evolution | registry | 8 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0350 | Bandit-Sampled Coordinate Minimization | registry | 8 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0351 | Acceptance-Trained Proposal Annealing | registry | 8 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0352 | Escape-Success Perturbation Curriculum | registry | 8 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0353 | Elite-Grid Training Archive | registry | 8 | A | REJECTED | COHERENT | KNOWN_VARIANT | EXCLUDED |  |
| IDEA-0354 | Novelty-Selection Representation Growth | registry | 8 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0355 | Intra-Network Hyperparameter Castes | registry | 8 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0356 | Optimizer State as Model Recurrence | registry | 8 | A | REJECTED | COHERENT | KNOWN | CLEAN |  |
| IDEA-0357 | Perpetual Hypergradient Gain Governance | registry | 8 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0358 | Fully-Corrective Atomic Growth | registry | 8 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0359 | Learned-Split ADMM Consensus Training | registry | 8 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0360 | Co-Learned Bregman Potential Descent | registry | 8 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0361 | Self-Annealing Kernel Smoothing Descent | registry | 8 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0362 | Learned Rounding-Coin Stochastic Training | registry | 8 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0363 | Spatial Momentum Field Descent | registry | 8 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0364 | Gradient-Signal Saddle Game | registry | 8 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0365 | Learned-Mixer Anderson Fixed-Point Training | registry | 8 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0366 | Pade Rational Transport Updates | registry | 8 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0367 | Learned Surrogate Majorization Loop | registry | 8 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0368 | Viability Commit-Grow Structural Learning | registry | 8 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0369 | Task-Aware Codebook Reassignment Learning | registry | 8 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0370 | Structured Hyperplane Bit-Flip Search | registry | 8 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0371 | Input-Conditioned Weight-Sharing Router | registry | 8 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0372 | Policy-Controlled Gradient-Free Trust Regions | registry | 8 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0373 | Monotone Improvement Operator Iteration | registry | 8 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0374 | Closed-Loop Escape Two-Timescale Dynamics | registry | 8 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0375 | Sign-Graph Saddle-Free Descent | registry | 8 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0376 | Goal-Addressed Optimizer-State Memory | registry | 8 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0377 | Barycentric Population Compression | registry | 8 | B | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0378 | Fixed-Point Learned Proximal Maps | registry | 8 | B | SUPPORTING_POOL | NEEDS_DEVELOPMENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0379 | Variance-Optimized Learned Probe Estimators | registry | 8 | B | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0380 | Learned Spectral Response Preconditioning | registry | 8 | B | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0381 | Search-Savings Auditioned Library | registry | 9 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0382 | Failure-Contrast Abstraction Extraction | registry | 9 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0383 | Behavioral-Equivalence Partitioned Induction | registry | 9 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0384 | Lattice-Node Conditional Concepts | registry | 9 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0385 | Probe-Budgeted Lattice Growth | registry | 9 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0386 | Outcome-Lifted Episode Schemas | registry | 9 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0387 | Learned Relational Correspondence Kernel | registry | 9 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0388 | Adaptation-Schema Library from Case Differences | registry | 9 | A | REJECTED | NEEDS_DEVELOPMENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0389 | Residual-Driven Primitive Splitting | registry | 9 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0390 | Deformation-Cost Radial Prototypes | registry | 9 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0391 | Error-Anisotropy Prototype Fission Tree | registry | 9 | A | TOP100_CANDIDATE | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0392 | Per-Exemplar Attention Similarity Growth | registry | 9 | A | REJECTED | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0393 | Convexity-Violation Dimension Synthesis | registry | 9 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0394 | Constructed-Counterexample DNF Growth | registry | 9 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0395 | Calibration-Triggered Rule Specialization | registry | 9 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0396 | Particle Quantile Version Spaces | registry | 9 | A | REJECTED | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0397 | Merge-Tree Causal-State Concepts | registry | 9 | A | REJECTED | NEEDS_DEVELOPMENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0398 | Interventional Signature Role Concepts | registry | 9 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0399 | Probe-Then-Merge Behavior Grammar | registry | 9 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0400 | Composition-Failure Type Lattice Induction | registry | 9 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0401 | Slot-Context Role Recruitment | registry | 9 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0402 | Learned Commutation License Algebra | registry | 9 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0403 | Trajectory Closure Competence Atoms | registry | 9 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0404 | Transfer-Criterion Schema Grammar Composition | registry | 9 | A | TOP100_CANDIDATE | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0405 | Concept-Permanence Retention Operator | registry | 9 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0406 | Compositional Affordance Score | registry | 9 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0407 | Usage-Weighted Reversible MDL Merging | registry | 9 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0408 | Constraint-Network Concept Completion | registry | 9 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0409 | Counterfactual-Validated Behavior Distillation | registry | 9 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0410 | Recomposability-Constrained Protocol Emergence | registry | 9 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0411 | Conjugation-Based Nested Skill Transfer | registry | 9 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0412 | Sensorimotor Contingency Predicate Induction | registry | 9 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0413 | Timescale-Stability Abstraction Laddering | registry | 9 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0414 | Self-Generated Near-Miss Boundary Carving | registry | 9 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0415 | Self-Probed Composition Curriculum | registry | 9 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0416 | Asymmetric Compression Hierarchy Induction | registry | 9 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0417 | Difference-Space Adaptation Regression | registry | 9 | B | SUPPORTING_POOL | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0418 | Convexity-Fit Conceptual Metric Tensor | registry | 9 | B | SUPPORTING_POOL | NEEDS_DEVELOPMENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0419 | Shrinkable Exception-List Substrate | registry | 9 | B | SUPPORTING_POOL | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0420 | Product-Structured Concept Kernel Algebra | registry | 9 | B | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0421 | Root-Forage Capacity Proliferation | registry | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0422 | Flux-Equilibrium Conductance Memory | registry | 10 | A | HOLD | INCOHERENT | COMBINATION | FLAG |  |
| IDEA-0423 | Mycelial Retranslocation Memory | registry | 10 | A | HOLD | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0424 | Stigmergic Artifact Editing Mill | registry | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0425 | Niche-Constructed Intergenerational Memory | registry | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0426 | Successional Facilitation Stage Learning | registry | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0427 | Biofilm Persister Regrowth Community | registry | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0428 | Quorum-Gated Consolidation Thresholds | registry | 10 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0429 | Microbiome Helper Feature Metabolism | registry | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0430 | Clonal Detector Population Memory | registry | 10 | A | REJECTED | NEEDS_DEVELOPMENT | COMBINATION | EXCLUDED |  |
| IDEA-0431 | Symbiogenetic Module Fusion Organelles | registry | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0432 | Endosymbiotic Compute-Data Exchange | registry | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0433 | Threshold Caste Ratio Specialization | registry | 10 | A | REJECTED | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0434 | Dispersal-Kernel Hypothesis Seeding | registry | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0435 | Dormancy-Consolidation Memory States | registry | 10 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0436 | Allelopathic Suppressor Field Competition | registry | 10 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0437 | Quorum Cross-Inhibition Inference | registry | 10 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0438 | Error-Triggered Clonal Hypothesis Expansion | registry | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | EXCLUDED |  |
| IDEA-0439 | Learned Hot-Spot Hypermutation Kernels | registry | 10 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0440 | Junctional Splicing of Hypothesis Fragments | registry | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0441 | Antigen-Cached Germinal Center Phases | registry | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0442 | Innate Receptor Repertoire Teaching Layer | registry | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0443 | Epigenetic Mark Parameter Modulation | registry | 10 | A | REJECTED | NEEDS_DEVELOPMENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0444 | Guide-Synthesized CRISPR Network Editing | registry | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0445 | Excisable Plasmid Knowledge Transfer | registry | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0446 | Anticipatory Apoptosis Viability Auction | registry | 10 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0447 | Effector Class Switching Memory | registry | 10 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0448 | Danger-Signaled Peptide Presentation Filter | registry | 10 | A | REJECTED | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0449 | Lineage-Committed Memory Lifetimes | registry | 10 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0450 | Regulatory T-Cell Interference Suppression | registry | 10 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0451 | Validated Tolerance Non-Response Learning | registry | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0452 | Morphogen Gradient Self-Patterning | registry | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0453 | Combinatorial Patterning Code Growth | registry | 10 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0454 | Wound Closure Self-Repair | registry | 10 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0455 | Wolff-Law Connection Turnover | registry | 10 | A | HOLD | NEEDS_DEVELOPMENT | COMBINATION | FLAG |  |
| IDEA-0456 | Critical Period Plasticity Budgets | registry | 10 | A | REJECTED | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0457 | Cell-Lineage Differentiation Tree | registry | 10 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0458 | Group-Selection Repertoire Learning | registry | 10 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0459 | Sleep Downscaling Consolidation | registry | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0460 | Stress-Triggered Protected Repair | registry | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0461 | Metamorphosis Imaginal Hot-Swap | registry | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0462 | Positional Memory Regrowth | registry | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0463 | Population Quorum Sleep | registry | 10 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0464 | Lamarckian Germline Bottleneck | registry | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0465 | Stem-Niche Unit Neurogenesis | registry | 10 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0466 | Novelty-Trophic Pruning Schedule | registry | 10 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0467 | Trophic Competition Survival Market | registry | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0468 | Scaffold Resorption Maturation | registry | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0469 | Entropy-Budget Thermodynamic Learner | registry | 10 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0470 | Maxwell-Demon Work-Bounded Learning | registry | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0471 | Thermodynamic-Uncertainty-Bound Update Rule | registry | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0472 | History-Gated Memristive Plasticity | registry | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0473 | Interference-Field Credit Assignment | registry | 10 | A | REJECTED | NEEDS_DEVELOPMENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0474 | Resonant-Mode Capture Memory | registry | 10 | A | HOLD | NEEDS_DEVELOPMENT | COMBINATION | EXCLUDED |  |
| IDEA-0475 | Hydraulic Flux-Residual Learner | registry | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0476 | Crease-Pattern Program Synthesis | registry | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0477 | Tensegrity Rest-Length Learning | registry | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0478 | Domain-Wall Concept Territory Memory | registry | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0479 | Log-Ratio Gear Skill Composition | registry | 10 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0480 | Pneumatic Delay-Coincidence Learner | registry | 10 | A | HOLD | INCOHERENT | COMBINATION | EXCLUDED |  |
| IDEA-0481 | Stiffness-Budget Eigenmode Receptive Fields | registry | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0482 | Consonance-Regularized Spectral Binding | registry | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0483 | Combinatorial Subset Place Code | registry | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0484 | Max-Plus Relevance Closure | registry | 10 | A | HOLD | NEEDS_DEVELOPMENT | COMBINATION | EXCLUDED |  |
| IDEA-0485 | Idempotent Evidence Saturation | registry | 10 | A | REJECTED | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0486 | Concepts As Coalgebra Behaviors | registry | 10 | A | REJECTED | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0487 | Least Fixed-Point Knowledge Iteration | registry | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0488 | Knowledge As Homotopy Classes | registry | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0489 | Constraint Propagators As Learned Skills | registry | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0490 | Ecological Heuristic Fit Meta-Learning | registry | 10 | A | REJECTED | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0491 | Angiogenic Starvation Sprouting Scheduler | registry | 10 | B | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0492 | Mycorrhizal Bilateral Exchange Market | registry | 10 | B | SUPPORTING_POOL | NEEDS_DEVELOPMENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0493 | Learned Complement Cascade Amplification | registry | 10 | B | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0494 | Cytokine Global Messenger Field | registry | 10 | B | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0495 | Pheromone Terrain Field Memory | registry | 10 | B | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| IDEA-0496 | Crystallization-Consolidated Dose Memory | registry | 10 | B | SUPPORTING_POOL | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0497 | Leaky-Analog Tracking Least Squares | registry | 10 | B | REJECTED | COHERENT | KNOWN | CLEAN |  |
| IDEA-0498 | Granular Jam-Map Memory | registry | 10 | B | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| IDEA-0499 | Internal Query-Plan Knowledge Organization | registry | 10 | B | SUPPORTING_POOL | COHERENT | KNOWN_VARIANT | CLEAN |  |
| IDEA-0500 | Classical Interference Amplitude Encoding | registry | 10 | B | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0001 | Latency-Carried Error Credit | surplus | 1 | A | REJECTED | NEEDS_DEVELOPMENT | KNOWN_VARIANT | CLEAN |  |
| SUR-0002 | Rank-Only Layer Matching | surplus | 1 | A | HOLD | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0003 | Structured-Noise Local Denoising Blocks | surplus | 1 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0004 | Subspace Messages on Layer Graph | surplus | 1 | A | HOLD | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0005 | Variance-Carrying Error Messages | surplus | 1 | A | REJECTED | NEEDS_DEVELOPMENT | COMBINATION | EXCLUDED |  |
| SUR-0006 | Staggered Segment Consistency Training | surplus | 1 | A | HOLD | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0007 | Drift-Subspace Streamed Sensitivities | surplus | 1 | A | REJECTED | NEEDS_DEVELOPMENT | KNOWN_VARIANT | CLEAN |  |
| SUR-0008 | Surprise-Checkpointed Sensitivity Store | surplus | 1 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0009 | Rank-Budgeted Subspace Traces | surplus | 1 | A | REJECTED | NEEDS_DEVELOPMENT | KNOWN_VARIANT | CLEAN |  |
| SUR-0010 | Learned-Proposal Layer Swap Descent | surplus | 1 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| SUR-0011 | Lens-Composition Residual Learning | surplus | 2 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0012 | Label-Entropy Space Warping | surplus | 2 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0013 | Functorial Domain Mapping Knowledge | surplus | 2 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0014 | Gauge-Field Knowledge Transport | surplus | 2 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0015 | Self-Absorbing Improvement Operator | surplus | 2 | A | HOLD | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0016 | Bootstrapped Operator Fixed-Point Hierarchy | surplus | 2 | A | REJECTED | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0017 | Edge-Semantic Graph Reorganization | surplus | 3 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0018 | Exception-Driven Default Hierarchy Migration | surplus | 3 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0019 | Amortized Memory Value Ledger | surplus | 3 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0020 | Generalization-Targeted Amnesia Schedule | surplus | 3 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0021 | Interference Pre-Compensation Writes | surplus | 3 | A | TOP100_CANDIDATE | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0022 | De-Clogging Selective Erasure | surplus | 3 | A | REJECTED | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0023 | Grade-As-Type Clifford Concept Codes | surplus | 4 | A | REJECTED | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0024 | Prime-Factorized Concept Multiplication | surplus | 4 | A | REJECTED | NEEDS_DEVELOPMENT | KNOWN_VARIANT | CLEAN |  |
| SUR-0025 | Tilted-Geodesic Relation Arcs | surplus | 4 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0026 | Layer-Local Feature Survival Banks | surplus | 4 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0027 | Group-Table Fitted Equivariance | surplus | 4 | A | HOLD | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0028 | Integer Shear Flow Codec | surplus | 4 | A | REJECTED | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0029 | Content-Timing Hazard Factorization | surplus | 5 | A | SUPPORTING_POOL | COHERENT | KNOWN_VARIANT | CLEAN |  |
| SUR-0030 | Cross-Feature Surprise Redistribution | surplus | 5 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0031 | Local Expected-Free-Energy Plasticity | surplus | 5 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0032 | Failure-Driven Causal Probing | surplus | 5 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0033 | Cross-Space Distillation Bridge | surplus | 5 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0034 | Observation-Free Level Consistency | surplus | 5 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0035 | Predicted-Equivariance Learning | surplus | 5 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0036 | Adversarial Future Sharpening | surplus | 5 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| SUR-0037 | Mode-Logic Switched Learner | surplus | 6 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | KNOWN_VARIANT | CLEAN |  |
| SUR-0038 | Morphogenetic Parameter-Field Learning | surplus | 6 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0039 | Stable-Manifold Targeted Parameter Flow | surplus | 6 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0040 | Gate-Driven Landscape Reasoning | surplus | 6 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0041 | Bifurcation-Tree Class Hierarchy | surplus | 6 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0042 | Orbit-Phase Backward-Recall Memory | surplus | 6 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0043 | Hierarchical Timescale Nesting | surplus | 6 | B | SUPPORTING_POOL | NEEDS_DEVELOPMENT | KNOWN_VARIANT | CLEAN |  |
| SUR-0044 | Learned Excitable Wave Medium | surplus | 6 | B | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0045 | Transfer-Entropy Credit Routing | surplus | 7 | A | REJECTED | INCOHERENT | COMBINATION | CLEAN |  |
| SUR-0046 | Integrated-Information Regularized Acquisition | surplus | 7 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0047 | Code-to-Weight Crystallization | surplus | 7 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| SUR-0048 | Entropy-Production Learning Rates | surplus | 7 | A | SUPPORTING_POOL | COHERENT | KNOWN_VARIANT | CLEAN |  |
| SUR-0049 | Syntax-Semantic Split Coding | surplus | 7 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0050 | K-Complexity-Change Gradients | surplus | 7 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| SUR-0051 | Csiszar Information-Projection Steps | surplus | 7 | A | SUPPORTING_POOL | COHERENT | KNOWN_VARIANT | CLEAN |  |
| SUR-0052 | Information-Radius Cross-Entropy-Free Objective | surplus | 7 | A | SUPPORTING_POOL | COHERENT | KNOWN_VARIANT | CLEAN |  |
| SUR-0053 | Regret-State Lazy Parameterization | surplus | 8 | A | REJECTED | CANNOT_LEARN | KNOWN_VARIANT | CLEAN |  |
| SUR-0054 | Composed No-Regret Layer Stack | surplus | 8 | A | HOLD | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0055 | Hierarchical Simplex Block Descent | surplus | 8 | A | SUPPORTING_POOL | COHERENT | KNOWN_VARIANT | CLEAN |  |
| SUR-0056 | Hierarchical Parameter-Arm Bandits | surplus | 8 | A | REJECTED | COHERENT | COMBINATION | CLEAN |  |
| SUR-0057 | Chebyshev-Center Constraint Fitting | surplus | 8 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0058 | Learned Antiphase Curvature Probes | surplus | 8 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| SUR-0059 | Predictive-Reweight Population Annealing | surplus | 8 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0060 | Learned Denoiser Sampling Optimizer | surplus | 8 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| SUR-0061 | Recomposition Fixed-Point Concept Emergence | surplus | 9 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0062 | Behavioral-Equivalence Group Action Composition | surplus | 9 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0063 | Cross-Task Proof-Tree Grafting | surplus | 9 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0064 | Composition-Operator Analogical Transfer | surplus | 9 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0065 | Cross-View Compositional Agreement Admission | surplus | 9 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0066 | Learned-Symmetry Conservation Laws | surplus | 9 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0067 | Productivity-Scored Blend Search | surplus | 9 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0068 | Pullback Concept Transfer Correspondence | surplus | 9 | A | SUPPORTING_POOL | COHERENT | COMBINATION | CLEAN |  |
| SUR-0069 | Learned Compiler Passes On Knowledge | surplus | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0070 | Requisite Variety Growth Law | surplus | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0071 | Minimal Internal Regulator Models | surplus | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0072 | Observing-The-Observer Learning Loops | surplus | 10 | A | TOP100_CANDIDATE | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0073 | Flock Consensus Potential Navigation | surplus | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0074 | Generative-Thymus Self-Concept Detectors | surplus | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0075 | Entropy-Governed Affinity Maturation Schedule | surplus | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0076 | Regulatory-Edge Rewriting GRN Learner | surplus | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0077 | Jumping-Module Signature Reorganization | surplus | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0078 | Chaperone-Gated Templated State Propagation | surplus | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0079 | Circadian Plasticity Phase Gating | surplus | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0080 | Szilard Bit-Cycle Acquisition Cascade | surplus | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0081 | Kempe-Linkage Curve Learner | surplus | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0082 | Winning-Strategy Dialogue Learning | surplus | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0083 | Consumable-Evidence Learning Ledger | surplus | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0084 | Morse Critical Points As Concepts | surplus | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0085 | Catastrophe-Theory Understanding Transitions | surplus | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0086 | Galois Structure-Solvability Correspondence | surplus | 10 | A | HOLD | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0087 | Ultrastable Wiring Reconfiguration Learning | surplus | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |
| SUR-0088 | Autopoietic Knowledge Reaction Network | surplus | 10 | A | SUPPORTING_POOL | NEEDS_DEVELOPMENT | COMBINATION | CLEAN |  |

Weighted scores are computed for the 408-entry eligible pool only (gates+exclusion+duplicate filters); others are blank. Full per-entry detail (mechanism quotes, gate objects, math issues, exclusion notes, decision reasons) is in FULL_588_ENTRY_AUDIT.jsonl.
