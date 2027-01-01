# Insight extraction: write the point, not only the process

## Applicability
Run for research-bearing units (problem/motivation, observations, contributions, design principles, result interpretation, discussion). For routine procedure, setup, definition, or implementation steps, clear factual description may be sufficient; record N/A if insight is not the unit's job. Do not force each paragraph to contain a new contribution or root cause. Read adjacent units to know where a point is already established.

## Writer diagnosis
Recover the intended claim from author-supplied text, project context and accessible evidence; distinguish:
- Process: what happens or which steps execute.
- Observation: what was measured or observed, with metric and scope.
- Cause or constraint: why the phenomenon occurs, including technical dependency, resource, abstraction or assumption. Distinguish a supported cause from a proposed explanation.
- Insight: what relationship, opportunity, limitation or property the observation reveals that matters for the question.
- Design principle: what the insight implies for a mechanism or decision, and under what requirements.
- Contribution: what is actually new relative to the stated prior-work class; separate new mechanism, adaptation, combination and empirical finding.

For each applicable unit, write a one-sentence point and map it to the existing evidence. Ask: what specific question does this solve, why does it matter, what is different, and what explains the result? Where appropriate identify existing assumption vs. changed workload, but this is one pattern, not a required research story. A measured observation can itself be a contribution even if causal attribution is not established. Before attributing a limitation to a hidden assumption, document what prior work actually optimizes, why it is reasonable, what changed, and evidence for the mismatch. Separate the insight from the design principle it licenses and the mechanisms implementing it; test transferability by asking what property could be understood even without the system name, without claiming other regimes are proven. See [research storyline](research-storyline.md). Do not invent a root cause, missing experiment, algorithm, novelty, or assumption to make a paragraph feel deep. Mark missing material facts as research blockers; distinguish unverified novelty from unclear novelty presentation.

## Reader tests
- So what: read the point; could someone state its research implication without guessing?
- Specificity/substitution: could an unrelated system's name replace the name while leaving the claimed insight unchanged? If so, identify the actual distinguishing operation, boundary, relationship, or finding rather than inflate language.
- Independent read-back: Reviewer summarizes the intended point and distinguishes mechanism from result, then compares to Writer intent and evidence. A list of operations alone is inadequate for a contribution-bearing paragraph.
- Evidence test: every newly articulated research claim must be entailed by supplied source material or author-confirmed facts. No causal language for an association alone; no "first" without support.

## Repair
Prefer a local clause or sentence that states the supported point in concrete terms; use a paragraph lead or close only if it helps its existing role. Do not repeat the insight in every paragraph or restate an adjacent passage. Keep established wording if adequate. If key insight is absent from available evidence, request author input; do not manufacture it. Reviewer must mark applicable G1 as PASS, FAIL or BLOCKED with span and reason; a genuine routine description may be N/A. See [OSDI exemplars](osdi-writing-exemplars.md) for concrete cases, not mandatory templates.
