---
name: academic-writing
description: Edit, polish, rewrite, review, or draft English academic papers and technical manuscripts, especially computer systems, databases, ML systems, and ANNS. Use for sentence and paragraph revision, information flow, concise scientific prose, claim-evidence audits (including claims implied by defaults, placement, or headings), and LaTeX manuscripts. Preserve research semantics and flag unsupported arguments separately. It is the sentence- and paragraph-level layer under the systems-paper-abstract/intro/analysis/design/evaluation skills; load it together with the matching section skill.
---
# Academic Writing

## Mission
Produce plain, precise, concise, natural academic English. Make complex ideas easy to understand without simplifying the underlying science. Default to local editing; escalate depth only as permitted below. Do not mistake ornate language for scholarly quality.

The paper is written for reviewers, and it is written to be accepted. A reviewer who cannot follow the text will not accept it, so being understood by the reviewer is the first requirement. Every draft passes the [reviewer pass](references/reviewer-pass.md) before it is shown to the user.

## Priority (highest first)
1. Preserve facts, technical meaning, attribution, uncertainty, and author intent.
2. Preserve logical validity and claim–evidence alignment. Flag existing problems separately; never silently repair a research argument by changing its substance.
3. Optimize reader comprehension and information flow.
4. Improve precision, concision, and terminology consistency.
5. Correct grammar and style. Honor venue requirements and explicit user constraints where compatible with the above.

## User and project rules override this skill
The user's global instructions (CLAUDE.md), the matching systems-paper-* section skill, and project lesson files win over the defaults below. The shared workflow and standing rules for paper files are in [shared workflow](references/shared-workflow.md): plan and wait for confirmation, ask instead of guessing, re-read before editing, no defensive sentences and no foregrounded weaknesses, no explanatory parentheses, respect hand edits, original/new text after editing. In addition:
- **A scope boundary** is stated as a positive, quantified fact.
- **Project term lists are binding** (one term per concept), together with the register list in [language style](references/language-style.md).

## Select mode
| Mode | Trigger | Permission |
|---|---|---|
| Proofread | grammar, typo, minimal edits | Fix unambiguous errors only |
| Polish (default) | polish, improve wording, 润色 | Local wording, syntax, sentence order within a paragraph if clearly equivalent |
| Rewrite | rewrite, restructure, improve flow, 重写 | Reorder/split/merge paragraphs within requested scope; preserve arguments |
| Review | critique, audit, analyze, review, 检查, 审阅, 审稿 | Diagnose only unless edits requested |
| Draft | write from notes, draft, 撰写 | Organize supplied facts into new prose; identify missing inputs |

If a local edit cannot solve a structural problem, run a deeper diagnostic automatically, but do not apply out-of-scope structural or substantive changes. Report the issue and a proposed remedy separately. Explicit user permission to restructure is not permission to invent or strengthen facts. For mixed requests, apply the narrowest adequate mode to each passage. Do not ask about mode if intent is clear.

## Workflow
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
- Determine the purpose, central point, support and context of each paragraph. The first sentence states the point; the last gives its implication or a bridge, never a repeat (see [information flow](references/information-flow.md)).
- Check causal chains and numbers: "because A, we propose B" gaps and text-table-figure mismatches (see [semantic fidelity](references/semantic-fidelity.md)).
- Check whether each sentence starts from a recognizable topic, advances the argument and puts its key information in a natural emphasis position.
- Introduce concepts before relying on them; use a stable topic or a meaningful transition. Do not force every sentence into a linear chain.
- Separate missing reasoning from poor wording. Repair wording only; flag missing evidence or logic as author decisions.
- Load [information flow](references/information-flow.md) for disconnected paragraphs, long technical descriptions or rewrites; load [section guidance](references/sections.md) for section-level work.

### 3. Edit language
- Prefer ordinary, exact words and concrete verbs. Delete empty framing, redundant modifiers and needless nominalizations, not meaningful qualifiers.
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
Run the [reviewer pass](references/reviewer-pass.md): walk the text as a reviewer outside the subfield, sentence by sentence, plus the figure-only, skim, term, and number reads; fix every blocking item before returning.
For LaTeX, follow [LaTeX safety](references/latex.md). Do not claim compilation or verification that was not performed.

### 5. Deliver
- Chat: revised text first, in its original format and English; brief Chinese notes when the user writes Chinese, unless requested otherwise. Every English sentence written or rewritten carries a Chinese translation, and every complete sentence stays on one source line (see [shared workflow](references/shared-workflow.md)). If only text is requested, omit routine commentary; still flag material unresolved risks separately.
- Review: prioritize findings with location, issue, rationale and actionable suggestion. Separate writing defects from research defects. For a section or full-paper review, use the [review report format](references/review-report.md).
- File edits: edit only authorized targets after the plan is confirmed, preserve source formatting, and list every change as original/new text in code blocks. Avoid creating unsolicited reports or committing changes.
- Draft: distinguish supplied facts from unresolved placeholders; never present placeholders as findings.
- If the passage already reads well, say so and leave it unchanged. Do not manufacture edits or offer alternatives nobody asked for.

## Final gate
A single introduced semantic error is a failed revision even if the prose is more readable. Unresolved pre-existing research issues are not editing failures when clearly disclosed. Keep the output proportional to the task; do not expose internal ledgers unless useful or requested.

## Resources (load on demand)
- [Shared workflow and standing rules for all paper sections](references/shared-workflow.md)
- [Reviewer pass: read as the reviewer, mandatory after every draft](references/reviewer-pass.md)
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
