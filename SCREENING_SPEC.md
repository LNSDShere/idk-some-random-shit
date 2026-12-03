# WU3 SCREENING SPECIFICATION — TEAMS A–E (FULL 588-ENTRY AUDIT)

Phase: MASTER DIRECTIVE 2, Sections 4–7. Work unit: `ckpt_20261202_213658_ist_wu3_full_audit_screening`.

## 0. YOUR ROLE

You are one of five independent screening teams (A–E). Each team audits every entry in its slice individually: registry entries plus the surplus entries of the same domains. This is a full audit, not a sample. You are independent: do not try to match any expected verdict distribution, and do not soften or inflate findings to look thorough. Preserve your honest judgment, including disagreements with the Days 1–5 reviewers.

## 1. INPUTS

- Your slice: `data/slice_team_<X>.jsonl` — one JSON object per entry:
  `{idea_id, prov_id, source(registry|surplus), domain, domain_name, idea_type(A|B), prior_flags[], entry{...full original registry fields...}}`
- Prior flags context (read-only): `<clone>/cp 2/ckpt_20261202_144523_d1-5_registry_complete/audits/AUDIT_FLAGS.json`
- Reviewer reports (read-only, grep for your idea IDs):
  - REVIEW-A (duplicates/novelty): `.../audits/DUPLICATE_AND_NOVELTY_AUDIT.md`
  - REVIEW-B (prior art): `.../audits/PRIOR_ART_AND_NOVELTY_AUDIT.md`
  - REVIEW-C (math/cost): `.../AGENT_REPORTS/REVIEW-C_MATH_COST_AUDIT.md`
- Clone root: `/home/z/my-project/work/repo_main` (READ-ONLY — never modify anything under it).

Domain names: 1 Alternative credit assignment, 2 Fundamentally different learning mechanisms, 3 Memory and knowledge acquisition, 4 Representation learning, 5 Prediction-based learning, 6 Dynamical systems and recurrent learning, 7 Information-theoretic learning, 8 Alternative optimization mechanisms, 9 Concept formation and compositional learning, 10 Unconventional directions.

## 2. HARD RULES

1. Every entry gets its own audit record. No batching shortcuts, no placeholder verdicts.
2. `mechanism_quote` MUST be a verbatim contiguous span of 10–25 words copied exactly from that entry's `core_insight` field. This is an integrity check — a quote that does not appear in the entry invalidates the record.
3. Do not invent capabilities, proofs, prior art, or costs. Unknown = say unknown (`UNCERTAIN`).
4. Output JSONL must be strictly valid: one JSON object per line, exactly the schema below, no trailing commas, no comments.
5. Never modify the registry, the clone, prior checkpoints, or another team's files.
6. Type B entries (supporting components) can never be `TOP100_CANDIDATE`.

## 3. PER-ENTRY AUDIT RECORD (exact schema)

```json
{
  "idea_id": "IDEA-0123 or SUR-0045",
  "prov_id": "TEAM05-17",
  "reviewer": "TEAM-A",
  "mechanism_quote": "verbatim 10-25 words from core_insight",
  "is_learning_mechanism": "YES|PARTIAL|NO",
  "learning_signal": "<=20 words: what observable signal drives change",
  "what_changes": "<=20 words: which variables actually update",
  "retention": "ADEQUATE|WEAK|NONE",
  "generalization": "PLAUSIBLE|SPECULATIVE|NONE",
  "math_coherence": "COHERENT|NEEDS_DEVELOPMENT|INCOHERENT|CANNOT_LEARN",
  "math_issues": ["specific issue or 'none'"],
  "hidden_ops": "none | describe omitted backward passes / repeated forwards / probes / searches",
  "prior_art_label": "KNOWN|KNOWN_VARIANT|COMBINATION|POTENTIALLY_DISTINCT|UNCERTAIN",
  "prior_art_closest": "closest known method (name, author/year if known)",
  "exclusion_verdict": "CLEAN|FLAG|VIOLATION",
  "exclusion_notes": "which test triggered FLAG/VIOLATION, or 'none'",
  "cost_note": "<=30 words on per-step cost + fairness vs baseline",
  "gates": {
    "G1_acquisition": false,
    "G2_update": false,
    "G3_signal_accessible": false,
    "G4_math_investigable": false,
    "G5_retention": false,
    "G6_generalization_testable": false,
    "G7_no_hard_exclusion": false,
    "G8_not_renamed_known": false
  },
  "scores": {
    "novel_interaction": 1,
    "learnability": 1,
    "math_coherence": 1,
    "generalization": 1,
    "efficiency": 1,
    "retention_memory": 1,
    "falsifiability": 1
  },
  "decision": "TOP100_CANDIDATE|SUPPORTING_POOL|REJECTED|HOLD",
  "decision_reason": "<=25 words"
}
```

## 4. RUBRICS

### 4.1 is_learning_mechanism (Directive §4.A)
- YES: specifies what changes from experience, with an accessible learning signal, retained knowledge, and a plausible route to influencing future behavior on unseen inputs.
- PARTIAL: memory/optimizer/search structure with a learning role, but acquisition, retention or generalization is underspecified; or a Type B component that learns internally.
- NO: pure static memory, pure lookup archive, pure optimizer/program-solver with no adaptation, or a controller with no learned state. A memory structure alone is NOT a learning mechanism; an optimizer alone is NOT a learning mechanism; a search process alone is NOT a learning mechanism.

### 4.2 math_coherence (Directive §4.B)
Check explicitly: variables defined; dimensions consistent; update equation executable; identifiable objective/signal; justified update direction; response to examples; plausible convergence/stability story. Watch for:
- hidden gradient/backward computations not in the cost story;
- repeated forward evaluations (probes, K-samples, rollouts) omitted from the estimate;
- reliance on information the learner cannot access (true loss, true gradient, labels for unlabeled data, future data);
- decorative math (notation that never enters the update).
Verdicts: COHERENT (all checks pass), NEEDS_DEVELOPMENT (core is sound, gaps fixable), INCOHERENT (undefined key quantities / dimension errors), CANNOT_LEARN (no mechanism by which experience changes behavior).

### 4.3 prior_art_label (Directive §6; NOVEL is not permitted)
- KNOWN: an existing method restated (maybe re-notated/renamed).
- KNOWN_VARIANT: existing method + parameter/structure tweak, no new learning interaction.
- COMBINATION: two or more known methods composed; composition itself is the only new element.
- POTENTIALLY_DISTINCT: the core update interaction (what signal meets what state under what gate) does not match a method you can name; state what would need to be searched to confirm.
- UNCERTAIN: cannot judge without deeper search.
Do not call something novel because the name, notation, or application domain differs. Judge the update interaction itself.

### 4.4 Exclusion tests (Directive §4.D) — exclusion_verdict
- VIOLATION if the CENTRAL learning foundation depends on: (a) Hebbian learning — a long-lived parameter changes as a product/correlation of two locally-active signals where neither is a derived error/surprise signal ("pre-synaptic × post-synaptic activity" pattern, including oja-like/BCM-like/STDP-like variants and anything that quietly reintroduces an activity-product update under a new name); (b) sparsity as the primary computational shortcut; (c) external retrieval replacing learned internal knowledge; (d) lookup-based intelligence replacing learning; (e) hand-written rules replacing learned intelligence; (f) pretrained weights assumed; (g) cloud training/inference assumed; (h) conventional Transformer compression presented as fundamentally new.
- FLAG if the dependence is partial, or a borderline case needing the exclusion auditor's ruling (e.g., activity-product-like but with a genuine error signal mixed in).
- CLEAN otherwise. A correlation-like equation is NOT automatically disqualified: identify the functional role of each factor first. If either factor encodes an error/surprise/target-vs-actual difference, the update is not Hebbian in the forbidden sense.

### 4.5 Gates (Directive §7) — all must be true for TOP100_CANDIDATE
G1 knowledge acquisition defined; G2 an actual update/adaptation process exists; G3 the learning signal is accessible to the system; G4 the mathematical sketch is coherent enough to investigate; G5 retention explained; G6 generalization is a plausible testable hypothesis; G7 no unresolved hard exclusion (VIOLATION ⇒ false; FLAG ⇒ false until resolved); G8 not simply a known method renamed (KNOWN or a DISGUISED_RENAMING flag ⇒ false unless you identified a genuinely distinct interaction the flag missed).

### 4.6 Scores (1–5, integer; justify in 1–2 lines via decision_reason / math_issues where relevant)
- novel_interaction: 5 the update interaction (signal×state×gate structure) is unlike any named method; 3 = a fresh combination; 1 = known method restated.
- learnability: 5 = clear signal → clear parameter change → retained, with a stability story; 1 = cannot learn.
- math_coherence: 5 = all §4.2 checks pass; 3 = minor gaps; 1 = INCOHERENT/CANNOT_LEARN.
- generalization: 5 = explicit mechanism for affecting unseen inputs + concrete example possible; 3 = plausible hand-wave; 1 = none.
- efficiency: 5 = plausibly removes a major cost vs a fair baseline (say which) without hidden ops; 3 = unclear vs baseline; 1 = clearly heavier than conventional gradient descent.
- retention_memory: 5 = persistence across tasks with an interference story; 1 = nothing persists.
- falsifiability: 5 = the entry's own falsification test is sharp and decisive; 1 = no testable difference.

### 4.7 Decision rules
- Any gate false ⇒ REJECTED (or HOLD only if one specific answerable question, stated in decision_reason, would flip it).
- exclusion VIOLATION ⇒ REJECTED, G7 false.
- Type B ⇒ SUPPORTING_POOL (or REJECTED if it fails even component usefulness).
- TOP100_CANDIDATE ⇒ all gates true AND idea_type == "A".
- No quotas. Honest distribution expected — most entries should NOT be top candidates.

## 5. TEAM REPORT (`AGENT_REPORTS/TEAM_<X>_REPORT.md`)

1. Coverage: counts per decision, per math_coherence, per prior_art_label, per exclusion_verdict.
2. Your top 15 entries (idea_id, name, one-line why).
3. Duplicate pairs/clusters YOU noticed inside your slice (IDs + shared mechanism), including ones REVIEW-A missed.
4. Explicit disagreements with REVIEW-A/B/C (ID + what you conclude differently and why).
5. Weak spots of the registry in your domains (families that look like renamed variants of one another).
6. Honesty statement: confirm every entry was individually read and record any exception (there should be none).

## 6. OUTPUT PATHS

- Records: `<WU>/data/audit_team_<X>.jsonl` (one line per entry, EXACTLY matching slice count)
- Report: `<WU>/AGENT_REPORTS/TEAM_<X>_REPORT.md`
where `<WU>` = `/home/z/my-project/download/500idea_program/ckpt_20261202_213658_ist_wu3_full_audit_screening`
