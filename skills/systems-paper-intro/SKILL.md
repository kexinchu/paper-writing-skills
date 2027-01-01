---
name: systems-paper-intro
description: Write, rewrite, or review the introduction of a systems / database / ML-systems paper (VLDB, SIGMOD, OSDI, SOSP, EuroSys, NSDI, ATC, MLSys, etc.). Use when the user wants to revise intro paragraphs (motivation, prior work, observations, design, contributions), add or fix the intro comparison table, remove repetition between abstract and intro, or make the intro "more direct". Pairs with systems-paper-abstract (use that one for the abstract itself).
---

# Systems Paper Introduction

A paragraph-by-paragraph method for introductions in which every paragraph has one job, every concept is fully stated once, and every claim survives a check against the paper's own tables and the cited papers.

## Workflow (always in this order)

**Mandatory revision contract.** Apply `academic-writing/references/shared-workflow.md`, `minimal-revision.md`, `multi-agent-workflow.md`, and `quality-rubric.md` (all in the academic-writing references directory). Every draft/revision uses an independent Writer and Reviewer with a per-unit >=8 gate on all applicable dimensions and exact bilingual patch plan, then author confirmation. Section-specific instructions below are diagnostic for existing text; keep adequate spans and use the smallest justified edit. Never expand editing scope or bypass the independent quality gate. If new premises/structure need author approval, ask before proceeding; do not require a fresh outline for a mature local revision.

**Meaning checks.** Follow the shared G1 insight, G2 argument completeness and G3 lexical semantics checks in `academic-writing/references/insight-extraction.md`, `argument-completeness.md`, and `lexical-precision.md` (same references directory). For research-bearing passages distinguish its key point from the process, establish necessary intermediate premises at the reader's point of need, and audit exact technical terms; no fabricated insight, causal link, or stronger claim. Routine descriptive passages do not need a contribution. Independent Reviewer gates apply; repair only real defects. Use `academic-writing/references/research-storyline.md` for applicable section-level framing and independent reader reconstruction; it refines G1/G2/G3, not the authorized revision scope.

**Shared workflow.** Follow `academic-writing/references/shared-workflow.md` for the steps every section shares (read first, plan and wait for confirmation, ask instead of guessing, re-read and back up before editing, mandatory reviewer pass, propagate, rebuild, report original/new text) and for the standing rules (minimal length growth, no gratuitous defensive sentences; preserve material limitations, no explanatory parentheses, prior work by class, no appendix citation, respect hand edits, one metric name). The steps below are the ones specific to this section.

1. **Read** the abstract, the whole introduction, the observation/motivation section, the design overview, the main results table(s), and the conclusion.
2. **Go paragraph by paragraph.** Plan one paragraph (or one tightly coupled pair) at a time. For each sentence give: the new text, why, and the table/figure/citation behind each number. Wait for confirmation before editing.
   - **Preserve first.** Before proposing changes to a paragraph, list what it already does well (its shape, its strongest evidence, its contrast words). If the paragraph already follows an accepted shape (see "Paragraph roles"), fix inside that shape: keep its sentence order, its names, and its numbers, and change only the faulty clauses. A whole-paragraph rewrite must state which problem a local edit cannot fix; a list of local issues is not such a reason.
   - **Smallest fix for an inconsistency.** When two numbers conflict (labels give 3.2x, text says 2.8x), remove the element that causes the conflict and keep the strongest evidence. Example: keep "+0.009 vs +0.008" (the surprising part: the hardest queries gain *more*), drop "3.2 s vs 0.9 s" in favor of "takes several times longer"; do not replace the whole evidence with a vague phrase.
   - **Line count.** Prefer the variant that does not add lines (inline numbering over `itemize`, merging two sentences over adding one).
   - **Deletion audit after a split or rewrite**: for each removed clause, name the later sentence that depends on it (e.g., "a registration may be revoked" needs "beyond registered prefixes" earlier) and restore it if nothing else supplies it.
3. **Run a global repetition pass** after the paragraphs are done (see "Repetition audit").
4. **Co-author and advisor comments override these defaults.** When a co-author leaves a template or margin comments (e.g., `\pw{...}`), never edit the comment itself; fill its placeholders with short phrases and change its wording only for grammar or for claims the data does not support (e.g., "comparable" when recall is higher, "the majority of" when each shortcoming belongs to a different class), and list every such deviation with its reason.

Sentence-level wording, claim strength, implied claims, and the final semantic gate follow the `academic-writing` skill; this skill refines section-specific checks only; the shared revision contract, semantic fidelity and author consent remain mandatory.

## Paragraph roles (default skeleton)

Each paragraph has exactly one job. Do not pre-state a later paragraph's conclusion.

First identify the supported research storyline. When a prior design assumption matters, explain why it was reasonable and which new condition changes the trade-off; do not create a strawman. State the research insight in plain technical words before the mechanisms and show how it motivates the design principle. Use a minimal consistent example or conceptual figure if it resolves a real comprehension obstacle; label illustrations, do not invent or imply measurements. Review the argument across the paragraph roles rather than demanding this exact skeleton in every paper.

1. **Setting and root cause.** Who uses what. Then the *root cause* of the difficulty (name it, cite it), then one cited number proving the difficulty. Root cause before number.
2. **The problem under the new condition** (e.g., updates, scale, drift). One measured number from your own experiments plus Figure 1. End on the data, not on a "therefore we need X" sentence.
3. **Prior work by class + comparison table.**
   - Name method *classes* with citations; never single out one paper as the only competitor.
   - For each class, say concretely why it falls short at the mechanism level ("rebuilding query-guided edges requires revisiting historical queries"), then its measurable consequence (slower serving during the rebuild, recall loss between rebuilds), tied to the root cause from paragraph 1. The reader should not have to infer the weakness.
   - Do not coin a term for other people's work ("separate maintenance rounds"); describe what they do in words reviewers already use. Reserve coined terms for the paper's own concepts.
   - A consequence number is allowed, but it must match the observations paragraph and not repeat the same number there; give it in one place.
   - Last sentence turns toward the next paragraph ("X would remove this gap, but only if its gain exceeds its cost").
   - Define the goal quantity the rest of the paper optimizes at its first use and bold it (e.g., **recall gain**).
4. **Observations.** One lead sentence that ties back to the goal quantity just defined ("To better understand the gain and cost of repairs (Section 2), we ..." or "Measuring A and B yields three observations"). The observations may be numbered inline (1., 2., 3.) so a reader can scan them without an `itemize` block. For each observation: a self-contained claim stated as a conclusion, followed by one sentence of evidence with one number. When the claim is a contrast, `\emph` the two contrasted words ("depends on the \emph{workload}, not only on query \emph{difficulty}") so the eye finds them. Use the reader's words, not Section 2's protocol terms: "a separate wide search" and "true neighbors", not "a fresh AKNN search with $L{=}1500$" or "the 100 true nearest neighbors". Introduce at most one coined term here (after describing the phenomenon in plain words). End on the tradeoff the system must manage. In an insight-driven intro, the key-observation paragraph (shape 3 under Design) may replace this paragraph.
5. **Design.** Three accepted shapes:
   - "Based on these observations, we present X, which ..." then one sentence per design: "To <purpose from an observation>, it <mechanism>."
   - Mechanism-first: each mechanism as "we propose **<name>**, a <category: metric / approach / policy> that <function> by <inputs>", then "Finally, we propose X, which <composes them> ...". This makes each novelty a citable name. Name in bold and with "we propose" only what is a new mechanism; an adaptation or a combination says so and cites its origin (see "Size of each contribution" in `academic-writing/references/semantic-fidelity.md`). Give every mechanism a category and, from the second one on, a purpose opener taken from an observation ("To cut repair costs, ...", "To bound traversal debt, ..."). A mechanism written as "We also find that ..., so we remove them" restates an observation; rewrite it as a mechanism with its purpose. The system sentence says what the system adds beyond the mechanisms and why ("caps the repairs admitted per epoch to avoid latency spikes"), not "following these mechanisms".
   - Insight-driven: "Our key observation is that **<insight>**." -> one sentence of evidence for the insight -> the system rule that follows from it -> the cost of the rule, with one number -> an analogy to established work, if any -> the guarantee and what an attacker or adversary must do to break it. A complementary mechanism gets its own short paragraph saying which failure each one covers. The next paragraph gives why enforcement is hard, the bold principle, and the structures.
   - These shapes are equal. If the user's paragraph uses one, keep it; switching shapes is a rewrite and needs a reason. The mechanism-first shape also avoids repeating the abstract's "To ..., it ..." sentences.
   Either way, put the main technical novelty in the main clause with a short "since/because" explaining why it works; no implementation details (locks, queues, thresholds). If the paragraph ends with results, report them per class and per cost dimension (recall loss, latency increase, CPU multiple), joined by "or" so that each item is true for the class it describes; then drop the same numbers from the contributions. Fix a faulty results sentence inside its structure; do not delete it. Never place numbers from different setups side by side as if comparable ("adding only 5.2% to P99" from a 24-worker run vs. "up to 4.8x" from a one-thread measurement). Name the latency metric the data supports for every dataset ("keeping average latency flat"); drop a tail-latency claim that the main results table contradicts.
6. **Contributions (three bullets).**
   - New observations: what was characterized and the coined concept.
   - New method: *all* mechanisms in one bullet, by name, with the difference from the closest prior work stated at its true size. Do not split the design across bullets.
   - Design + evaluation: scope in one clause, then results that highlight cost and latency, with the same ranges and terms as the abstract (unless the design paragraph already gives them).
   Bullets name and claim; they do not repeat the design paragraph's details.

## Sentence rules

- **Bold carries the storyline.** Bold the root cause (**modality gap**), the goal quantity (**recall gain**), each observation's claim, and each new mechanism's name; a reader skimming only bold text should get the argument. Use bold only, not `\textbf{\emph{}}`.
- **Every cited number carries its source**, including the dataset it was measured on ("On LAION~\cite{laion}, HNSW visits ...~\cite{roargraph}").
- **Conclusion first, then evidence, so the reader does not have to infer.** Not "gain depends on the workload", but "repairing the hardest items is not the best use of repair time: it gains slightly more (+0.009 vs +0.008) but takes 3.2 s instead of 0.9 s, so it gains 2.8x less per second."
- **Reader's words over internal terms.** "need not search for neighbors from scratch", not "reuses the serving search state".
- **Definite article needs an antecedent.** The first mention of a component is indefinite and says what it does ("a detector that flags sensitive content"); "the detector" only afterward.
- **Claims about a class must hold for every member.** Prefer describing what the methods do over an umbrella term; if you must group them, check each named system against the claim (e.g., a method that adapts to the query workload is not "base-data only").
- **Scope words must match the evidence.** "every later search" -> "later searches"; "most" vs "many" as the body states it; do not attribute a measured effect (latency) to a case you did not measure (e.g., rebuilds) — choose wording true for all cases ("adds CPU and latency cost").
- **Order by evidence strength.** Lead with the mechanism whose ablation shows the largest effect.
- **Cited numbers keep the source's scope.** Name the source's dataset/index as the source does (not your similarly named dataset); give the raw numbers and state your computed ratio; cite at the sentence end.
- **Acronyms:** define once in the abstract and once at first use in the body; never again afterward.
- **No repeated sentence templates** ("X therefore requires ..." twice in one intro).
- **Contrast sentences put the paper's point in the main clause.** When a sentence concedes a property of prior work and then states the cost the paper is about, use "Although <concession>, <cost with its number>", so the emphasized quantity (e.g., latency) is in the main clause.

## Comparison table (intro "Table 1")

- Columns map one-to-one to limitations stated in the prior-work paragraph (e.g., "Continuous Repair" <-> "separate rounds", "Cost Aware" <-> "gain must exceed cost").
- Every class named in the text has a row; every row's class appears in the text.
- Cells you cannot verify from the cited paper: flag them to the user instead of guessing.
- Width fixes, in order: remove spaces around "/" in combined row names, reduce `\tabcolsep` (2pt -> 1.5pt), shorten headers; keep `\footnotesize`, `booktabs`, `\ding{51}/\ding{55}` (pifont), `\makecell` for two-line headers.

## Repetition audit (after all paragraphs)

Abstract-vs-intro overlap of the core numbers is expected. Inside the intro, look for:
- the same conclusion stated in several paragraphs (keep it where it first becomes justified);
- the list of decisions/mechanisms repeated in the observations ending, design paragraph, and contributions (keep details in the design paragraph only);
- a qualitative statement in prior work that the observations then repeat with numbers (keep only the quantified one);
- system properties (e.g., "never pauses search") stated in both design and contributions;
- contributions restating the observations or design verbatim;
- sentences copied word for word from the abstract (vary wording, keep numbers).
For each, give original/new text and the line saving.

## Verification checklist (run before proposing and after editing)

- [ ] Every number traced to a specific table/figure cell (including figure bar labels); ranges recomputed; rounding checked from unrounded inputs when possible (flag cases like 0.0083/0.0029 = 2.86 but text says 2.8x).
- [ ] Metric named correctly (average vs. P95 vs. P99; maintenance CPU vs. total CPU); "comparable/flat" claims hold for every dataset, otherwise scope them.
- [ ] External numbers checked against the cited paper's exact text and scope; if the paper cannot be accessed, say so instead of asserting.
- [ ] Ablation side effects (e.g., small recall loss) are not contradicted by the wording, without adding defensive sentences.
- [ ] Attribution claims not stronger than the ablations; each contribution has its class, closest prior work, and evidence.
- [ ] Every description of prior work passed the citation read of `correctness-pass.md`.
- [ ] Every term, number, and claim changed in the intro is consistent with the abstract, observation boxes, figure captions, evaluation, and conclusion (search all files).
- [ ] No re-expanded acronyms after first body use.
- [ ] Overfull boxes caused by unbreakable `\cite[...]` or system-name macros fixed by moving the citation after the subject or reordering the clause.
- [ ] Shared checklist (`shared-workflow.md`) done.

See `examples.md` for an anonymized before/after. For the analysis/observations section (usually Section 2), use the `systems-paper-analysis` skill; for the design section, use the `systems-paper-design` skill.
