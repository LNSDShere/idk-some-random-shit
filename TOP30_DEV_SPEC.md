# WU3 TOP-30 DEVELOPMENT SPECIFICATION — TEAMS DEV-1/2/3

Directive §8. For each of your 10 candidates produce a complete mathematical development in 12 mandatory sections. Work unit: `ckpt_20261202_213658_ist_wu3_full_audit_screening`.

## Your inputs

1. `/home/z/my-project/download/500idea_program/ckpt_20261202_213658_ist_wu3_full_audit_screening/data/top30_dev_<g>.jsonl` — your 10 candidates: full registry entry fields (core_insight, assumption_challenged, knowledge_acquisition, representation, adaptation, retention, generalization, mathematical_sketch, training_process, inference_process, computational_hypothesis, memory_hypothesis, closest_prior_art, potential_distinction, failure_modes, cheapest_falsification_test) plus the screening team's audit verdicts (math issues, cost notes, scores).
2. `SCREENING_SPEC.md` §4 rubrics (exclusion tests, math-coherence checklist) — same standards apply.
3. Read-only registry snapshot: `inputs/registry_snapshot/`.

## Ground rules

1. Develop THE CANDIDATE AS REGISTERED — same mechanism identity, same learning interaction. Fill genuine gaps (undefined variables, missing normalization, unspecified schedules) as part of development, marking each fill with `[DEVELOPED]`. If a fix changes the mechanism's identity (different plastic object, different signal source), mark the candidate `REQUIRES_NEW_ID` and describe the minimal redesign without renaming the original.
2. No undefined functions in update equations. Every symbol defined with dimensions. No hidden backward passes — if the mechanism needs one, say so and cost it.
3. Honesty over elegance: a candidate whose development reveals it cannot learn gets `REJECTED` with the reason. A candidate cannot be READY_FOR_PROTOTYPE solely because its equations look elegant.
4. Baselines: compare against conventional gradient-descent training of a comparable-size network (state the architecture you compare to).
5. No fabricated prior art. Name only methods you are confident exist; mark uncertain ones uncertain.

## The 12 sections per candidate (exact JSON schema for `data/top30_dev_<g>.jsonl`)

```json
{
  "idea_id": "IDEA-xxxx",
  "name": "...",
  "developer": "TEAM-DEV-1",
  "s1_formal_definition": {
    "state": "variables with dimensions",
    "inputs": "...", "outputs": "...",
    "parameters": "...", "memory": "...",
    "learning_variables": "...", "update_variables": "...",
    "domains": "..."
  },
  "s2_learning_rule": {
    "update_equations": ["eq1", "eq2", "..."],
    "term_by_term_explanation": ["..."],
    "observable_quantities": ["..."],
    "learned_quantities": ["..."]
  },
  "s3_algorithm": {
    "pseudocode": ["step 1", "step 2", "..."],
    "on_each_training_example": "...",
    "changes": "...", "unchanged": "..."
  },
  "s4_knowledge_acquisition": "how a new example becomes useful internal knowledge (5-8 sentences)",
  "s5_retention": "what persists after the example/sequence ends (4-6 sentences)",
  "s6_generalization": {
    "mechanism": "what lets learned knowledge affect unfamiliar examples (5-8 sentences)",
    "synthetic_example": "concrete toy domain where generalization is observable"
  },
  "s7_stability": {
    "convergence": "honest statement: proven / argued / unknown",
    "oscillation_divergence": "...", "catastrophic_interference": "...",
    "initialization_sensitivity": "...", "numerical_stability": "...",
    "noise_sensitivity": "..."
  },
  "s8_computational_analysis": {
    "per_step_cost": "forward / update / inner loops / probes / memory traffic, in d-terms",
    "hidden_operations": "everything the registry hypothesis omitted",
    "baseline_comparison": "vs conventional GD training of <stated architecture>",
    "fairness_caveat": "what would make the comparison unfair"
  },
  "s9_scaling": {
    "sequence_length": "...", "representation_dimension": "...",
    "concept_count": "...", "dataset_size": "...", "memory_capacity": "..."
  },
  "s10_falsification": {
    "task": "...", "dataset_generation": "...", "model_size": "...",
    "baselines": "...", "seeds": "...", "compute_measurement": "...",
    "quality_measurement": "...", "failure_threshold": "...",
    "null_expectation": "expected result if the mechanism is worthless"
  },
  "s11_prior_art": {
    "closest_equation_or_algorithm": "...",
    "side_by_side": "their rule vs this rule, term by term",
    "exact_new_interaction": "what is new, or 'none found'"
  },
  "s12_verdict": "READY_FOR_PROTOTYPE | MATHEMATICAL_REVISION_REQUIRED | PRIOR_ART_COLLISION | EXCLUSION_CONFLICT | REJECTED",
  "s12_justification": "why, in 2-4 sentences"
}
```

## Output paths

- Records: `data/top30_dev_<g>.jsonl` (exactly 10 records)
- Report: `AGENT_REPORTS/TEAM_DEV_<g>_REPORT.md` — summary table (verdicts), the 2-3 hardest development problems you hit and how you resolved them, any candidates you recommend for demotion, honesty statement.

Validate before finishing: 10 valid JSONL records, all 12 sections present per record, every update equation symbol defined somewhere in s1/s2, verdict in the allowed set.
