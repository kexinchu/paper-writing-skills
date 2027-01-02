---
name: systems-paper-analysis
description: "Write, rewrite, or review the analysis / motivation / observations section of a systems or database paper (usually Section 2: \"Background and Motivation\", \"Analysis of X\", measurement study + problem statement) for VLDB, SIGMOD, OSDI, SOSP, EuroSys, NSDI, ATC, MLSys, etc. Use when the user wants to restructure observations, build the argument of an observation from the reader's questions, write a measurement-setup paragraph, polish an observation box, define a problem statement / cost model / challenges, pick the section title, or run a term-consistency pass across the paper. Pairs with systems-paper-intro and systems-paper-abstract."
---

# Systems Paper Analysis Section

The section between the introduction and the design: a short mechanism background, one shared measurement setup, observations that each argue one claim and end in a design requirement, and a problem statement that maps each decision to one cost term and one challenge.

The section is written for a reviewer outside the subfield who reads it once. Each observation is an argument that answers that reviewer's questions in the order they arise; the measurement tests the argument. A reviewer who cannot follow it will not accept the paper.

## Workflow (always in this order)

**Mandatory revision contract.** Apply `academic-writing/references/shared-workflow.md`, `minimal-revision.md`, `multi-agent-workflow.md`, and `quality-rubric.md` (all in the academic-writing references directory). Every draft/revision uses an independent Writer and Reviewer with a per-unit >=8 gate on all applicable dimensions and exact bilingual patch plan, then author confirmation. Section-specific instructions below are diagnostic for existing text; keep adequate spans and use the smallest justified edit. Never expand editing scope or bypass the independent quality gate. If new premises/structure need author approval, ask before proceeding; do not require a fresh outline for a mature local revision.

**Meaning checks.** Follow the shared G1 insight, G2 argument completeness and G3 lexical semantics checks in `academic-writing/references/insight-extraction.md`, `argument-completeness.md`, and `lexical-precision.md` (same references directory). For research-bearing passages distinguish its key point from the process, establish necessary intermediate premises at the reader's point of need, and audit exact technical terms; no fabricated insight, causal link, or stronger claim. Routine descriptive passages do not need a contribution. Independent Reviewer gates apply; repair only real defects. Use `academic-writing/references/research-storyline.md` for applicable section-level framing and independent reader reconstruction; it refines G1/G2/G3, not the authorized revision scope.

**Shared workflow.** Follow `academic-writing/references/shared-workflow.md` for the steps every section shares (read first, plan and wait for confirmation, ask instead of guessing, re-read and back up before editing, mandatory reviewer pass, propagate, rebuild, report original/new text) and for the standing rules (minimal length growth, no gratuitous defensive sentences; preserve material limitations, no explanatory parentheses, prior work by class, no appendix citation, respect hand edits, one metric name). The steps below are the ones specific to this section.

1. **Read** the whole section, the intro's observations paragraph and contribution list, the design overview, and the figures and tables the section uses; render figures and look at them.
2. **Question chain first.** For one observation at a time, write its claim and the ordered chain of questions a reviewer must have answered before believing it, each with its one-sentence answer and the evidence behind it (see "Question chain"). For new or substantively changed reasoning, give the chain to the user and wait for confirmation before writing prose. For a mature local revision, reconstruct the existing chain internally; do not restart the argument or require approval of an unchanged chain. An outline from a co-author is usually such a chain; keep its order unless a question is answered too late.
3. **Evidence check.** Map every answer that is a result to one figure panel, table cell, or number (see "Evidence"). If no evidence tests an answer, propose a quantity derivable from existing data or a figure change, and ask; never fill the gap with an unbacked sentence.
4. **Draft from the chain.** Each paragraph answers one question, or two tightly coupled ones; its first sentence carries the link to the previous paragraph (see "Paragraph links"). Give the draft as a sentence-level plan: new text, why, and the source of each number.
5. **Reviewer pass** on the draft and on every hand-edited version; fix every blocking item first.
6. **Verify numbers.** Trace every number to its source; if the user's recollection is the source, check the data before it reaches the paper. Flag every unsupported number each round until it is resolved. If the setup text and the experiment behind a figure disagree (set sizes, thread counts), report both and ask; do not choose.
7. **Term pass** after the section is done (see "Term consistency").

Sentence-level wording, claim strength, implied claims, and the final semantic gate follow the `academic-writing` skill; this skill refines section-specific checks only; the shared revision contract, semantic fidelity and author consent remain mandatory.

## Principles

1. **Question and context before data.** Before a result, establish the reader's question, relevant practice and comparison. For a hypothesized alternative, explain its mechanism and prediction before the test. For an empirical discovery, show the measured pattern first if appropriate, then distinguish supported explanations from hypotheses. A performance ranking alone does not establish why a mechanism works; do not invent a rationale or claim a retrospective observation was predicted.
2. **The reviewer's questions set the order.** A question is answered before or where it arises, never a paragraph later. Each compared option enters with its reason; the reviewer never meets a rule, group, or set without knowing why it is there.
3. **Paragraphs are linked, not stacked.** Each paragraph's first sentence states its point and its relation to the previous paragraph.
4. **Evidence tests the mechanism.** Besides the headline metric, one piece of evidence tests the mechanism itself, reported as the same quantity for every key option, with every group and ratio defined.
5. **Facts once, by role.** Shared experiment facts live in the measurement setup; every query or data set is named by its role and used under that name everywhere.
6. **Length serves the argument.** Report the page impact of every change, but never cut a step of the argument, a definition, or a reason to save lines. Cut repetition, setup details that belong in the setup, and sentences that answer no question.
7. **Controlled variables and regime crossover (no strawman pain points).** Never manufacture a motivation bottleneck using an unfair strawman (such as single-query under-utilization or coarse-grained read amplification). Hold confounding variables fixed (e.g., equal reads, fixed resources), acknowledge the operating regime where existing practice works, locate the exact crossover where it breaks down, and derive the design challenges directly from that breakdown.

## Question chain

Write the chain before any prose, as numbered reviewer questions with one-sentence answers and evidence:

```
Claim: Repair priority must reflect the future workload, not only query difficulty.
Q1 What does this stage decide, and how do we judge it?   -> selects queries; gain per second, because repair consumes CPU
Q2 What does current practice do, and why is it plausible? -> prior repair selects the hardest queries [cite], most recall to gain
Q3 Why is that not enough?                                 -> repair helps only queries that reach the same region; hardest are costly
Q4 What would be better, and why?                          -> queries near the workload: later queries sharing neighbors reuse the edges
Q5 What are the exact options, and why each?               -> hardest, easiest (cheapest), nearest, nearest-to-hard (both views)
Q6 Does the data confirm it?                               -> Fig. a: 2.8x gain per second; Fig. b: same quantity per rule on defined groups
Q7 What do the compared rules assume?                      -> the workload rules know the test queries in advance; say so where they enter
Q8 How does the system get that online?                    -> left to Challenge 1 and the design (do not explain it here)
```

Mark each answer as **[argued]** (a reason or prediction) or **[measured]** (a number from a figure or table). A measured answer is placed in the paragraph of the question it answers, not collected in a later evidence paragraph (see "Evidence").

Two kinds of question look alike and must be handled differently. An **assumption question** asks what a compared option knows or needs ("do these rules see future queries?", "is this an oracle?"); it arises where the option enters, in the text or in a figure legend, and is answered there in one clause. A **design question** asks how the system obtains that knowledge online; it belongs to the challenges and the design, and an observation never explains it. Deferring an assumption question to the challenges is too late: the reviewer reads the evidence while doubting it.

A co-author's outline written as questions ("why do we need proximity?", "why could it benefit more? explain overlap") is the best input; turn it into this chain and keep its order.

## Observation shapes

**Across observations.** For a section-level analysis, map the question that each observation answers, its evidence, and what question or independent requirement remains. If two observations jointly reveal a supported relationship, name it and explain how it motivates the principle; do not merely stack conclusions or invent a single cause for independent findings. Contrast the usual rationale of a prior policy with the actual changed regime where applicable. A measured phenomenon may be presented before its cause is known; distinguish observation from hypothesized explanation and do not retroactively claim the measurement was a prospective test. Preserve the mature local revision scope.

The shape fixes the order of questions, not the number of paragraphs or numbers. **Allocate figure panels by claim, not by panel order.** For each paragraph, name its claim and the panel that proves it; a panel that supports two claims is cited in both, with the numbers each claim needs. Spreading panel (a) over one paragraph and panel (b) over the next because they are adjacent produces paragraphs whose numbers do not prove their lead. Example: the difficulty paragraph uses the per-group panel to show why selecting by difficulty alone falls short, the workload paragraph uses the same panel for the workload rules, and the verdict paragraph uses the gain-per-second panel. Pick by what the observation argues. Shapes share one logic, not one layout: stage and metric -> what exists and its shared flaw -> the option that follows from the flaw. When writing a second observation "in the style of" the first, copy this logic (the flaw paragraph closes on the shared cause, the next one opens with what follows from it), never the wording of the link sentences, the paragraph count, or where the numbers sit. A slot-by-slot mapping table from one observation to another is a warning sign.

**Comparison** (choosing among rules or policies: which queries to select, which edges to keep). Stage and metric -> current practice as a class, cited, and why it is plausible -> its flaw, first in reader terms (who benefits: one query or many), then the technical reason -> the alternative that follows from the flaw and its mechanism -> the options, group by group, each with its reason; a combined option says which two views it combines -> verdict, headline number, mechanism evidence. Introduce the groups in separate paragraphs; never list all options in one sentence with semicolons.

**Opportunity** (existing work can be reused: continue the serving search instead of a fresh one). Usually three paragraphs:
1. Stage, the object it produces (defined), and the metric with its reason. No "We compare N ways" sentence: the table shows the options.
2. Existing ways, cited as a class, and the claim of their flaw ("either too slow or too narrow"), each half followed at once by its number from the table; the paragraph closes with the shared root cause ("Both methods ignore work that is already done: ..."), which sets up the next paragraph.
3. The reuse option, introduced as the consequence of that root cause. Write the chain in this order: **what is reused** (the beam, visited nodes, or computed distances of the search that served the query) -> **which computation it removes** (distance computations, node visits) -> **the resulting latency or time saving**. Then give the prediction and its mechanism, the condition that makes the comparison fair (e.g., stop at the same Recall@100) where the option enters, then the headline number and the mechanism evidence (e.g., fewer distance computations).
What reuse requires online (keeping state, stopping without ground truth) goes to the challenges, as in any shape; keep it in the observation only if no challenge states it.

**Cost** (an operation slows something). Mechanism before the experiment: what happens during the operation and after it -> how both effects are measured -> each effect in a labeled `\niparagraph` ("Immediate cost." / "Traversal debt.") with one claim and its number. Claim only effects the data shows: if NDC did not change, say the adjacency lists got longer and give the measured out-degree change.

**The last paragraph** of any shape is optional and at most one or two sentences. Omit it when a later challenge already states the gap. This applies to design questions only; an assumption of a compared option (an oracle, knowledge of future queries) is stated where the option enters, not here. Never explain the design's mechanism in an observation; that repeats the design section and takes focus from the observation.

## Paragraph links

- The first sentence of each paragraph states its point and how it follows from the previous one: a flaw leads to an alternative, a mechanism explains why the alternative should work ("because"), the evidence confirms or refutes ("Figure 2 shows ...").
- A topic sentence that only names its topic ("The second group selects by proximity.") is a stacked paragraph. Test: if a paragraph reads equally well with the previous one deleted, the link is missing.
- The quoted sentences in this skill show the relation to express. Word each link for its own content; do not reuse one opener in every observation.
- A transition word cannot create a missing relation; if the relation is missing, the chain is wrong, so fix the chain.

## Evidence

- **Problem evidence vs solution evidence.** A flaw of an existing method is a measured fact: state the claim and put its number right after it, in the same paragraph. Only a new option is argued before its data: prediction and mechanism first, then the number that tests it. Collecting all numbers in a final "Table X shows" paragraph delays problem evidence and is wrong.
- **Options that differ in one parameter** (the same search at several candidate-list lengths) are one method swept over that parameter: give them one name by mechanism ("fresh AKNN, $L{=}128/500/1500$"), not separate system names that each need a citation, a definition, and a reason.
- **Headline number**: one number for the metric of the stage, compared with current practice.
- **Mechanism evidence**: the same quantity for every key option, in a progression that also places the combined option. Give it in units the reader can picture (queries out of the test set) and the ratio between options. Different quantities for different options are not a comparison.
- **Groups and cohorts**: define each at first use in the text by its criterion, threshold, and size, so the groups sum to the set; a caption definition does not count. Say which claim the split tests. Use the same group names in text, caption, and figure labels. When a figure is redrawn, check the rendered result: a tick label that reads as a second axis misleads; prefer named groups defined in the text.
- **Check each per-group claim group by group.** "Option X is lowest" or "X gains mostly on Y" must hold in every group the sentence covers; if X is lowest in two groups and least negative in the third, scope the claim to the two groups. Read the values off the figure before writing the sentence.
- **Every ratio names its quantity** ("raise the mean recall@10 of the partial queries 1.6x as much", not "raise the partial queries 1.6x as much"); every count gives its total.
- Other numbers stay in the figure; no number lists in the text.

## Section skeleton

1. **Mechanism background (1-2 paragraphs, no subsection heading).** Why the problem exists, as a causal chain ending in what breaks ("Recall for OOD queries depends on a few bridge edges. Updates remove exactly these edges: ..."). Then the stages of the process ("Each repair passes through three stages: ...; Sections X-Y examine these stages"). Each stage gets one observation.
2. **Measurement setup (one `\niparagraph`, written once).** Dataset and index; where every added vector comes from and what it is disjoint from; how it is inserted; resulting size; the search parameter (efSearch or $L$); the definition of difficulty or "hard"; every metric reported (quality, hardware-independent work such as NDC, latency average or mean, P50, P95, P99, under one name used throughout). Experiment facts shared by observations (selected fraction, threads, rounds) go here, and observations state only what differs. A fact that belongs to one figure or table only does not go in the setup: there it reads as applying to the whole section. Decide between text and caption by who needs the fact:
     - **Text** (the sentence that introduces the figure, or the next one): any fact without which the reader cannot interpret a claim in the text, and any fact that differs from the setup (thread counts, number of repaired queries, phase duration, which query set is measured). A reader who meets "latency rises 4.8x" must already know the thread ratio and the repair size.
     - **Caption**: what is measured and how to read rows, columns, and units ("$\Delta$ rows are changes relative to the before row"), plus a fact that only labels the table's population ("the 1,000 hardest historical queries").
     - A caption longer than two sentences of protocol has become a second setup paragraph; move the protocol to the text.
   - **Sets by role.** For each query or data set give its name, size, origin, and use: the set repair targets are selected from (e.g., historical queries, of which a rule selects 1%) versus the set that only measures recall (e.g., the dataset's test set). If two sets have the same size, say how they differ. Choose names that do not clash with design terms (not "pool" if the design has a candidate pool) and use them in every observation and caption.
3. **One subsection per observation**, built from its question chain.
4. **Problem statement and challenges** (template below).

## Observation box and titles

Observation box (`\colorbox{gray!10}`):
- One or two sentences, no numbers. Sentence 1 states the conclusion ("Repair priority must reflect the future workload, not only query difficulty."); optional sentence 2 states the requirement it places on the design ("Sharing only registered prefixes is therefore not enough."). Numbers stay in the paragraph text and figures.
- The box is read in the skim before the figure: avoid terms relative to the figure ("the widest fresh search", "the second rule"); use self-contained ones ("a wide fresh search", "the hardest queries").
- The box claim matches the intro's observation sentence and the subsection title.

Subsection titles:
- Same prefix for all: "Observation I/II/III:". No abbreviations: not "Obs", not field acronyms such as OOD (see `academic-writing` conventions).
- The title is the conclusion, not the topic: "Repair Gain Depends on the Workload", not "Repair Gain Varies by Queries".
- Fits on one line in the column; check the PDF.

## Problem statement template

1. **Bridge sentence** summarizing the observations in the cost terms to be formalized ("each repair brings a recall gain, an immediate cost while it runs, and a traversal debt while its edges remain").
2. **Setting, decisions, goal**: the system condition; "A policy decides which X, how much Y, and which Z" (the abstract's wording); the goal metric and the constraint.
3. **Cost model as a guide, not an optimization target**: "We do not optimize this goal directly; instead, Equation N shows which decision controls which cost." Define every symbol once, in words a reader can check.
4. **Why it cannot be measured online**, then the mapping from decisions to cost terms.
5. **Challenges as an itemized list**, one per decision: `\textbf{Challenge~k (decision).}` + what is hard + which observation shows it. The design overview later says "Sections A-C address Challenges 1-3".

Wording: use "time window T", not "horizon"; reuse terms defined in the observations (immediate cost), not new synonyms; no prose name such as "net value"; metric names that are terms keep one form everywhere (`\emph{MeanRecall@10}`, `\emph{Recall@100}`); no explanatory parentheses (only section/figure/table/observation/challenge pointers, citations, first acronym definitions, class member lists, hardware specs).

## Section title

- Mostly measurements/observations + problem statement -> **"Analysis of <X>"** (RoarGraph Sec. 3, Wolverine Sec. 3).
- Background plus some measurements -> "Background and Motivation" or "Motivations and Opportunities".
- Definitions and problem definition only -> "Preliminaries".
The title matches the intro's pointer and contribution 1.

## Term consistency

- List the words replaced this round and grep all `.tex` files, including figure sources and captions; skip comment lines. Replace hits with the same meaning; keep different everyday meanings and baseline names.
- Propagate symbol and set renames everywhere (design text, figures, captions).
- Remove leftover author comments and orphan labels only if nothing references them.
- A name used in a later paragraph ("the oracle") is introduced earlier or replaced with the earlier wording.

## Verification checklist

- [ ] Question chain confirmed by the user before prose; every paragraph answers one question; no question answered later than it arises.
- [ ] Reviewer pass run on the final draft and on the user's hand-edited version; no blocking item left.
- [ ] Each paragraph's first sentence links to the previous one; no stacked paragraphs; no one-sentence menu of options.
- [ ] Every option, group, and set enters with its reason or definition; groups defined in the text with criterion, threshold, and size; every ratio names its quantity and every count its total.
- [ ] Headline number plus one mechanism evidence series, same quantity for every key option.
- [ ] Setup facts appear once, sets named by role, the same names in text, captions, and figures; setup and figure source agree.
- [ ] Every number traced to a figure, table, or data file; no claim stronger than the data.
- [ ] No design mechanism explained inside an observation; every assumption of a compared option (oracle knowledge, future queries) stated in one clause where the option enters, and figure legends carry no assumption label the text does not explain.
- [ ] Titles, boxes, intro sentences, and contribution 1 state the same claims in the same terms.
- [ ] Each paragraph's numbers come from the panel that proves its claim; reuse claims follow reused -> computation removed -> latency.
- [ ] Shared checklist (`shared-workflow.md`) done; titles one line; no argument step cut for length.

See `examples.md` for anonymized examples, including a question chain and its prose. The equation audit for any section is in the `systems-paper-design` skill.
