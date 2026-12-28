# Reviewer pass

A paper is written to be accepted, and a reviewer who cannot follow it will not accept it. Comprehension is necessary but not sufficient: evaluate novelty presentation, technical soundness, clarity, accuracy, consistency and readability independently. The independent Reviewer agent runs this pass on each assembled candidate, before approving a plan, and again on materially affected hand-edited versions. Follow [multi-agent workflow](multi-agent-workflow.md) and [quality rubric](quality-rubric.md); do not substitute Writer self-review.

## Who the reviewer is
- An expert in databases or systems, but not in this subfield: knows graph indexes and recall, does not know this paper's terms, datasets, or prior repair methods in detail.
- Reads once, in order, with limited time and many papers to review; does not reread unless forced, and dislikes being forced.
- Looks at a figure before the paragraph that discusses it, and judges the figure from its labels, legend, and caption alone.
- Skims first: titles, first sentences of paragraphs, observation boxes, figure captions. If the skim does not tell the story, the careful read starts from confusion.
- Is looking for reasons to accept and reasons to reject. Every unanswered question becomes a candidate reason to reject.

## How to run it
First read original and candidate independently without the Writer's rationale. Summarize each review unit in one sentence (read-back test); reconstruct the intended contribution and why its mechanism works, compare to context, and identify the supporting evidence. Check novelty presentation separately from actual novelty verification; distinguish technical rationale from measured performance. Then walk the text sentence by sentence and keep the reviewer's state explicit. For each sentence write:
1. **What the reviewer knows now** (terms defined so far, claims made so far).
2. **What the reviewer is asking now** ("why these four rules?", "what is partial?", "1.6x of what?", "is higher better?", "is this the same set as before?").
3. **Does this sentence answer the open question, or raise a new one?** A question must be answered before or in the sentence where it arises. An answer that comes a paragraph later is too late: the reviewer has already stalled.

Distinguish two kinds of open question. An **assumption question** asks what a compared option or experiment knows or needs (an oracle, knowledge of future queries, ground truth); answer it in one clause where the option first appears, including when it first appears as a figure legend. A **design question** asks how the system achieves something; it is answered in the design, and pointing to it is enough. Deferring an assumption question to a later section is a tier-1 problem: the reviewer reads the evidence while doubting it.

Then run the applicable reads that the sentence walk misses:
- **Figure-only read.** Cover the text and read each figure with its caption. Every axis label, tick label, group name, legend entry, and unit must be understandable without the text, or be defined in the caption. A legend label that states an assumption ("oracle") must match what the text says where that option enters; otherwise drop the label or explain it there. A tick label that looks like a second axis or a number with no unit misleads.
- **Skim read.** Read only titles, first sentences, and boxes. They must state the argument in order: the problem, the claim, and what follows from it.
- **Term read.** List every term, group name, symbol, and set name with the sentence that defines it in the text. A definition only in a caption, only in a later section, or only in the appendix does not count. One name per concept across text, caption, figure, and later sections.
- **Number read.** For every number: which quantity, compared with what, measured on which set, and which direction is better. A ratio without its quantity, or a count without its total, fails.
- **Plain-statement read.** State each mechanism in one sentence a systems reader outside the subfield can follow. If the text has no such sentence, add it before the details; if a term is not needed to say it, question the term.
- **Repetition read** (whole paper, or all sections that share the concept). List each equation, variable, and mechanism with every place that explains it. Keep one full explanation, where the reader first needs it; elsewhere use the name or a short pointer. A summary in the abstract, introduction, or conclusion is not a repetition.
- **Necessity read.** Being understood is necessary, not sufficient; a draft that passes every read above can still be too long. For each sentence ask what the reviewer would lose if it were deleted; delete it if nothing ("We compare three ways" before a table that shows them, a sentence that repeats the previous paragraph). For each pair of adjacent paragraphs ask whether one only delivers the numbers for the other's claims; if so, consider a minimal local repair; merge only if necessary and within scope. Compare the draft's length with the user's version when one exists; a longer draft must say what the extra sentences answer. Report the words added and the new facts, reasons, or definitions they carry; words with none are removed.

## Three mandatory content checks
- G1: [insight extraction](insight-extraction.md). Independently articulate the contribution-bearing unit's core point (not a component list); test why the observation matters and the supported difference. Do not demand new insight from a procedure or invent a contribution.
- G2: [argument completeness](argument-completeness.md). Reconstruct each material A -> B -> C claim; identify exact missing premise or reasoning step and when the reader needs it. A lead conclusion with a nearby sufficient explanation can be sound; do not require an exhaustive derivation or all domain basics. Distinguish unavailable evidence from repairable writing.
- G3: [lexical precision](lexical-precision.md). Audit changed high-risk terms and material ambiguities in context: operation, metric, entity, causal/claim-strength verbs, quantifiers, and terminology. Reject meaning drift even when the wording is polished. Do not penalize an accurate word simply for style.
Record PASS/FAIL/BLOCKED/N/A and span/rationale for each; all applicable checks must pass together with six scores. Report specific minimal repair or author-input blocker.

## Differential review and report
After the initial read, receive the Writer's exact patch and reasons. Apply [minimal revision](minimal-revision.md) to every edit: reject stylistic churn, check lower-scope alternatives, revert unjustified changes, audit removed content and semantic fidelity. Score original/candidate for each review unit using [quality rubric](quality-rubric.md); every deduction cites a concrete finding, verification limits are explicit. Return version, read-back, scores, findings and PASS/REVISE/BLOCKED/NO_CHANGE verdict. Report in three tiers, quoting the sentence:
1. **Blocks understanding** (must fix): an undefined term or group, a reasoning gap, a question raised and never answered, a contradiction with another section or with the setup, a figure label that misleads.
2. **Makes the reader reread** (should fix): an answer that arrives late, a forward reference without a pointer, a ratio or count without its quantity or total, a set or term used under two names, a paragraph whose link to the previous one is missing.
3. **Understandable** (keep): list explicitly, so the user sees what not to touch.

Distinguish speculative or immaterial questions from material assumptions, limitations and validity concerns; never suppress the latter. Do not add irrelevant defensive prose merely to anticipate hypothetical objections. Never fix a reviewer question by adding a defensive sentence; fix it by stating the fact, the definition, or the reason where the question arises.

## Fix order
Fix Tier 1 before polishing. Treat any Tier 2 issue that materially reduces a dimension below 8 as a required fix; optional stylistic issues are not blockers. Retain Tier 3 text. Only approve when every applicable score is >=8, no major/blocking findings or introduced errors remain, and every edit is necessary. If a fix needs a fact the text does not contain (a definition, a set size, a threshold from a script), ask the user or read the source the user points to; do not guess.
