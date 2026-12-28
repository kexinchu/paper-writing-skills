---
name: acl-paper-writing
description: Plan, restructure, compress, or review a paper for ACL-family venues (ACL, EMNLP, NAACL, EACL, AACL, Findings, submitted through ACL Rolling Review), especially empirical, diagnostic, and controlled-study papers. Use when the user targets ACL or ARR, asks to follow ACL best-paper structure, wants the storyline, findings list, result headings, or experiment order reworked, needs the main text cut to the 8-page limit, wants to decide what goes to the appendix, or wants the abstract, limitations, or conclusion checked against ACL rules. For systems and database venues use the systems-paper-* skills instead.
---

# ACL Paper Writing

A method written mainly for papers whose contribution is a finding: one question, one controlled design, and a chain of results in which each result raises the next question. It works at the level of the whole paper and its sections. Sentence-level wording follows `academic-writing`.

**Where the rules come from.** Each rule carries a tag, because the tags do not have equal weight:
- **[venue]**: an ACL or ARR requirement, listed in `references/venue-rules.md`. Never break it.
- **[survey n/30]**: counted over 30 award-winning ACL 2026 long papers; see `references/survey.md` for the method and its limits. The only basis for saying that something is common.
- **[both]**: done by both best papers analyzed in `references/exemplars.md`. Two papers show that a choice works, not that it is usual.
- **[A]** / **[B]**: done by one of them. An option, not a norm.
- **[advice]**: our judgment. An untagged rule is also advice.

**Before writing "ACL papers do X"**, find a survey count. Without one, name the paper that does it, or count it over at least 20 papers of the venue and add the result to the survey file. An absence in the two exemplars is never evidence that ACL papers lack something.

## Scope: which papers this fits

The exemplars are a diagnostic study and an experiment series, and the storyline and skeletons below are for papers whose contribution is a finding. Most papers in the survey propose a method or a benchmark. For those, use the venue rules, the survey counts, and the section rules, but keep a method or benchmark structure (task or problem, method or data construction, experiments, ablations or analysis). For theory papers, neither skeleton applies.

## Workflow

**Mandatory revision contract.** Apply `academic-writing/references/shared-workflow.md`, `minimal-revision.md`, `multi-agent-workflow.md`, and `quality-rubric.md` (all in the academic-writing references directory). Every draft/revision uses an independent Writer and Reviewer with a per-unit >=8 gate on all applicable dimensions and exact bilingual patch plan, then author confirmation. Section-specific instructions below are diagnostic for existing text; keep adequate spans and use the smallest justified edit. Never expand editing scope or bypass the independent quality gate. If new premises/structure need author approval, ask before proceeding; do not require a fresh outline for a mature local revision.

**Meaning checks.** Follow the shared G1 insight, G2 argument completeness and G3 lexical semantics checks in `academic-writing/references/insight-extraction.md`, `argument-completeness.md`, and `lexical-precision.md` (same references directory). For research-bearing passages distinguish its key point from the process, establish necessary intermediate premises at the reader's point of need, and audit exact technical terms; no fabricated insight, causal link, or stronger claim. Routine descriptive passages do not need a contribution. Independent Reviewer gates apply; repair only real defects.

Follow `academic-writing/references/shared-workflow.md` (baseline first, plan and wait for confirmation, back up, reviewer pass, propagate, rebuild, report original/new text), with the overrides below. Steps specific to this skill:

1. **Check the venue rules.** Open the current ARR call and formatting page; limits change between cycles. `references/venue-rules.md` records what they said and when.
2. **Extract the storyline** from the current text without improving it: the question, the hypothesis, the critical comparison, the findings in order, the implication. If one is missing, report it before planning any prose.
3. **Build the page budget when length/layout is in scope** from the compiled PDF: pages per section, floats per page, and where the conclusion ends. Compare it with "Page budget".
4. **For new or authorized structural work only, choose the skeleton** (diagnostic or experiment series) and map subsections to slots. For a local revision, preserve the existing skeleton.
5. **For proposed structural changes only, write the heading outline**: all section titles and run-in heads, with result heads as claims where the result fits one line. Get it confirmed before rewriting paragraphs, because it is cheap to change and fixes the argument.
6. **Build the argument before the prose.** For new or changed reasoning, write affected question chains and evidence mappings (`references/argument.md`) and get them confirmed. For local editing, reconstruct existing reasoning without requiring a new outline.
7. **For authorized new drafting or structural revision**, work section by section in this order: results, method, introduction, abstract, conclusion. For an existing stable paper, repair only identified defects in the requested scope; check related sections without rewriting them. The introduction can only promise what the results section delivers.
8. **Run the reviewer pass** of `academic-writing/references/reviewer-pass.md` with the ACL reader below, then the checklist at the end of this file.

### The ACL reader

Replace the reviewer described in the shared pass with this one: an NLP researcher who uses language models daily and knows decoding, benchmarks, and significance tests, but not the inside of an inference engine, floating-point behavior, or this paper's terms. Explain systems concepts such as cache updates or batching effects in one plain sentence at first use.

The citation, deletion, and number checks also come from `academic-writing`. Follow them there; do not copy them here.

### Venue-specific overrides (do not override the mandatory revision contract)

- **Limitations are required [venue].** The shared rule against pointing at weaknesses does not apply to that section. It still applies elsewhere, except that a result that contradicts the paper's claim stays in the main text.
- **Appendix pointers are allowed [survey 27/30].** Point to it for extra detail only. The main text must stand alone, since reviewers need not read the appendix [venue].
- **An example may open the argument.** Whether it is the first sentence is the user's choice; see "Introduction".

## Storyline

Write these five lines before anything else:

```
Question     What do we not know, phrased so that either answer would be interesting?
Hypothesis   What do we expect, and by what mechanism?
Comparison   Which single contrast separates the hypothesis from its simplest rival explanation?
Findings     Usually two to four, each a full sentence that could turn out false.
Implication  What should a reader now do or believe differently?
```

- **One question carries the paper [advice].** A asks one; B asks three linked ones. Every section answers part of it. A section that answers another question goes to the appendix.
- **Name the critical comparison and point at it [A].** State which condition is the critical probe, and say it in the table caption too.
- **One distinction runs through the paper [both].** A uses encoding versus inference; B uses encoding versus retrieval. The same two words appear in the abstract, results, and conclusion.
- **At most one or two coined terms [advice].** Name a phenomenon the reader has already seen in plain words. Do not name procedures, settings, or known ideas.

## Readability

A reviewer reads once, quickly, often in a second language. Text that has to be decoded costs more than text that is a little longer.

- **State the point; never leave it to be inferred.** Each core claim appears as a plain sentence where the reader first needs it, before its evidence. If the text gives two results and expects the reader to see what they mean together, write that sentence.
- **Common words, direct syntax.** Prefer "depends on" to "is contingent upon". No rare words, literary phrasing, wordplay, or riddles as paragraph openings.
- **One idea per sentence**, usually under 25-30 words, subject and verb close together. Use the same word for the same thing every time.
- **At most one new term per paragraph**, each explained in plain words first. If a term is used fewer than three times, use the plain words.
- **Say what a number means** in the same sentence or the next.
- **Read-back test.** After each paragraph, a reader outside the subfield states its point in one sentence. If they cannot, or give a different point, diagnose the specific gap and make the smallest sufficient repair; restructure the paragraph only when local fixes cannot resolve it.

## Novelty

A reviewer who sees only a list of steps concludes that known parts were combined. Show the new thing as an answer nobody had.

- **Name what is new in one sentence**: the question that could not be answered before, the design that makes it answerable, or the finding that changes what people should do.
- **Say why it was not already known.** Name what earlier work varied and what it left mixed together, then the control that separates the two.
- **Put the insight before the mechanism.** "To tell A from B, we ..." and not "We use X, then Y, then Z". Each component enters as the answer to a need of the question; a component without such a need goes to the appendix.
- **Say what is not claimed as new.** Credit the borrowed parts by citation, in the same sentence that states the new part.
- **Size each contribution** with the classes in `academic-writing/references/semantic-fidelity.md` (new mechanism, adaptation, combination, finding), plus two for ACL: *dataset* ("we build", with what it covers that others do not) and *evaluation method* ("we design a test that separates A from B"). For each, write the closest prior work, the one difference, and the evidence.
- Novelty comes from a sharper statement of what the evidence shows, never from stronger adjectives or a wider scope.

## Skeletons

**Diagnostic study [A]**: one phenomenon, one dataset or protocol, several questions.
Introduction, Background (concepts, then related work), Dataset or Protocol, Experimental Settings, Results (one subsection per question), Conclusion, Limitations.
One possible question order: does it occur, can the obvious fix remove it, does it change with scale, where is it worst, where does it arise.

**Experiment series [B]**: one manipulation, several measurements.
Introduction, Background (ending in "The current study"), Framework, Experiment 1, 2, 3 (each with setup, then results and discussion), General discussion, Conclusion, Limitations.
Each experiment ends on an observation that the next one tests.

Choose the diagnostic skeleton when the experiments share one setup, and the series when each needs its own. Avoid mixing them [advice]: a shared setup section followed by per-experiment setups makes the reader look in two places.

## Page budget

Long paper under review: 8 pages of content [venue]. Approximate budget [advice], scaled from only the two exemplars' 9-page final versions. A starting point for a finding paper, not a target:

| Part | Pages |
|---|---|
| Abstract and introduction | 1.5 |
| Background and related work | 1 |
| Method, dataset, settings | 1.5-2 |
| Results | 3-3.5 |
| Discussion and conclusion | 0.5 |

Main-text floats: about 10 is the median and 7-11 the middle half [survey]. A has 7 and B has 4, so both are below the median. These are 9-page final versions; at 8 pages expect slightly fewer. Count multi-panel figures by area, and judge each float by whether a claim needs it, not by the count.

### Compressing to the limit

1. **Find out what is too long.** Measure the area of floats and of prose per section. If the floats are at or below the survey range, look at the prose first.
2. Cut in this order: repeated statements of one result; setup details that no claim depends on; robustness variants that agree with the main result (keep one sentence and a pointer); secondary questions; separate related-work paragraphs that can join the background.
3. **Never move out** the critical comparison, the definition of the main metric, the sample sizes, related work as a whole [venue], or a result that limits the main claim.
4. Never shrink fonts, margins, or vertical space [venue].
5. Cut repetition first: state each conclusion once where it first becomes justified, then refer to it. The abstract, introduction, and conclusion may restate it once each.
6. Last, save whole lines: a cut helps only if it removes a line, so look for paragraphs whose last line has a few words.
7. Report for each cut: what leaves, where it goes, lines saved, and which later sentence relied on it.

## Section rules

### Title
Name the phenomenon, question, or topic in plain words [both]. A system or dataset name is common when the contribution is one, and not needed when it is a finding.

### Abstract
- At most 200 words, plain text without LaTeX commands [venue]. Avoid citations [advice].
- Five moves, one workable order [both]: question or gap; what we do; main finding; the deeper finding ("More importantly"); what it means.
- Result numbers are optional: 9 of 30 abstracts give one [survey 9/30], mostly methods and benchmarks reporting a gain or a score; A and B give none. For a finding paper, prefer one contrast, the one behind the main finding [advice]. Drop protocol numbers such as lengths, counts of settings, and secondary models.
- End on the implication, not on a caveat or a secondary result.

### Introduction (1.3-1.5 pages)
1. **Why the question matters**, in terms the community already accepts, then what remains unknown.
2. **A concrete case.** A single minimal example, small enough for a one-column table or figure on page 1 or 2 [A]. Reuse the same example in the method and results.
3. **Hypothesis and mechanism**: what we expect and why [A], or the research questions written out [B].
4. **Gap**: what prior work measured, and why that does not answer the question. Describe classes of work.
5. **What we do**, in two or three sentences, including the critical comparison.
6. **Contributions or findings.** An explicit contribution list is the most common form [survey, at least 17/30]; at least 2 more list findings instead, including A; B uses prose. Not a venue requirement. Default to a list of about three items, with content by genre:
   - *Method or benchmark*: what is proposed or built, what is new in it, what it achieves.
   - *Finding paper*: the findings themselves, each opening with a bold claim [A].
   - *Controlled study with a new design*: mixed. Item 1 is the design and what it separates; the other items are findings, each with the one number that proves it.
   Each item is a claim a reviewer can check, not an activity ("we conduct extensive experiments"). When adding a list, delete the paragraphs it replaces.
7. **Implication** in one or two sentences.

Do not explain the protocol here beyond what the findings need. If the user prefers importance first, keep item 1 before the example and do not open on the anecdote.

### Background and related work
- Define only the concepts the design needs, each with its example [A].
- Close each block of prior work with what it leaves open, and close the section with how this study differs [both].
- Placement: a separate section right after the introduction is the most common form [survey, at least 17/30]; at least 5 place it near the end; A puts it inside the background. All are accepted. Choose by whether the reader needs it to understand the design, and merge it into the background only when that removes repetition.

### Method or dataset
- Present the design as a small matrix (factor by factor), then one table with a real example per condition [A].
- For each condition give: what it holds fixed, what it varies, what outcome each explanation predicts [advice, extending A].
- For each design choice give its reason in one clause ("for two reasons. First, ...") [B].
- Define each metric with its direction, and say when it misleads [A].

### Results
- Optionally open the section with the questions in subsection order [A]. Few surveyed papers number their research questions.
- **Let headings state results [advice].** This is a choice, not an ACL norm: most numbered headings in the survey are topics such as "Main Results" or "Ablation Study", and B's are too. The claims sit in the run-in heads: "More compressed representational space with higher WM constraint" [B]. For a finding paper it lets a skimming reader follow the argument; use it only where the result is clear enough for one line.
- **Paragraph order**: what the result means, pointer to the float, the one or two numbers that prove it, the reason or the explanation it rules out, what follows. A lead that its table caption could replace is a data listing.
- **Numbers serve the claim.** Remove a number that proves nothing in its paragraph; the table keeps it. Give the difference when the claim is a difference.
- **Link paragraphs.** The first sentence states the point and how it follows from the previous paragraph. If the paragraph reads equally well without the one before it, the link is missing.
- **Check what headings and neighbors imply.** A heading that states a result can claim a cause or a scope the run does not support. For each one ask: which models, which data, was this the only difference? Do the same for "unless stated otherwise".
- **Link experiments.** End on an open point and name the section that tests it [B].
- **Keep results that disagree in view.** B turns a non-monotonic result into one of its conclusions. State which claim the result limits, and do not leave it in a footnote.
- Separate what was measured from why: "We hypothesize" or "speculate" for untested causes [B]. A does this in places and states untested causes as findings in others.

### Figures, tables, captions
- One float per claim. A multi-panel figure answers one question.
- Color encodes meaning and keeps it across figures. Check font size as printed, not in the source.
- The caption says what is plotted and what to notice; bold the contrasted groups [A]. It must be readable without the text.
- Mark which column or condition is critical.
- Do not rely on color alone [venue]. Avoid dual y-axes [advice].

### Discussion and conclusion
- A separate discussion section is optional [survey, about 8/30]. If there is one, it connects the results to existing accounts and to a neighboring problem, and does not list them again [B].
- The conclusion answers the opening question, then states the consequence for the reader. Repeat at most one number [advice].

### Limitations
- Required, titled "Limitations", after the conclusion and before the references, outside the page limit; no new experiments, figures, or analysis [venue].
- Each paragraph: the choice we made, why, what it may change in the findings, what would test it [advice; A and B each cover most of these]. Use run-in heads [A].
- Check every fact in it: if a result appears here first, move it to the main text or drop it.

### Appendix
Prompts, annotation details, and per-model tables [A]; training details and further plots [B]; robustness variants [advice]. Point to each item from the main text [advice]. In review versions it follows the references.

## What not to copy from the exemplars

- Correlations over four or five points used as support for a trend (A). Report the points, not r and p.
- A cause inferred from a different model than the one tested (A).
- Dramatic wording: "catastrophic", "alarming", "paranoid" (A).
- "Emergent" or "phase shift" from a few sizes of one model family (A).
- Exceptions to the main result kept in footnotes, and more than 20 footnotes (B).

An award does not make these safe for another submission; reviewers can raise each one.

## Checklist

- [ ] Venue rules rechecked for the current cycle; content ends within the limit; anonymous.
- [ ] Five storyline lines written and confirmed; every section serves the question.
- [ ] Skim test: title, abstract, headings, and captions alone give the question, the critical comparison, and all findings.
- [ ] The introduction's findings, the result headings, and the conclusion state the same claims in the same terms and order.
- [ ] Finding papers: the critical comparison appears in the abstract, the introduction, and a float. If an example is used, it is the same one throughout.
- [ ] The introduction lets a reader find the contributions or findings at a glance.
- [ ] Every result subsection has a question chain; every experiment has a row in the evidence table, and its setting is clear where its number appears.
- [ ] Every core claim is written out in plain words; the read-back test passes for each paragraph.
- [ ] The new part is stated in one sentence in the abstract and introduction, with what earlier work left open.
- [ ] One term per concept, one meaning per word; no heading claims more than its run.
- [ ] Every "usual" or "normal" in the advice given to the user has a survey count behind it.
- [ ] Abstract at most 200 words; each number in it supports the main finding or result.
- [ ] Every experiment answers part of the paper's question.
- [ ] Results that limit a claim are in the main text; untested causes are worded as hypotheses.
- [ ] Main text is complete without the appendix; Limitations contains nothing new.
- [ ] No number, scope, or claim changed by restructuring (deletion audit in `academic-writing`).

See `examples.md` for before/after patterns.
