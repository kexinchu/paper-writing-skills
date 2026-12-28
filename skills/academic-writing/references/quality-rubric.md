# Quality rubric and gate

Score the original and the *assembled candidate text* independently for each review unit (a requested section/subsection or coherent paragraph group, including surrounding context). A small revision may use a compact report; do not force every dimension on each sentence. Score locally and check relevant cross-section dependencies. Use the same rubric and evidence for both versions.

| Dimension | 8/10 threshold | Inspect |
|---|---|---|
| Novelty presentation | Reader can identify the actual new idea and its supported distinction from prior work, where this unit has that role | problem/gap, insight, mechanism vs. reused components, contribution scope; no invented novelty |
| Technical soundness | Stated mechanism and reasoning are intelligible and consistent with supplied assumptions/evidence; no material unresolved contradiction | why it works, inputs/outputs, dependencies, invariants, costs/trade-offs, derivations, causal inference; run correctness pass when applicable |
| Clarity | Reader can reconstruct the intended argument and paragraph purpose without an unexplained reasoning step | problem → insight → mechanism → evidence as appropriate; read-back test; logical relations |
| Accuracy | Facts, metrics, numbers, qualifiers, citations, symbols, provenance and claim strength are preserved and supported within available evidence | semantic fidelity, implied claims, comparison scope, math and citations |
| Consistency | No conflict with baseline, approved terminology, claims, figures, tables, equations or related sections | cross-section dependency audit, approved/rejected edits |
| Readability | Venue reader can understand on one ordinary reading without avoidable friction | topic/stress, given-to-new, subject/verb, natural academic register, precise economy |

Novelty presentation is not proof of research novelty. Report actual novelty verification separately (verified for named comparisons / partial / not verified). Technical soundness is not proof of correctness beyond available material. Mark verification gaps explicitly, never invent external research, results or guarantees. If a missing fact is material to an applicable dimension, score it as blocked/not verified and do not pass; incomplete but immaterial context may be disclosed without blocking. N/A requires a concrete reason (e.g., novelty presentation in a hardware setup paragraph). Missing evidence is not N/A. Do not use scores to manufacture substantive novelty or change author intent.

## Anchors (integer 1–10)
10: no meaningful defect identified in scope; 9: mature, minor optional issues only; 8: ready in scope, no major defect; 7: concrete fix needed; 6: multiple important defects; 5: substantial restructuring or evidence needed; 1–4: severe factual, technical, or argumentative defects. Not assessed / blocked is not a numeric pass. Every score below 8 must reference a finding ID and exact span; every score at or above 8 needs a short evidence-based rationale. Explain score changes; do not award a point simply because text changed or more iterations ran.

## Acceptance
PASS only if every applicable candidate dimension >=8, no undisposed blocking/major issue, no introduced semantic error, no unexplained meaningful regression, every edit is necessary and within scope, and independent Reviewer has reviewed the exact final candidate and plan. Do not average scores to compensate for a failing dimension. Minor optional preferences are not blockers and do not justify an edit; classify them and stop. If the original meets the gate and no material defect or explicit requirement remains, return NO_CHANGE, even if a stylistic variant could score higher. If a material research issue requires new facts or author permission, mark BLOCKED, not PASS; separate it from language issues. Report limits and do not imply actual peer-review acceptance.

Use a table: dimension | original | candidate | evidence/finding IDs | verification status. Score each review unit, then summarize cross-unit dependencies. Do not label a whole section accepted if a relevant unit fails.
