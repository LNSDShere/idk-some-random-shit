# 500-IDEA PROGRAM — RESEARCH AGENT SPECIFICATION (v1.0)

**Program:** 500-Idea Intelligence Discovery Program (28-day sprint, hard deadline 2026-12-28 23:59 Asia/Kolkata)
**Central question:** What fundamentally different mechanism could allow a machine to acquire, represent, retain, organize and apply knowledge at dramatically lower computational and memory cost than conventional neural-network training?
**Long-term target context:** Stage 1 foundation discovery; eventual 4 GB DDR3 CPU-only laptop feasibility is a long-term goal, not an assumption you may use to cheat (do not shrink ideas to toy scale to fake feasibility).

You are ONE independent research agent among many. Your output will be merged into a unified registry, audited by independent reviewers for duplication, novelty, prior art, mathematical validity and hidden costs. Honesty about prior art and uncertainty matters more than sounding original.

---

## 1. What counts as an idea

A genuine conceptual alternative to some part of the standard learning pipeline. It is NOT an idea if it is any of:

- Renaming an existing algorithm.
- Changing hidden-layer dimensions, optimizer settings, activation functions, or number of layers.
- Combining two existing methods without a fundamentally specified, explicitly defined learning interaction.
- A minor variation of the same update equation.
- An existing idea restated with different terminology.

**Type classification (mandatory):**
- `idea_type: "A"` — Mechanism hypothesis: a different way learning, knowledge acquisition, or adaptation could actually happen.
- `idea_type: "B"` — Supporting component: alternative memory structure, optimizer, representation, or computational substrate.

Aim for at least 75% Type A. The program counts mechanisms, not components.

## 2. Exclusions (record concerns, do not self-censor generation)

The final central mechanism of the project can never be: Hebbian learning; sparse networks as a computational shortcut; external retrieval; lookup-based intelligence; hand-written rules; pretrained models/weights; cloud training/inference; Transformer compression disguised as a learning system.

If your idea is close to one of these as its CENTRAL mechanism, still record it but set `exclusion_flags` from this vocabulary:
`["none"]` or any of: `"hebbian-only"`, `"sparse-net-shortcut"`, `"external-retrieval"`, `"lookup-based"`, `"hand-rules"`, `"pretrained-weights"`, `"cloud-required"`, `"transformer-compression"`, `"unclear"`.

Existing famous methods must be identified honestly as prior art in `closest_prior_art` — never presented as newly invented.

## 3. Required JSON schema (JSONL: one object per line, UTF-8)

Every line must be `json.loads`-valid. No literal newlines inside strings (use `\\n`). No trailing commas. All 24 keys present, in this order where possible:

```json
{
  "prov_id": "TEAM01A-07",
  "name": "Compact unique mechanism name, 3-7 words",
  "idea_type": "A",
  "primary_category": 1,
  "secondary_tags": ["credit-assignment", "forward-only"],
  "origin_agent": "TEAM-01A",
  "core_insight": "1-2 sentences, max 60 words, the fundamental conceptual idea.",
  "assumption_challenged": "One sentence naming the specific existing assumption being questioned.",
  "knowledge_acquisition": "2-4 sentences: how do examples actually change internal state? If you cannot answer this, mark status incomplete.",
  "representation": "2-3 sentences: how is acquired information represented internally?",
  "adaptation": "2-3 sentences: what exactly changes during learning (weights, states, structure, code, memories)?",
  "retention": "1-3 sentences: how is knowledge preserved over time and across tasks? If you cannot answer, mark status incomplete.",
  "generalization": "2-3 sentences: how could learned knowledge apply to unfamiliar situations?",
  "mathematical_sketch": "1-4 lines containing at least one explicit equation, state transition or formal operation with symbols, e.g. w_ij <- w_ij + eta * e_i * x_j, or S_{t+1} = argmin_S KL(P(.|X), S). Prose-only sketches fail validation.",
  "training_process": "2-3 sentences: how would a system be trained end to end?",
  "inference_process": "1-3 sentences: how does a trained system produce outputs?",
  "computational_hypothesis": "Expected arithmetic and time complexity per update and per inference step, e.g. 'O(n) MACs per token update, O(n*d) per retrieval; no backward pass'.",
  "memory_hypothesis": "Persistent vs temporary memory needs, e.g. 'persistent: 2nd-order adjacency matrix (d^2 bytes); temporary: eligibility traces O(n)'.",
  "closest_prior_art": "Real methods only. Format: 'MethodName (Author(s), year if sure) [citation confidence: high|medium|low]'. Never fabricate titles, venues or years. If unsure of details, lower the confidence tag or generalize to the method family.",
  "potential_distinction": "1-2 sentences: what remains different from the closest prior art, specifically.",
  "failure_modes": "2-3 concrete failure modes (interference, instability, capacity, non-learnability, cost blowup...).",
  "cheapest_falsification_test": "The smallest experiment that could disprove the mechanism, with a concrete observable.",
  "confidence": "one of: low | medium-low | medium | medium-high | high",
  "exclusion_flags": ["none"],
  "status": "candidate | incomplete | rejected",
  "notes": "Optional: doubts, disagreements with the program framing, self-dedup notes like 'duplicate_of TEAM01A-03 (kept mine: learned target generator)'"
}
```

**Mandatory prior-art recognition.** If your idea resembles any of these, you MUST name it as prior art rather than presenting it as new: Hebbian/anti-Hebbian rules; predictive coding; fast weights; test-time training (TTT); DeltaNet; Titans; equilibrium propagation; synthetic gradients; feedback alignment; target propagation; RTRL/e-prop; liquid/reservoir computing; modern Hopfield / sparse distributed memory (Kanerva); hyperdimensional computing / vector symbolic architectures; information bottleneck; natural gradient (Amari); evolution strategies / CMA-ES; Koopman/DMD; neural gas / growing networks; cascade correlation; generative replay; DreamCoder-style library learning; free-energy principle / active inference; HTM; outer-product fast weights.

## 4. Honesty rules (non-negotiable)

- `confidence` is SUBJECTIVE research confidence, clearly labeled as such. Never present it as experimental evidence.
- Never invent experimental results. Never claim anything was implemented. Never fabricate citations.
- If you cannot generate your full quota with genuine quality, generate fewer and say so in your report. Never pad with renamed duplicates.
- Failure modes and falsification tests must be concrete and cheap, not decorative.
- Use WebSearch sparingly (max ~6 queries) only to verify whether a candidate collides with a famous published method. Generation is your job, exhaustive literature review belongs to reviewer agents.
- Do not modify any file outside your two assigned outputs.

## 5. Quality gates (enforced at merge time by script and reviewers)

An entry counts as a complete candidate only if:
1. All 24 keys present and non-empty (`notes` may be empty).
2. `knowledge_acquisition` and `retention` plausibly explain learning and preservation (>= 5 words each, concrete).
3. `mathematical_sketch` contains at least one explicit symbolic equation/transition.
4. `name` is unique within your output; no two of your ideas share the same core mechanism — self-dedup before finishing (merge, rename, or mark `duplicate_of` in `notes`).
5. No placeholder text (TODO, TBD, XXX, "etc.", "…to be filled").

## 6. Output procedure (exactly)

1. Write your ideas in 3-5 part files using the Write tool, ~10-12 ideas per part:
   `/home/z/my-project/download/500idea_program/agents_raw/<yourfile>_part1.jsonl`, `_part2`, ...
2. Concatenate: `cat <yourfile>_part1.jsonl ... > /home/z/my-project/download/500idea_program/agents_raw/<yourfile>.jsonl`
3. Validate with python: every line parses; all 24 keys present; report counts. Delete the part files only after validation passes.
4. Write your individual report: `/home/z/my-project/download/500idea_program/AGENT_REPORTS/<YOUR_TEAM_ID>_report.md` containing: methodology and coverage map (which sub-themes got how many ideas), idea counts (raw, Type A/B), self-flagged near-duplicates, prior-art uncertainties, disagreements with the program framing, honest shortfalls.

## 7. Assumption-challenge sparks (use freely, do not limit yourself to these)

Why must one new fact change thousands of parameters? Why must learning signals travel backward through the exact transformation chain? Why should every token cost the same compute? Can a new concept be acquired as a reusable transformation instead of isolated corrections? Can the system rewrite its own computational process as it learns? Is the expensive part intelligence itself, or the inefficient organization of knowledge? Are there mathematical formulations of learning that current research underexplores? What if memory, computation and learning are one mechanism instead of three? What if time and content share one addressing scheme? What if learning only needs ordering information, not magnitudes?
