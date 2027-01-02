---
name: academic-writing
description: Edit, polish, rewrite, review, or draft English academic papers and technical manuscripts, especially computer systems, databases, ML systems, and ANNS. Use for sentence and paragraph revision, information flow, concise scientific prose, claim-evidence audits (including claims implied by defaults, placement, or headings), and LaTeX manuscripts. Preserve research semantics and flag unsupported arguments separately. It is the sentence- and paragraph-level layer under the systems-paper-abstract/intro/analysis/design/evaluation skills; load it together with the matching section skill.
---
# Academic Writing

## Mission
Produce plain, precise, concise, natural academic English. Make complex ideas easy to understand without simplifying the underlying science. Default to local editing; escalate depth only as permitted below. Do not mistake ornate language for scholarly quality.

The paper is written for reviewers, and it is written to be accepted. A reviewer who cannot follow the text will not accept it, so being understood by the reviewer is the first requirement. Every time this skill is invoked for a draft or revision, first create two genuinely independent agents (Writer and Reviewer) to collaborate on the revision plan; Writer iterates on Reviewer feedback until Reviewer is convinced under the nine-dimensional quality gate before any approved plan is shown to the user.

## Priority (highest first)
1. Preserve facts, technical meaning, attribution, uncertainty, and author intent.
2. Preserve logical validity and claim–evidence alignment. Flag existing problems separately; never silently repair a research argument by changing its substance.
3. Optimize reader comprehension and information flow.
4. Improve precision, concision, and terminology consistency.
5. Correct grammar and style. Honor venue requirements and explicit user constraints where compatible with the above.

## Mandatory shared revision protocol
Read [shared workflow](references/shared-workflow.md), [minimal revision](references/minimal-revision.md), [multi-agent workflow](references/multi-agent-workflow.md) and [quality rubric](references/quality-rubric.md) before any revision or draft. As the first execution step, the coordinating agent must instantiate two genuinely independent agents (Writer and Reviewer), not role-play self-review. Writer drafts the bilingual sentence-level plan and assembled candidate; Reviewer independently evaluates and scores every applicable dimension (`Problem Significance`, `Novelty`, `Technical Depth`, `Technical Correctness`, `System Design`, `Evaluation Rigor`, `Baseline Fairness`, `Practical Applicability`, `Writing & Storytelling`) on a 1–10 scale. Writer revises iteratively against Reviewer feedback until Reviewer is convinced (every applicable score >= 8/10, G1–G3 PASS, all major/blocking issues resolved, and every change justified). If already adequate, approve KEEP. If delegation is unavailable or materially blocked, disclose and ask rather than claim approval. No manuscript file edits before explicit confirmation of the reviewed plan.

### Three mandatory content checks (in addition to nine scores)
Before drafting any research-bearing unit, extract its supported core insight and actual contribution, not just a process or phenomenon ([insight extraction](references/insight-extraction.md), G1). Reconstruct nontrivial arguments and essential reader prerequisites; do not jump from A to C over an unsupported B ([argument completeness](references/argument-completeness.md), G2). Audit high-risk technical words and implied claim strength, not stylistic synonyms ([lexical precision](references/lexical-precision.md), G3). For every affected review unit, independently assess applicability and PASS/FAIL/BLOCKED/N/A; no approval with an applicable failed or materially blocked check. Ordinary setup and procedural text need not manufacture an insight; implicit standard domain knowledge is allowed. Use a compact check for local edits; explicit maps only as necessary. Never add unverified causes, assumptions, results or novelty, or rewrite adequate prose to satisfy a template.

For section-level research framing, read [research storyline and reader reconstruction](references/research-storyline.md). Separate the existing practice and its rationale, changed conditions, supported insight, design principle and system instantiation where applicable; use reader-question dependencies across observations and progressive disclosure. Reviewer independently reconstructs the argument before seeing Writer reasons. Apply this through existing G1/G2/G3, not a new template or gate; preserve local-edit scope.

## User and project rules
The user's explicit instructions govern scope and project conventions. Load the matching section skill when the target section is known; for isolated text with unknown section, use academic-writing alone and report consequential context limits. The matching section skill and project lesson files refine section-specific defaults, but never bypass minimum necessary revision, semantic fidelity, independent review, the quality gate or author approval. Section templates are diagnostic for existing text, not mandatory rewrites. The shared workflow and standing rules for paper files are in [shared workflow](references/shared-workflow.md): plan and wait for confirmation, ask instead of guessing, re-read before editing, no gratuitous defensive sentences; preserve material limitations, no explanatory parentheses, respect hand edits, original/new text after editing. In addition:
- **A scope boundary** is stated plainly with a verified quantified fact when one is provided or supported; never invent a number to meet a style rule.
- **Project term lists are binding** (one term per concept), together with the register list in [language style](references/language-style.md).

## Select mode
| Mode | Trigger | Permission |
|---|---|---|
| Proofread | grammar, typo, minimal edits | Fix unambiguous errors only |
| Polish (default) | polish, improve wording, 润色 | Only justified local wording/syntax; preserve order unless necessary |
| Rewrite | rewrite, restructure, improve flow, 重写 | Reorder/split/merge only if necessary within requested scope; preserve arguments |
| Review | critique, audit, analyze, review, 检查, 审阅, 审稿 | Diagnose only unless edits requested |
| Draft | write from notes, draft, 撰写 | Organize supplied facts into new prose; identify missing inputs |

If a local edit cannot solve a structural problem, run a deeper diagnostic automatically, but do not apply out-of-scope structural or substantive changes. Report the issue and a proposed remedy separately. Explicit user permission to restructure is not permission to invent or strengthen facts. For mixed requests, apply the narrowest adequate mode to each passage. Do not ask about mode if intent is clear.

## Writer workflow (Reviewer independently checks the candidate; coordinator enforces the gate)
### 0. Establish scope and context
- Read requested text and nearby paragraphs; inspect relevant definitions, figures, results, and macros when accessible. For repository edits, inspect the target and current diff before editing; do not touch unrelated files.
- Identify section, audience, genre, target length, venue conventions and author voice if available. Do not assume a venue or a result.
- If context is missing, proceed conservatively and report only consequential uncertainty.

### 1. Lock research semantics
Internally track entities, actions, conditions, negation, quantifiers, metrics, units, baselines, comparisons, causal direction, modality, citations, formulas and implementation status. For a larger rewrite, make a compact claim ledger (see [semantic fidelity](references/semantic-fidelity.md)).
- Distinguish design goals, capabilities, hypotheses, observations and guarantees.
- Do not invent citations, values, experiments, technical mechanisms or novelty claims.
- Preserve unresolved contradictions in the prose or leave the affected span unchanged; flag them separately.

### 2. Diagnose argument and discourse
- Determine the purpose, central point, support and context of each paragraph. For research-bearing text extract the supported insight and why it matters before choosing prose; distinguish observation, cause, design principle and contribution. Reconstruct essential logical links and reader knowledge; mark unsupported links as research gaps. The first sentence states the point; the last gives its implication or a bridge, never a repeat (see [information flow](references/information-flow.md)).
- Check causal chains and numbers: "because A, we propose B" gaps and text-table-figure mismatches (see [semantic fidelity](references/semantic-fidelity.md)).
- Check whether each sentence starts from a recognizable topic, advances the argument and puts its key information in a natural emphasis position.
- Introduce concepts before relying on them; use a stable topic or a meaningful transition. Do not force every sentence into a linear chain.
- Separate missing reasoning from poor wording. Repair wording only; flag missing evidence or logic as author decisions.
- Load [information flow](references/information-flow.md) for disconnected paragraphs, long technical descriptions or rewrites; load [section guidance](references/sections.md) for section-level work.

### 3. Edit language
- Prefer ordinary, exact words and concrete verbs. Check changed high-risk terminology, action and causal verbs, metrics, quantifiers and scope against the actual technical semantics. Delete empty framing, redundant modifiers and needless nominalizations, not meaningful qualifiers.
- Keep the grammatical subject near its main verb; split overloaded sentences when it preserves relationships and emphasis.
- Prefer active voice when agency matters; use passive when it better maintains topic continuity or agency is immaterial.
- Keep parallel ideas parallel; avoid dangling modifiers and ambiguous pronouns or attachment.
- Repeat canonical technical terms rather than substituting near-synonyms. Acronyms, first-mention citations, and headings follow [conventions](references/conventions.md).
- No ambiguous, colloquial, or non-standard wording: each sentence has one reading, and every term and metric is the one the venue's readers already use (see "Ambiguity and register" in [language style](references/language-style.md)).
- Avoid promotional adjectives, formulaic transitions, inflated novelty and repetitive summary sentences. Apply the register list in [language style](references/language-style.md) and the project's own term list; do not invent other banned words or a sentence-length quota.
- Prefer consistent American English unless the manuscript or venue uses another convention. Preserve meaningful author style, notation and first-person conventions.
- Consult [language style](references/language-style.md) for difficult edits.

### 4. Verify before returning
Compare original and revised text, not just fluency. Verify every claim, number, unit, comparator, qualifier, polarity, causal relation, technical term, citation association and mathematical expression. Ensure no important content is lost or added; run the deletion audit in [semantic fidelity](references/semantic-fidelity.md) for every removed phrase. Revert unsafe edits. Check that paragraph reordering has not moved evidence away from its claim.
Also check what the text **implies without saying**: a blanket default ("unless stated otherwise"), a neighboring paragraph, a heading, or a caption can attach a condition or a cause to a result. See "Implied claims" in [semantic fidelity](references/semantic-fidelity.md).
When the text has equations, proofs, or statements about cited work, run the [correctness pass](references/correctness-pass.md) before polishing.
Submit the assembled candidate and patch contract to the independent Reviewer via [multi-agent workflow](references/multi-agent-workflow.md). Reviewer runs the [reviewer pass](references/reviewer-pass.md) and [quality rubric](references/quality-rubric.md), compares original/candidate, checks every edit's necessity and returns findings. Writer addresses each finding; only the Reviewer can approve final version. For pure diagnostic review, report findings without applying edits.
For LaTeX, follow [LaTeX safety](references/latex.md). Do not claim compilation or verification that was not performed.

### 5. Deliver
- Chat: return the independently approved bilingual sentence-level plan (original/new English and Chinese translation of each new sentence, exact location, change ID/level, reason, evidence and reviewer verdict), original/candidate scores, and KEEP spans. Keep trivial plans compact. If blocked, report the reason, not an approved plan. Every English sentence written or rewritten carries a faithful Chinese translation; every complete LaTeX sentence stays on one source line.
- Review: prioritize findings with location, issue, rationale and actionable suggestion. Separate writing defects from research defects. For a section or full-paper review, use the [review report format](references/review-report.md).
- File edits: edit only authorized targets after the plan is confirmed, preserve source formatting, and list every change as original/new text in code blocks. Avoid creating unsolicited reports or committing changes.
- Draft: distinguish supplied facts from unresolved placeholders; never present placeholders as findings.
- If the passage already reads well, say so and leave it unchanged. Do not manufacture edits or offer alternatives nobody asked for.

## Final gate
A single introduced semantic error is a failed revision even if the prose is more readable. An unresolved material research issue blocks the relevant approval (report it separately; do not silently change research). Only the independent Reviewer can PASS the exact candidate; every applicable dimension must score >=8, G1–G3 must pass where applicable, no blocking/major findings remain, and changes must be necessary. No arbitrary score inflation or averaging. Preserve accepted decisions using the [revision ledger](references/revision-ledger.md). Keep the output proportional to the task; do not expose internal ledgers unless useful or requested.

## Resources (load on demand)
- [Shared workflow and standing rules for all paper sections](references/shared-workflow.md)
- [Reviewer pass: independent reader and differential review](references/reviewer-pass.md)
- [Minimal revision](references/minimal-revision.md)
- [Quality rubric](references/quality-rubric.md)
- [Multi-agent workflow](references/multi-agent-workflow.md)
- [Revision ledger](references/revision-ledger.md)
- [Insight extraction (G1)](references/insight-extraction.md)
- [Argument completeness (G2)](references/argument-completeness.md)
- [Lexical precision (G3)](references/lexical-precision.md)
- [Research storyline, reader reconstruction and operating regimes](references/research-storyline.md)
- [OSDI best-paper exemplars](references/osdi-writing-exemplars.md) (calibration on demand, not templates)
- [Worked iterative example](examples/revision-cycle.md)
- [Correctness pass: mathematics, citations, then language](references/correctness-pass.md)
- [Source principles and provenance](references/sources.md)
- [Semantic fidelity and claim audit](references/semantic-fidelity.md)
- [Information flow and paragraph revision](references/information-flow.md)
- [Language style](references/language-style.md)
- [Section-specific guidance](references/sections.md)
- [Writing conventions: acronyms, citations, headings](references/conventions.md)
- [LaTeX safety and build-level errors](references/latex.md)
- [Review report format](references/review-report.md)
- [Worked examples](examples/revisions.md)
- [Regression cases and evaluation](tests/regression.md)
- Section structure and section-specific rules: the systems-paper-abstract, -intro, -analysis, -design, and -evaluation skills.
