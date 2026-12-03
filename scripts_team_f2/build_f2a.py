#!/usr/bin/env python3
"""TEAM-F2a prior-art deep-dive: build data/prior_art_deep_a.json (15 records).
All sources were retrieved live via Crossref/arXiv APIs (see URLs); failed
searches are recorded as UNCERTAIN, never guessed."""
import json, os, collections

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "data", "prior_art_deep_a.json")

def S(title, authors, year, venue, url):
    return {"title": title, "authors": authors, "year": year, "venue": venue, "url": url}

R = []

# ---------------------------------------------------------------- IDEA-0129
R.append({
 "idea_id": "IDEA-0129", "name": "Known-Item Suppressed Delta Writes", "label": "KNOWN_VARIANT",
 "closest_mechanism": "Error/novelty-thresholded plasticity in delta-rule families. (a) Resource-Allocating Networks (Platt 1991): commit new capacity only when prediction error exceeds a threshold (novelty criterion); Roberts 1994 made the criterion probabilistic, McLachlan 1997 improved it. (b) Gated Delta Networks (Yang, Kautz, Hatamizadeh 2024): delta-rule updates with a learned decay gate on the update itself. (c) SAGE (2026): a novelty gate controls which entries a memory system writes. (d) Rescorla-Wagner/delta-rule lineage: update amplitude proportional to prediction error.",
 "shared_operation": "Compute readout error e = v - M k; compare ||e|| against a threshold; scale the outer-product update eta*e*k^T by the gate. Threshold-on-error controlling plasticity amplitude is exactly the RAN novelty criterion / gated delta-rule operation.",
 "exact_difference": "The candidate is not binary insert-vs-skip: known items still receive a small consolidation refresh gamma*(theta-||e||)*e k^T (two-speed write policy), and the threshold theta is itself an online-learned scalar driven by capacity telemetry theta <- theta + eta_t*(load - capacity_target), i.e. a learned write budget. RAN allocates units (not matrix writes), Gated DeltaNet gates by decay not by readout error, SAGE gates LLM memory entries without a capacity-load-adaptive threshold.",
 "fundamental_or_variation": "Variation. Error-gated writes are standard; the variation is (i) the refresh-only second branch for known items and (ii) threshold adaptation to capacity load.",
 "exact_interaction_found_in_paper": "The threshold-gated delta write itself has appeared (RAN novelty criterion; SAGE novelty gate for memory evolution; Gated DeltaNet). The specific two-speed interaction 'full write above threshold, small refresh below it, threshold trained from capacity load' was not found in any retrieved paper.",
 "unexplored_remainder": "Treating write suppression in a pure outer-product association matrix as a learned consolidation policy with a capacity-adaptive budget, rather than as unit allocation (RAN) or decay gating (Gated DeltaNet).",
 "sources": [
  S("A Resource-Allocating Network for Function Interpolation", "J. Platt", 1991, "Neural Computation", "https://doi.org/10.1162/neco.1991.3.2.213"),
  S("A Probabilistic Resource Allocating Network for Novelty Detection", "S. Roberts", 1994, "Neural Computation", "https://doi.org/10.1162/neco.1994.6.2.270"),
  S("An improved novelty criterion for resource allocating networks", "G. McLachlan et al.", 1997, "Fifth Int. Conf. on Artificial Neural Networks", "https://doi.org/10.1049/cp:19970700"),
  S("Gated Delta Networks: Improving Mamba2 with Delta Rule", "S. Yang, J. Kautz, A. Hatamizadeh", 2024, "arXiv", "https://arxiv.org/abs/2412.06464"),
  S("SAGE: A Novelty Gate for Efficient Memory Evolution in Agentic LLMs", "S. Wang, D. Brahma, R. Henao et al.", 2026, "arXiv", "https://arxiv.org/abs/2605.30711"),
 ]})

# ---------------------------------------------------------------- IDEA-0183
R.append({
 "idea_id": "IDEA-0183", "name": "Prototype-Plus-Error-Archetype Codes", "label": "COMBINATION",
 "closest_mechanism": "Predictive/residual vector quantization (Rizvi & Pearlman 1995): a first codebook approximates the signal and a second codebook encodes the residual; prototype-based symbolic concept learning (de la Maza 1991); residual-correction learning for matrix factorization (Emami 2026); concept learning with exceptions literature.",
 "shared_operation": "Residual formation e = x - proto, matching the residual against a secondary code/archetype list by nearest-neighbor (argmin ||e - a_k||), and applying the matched element's correction at readout: yhat = f(proto + a_k). This is exactly second-stage residual quantization.",
 "exact_difference": "Archetypes carry promotion/demotion statistics (promote iff successes_k/n_k > tau) and a per-class merge budget, i.e. recurring residuals are promoted to second-level concepts; classic RVQ codebooks are static, frequency-blind and never promoted into class semantics.",
 "fundamental_or_variation": "Combination of (1) residual vector quantization, (2) prototype/exemplar concept learning, (3) frequency-tracked exception handling. No new mathematical operation.",
 "exact_interaction_found_in_paper": "Residual quantization + correction: yes, published (Rizvi & Pearlman 1995). Promotion/demotion of recurring residual patterns into class-level concepts with success-rate statistics: not found in retrieved sources.",
 "unexplored_remainder": "Exception-to-concept promotion as a memory-formation principle: the statistics-gated lifecycle of residual archetypes within a class taxonomy.",
 "sources": [
  S("Predictive residual vector quantization [image coding]", "S.A. Rizvi, N.D. Pearlman", 1995, "IEEE Transactions on Image Processing", "https://doi.org/10.1109/83.469930"),
  S("A Prototype Based Symbolic Concept Learning System", "M. de la Maza", 1991, "Machine Learning Proceedings 1991", "https://doi.org/10.1016/b978-1-55860-200-7.50012-x"),
  S("Residual correction learning for matrix factorization", "S. Emami et al.", 2026, "SSRN preprint", "https://doi.org/10.2139/ssrn.7273388"),
 ]})

# ---------------------------------------------------------------- IDEA-0435
R.append({
 "idea_id": "IDEA-0435", "name": "Dormancy-Consolidation Memory States", "label": "COMBINATION",
 "closest_mechanism": "(a) Complementary Learning Systems (McClelland, McNaughton & O'Reilly 1996): hippocampal traces become effectively dormant/frozen while consolidated knowledge lives in neocortex. (b) Sleep-consolidation neural network models (Walker 2004) compress and remove traces. (c) Class-incremental exemplar compression (Luo 2023 CVPR; iCaRL selection, Varga 2024): store compressed exemplars instead of full items. (d) 'Memory as a Controlled Process' (Jiang et al. 2026): learned adaptive memory management policies for agents. (e) Biology source: seed-bank dormancy principles (Lennon 2020); cue-triggered reactivation/pattern completion (Vieweg 2018, Hippocampus).",
 "shared_operation": "Per-item utility statistics (EMA u_i) drive a state transition toward compression/freezing; cue-feature similarity (cos(x, cue_i)) triggers reactivation; active vs stored byte cost tradeoff. All three ingredients individually standard in memory management.",
 "exact_difference": "A graded per-item dormancy level d with a learned cue profile per item, a mistiming penalty trained purely from performance drops, and cue-triggered *content-preserving* revival of the same item (not consolidation into distributed representations as in CLS, and not eviction as in exemplar selection). The sigmoid(a*u_i + b*age_i - c) deepen rule with a cos-similarity minus d*theta reactivation score was not retrieved as a combined mechanism.",
 "fundamental_or_variation": "Combination of utility-based memory management + compression-based consolidation + cue-triggered pattern completion, recombined around a new per-item dormancy state variable.",
 "exact_interaction_found_in_paper": "Learned memory management (Jiang 2026), exemplar compression (Luo 2023), CLS dormancy of episodic traces (McClelland 1996) each cover one ingredient; the exact dormancy-level-with-cue-profile update interaction was not found in any retrieved paper.",
 "unexplored_remainder": "Dormancy as a first-class learned state variable per item, with reactivation cues trained from item-local futures, and policy error penalized by task performance rather than by reconstruction loss.",
 "sources": [
  S("Considerations arising from a complementary learning systems perspective on hippocampus and neocortex", "J.L. McClelland et al.", 1996, "Hippocampus", "https://doi.org/10.1002/(sici)1098-1063(1996)6:6<654::aid-hipo8>3.0.co;2-g"),
  S("Memory Consolidation and Forgetting During Sleep: A Neural Network Model", "J. Walker", 2004, "Neural Processing Letters", "https://doi.org/10.1023/b:nepl.0000023445.96334.eb"),
  S("Class-Incremental Exemplar Compression for Class-Incremental Learning", "Y. Luo et al.", 2023, "CVPR 2023", "https://doi.org/10.1109/cvpr52729.2023.01094"),
  S("Class-Incremental Learning Enhanced: Assessing New Exemplar Selection Strategies in the iCaRL Framework", "L. Varga et al.", 2024, "SYNASC 2024", "https://doi.org/10.1109/synasc65383.2024.00045"),
  S("Memory as a Controlled Process: Learned Adaptive Memory Management for LLM Agents", "E.H. Jiang et al.", 2026, "arXiv", "https://arxiv.org/abs/2607.13591"),
  S("Principles of seed banks: complexity emerging from dormancy", "J.T. Lennon et al.", 2020, "arXiv", "https://arxiv.org/abs/2012.00072"),
  S("Memory Image Completion: Establishing a task to behaviorally assess pattern completion in humans", "A. Vieweg et al.", 2018, "Hippocampus", "https://doi.org/10.1002/hipo.23030"),
 ]})

# ---------------------------------------------------------------- IDEA-0453
R.append({
 "idea_id": "IDEA-0453", "name": "Combinatorial Patterning Code Growth", "label": "COMBINATION",
 "closest_mechanism": "(a) Adaptive mixtures of local experts (Jacobs, Jordan et al. 1991): gate partitions inputs among expert modules. (b) Dynamically Expandable Networks (Yoon et al. 2017): grow new units/branches for new tasks, freeze old ones. (c) PackNet (Mallya & Lazebnik 2017): iterative freeze/prune to allocate capacity to new tasks. (d) Progressive/continuous networks for streams (Giannini 2026 cPNN). (e) Gated low-rank experts for compositional continual learning (Kushawaha 2026).",
 "shared_operation": "Hard gating partition zone_i = prod_k H(g_k*r_i - b_k) is a conjunction gate like MoE hard routing; growth = add capacity for unmatched regimes (DEN); freeze = delta_theta = 0 on consolidated zones (PackNet/progressive nets).",
 "exact_difference": "Zone addresses are formed combinatorially from a SMALL GLOBAL SET of patterning factors along a collinear axis (Hox-code semantics): new capacity is opened by extending a factor's domain so that an UNUSED COMBINATION becomes a fresh zone, and earlier zones freeze by consolidation windows. MoE/DEN grow experts by utility/error criteria, not by combinatorial address exhaustion; thresholds placed by quantile_0.9 of a new factor's responses.",
 "fundamental_or_variation": "Combination of MoE gating + network expansion + freezing; the Hox-like combinatorial addressing rule (product of k Heavisides over shared factors as the address/growth criterion) is the variant kernel. arXiv search for Hox-style patterning in neural nets returned no results (NO_RESULTS).",
 "exact_interaction_found_in_paper": "Each ingredient published (Jacobs 1991; Yoon 2017; Mallya 2017). The factor-conjunction addressing scheme deciding WHERE new capacity opens was not found in any retrieved paper.",
 "unexplored_remainder": "Combinatorial factor-domain exhaustion as the growth trigger and address scheme for new skills, with zone-level freezing schedules tied to consolidation windows.",
 "sources": [
  S("Adaptive Mixtures of Local Experts", "R.A. Jacobs, M.I. Jordan, S.J. Nowlan, G.E. Hinton", 1991, "Neural Computation", "https://doi.org/10.1162/neco.1991.3.1.79"),
  S("Lifelong Learning with Dynamically Expandable Networks", "J. Yoon, E. Yang, J. Lee", 2017, "arXiv", "https://arxiv.org/abs/1708.01547"),
  S("PackNet: Adding Multiple Tasks to a Single Network by Iterative Pruning", "A. Mallya, S. Lazebnik", 2017, "arXiv", "https://arxiv.org/abs/1711.05769"),
  S("cPNN: Continuous Progressive Neural Networks for Evolving Streaming Time Series", "F. Giannini et al.", 2026, "arXiv", "https://arxiv.org/abs/2603.03040"),
  S("LLM-Guided Compositional Continual Learning for Robot Manipulation with Gated Low-Rank Experts", "N. Kushawaha et al.", 2026, "arXiv", "https://arxiv.org/abs/2611.30667"),
 ]})

# ---------------------------------------------------------------- IDEA-0479
R.append({
 "idea_id": "IDEA-0479", "name": "Log-Ratio Gear Skill Composition", "label": "COMBINATION",
 "closest_mechanism": "(a) Successor features (Barreto et al. 2016): skills/behaviors composed by linear combination; adaptive successor-feature composition (Garces 2026). (b) Sparse approximation by dictionary: Orthogonal Matching Pursuit lineage (Rath 2009 ICASSP; Mallat & Zhang) - approximating a signal as a sum of <= k dictionary elements is exactly the decomposition S*(r). (c) Power-of-two quantization (Przewlocka-Rus 2022): represent magnitudes as products of power-of-2 elements, i.e. sums of log-2 elements from a fixed catalog. (d) Compositional RL skill repertoires (Gur 2022; SkillGraph 2026).",
 "shared_operation": "Decompose log r over a catalog of log-elements with |S| <= k (greedy/OMP-like matching), and insert a new dictionary atom equal to the residual (exp(rho)) when the quantization floor is exceeded - online dictionary expansion with novelty criterion (same shape as RAN insertion).",
 "exact_difference": "The dictionary is restricted to scalar MULTIPLICATIVE scale factors ('gear ratios') of task transformations, composition is certified (max residual <= floor after insertion, a coverage guarantee), and catalog growth is triggered by proof that no existing <= k product covers the example. No retrieved paper composes learned skills as products of scalar ratios with a certified coverage floor.",
 "fundamental_or_variation": "Combination of sparse coding in log domain (with power-of-two quantization as the known 1-D special case) + compositional skill learning. The math itself is standard sparse quantization.",
 "exact_interaction_found_in_paper": "Additive skill composition (successor features) and multiplicative element quantization (power-of-two) are published separately; the certified gear-catalog coverage interaction was not found.",
 "unexplored_remainder": "Coverage-certified composition of learned transformations via a small multiplicative basis, with insertion gated by a quantization-floor proof.",
 "sources": [
  S("Successor Features for Transfer in Reinforcement Learning", "A. Barreto, W. Dabney, R. Munos et al.", 2016, "arXiv", "https://arxiv.org/abs/1606.05312"),
  S("Adaptive Successor Features Composition for Transfer Reinforcement Learning", "E. Garces et al.", 2026, "IEEE Trans. on Artificial Intelligence", "https://doi.org/10.1109/tai.2025.3610392"),
  S("Sparse approximation with an orthogonal complementary matching pursuit algorithm", "G. Rath, C. Guillermot", 2009, "IEEE ICASSP 2009", "https://doi.org/10.1109/icassp.2009.4960336"),
  S("Power-of-Two Quantization for Low Bitwidth and Hardware Compliant Neural Networks", "D. Przewlocka-Rus et al.", 2022, "arXiv", "https://arxiv.org/abs/2203.05025"),
  S("Environment Generation for Zero-Shot Compositional Reinforcement Learning", "I. Gur, N. Jaques, Y. Miao et al.", 2022, "arXiv", "https://arxiv.org/abs/2201.08896"),
 ]})

# ---------------------------------------------------------------- IDEA-0224
R.append({
 "idea_id": "IDEA-0224", "name": "Minimal-Correction World Models", "label": "KNOWN_VARIANT",
 "closest_mechanism": "Predict-correct state estimation: Kalman filter (Kalman 1960) - latent rolls forward by the model, the observation generates a correction (innovation x Kalman gain). Modern world models: Dreamer (Hafner et al. 2019) trains a transition prior plus an observation posterior; the prior-vs-posterior KL penalty (with annealed beta in PlaNet/Dreamer) pushes the transition model to internalize dynamics so posterior corrections shrink. Predictive coding (Rao & Ballard 1999) propagates only prediction residuals.",
 "shared_operation": "zhat_{t+1} = f(z_t); c_t derived from (o_t, zhat_{t+1}); z_{t+1} = zhat_{t+1} + c_t; penalty on the correction/divergence between prediction-only and corrected latent. Identical to prior/posterior KL training in Dreamer and to innovation-based filtering.",
 "exact_difference": "The correction is an explicit L1-penalized code c_t with lambda_t annealed upward so ||c_t|| -> 0 is the training target, and the shrinking correction stream is read as the visible trace of knowledge acquisition. Dreamer penalizes statistical KL (not an explicit bounded correction code) and anneals beta only to stabilize; Kalman filtering has no penalty/annealing at all.",
 "fundamental_or_variation": "Variation of predict-correct world modeling (Kalman/Dreamer/predictive coding). The structure is a known fundamental mechanism; the candidate adds a regularization schedule on the correction channel.",
 "exact_interaction_found_in_paper": "Yes - the posterior-corrects-forecast-with-penalty interaction is exactly published (Dreamer 2019: KL(prior || posterior) minimized by both, in practice forcing the prior to absorb observations; Kalman 1960 for the update form).",
 "unexplored_remainder": "L1 correction-code budgets annealed to zero as an explicit knowledge-acquisition signal, with the correction stream monitored as a learning trace.",
 "sources": [
  S("A New Approach to Linear Filtering and Prediction Problems", "R.E. Kalman", 1960, "Journal of Basic Engineering", "https://doi.org/10.1115/1.3662552"),
  S("Dream to Control: Learning Behaviors by Latent Imagination", "D. Hafner, T. Lillicrap, J. Ba, M. Norouzi", 2019, "arXiv/ICLR 2020", "https://arxiv.org/abs/1912.01603"),
  S("Predictive coding in the visual cortex: a functional interpretation of some extra-classical receptive-field effects", "R.P.N. Rao, D.H. Ballard", 1999, "Nature Neuroscience", "https://doi.org/10.1038/4580"),
 ]})

# ---------------------------------------------------------------- IDEA-0391
R.append({
 "idea_id": "IDEA-0391", "name": "Error-Anisotropy Prototype Fission Tree", "label": "KNOWN_VARIANT",
 "closest_mechanism": "Error-driven node insertion/splitting: Growing Cell Structures (Fritzke 1994) inserts new units where accumulated error is largest, between the max-error node and its neighbor; split-and-merge EM for Gaussian mixtures (Li 2009; Ueda-lineage) splits components along the principal axis; PCA-guided divisive clustering.",
 "shared_operation": "Accumulate residual/error second moments E_u; compare leading eigenvalues (lambda_1/lambda_2 > rho as elongation/anisotropy test); split along dominant eigenvector v_1 with children at m +/- alpha*v_1. Same eigen-split machinery as PCA divisive clustering / split-merge EM.",
 "exact_difference": "The split trigger is ANISOTROPY OF MISCLASSIFICATION/LOW-MARGIN RESIDUALS (not data covariance or total error volume), children are initialized at residual-mass centers, ancestry is recorded, and graded typicality is defined as radial depth via the ancestry path sum of per-node Gaussian terms / depth(path(x)).",
 "fundamental_or_variation": "Variation of error-driven top-down splitting; typicality-from-tree-geometry is a variant of distance-to-prototype typicality.",
 "exact_interaction_found_in_paper": "Error-accumulation-driven insertion: yes (Fritzke 1994). Eigen-direction splitting: yes (split-merge EM). The anisotropy-of-error-ratio fission criterion combined with ancestry-based typicality was not found as such.",
 "unexplored_remainder": "Graded membership (typicality) derived from tree ancestry depth rather than distance metrics, driven specifically by anisotropic error mass.",
 "sources": [
  S("Growing cell structures - A self-organizing network for unsupervised and supervised learning", "B. Fritzke", 1994, "Neural Networks", "https://doi.org/10.1016/0893-6080(94)90091-4"),
  S("A Novel Split and Merge EM Algorithm for Gaussian Mixture Model", "J. Li et al.", 2009, "Fifth Int. Conf. on Natural Computation", "https://doi.org/10.1109/icnc.2009.625"),
  S("Gaussian mixture models for spots in microscopy using a new split/merge EM algorithm", "H. Pan et al.", 2010, "IEEE ICIP 2010", "https://doi.org/10.1109/icip.2010.5652472"),
 ]})

# ---------------------------------------------------------------- IDEA-0130
R.append({
 "idea_id": "IDEA-0130", "name": "Gist-Exception Online Splitter", "label": "KNOWN_VARIANT",
 "closest_mechanism": "Robust PCA: decomposition of a data matrix into low-rank + sparse components (Candes et al. 2010 RPCA; Handbook chapters 2016); ONLINE Robust PCA (Vaswani et al. 2016) performs exactly this split in streaming form; compressive online RPCA (2017). The rank-1 update in the sketch is textbook recursive least squares.",
 "shared_operation": "r = x - Lq residual; small residual -> rank-1 low-rank update L <- L + alpha*r*q^T/(1+alpha*q^T q) (RLS); large residual -> sparse outlier entry. Identical to online RPCA's low-rank-update-vs-sparse-outlier routing by residual size.",
 "exact_difference": "The router threshold tau is trained from downstream READOUT UTILITY (task supervision), and the sparse side stores explicit keyed exceptions (q, r) with match-based readback y = Lq + sum_j match(q,q_j)*r_j - an agent-memory semantics, not a signal-decomposition objective; RPCA uses convex relaxation/l1 constraints instead of a utility-trained threshold.",
 "fundamental_or_variation": "Variation. M = L + S is a fundamental, heavily published decomposition; the candidate is an application with a utility-supervised router.",
 "exact_interaction_found_in_paper": "Yes - the update interaction (residual-size routing between low-rank update and sparse entry) is exactly online RPCA (Vaswani 2016). The utility-trained router is the only novel-flavored piece.",
 "unexplored_remainder": "Task-utility-supervised routing thresholds for gist/exception memory in online agents (RPCA optimizes reconstruction, not downstream readout).",
 "sources": [
  S("Robust principal component analysis? Recovering low-rank matrices from sparse errors", "E.J. Candes et al.", 2010, "IEEE SAM 2010", "https://doi.org/10.1109/sam.2010.5606734"),
  S("Online (and Offline) Robust PCA: Novel Algorithms and Performance Guarantees", "J. Zhan, B. Lois, N. Vaswani", 2016, "arXiv", "https://arxiv.org/abs/1601.07985"),
  S("Incorporating Prior Information in Compressive Online Robust Principal Component Analysis", "H. Van Luong et al.", 2017, "arXiv", "https://arxiv.org/abs/1701.06852"),
 ]})

# ---------------------------------------------------------------- IDEA-0143
R.append({
 "idea_id": "IDEA-0143", "name": "Surprise-Bounded Reconsolidation", "label": "KNOWN_VARIANT",
 "closest_mechanism": "Memory reconsolidation: retrieval destabilizes a trace which must re-consolidate (Nader, Schafe & LeDoux 2000, Nature); computational treatment of reconsolidation (Siegelmann 2010); synaptic cascade models with multiple plasticity states and timescales (Fusi, Drew & Abbott 2005) implementing per-trace labile/stable states; error-modulated three-factor plasticity rules.",
 "shared_operation": "PE = ||y_obs - read(k)|| gates the write to the retrieved trace; plasticity amplitude decays exponentially after retrieval eta_t = eta_0*exp(-t/W) (a labile window); Fusi's cascades give exactly synapse states with transient high plasticity after activation.",
 "exact_difference": "Window length W and per-class rewrite mass budget are LEARNED (from current-vs-history tradeoff), and rewrite mass is accumulated and capped per memory class - reconsolidation literature treats the window as fixed physiology, cascade models as fixed state transitions; neither learns the budget.",
 "fundamental_or_variation": "Variation of reconsolidation-gated, error-proportional rewriting. The mechanism (retrieval opens labile window; surprise writes) is textbook neuroscience-inspired ML.",
 "exact_interaction_found_in_paper": "Yes - retrieval-triggered labile window with error-driven rewrite is the standard reconsolidation model (Nader 2000; Siegelmann 2010; Fusi 2005 cascade plasticity).",
 "unexplored_remainder": "Learned (not fixed) window durations and per-class stability budgets, optimized online from the stay-current-vs-preserve-history tradeoff.",
 "sources": [
  S("Fear memories require protein synthesis in the amygdala for reconsolidation after retrieval", "K. Nader, G.E. Schafe, J.E. LeDoux", 2000, "Nature", "https://doi.org/10.1038/35021052"),
  S("Memory Reconsolidation and Computational Learning", "H.T. Siegelmann", 2010, "arXiv/DTIC", "https://doi.org/10.21236/ada516675"),
  S("Cascade Models of Synaptically Stored Memories", "P. Fusi, P.J. Drew, L.F. Abbott", 2005, "Neuron", "https://doi.org/10.1016/j.neuron.2005.02.001"),
 ]})

# ---------------------------------------------------------------- IDEA-0246
R.append({
 "idea_id": "IDEA-0246", "name": "Meta-Predicted Error Surprise", "label": "POTENTIALLY_DISTINCT",
 "closest_mechanism": "Uncertainty-driven plasticity modulation: expected vs unexpected uncertainty (Dayan & Yu lineage; Dayan 2006 'Phasic norepinephrine: a neural interrupt signal for unexpected events'; Ez-zizi 2022; Lee 2022 adaptive tuning of human learning to unexpected uncertainty); metaplasticity frameworks (Lee 2023 Frontiers Synaptic Neurosci.); surprise as a plasticity/metacognition signal (Mouchon 2026); learning-rate meta-adaptation from online meta-gradients (Baydin et al. 2017 hypergradient descent; Donini et al. 2019 MARTHE).",
 "shared_operation": "A model over error statistics is maintained online; the deviation of realized error from its forecast (meta-residual s_t = ||e_t - ehat_t||^2) modulates plasticity amplitude w_ij <- w_ij + eta*s_t*e_i*x_j. Same shape as innovation-covariance adaptation in adaptive filtering and as RMSprop's running second moment acting as an error-magnitude forecast.",
 "exact_difference": "The meta-model m forecasts the FULL error vector including SIGN PATTERN from error history (ehat_t = m(e_<t)), gating is per-unit and fires on realized-vs-forecast deviation, so persistent structured errors (e.g., sensor bias) become predictable to m and stop teaching even though their magnitude stays large - magnitude-based gates (RMSprop, Pearce-Hall-style attention, unexpected-uncertainty scalars) forecast magnitude or uncertainty, not sign structure, and none retrieved re-run the gate on the error's own forecast residual in this per-unit vector form.",
 "fundamental_or_variation": "Fundamental-adjacent but plausibly distinct at the interaction level: gating plasticity by error-of-error is adjacent to metaplasticity/unexpected uncertainty, yet the explicit per-unit error-vector forecaster (sign pattern included) with plasticity proportional to the meta-residual was not retrieved in any paper. Residual uncertainty: cannot rule out that some adaptive-Kalman or meta-plasticity paper implements it (searches 'error prediction gating plasticity', 'metaplasticity computational', 'hypergradient' returned the above, closest-but-not-identical).",
 "exact_interaction_found_in_paper": "Not exactly. Nearest retrieved: Dayan 2006 (NE interrupt for unexpected events); Mouchon 2026 (surprise for plasticity and metacognition - title-level match, full text not inspected); Baydin 2017/MARTHE 2019 (meta-gradient learning-rate schedules). None documents the per-unit error-vector forecast gate.",
 "unexplored_remainder": "Per-unit meta-model over error sign pattern with plasticity proportional to meta-residual, such that predictable-but-large errors lose teaching force.",
 "sources": [
  S("Phasic norepinephrine: A neural interrupt signal for unexpected events", "P. Dayan, A. Yu", 2006, "Network: Computation in Neural Systems", "https://doi.org/10.1080/09548980601004024"),
  S("Reinforcement learning under uncertainty: expected versus unexpected uncertainty and state versus reward uncertainty", "I. Ez-zizi et al.", 2022, "PsyArXiv", "https://doi.org/10.31234/osf.io/7uxvy"),
  S("Adaptive tuning of human learning and choice variability to unexpected uncertainty", "S.W. Lee et al.", 2022, "bioRxiv", "https://doi.org/10.1101/2022.12.16.520751"),
  S("Surprise as a Signal for Plasticity and Metacognition", "L. Mouchon et al.", 2026, "arXiv", "https://arxiv.org/abs/2606.31495"),
  S("Online Learning Rate Adaptation with Hypergradient Descent", "A.G. Baydin et al.", 2017, "arXiv/ICLR 2018", "https://arxiv.org/abs/1703.04782"),
  S("MARTHE: Scheduling the Learning Rate Via Online Hypergradients", "M. Donini, L. Franceschi, M. Pontil", 2019, "arXiv/IJCAI 2020", "https://arxiv.org/abs/1910.08525"),
 ]})

# ---------------------------------------------------------------- IDEA-0394
R.append({
 "idea_id": "IDEA-0394", "name": "Constructed-Counterexample DNF Growth", "label": "KNOWN_VARIANT",
 "closest_mechanism": "Query-by-committee (Seung, Opper & Sompolinsky 1992; Freund et al. 1997): query at points where the committee of consistent hypotheses maximally disagrees. Exact learning with membership queries (Angluin 1988): synthesize arbitrary queries to pin down the concept. Counterexample-guided inductive synthesis (SAT-based counterexamples; Chukharev 2020; Hussein 2021).",
 "shared_operation": "Maintain the version space of consistent hypotheses; construct/choose x* maximizing disagreement sum_H' 1[H'(x) != H(x)]; obtain label; refine hypothesis. Identical to QBC disagreement maximization (halving algorithm) and to CEGIS counterexample synthesis as a SAT problem.",
 "exact_difference": "Hypothesis class is minimal DNFs maintained by lazy constraints; the SAT objective includes a Hamming-weight budget on x*; integration is DNF-specific cube growth (literal removal) or new-cube spawn on label 0. QBC papers select queries from a distribution/pool and use majority vote but not DNF cube-growth semantics; CEGIS synthesizes counterexamples for programs, not minimal-DNF family shrinkage.",
 "fundamental_or_variation": "Variation of active learning (QBC/halving) + SAT-based query synthesis; the DNF cube-growth integration is a domain-specific variation, not a new operation.",
 "exact_interaction_found_in_paper": "Constructed maximally-splitting queries: yes in exact learning/QBC/CEGIS. The exact 'lazy minimal-DNF version space + majority-flip SAT query + cube growth' combination was not found as a single paper.",
 "unexplored_remainder": "Minimal-DNF version-space maintenance by lazy constraints whose growth operators are cube edits chosen to maximize family disagreement.",
 "sources": [
  S("Query by committee", "H.S. Seung, M. Opper, H. Sompolinsky", 1992, "Proc. 5th ACM Workshop on Computational Learning Theory (COLT)", "https://doi.org/10.1145/130385.130417"),
  S("Selective Sampling Using the Query by Committee Algorithm", "Y. Freund, H.S. Seung, E. Shamir, N. Tishby", 1997, "Machine Learning", "https://doi.org/10.1023/a:1007330508534"),
  S("Queries and Concept Learning", "D. Angluin", 1988, "Machine Learning", "https://doi.org/10.1023/a:1022821128753"),
  S("SAT-Based Counterexample-Guided Inductive Synthesis of Distributed Controllers", "K. Chukharev et al.", 2020, "IEEE Access", "https://doi.org/10.1109/access.2020.3037780"),
 ]})

# ---------------------------------------------------------------- IDEA-0395
R.append({
 "idea_id": "IDEA-0395", "name": "Calibration-Triggered Rule Specialization", "label": "KNOWN_VARIANT",
 "closest_mechanism": "Statistical rule induction: CN2 (Clark & Niblett 1989) accepts/refines rules gated by a likelihood-ratio significance test; Bayesian rule lists/sets put Beta/Bernoulli posteriors over rule outcomes (Letham et al. 2015; Yang, Rudin & Seltzer 2016); streaming decision-rule learners use Hoeffding-style confidence (VFDR implementations, 2015).",
 "shared_operation": "theta_r ~ Beta(alpha_r, beta_r) conjugate counting; a statistical criterion (here drift D_r = |posterior mean - p_hat| / se > z) decides when a rule's coverage is out-of-spec and refinement (adding one literal) is triggered via beam search.",
 "exact_difference": "The specialization TRIGGER is the rule's own posterior-calibration drift against a running empirical window (only drifted rules enter the beam), and literals are chosen by expected posterior log-likelihood gain. CN2 gates once on global significance during search; Bayesian rule lists fit posteriors within a fixed structure; neither runs a continuous calibration monitor that conditionally re-opens beam search per rule on a stream.",
 "fundamental_or_variation": "Variation of statistically-gated rule refinement with conjugate posteriors.",
 "exact_interaction_found_in_paper": "Components published (CN2 significance gating; Beta posteriors on rules; streaming rule learners). The continuous per-rule calibration-drift monitor conditionally re-triggering specialization was not found verbatim.",
 "unexplored_remainder": "Calibration drift as the online trigger that re-opens beam search for a subset of rules, with expected-posterior-gain literal selection.",
 "sources": [
  S("The CN2 Induction Algorithm", "P. Clark, T. Niblett", 1989, "Machine Learning", "https://doi.org/10.1023/a:1022641700528"),
  S("Interpretable classifiers using rules and Bayesian analysis: Building a better stroke prediction model", "B. Letham, C. Rudin, T.H. McCormick", 2015, "arXiv (Ann. Appl. Stat.)", "https://arxiv.org/abs/1511.01644"),
  S("Scalable Bayesian Rule Lists", "H. Yang, C. Rudin, M. Seltzer", 2016, "arXiv (ICML 2017)", "https://arxiv.org/abs/1602.08610"),
 ]})

# ---------------------------------------------------------------- IDEA-0405
R.append({
 "idea_id": "IDEA-0405", "name": "Concept-Permanence Retention Operator", "label": "COMBINATION",
 "closest_mechanism": "(a) Spaced repetition models: trainable prediction of recall probability as a function of the inter-review gap (Settles & Meeder 2016, ACL; FSRS-lineage) - P_hat(C, a) over absence duration a is exactly the retained-utility curve. (b) Learned forgetting: meta-learned forgetting gates (Baik et al. 2019; Lara Rangel et al. 2024 hypernetwork forgetting). (c) Utility-scored agent memory management (Jiang et al. 2026; GARP 2026 recency/importance/relevance scoring).",
 "shared_operation": "Events (concept, absence a, utility at return) update a per-concept predictor P_hat(C,a); retention decision compares predicted utility integral against storage/keep costs. Utility scoring of memories + time-gap-dependent value prediction are both standard.",
 "exact_difference": "Retention is framed as a LEARNED OPERATOR with two thresholds: promotion into permanent store iff integral_0^inf P_hat(C,a) da - c_store > 0, and explicit REVOCATION when E[u | a > a0, recent] < c_keep; re-acquisition costs feed back as negative signals. Spaced repetition predicts recall probability but neither promotes into permanent store nor revokes; agent memory systems score utility but not as a function of post-absence utility specifically.",
 "fundamental_or_variation": "Combination of spaced-repetition gap functions + learned forgetting gates + two-store promotion/revocation policy.",
 "exact_interaction_found_in_paper": "Not found as the promotion/revocation permanence operator; each component retrieved separately.",
 "unexplored_remainder": "Permanence promotion/revocation thresholds computed from the post-absence utility integral with re-acquisition cost feedback.",
 "sources": [
  S("A Trainable Spaced Repetition Model for Language Learning", "B. Settles, B. Meeder", 2016, "ACL 2016", "https://doi.org/10.18653/v1/p16-1174"),
  S("Learning to Forget for Meta-Learning", "S. Baik, S. Hong, K.M. Lee", 2019, "arXiv", "https://arxiv.org/abs/1906.05895"),
  S("Learning to Forget using Hypernetworks", "J.M. Lara Rangel et al.", 2024, "arXiv", "https://arxiv.org/abs/2412.00761"),
  S("Memory as a Controlled Process: Learned Adaptive Memory Management for LLM Agents", "E.H. Jiang et al.", 2026, "arXiv", "https://arxiv.org/abs/2607.13591"),
 ]})

# ---------------------------------------------------------------- IDEA-0446
R.append({
 "idea_id": "IDEA-0446", "name": "Anticipatory Apoptosis Viability Auction", "label": "COMBINATION",
 "closest_mechanism": "(a) Saliency pruning: Optimal Brain Damage lineage and Optimal Brain Surgeon (Hassibi & Stork 1993) - estimate the loss increase that deleting a parameter WOULD cause, i.e. anticipatory marginal-utility scoring; OBD-derivative pruning (Liu 2014 Interspeech). (b) RL-learned pruning policies (Zhan et al. 2019 two-stage DRL compression; Yu et al. 2021 graph-RL pruning). (c) Homeostatic structural plasticity (Butz & van Ooyen 2014; Butz-Ostendorf 2017): biological units die/grow driven by activity-mismatch 'trophic'-like signals.",
 "shared_operation": "Per-unit score; delete the argmin_{|A|=B} sum of scores under a fixed budget B. Budgeted deletion by lowest score is standard pruning; 'trophic budget' is the biological analogy of a parameter budget.",
 "exact_difference": "The scorer N_phi is a LEARNED VIABILITY NETWORK trained by hindsight: after each epoch, random low-scored units are ablated and phi regresses toward the MEASURED marginal utility y_i = F(model) - F(model minus {i}) on a probe batch. OBD/OBS use analytic second-order estimates; RL-pruning learns policies by reward, not by regression on hindsight-ablation ground truth; structural plasticity uses fixed homeostatic rules.",
 "fundamental_or_variation": "Combination of saliency pruning + learned pruning policy + structural plasticity framing; the hindsight-ablation regression supervision is the variant kernel.",
 "exact_interaction_found_in_paper": "Anticipatory would-be-loss scoring: yes (OBD/OBS). Empirical ablation attribution: standard in interpretability. The specific hindsight-trained viability network under a fixed trophic-budget auction was not found as such.",
 "unexplored_remainder": "A viability predictor supervised by randomized ablation experiments on a probe batch, driving budgeted apoptosis before obsolescence (training-time dynamics rather than one-shot pruning).",
 "sources": [
  S("Optimal Brain Surgeon and general network pruning", "B. Hassibi, D.G. Stork", 1993, "IEEE Int. Conf. on Neural Networks", "https://doi.org/10.1109/icnn.1993.298572"),
  S("Pruning deep neural networks by optimal brain damage", "S. Liu et al.", 2014, "Interspeech 2014", "https://doi.org/10.21437/interspeech.2014-281"),
  S("Deep Model Compression Via Two-Stage Deep Reinforcement Learning", "H. Zhan, W.-M. Lin, Y. Cao", 2019, "arXiv", "https://arxiv.org/abs/1912.02254"),
  S("Topology-Aware Network Pruning using Multi-stage Graph Embedding and Reinforcement Learning", "S. Yu et al.", 2021, "arXiv", "https://arxiv.org/abs/2102.03214"),
  S("Homeostatic structural plasticity - a key to neuronal network formation and repair", "M. Butz, G. van Ooyen", 2014, "BMC Neuroscience", "https://doi.org/10.1186/1471-2202-15-s1-p17"),
 ]})

# ---------------------------------------------------------------- IDEA-0447
R.append({
 "idea_id": "IDEA-0447", "name": "Effector Class Switching Memory", "label": "COMBINATION",
 "closest_mechanism": "(a) BlockDrop (Wu et al. 2017/18): a context-conditioned RL policy selects which residual blocks execute per example; reward = accuracy - cost; REINFORCE update - identical policy shape pi_theta(c | ctx, s) with reward r = utility(a) - cost. (b) Options framework (Sutton, Precup & Singh 1999): closed sets of modes with termination conditions over fixed policies. (c) Learned adaptive memory management for agents (Jiang 2026): switching between memory operations per context.",
 "shared_operation": "c* = argmax_c pi_theta(c | ctx, s); execute mode; theta <- theta + eta*r*grad log pi_theta - exactly BlockDrop's dynamic-inference-path RL.",
 "exact_difference": "The execution-mode switch leaves the SOLUTION CONTENT (specificity) untouched - only the effector mechanism changes (retrieve/recompute/escalate/compress) - and switching is constrained to be ORDERED and effectively irreversible (c_t in Succ(c_{t-1})), mirroring immune class switching (IgM -> IgG -> IgA). BlockDrop re-selects freely per example with no commitment ordering; options have termination but not irreversible ordered mode commitment on fixed content.",
 "fundamental_or_variation": "Combination of conditional-computation RL routing + ordered commitment constraint; the immune-effector semantics (content/effector separation) is a reframing, the math is REINFORCE over discrete modes.",
 "exact_interaction_found_in_paper": "RL mode routing: yes (BlockDrop). Ordered irreversible switching over fixed content: not found in retrieved sources.",
 "unexplored_remainder": "Irreversible ordered effector-class commitment for stored solutions, with switch policy trained by outcome utility while content is frozen.",
 "sources": [
  S("BlockDrop: Dynamic Inference Paths in Residual Networks", "Z. Wu, T. Nagarajan, A. Kumar et al.", 2017, "arXiv (CVPR 2018)", "https://arxiv.org/abs/1711.08393"),
  S("Between MDPs and semi-MDPs: A framework for temporal abstraction in reinforcement learning", "R.S. Sutton, D. Precup, S. Singh", 1999, "Artificial Intelligence", "https://doi.org/10.1016/s0004-3702(99)00052-1"),
  S("Memory as a Controlled Process: Learned Adaptive Memory Management for LLM Agents", "E.H. Jiang et al.", 2026, "arXiv", "https://arxiv.org/abs/2607.13591"),
 ]})

# ---------------------------------------------------------------- write
order = ["IDEA-0129","IDEA-0183","IDEA-0435","IDEA-0453","IDEA-0479","IDEA-0224","IDEA-0391",
         "IDEA-0130","IDEA-0143","IDEA-0246","IDEA-0394","IDEA-0395","IDEA-0405","IDEA-0446","IDEA-0447"]
R.sort(key=lambda r: order.index(r["idea_id"]))
for r in R:
    r["reviewer"] = "TEAM-F2"
    assert all(k in r for k in ("idea_id","label","closest_mechanism","shared_operation","exact_difference",
        "fundamental_or_variation","exact_interaction_found_in_paper","unexplored_remainder","sources")), r["idea_id"]
os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "w") as f:
    json.dump(R, f, indent=1, ensure_ascii=False)
dist = collections.Counter(r["label"] for r in R)
print("WROTE", OUT, len(R), "records")
print("LABELS:", dict(dist))
