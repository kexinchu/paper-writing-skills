---
name: systems-paper-abstract
description: Write, rewrite, or review the abstract of a systems / database / ML-systems paper (VLDB, SIGMOD, OSDI, SOSP, EuroSys, NSDI, ATC, MLSys, etc.). Use when the user asks to polish/restructure an abstract, says the abstract "doesn't show the contribution", is too technical/jargon-heavy, lacks a core idea, wants it compared with best-paper abstracts, or wants abstract, introduction contributions, and conclusion made consistent. Also useful for the problem paragraph of an introduction.
---

# Systems Paper Abstract

A two-paragraph method for abstracts that make the problem, the core idea, and the evidence obvious to a reviewer on first read, plus a verification checklist that keeps every claim defensible against the paper's own tables.

The abstract is read before the reader knows anything about the paper. It persuades with a causal chain and one idea, not with numbers and terms: problem numbers, coined terms, and definitions belong to the introduction and the analysis section, where figures and space support them. When this skill is used for the problem paragraph of an introduction, numbers and the one coined term are allowed there (follow `systems-paper-intro`).

## Workflow (always in this order)

**Mandatory revision contract.** Apply `academic-writing/references/shared-workflow.md`, `minimal-revision.md`, `multi-agent-workflow.md`, and `quality-rubric.md` (all in the academic-writing references directory). Every draft/revision uses an independent Writer and Reviewer with a per-unit >=8 gate on all applicable dimensions and exact bilingual patch plan, then author confirmation. Section-specific instructions below are diagnostic for existing text; keep adequate spans and use the smallest justified edit. Never expand editing scope or bypass the independent quality gate. If new premises/structure need author approval, ask before proceeding; do not require a fresh outline for a mature local revision.

**Meaning checks.** Follow the shared G1 insight, G2 argument completeness and G3 lexical semantics checks in `academic-writing/references/insight-extraction.md`, `argument-completeness.md`, and `lexical-precision.md` (same references directory). For research-bearing passages distinguish its key point from the process, establish necessary intermediate premises at the reader's point of need, and audit exact technical terms; no fabricated insight, causal link, or stronger claim. Routine descriptive passages do not need a contribution. Independent Reviewer gates apply; repair only real defects. Use `academic-writing/references/research-storyline.md` for applicable section-level framing and independent reader reconstruction; it refines G1/G2/G3, not the authorized revision scope.

**Shared workflow.** Follow `academic-writing/references/shared-workflow.md` for the steps every section shares (read first, plan and wait for confirmation, ask instead of guessing, re-read and back up before editing, mandatory reviewer pass, propagate, rebuild, report original/new text) and for the standing rules (minimal length growth, no gratuitous defensive sentences; preserve material limitations, no explanatory parentheses, prior work by class, no appendix citation, respect hand edits, one metric name). The steps below are the ones specific to this section.

1. **Read** the current abstract, the introduction (motivation paragraphs + contribution list), the conclusion, and the main results table(s).
2. **Diagnose.** Compare the abstract against the rules below and list concrete problems (structure, jargon, missing evidence, over/under-claims, inconsistency with intro/conclusion).
3. **Compare with exemplars when asked** (or when the user questions the overall quality). Take 1-2 abstracts from the target venue's recent best-paper awards (award page, then the PVLDB/proceedings PDF; extract text with `pdftotext`, since fetch tools return binary PDFs). Compare in a table on fixed dimensions: numbers in the problem paragraph, definitions and coined terms, core-idea sentence, how much mechanism detail, numbers in the results, longest and average sentence length, word count. Adapt to genre: a performance or maintenance paper keeps relative numbers in its results (as Garnet does); a framework paper may persuade by integrations instead.
4. **Plan** sentence by sentence; flag every claim the data does not support and offer the narrowest true version.
5. **Plan dependent edits; propagate only after approval** to the targets listed under "Propagation targets".
6. **Rebuild**; if over length, propose cuts in a stated order, not silently.

Sentence-level wording, claim strength, implied claims, and the final semantic gate follow the `academic-writing` skill; this skill refines section-specific checks only; the shared revision contract, semantic fidelity and author consent remain mandatory.

## Structure: one or two paragraphs

Default to one paragraph (all four exemplars checked—BOSS, AnyBlox, SWAT, OasisDB—use one). Split into two only when the problem chain and the system part each exceed about 100 words. The roles below apply either way; "paragraph 1" and "paragraph 2" then mean the problem part and the system part.

### Paragraph 1: the problem chain (about 90-110 words, no numbers)

Each link is one sentence and states a cause and its effect, not a measurement:

1. **Setting**: who uses what, under which condition (one concrete example in a short appositive is fine).
2. **Problem**: what goes wrong and why ("updates break the graph paths these queries rely on, and their recall declines steadily").
3. **What existing methods do**: name method *classes*, not one paper. Name every class the results will compare against (if the results cite "periodic rebuilds", paragraph 1 says rebuilds).
4. **Why that is insufficient**: the mechanism of each shortcoming. If there are two kinds of cost, say "in two ways" and separate them by when they occur ("while it runs, ... and afterward, ..."); a "while" that reads as "at the same time" or as a contrast loses this split.
5. **The essence**: one sentence naming the core tension, e.g. "…is thus a continuous tradeoff between A and B." Use the noun that paragraph 2 refers back to ("tradeoff" here if paragraph 2 says "manages this tradeoff").

Default to no numbers in the problem part: the reader accepts the problem from the causal chain, and measurements usually require setup the abstract cannot give. A self-explanatory scale figure that needs no setup (or a compact single-paragraph four-beat arc: setting/conflict -> crossover insight -> boundary-driven design -> two-tier results) is acceptable when clearer. Do not end the problem part with a definition or an abstract formula ("its net value depends on…").

**Insight-driven variant.** End the problem part with a gap sentence naming the missing combination ("None of these policies shares X while withholding Y."), then state one observation about the world that makes the design possible ("We observe that the text worth sharing and the text worth protecting are held differently."), then the system. The insight is a property of the data or workload, not a summary of the mechanism; if it names thresholds, structures, or steps, it is too detailed. The insight sentence and the sentence that explains it use the same verb: "held differently" followed by "sent by many tenants" makes the reader stop; state the insight in the explanation's terms ("sent by different numbers of tenants").

For an assumption-breaking story, explain the existing approach's usual rationale and the changed condition that makes it insufficient, then state the supported insight separately from its implementation. Use this only when warranted; a characterization or scoped improvement is also a valid contribution. A reader should be able to reconstruct the idea without knowing internal component names.

### Paragraph 2: core idea, one sentence per problem, results (about 150-170 words)

1. **Core-idea sentence first**: the system, the decisions it makes ("which X, how much Y, and which Z"), and the single insight from which they follow ("guided by the searches it already serves"). Exemplars: AnyBlox, "By decoupling decoders from both systems and file format specifications, ..."; Garnet, "rethinks from a database perspective how such a modern cache-store system should be designed". Test: every following design sentence must read as a consequence of this sentence. Three purpose sentences with no shared idea read as three unrelated fixes.
2. **One sentence per problem from paragraph 1, not per mechanism**, in paragraph 1's order (e.g., recall loss → cost while repair runs → cost afterward). Mechanisms that address the same problem share one sentence ("To limit interference with concurrent searches, it repairs continuously and cheaply: it admits ..., resumes ..., and connects ..."). If one problem gets two sentences while the others get one, the split is wrong. Each sentence carries:
   - **its purpose**, mapped to a problem in paragraph 1. Vary the syntax: at most one "To X, it Y" in the paragraph; others use "..., so ...", "... to bound ...", or "where later searches benefit most".
   - **its criteria in the reader's words, complete**: a selection sentence names what it selects by (both difficulty and workload: "queries that lose the most recall and resemble the current workload"), not only the outcome ("those whose repair helps later searches most").
   - **what distinguishes it from the prior-work class** ("continuously rather than in separate phases").
   - A purpose shared by merged mechanisms must hold for each of them: "limit interference" when one mechanism mainly saves CPU, not "avoid latency spikes".
3. **No restatement**: the core-idea sentence names the decisions and the following sentences answer them. Do not list the signals ("completed searches show which queries ..., later searches show which edges ...") and then list the decisions again.
4. **Results in at most two sentences**, introduced by "In our experiments" (no run length, hardware, or setup details).

## Rules for wording

- **No definitions and no coined terms.** Replace a coined term by the phenomenon it names ("later searches keep scanning the added edges, a cost that grows as repairs accumulate", not "traversal debt"); replace a component definition ("a repair priority that combines A, B, and C") by its main criteria in plain words or by what it achieves. Definitions go to the introduction.
- **Delete words that need the body to decode**: "net value", "cost decomposition", compound modifiers ("shortfall-fragmentation"), internal knob and mode names, unit abbreviations (core-s/s), "workload-driven physical maintenance", "the serving search" (write "the search that served the query").
- **Term collisions** (flag; the author decides): an ordinary word that is also a paper term with another meaning ("using feedback from searches" when the paper has "feedback admission" as one mode); a word used against prior work and then for the system itself ("rather than in periodic phases ... periodically removing").
- **No repeated words in adjacent clauses** ("the searches it already serves: ... which queries the graph serves poorly"); avoid repeating the same adverb (e.g., "continuously" twice).
- **No expendable implementation explanations or defensive caveats in the abstract.** Remove setup detail only if doing so preserves the result's meaning; keep material workload, hardware, correctness and comparison qualifiers when omitting them would imply a stronger or more general result. A replay, emulation, isolated mechanism or scoped guarantee must not read as a production result or a universal guarantee.
- **Formal but exact verbs**: "removes those that later searches leave unused", not "removes the rest" (which over-claims if only a fraction is removed).
- **Refer to baselines by class** ("periodic repair", "dynamic indexes", "periodic rebuilds"), not by one paper's name, so no single prior work looks like the only competitor.
- **Sentence length like the exemplars**: best-paper abstracts average about 20-25 words per sentence with a maximum near 45; split a sentence over about 40 words or one with nested "while ..., and afterward, ..." clauses, except when merging mechanisms per rule 2 above.
- **Multipliers**: write "rises 2.2-4.8x", not "rises by 2.2-4.8x" (ambiguous).
- **Name the field's technique in the setting sentence** ("With prefix caching, ...") so later words ("prefix", "prefix cache") have an antecedent. Introduce the system by its field category ("a prefix cache that ...", as AnyBlox writes "a framework for reading ... using ..."), not a generic noun ("a cache", "a system").
- **Domain words keep their technical sense.** In a caching paper, "miss", "hit", "serve", "evict", and "hold" are terms; do not use "misses documents" for "does not share documents" or "another tenant's cache" when the cache is shared.
- **Guarantees: effect, scope, no derivation** (security and privacy papers; see `systems-paper-security`). State what the attacker cannot obtain with its exact scope ("no cross-tenant hit", not "no hit"), never stronger than the lemma. Do not derive the condition in the abstract ("because ... hold it ..."); name the concrete cases instead. When two safeguards complement each other, give each one clause saying what it stops that the other misses.
- **A component's reason travels with it.** When a sentence states why a component exists ("Because a secret is not always sent by one tenant, a detector ..."), the intro and conclusion state the same reason in the same words.

## Rules for results

- **Cover every quantity of the tradeoff in paragraph 1.** If the tension is recall versus latency, the results state both; recall and CPU alone leave the latency half of the problem unanswered.
- **Relative gains, not absolute values.** Give a range per baseline class: "by 2.7-6.4 points over A at equal CPU and by 2.9-10.7 points over B".
- **Each number belongs to the class it names.** When a class name changes (e.g., "periodic OOD rebuilds" to "periodic OOD repairs"), recheck that the number (78-112x) still belongs to it; two class names that look alike in one sentence are read as one class.
- **Never lead with the weakest number** ("at least 1.6 points"). If one baseline comes close in quality, switch to the dimension where it loses: "…while periodic rebuilds narrow the gap only by spending 78-112x as much maintenance CPU."
- **Two-layer cost claim and budget honesty**: (1) lead with equal-resource or equal-read gains to isolate mechanism value before reporting end-to-end speedups; (2) never write self-defeating resource disclaimers ("using more threads/slots/workers, we reach Nx"). Proactively disclose key resource overhead (such as host memory footprint) as a transparent trade-off.
- **Latency/tail**: state the metric and the trend the data actually shows ("its average latency stays flat, whereas periodic repair spikes in every repair phase"). Never imply P99/tail parity if only the mean is comparable. End on a property of the system, not only on a baseline's weakness.
- If a mechanism mainly saves resources rather than adding quality, say so instead of attributing the quality gain to it.

## Revision discipline

- **Deletion audit.** For every phrase a revision removes, name the job it did (purpose, criterion, contrast with prior work, mapping to a baseline class, a result dimension) and the new sentence that does that job. If none does, restore the job in new words. Removing three "To X, it Y" openers to avoid a template also removed the three purposes; the fix is to keep the purposes in varied syntax.

## Verification checklist (run before proposing and after editing)

- [ ] Paragraph 1 has no numbers, no coined term, and no definition; it names every baseline class the results use and ends on the noun paragraph 2 refers back to.
- [ ] Paragraph 2 opens with a core-idea sentence; each later design sentence follows from it; one sentence per paragraph-1 problem; each states purpose, criteria, and difference from prior work.
- [ ] Every number traced to a specific table/figure cell (including figure bar labels); ranges recomputed (min/max over the stated datasets/baselines); rounding checked from unrounded inputs when possible.
- [ ] Each number is attached to the right baseline class; the results cover every quantity of the tradeoff.
- [ ] Metric is named correctly (average vs. P95 vs. P99; maintenance CPU vs. total CPU), with the same latency-statistic name as the body.
- [ ] "Comparable / equal / lower" holds for every dataset in the claim; otherwise scope it ("on X and Y") or drop it.
- [ ] Confidence-interval language ("non-overlapping") checked per dataset.
- [ ] External numbers checked against the cited paper's exact definition (what is measured, from what to what) and cited; never present a cited number as "on our datasets". If the paper cannot be accessed, say so instead of asserting.
- [ ] Scope words match the evidence ("most" vs "many", "every" vs "later"); umbrella terms cover every member of a baseline class.
- [ ] Acronyms defined once in the abstract and again at first use in the body, never re-expanded later; acronyms the abstract never reuses are not defined there.
- [ ] The core-idea sentence claims no more than the contribution's class (new mechanism, adaptation, combination, finding).
- [ ] Attribution claims ("the gain comes from X", a shared purpose for merged mechanisms) are not stronger than the ablations.
- [ ] Abstract, intro contribution list, and conclusion state the same numbers in the same terms.
- [ ] Abstract, intro (bold insight, contributions), and conclusion use the same insight wording, the same verb for each role (e.g., "sent" for the insight, "hold" for the threshold condition), the same result order (security before performance), the same tense (past for experiments), and the same comparator phrasing.
- [ ] Deletion audit done; term collisions flagged.
- [ ] No word that needs the body to decode or that the register list rejects ("interference", "budget", an unexplained "gap"): name the concrete cost or quantity instead.
- [ ] Shared checklist (`shared-workflow.md`) done: no gratuitous defensive sentence; preserve material limitations, no explanatory parentheses, propagated, build clean, diffs reported.

## Propagation targets

When the abstract changes, check and align:
- Intro problem/cost paragraph: carries the problem numbers and the coined term that the abstract leaves out; its causal chain and class names match the abstract's.
- Intro design paragraph: the same purposes as the abstract, in the same order (the intro may use "To X, it Y" and name mechanisms).
- Contribution list: one decision per cost term; results bullet uses the same ranges.
- Background/observation paragraphs that report the same measurements (lead with the same metric).
- Conclusion first sentence.

## Conclusion

One paragraph, no outlook unless the user asks: problem in one sentence -> the same insight as the abstract -> the guarantee with its scope -> the design principle -> results in the abstract's order, tense, and terms (body code names such as baseline labels are fine). No summary beat before the details ("In our attacks, this sharing revealed no secret." followed by the two results).

See `examples.md` for an anonymized before/after. For the introduction itself, use the `systems-paper-intro` skill.
