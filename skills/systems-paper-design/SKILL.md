---
name: systems-paper-design
description: Write, rewrite, or review the design / system section of a systems or database paper (VLDB, SIGMOD, OSDI, SOSP, EuroSys, NSDI, ATC, MLSys, etc.), including its overview, mechanism subsections, equations, terminology, and architecture/algorithm figures. Use when the user says the design "reads like a roadmap", "has too many formulas", "a reviewer cannot follow it", wants the overview or a mechanism subsection restructured, wants an architecture or algorithm figure fixed (colors, legend, numbering, font size, whitespace), or asks for an outsider-reviewer pass. Pairs with systems-paper-analysis (the section before) and systems-paper-intro.
---

# Systems Paper Design Section

A method for design sections that a reviewer outside the subfield can follow: an overview that states the idea and walks numbered steps tied to the challenges, subsections that each go problem -> intuition -> mechanism -> bound, only the equations that earn their place, standard terminology with no word used in two senses, and figures that carry their own legend.

## Workflow (always in this order)

**Mandatory revision contract.** Apply `academic-writing/references/shared-workflow.md`, `minimal-revision.md`, `multi-agent-workflow.md`, and `quality-rubric.md` (all in the academic-writing references directory). Every draft/revision uses an independent Writer and Reviewer with a per-unit >=8 gate on all applicable dimensions and exact bilingual patch plan, then author confirmation. Section-specific instructions below are diagnostic for existing text; keep adequate spans and use the smallest justified edit. Never expand editing scope or bypass the independent quality gate. If new premises/structure need author approval, ask before proceeding; do not require a fresh outline for a mature local revision.

**Meaning checks.** Follow the shared G1 insight, G2 argument completeness and G3 lexical semantics checks in `academic-writing/references/insight-extraction.md`, `argument-completeness.md`, and `lexical-precision.md` (same references directory). For research-bearing passages distinguish its key point from the process, establish necessary intermediate premises at the reader's point of need, and audit exact technical terms; no fabricated insight, causal link, or stronger claim. Routine descriptive passages do not need a contribution. Independent Reviewer gates apply; repair only real defects. Use `academic-writing/references/research-storyline.md` for applicable section-level framing and independent reader reconstruction; it refines G1/G2/G3, not the authorized revision scope.

**Shared workflow.** Follow `academic-writing/references/shared-workflow.md` for the steps every section shares (read first, plan and wait for confirmation, ask instead of guessing, re-read and back up before editing, mandatory reviewer pass, propagate, rebuild, report original/new text) and for the standing rules (minimal length growth, no gratuitous defensive sentences; preserve material limitations, no explanatory parentheses, prior work by class, no appendix citation, respect hand edits, one metric name). The steps below are the ones specific to this section.

1. **Read** the problem statement/challenges, the whole design section, its figures (render them, do not only read the TikZ), the implementation section, and the abstract/intro design sentences.
2. **One subsection at a time**, diagnosis table first.
3. **Ask about implementation semantics** the text does not state (what a lock protects, whether deleted nodes are traversed, which edge is replaced when full, why a parameter has its value). Never invent parameter values; keep symbols if the user gives none.
4. **Outsider-reviewer pass after each subsection** (see below).
5. **Plan dependent renames in figures; apply only after approval**: labels inside TikZ, the overview, and the implementation chapter. If a macro appears in a caption and the appendix imports labels via `xr`, the appendix needs that macro too (`\DeclareRobustCommand`, a plain-text version is fine there). Render every changed figure.

If the input is a meeting summary produced by speech recognition, first give a mapping table (garbled phrase -> likely meaning -> affected text) and ask the user to confirm it before planning.

Sentence-level wording, claim strength, implied claims, and the final semantic gate follow the `academic-writing` skill; this skill refines section-specific checks only; the shared revision contract, semantic fidelity and author consent remain mandatory.

## Overview subsection

For a section-level overview, map supported insight -> design principle -> design question or challenge -> mechanism -> cost/invariant. A component list cannot explain why this architecture follows from the insight. Apply the **boundary-unlocked causal chain** test: identify the 1–2 core system boundaries or invariants and state explicitly which downstream optimizations they structurally unlock that prior paradigms cannot achieve. Use a running example already introduced in the motivation when it helps; keep the same factual setup and terminology, and introduce queues, buffers, thresholds and other internal details at the point they answer a concrete design question. A conceptual illustration is not an implementing algorithm or measured result. Keep formal semantics precise even when intuitive language helps.

Not a roadmap. A roadmap lists components in pipeline order (queue -> workers -> coordinator) or previews sections ("Section 3.2 describes X"). Instead:

1. **Core idea paragraph**: what the system does and the one principle behind every decision ("takes every maintenance decision from the searches it already serves"), what that principle buys, and the decisions in the abstract's exact words.
2. **Numbered steps paragraph**: "Figure N shows the four steps a query goes through." Then one sentence per step: `\stepnum{k}~\textbf{Name} (Challenge~j): <what it does>; <why / which cost it controls> (Section~x)`. Section references only in trailing parentheses.
3. **One-sentence system property** (e.g., concurrency) with a precise claim ("a search never waits for a whole repair, only for the edit of the adjacency list it is about to read"), not an absolute that a later subsection contradicts ("never blocks").

Step numbers in text and figure must be the same macro/glyph (e.g., a robust `\stepnum` TikZ circle).

## Mechanism subsection template

- Open with the problem this subsection solves and the observation/challenge it comes from.
- Give the intuition in one plain sentence before any mechanism or formula.
- **State the goal before the algorithm** (e.g., "after repair, every neighborhood node should reach every other through edges inside the neighborhood") so terms like "reachability" have a purpose.
- **Describe the variant used online first**; alternatives get one sentence with a reason to exist ("a lighter variant that needs less saved state").
- **Cost, then waste, then remedy.** When a mechanism avoids work, state the cost of the naive way with its number, then why most of that work is wasted, then the mechanism as the consequence ("Checking pair by pair takes 9,900 checks for 100 nodes. Most are wasted, because ... Grouped repair therefore ..."). Opening with the remedy and adding the reason afterward reads as causally inverted.
- **Close every reasoning gap**: if X is used as evidence for Y, say why ("two queries that return the same nodes share neighbors and thus lie close to each other"; "a split result set shows the neighborhood consists of regions the graph does not connect").
- End with cost and bounds (work per item, memory, caps), not implementation details (bitmaps, queues, thread counts belong in the implementation section).
- If one equation combines several factors, give each factor its own subsection in the same order.
- Titles say what the subsection does ("Bounding Repair Cost", "Removing Unused Repair Edges"), not internal verbs ("Executing").

## Equation audit

Before editing a formula-heavy subsection, make a table: equation, what it is used for, necessary?, action.

- Keep: the central equation (displayed and numbered, at the start), definitions of new metrics, and the one formula a reader needs to check a claim.
- Remove: intermediate forms that restate the central equation, implementation counters, aggregates that a phrase can say ("the mean over the pool"), and model notation never used again (`f_\theta(x)`).
- Drop arguments and subscripts that never vary in the text (a fixed serving allowance `b_0`, epoch index `t` when "at each epoch boundary" says it). One quantity, one symbol.
- Every symbol is explained at first use, including `k`, set sizes, clip, and parameter ranges.
- **Physical meaning and direction at first appearance.** Where a term first appears, say what a high and a low value mean for the decision ("a low Frag means the results already lie in one region, so repair has little to connect"), not in a later subsection. For a weight or clip range, explain from its meaning why it crosses 1 or why each bound has its value ("above 1 raises the priority of queries whose recall is falling; the bounds keep one factor from overriding the others"). Do not move this to the appendix: reviewers may not read it.
- **Statistics and thresholds get their reason where they are defined.** Say why this statistic and not a neighbor ("each epoch has about 3,800 searches, so P99 rests on the 38 slowest and fluctuates; P95 is stable"), and give each threshold's meaning, value, and how it is measured (baseline period, multiplier) in the mechanism's own paragraph.
- Explain each term of a kept formula ("the numerator counts ordered pairs within a component") and give one numeric example, ideally computed from a figure (and state the figure's `k` if it differs from the text's).
- Prefer words for simple rules ("considers u->v only if u and v are in different groups and u's group cannot reach v's"); prefer a short inline formula when the words get convoluted (a trend update with clip).
- **Only remove or correct, never add.** Do not introduce a variable, constraint, or assumption to make the design look more formal. A rule that one sentence states exactly needs no equation.
- **Check that each kept equation holds**: run the mathematics read of `academic-writing/references/correctness-pass.md` and report its verdicts next to the audit table.
- **Separate formal claims from engineering heuristics**: keep Propositions, Lemmas, and Theorems strictly to provable safety properties or invariants; move runtime-dependent heuristics (such as retry policies, capacity headroom, or starvation mitigation) into separate engineering prose, and re-sync earlier wording and algorithm pseudocode whenever a formal claim is narrowed.
- Report the equation count before/after and the symbol list after.

## Terminology

- **Use the field's standard term**: deadlock (not "lock cycle"), reader-writer lock, beam / beam search, induced subgraph, connected components, lazy deletion, tombstone, admission control, feedback control.
- **The name states what the mechanism does.** If the mechanism adjusts a quantity using measurements, a name that suggests a different mechanism class ("feedback admission" when the paper also uses "feedback" in its ordinary sense) is replaced by one that states the action ("adjustable admission"); the subsection title follows ("Repair Allowance and Its Adjustment"). Rename across text, captions, table row names, and appendix headings.
- **Fixed terms stay whole.** A field term (lazy deletion, tombstone, beam search) is used as the noun phrase, never split into a predicate ("Deletion is lazy"): "uses lazy deletion~\cite{...}: a deletion only marks its node with a tombstone, ...". Describe a well-known technique in one or two sentences and cite it.
- **Replace words from other fields** that make readers pause (e.g., "shortfall" -> "missed recall"); check candidate replacements for clashes ("miss rate" evokes caches; "loss" evokes training; "gap" clashed with another use).
- **Borrowed metrics get their source**: keep an established name if it matches a known measure and cite it (e.g., network fragmentation), and give a plain-words definition at first use.
- **No word in two senses within the section**: check "target" (repair target vs. edge endpoint -> "destination"), "candidate" (pool entry vs. search list -> "beam"), "retain/keep" (a step name vs. ordinary use), "net". Keep a term table: concept -> the one term used.
- Define every term at first use, including those introduced only in a removed paragraph (after rewriting an overview, check that "workers", "coordinator", "scoring workers" are still defined or replaced by the system name).
- Text, figure labels, overview, and implementation use the same words and symbols.

## Figures (architecture and algorithm diagrams)

- **Color encodes meaning, not panels.** Panels are neutral gray; color marks element roles (results, saved state, added edges, control signals, removed elements). Use one colorblind-safe palette (e.g., Okabe-Ito: 0072B2, 009E73, E69F00, D55E00, CC79A7) shared by all figures, with the same role -> color mapping.
- **Legend inside the figure, not in the caption.** The caption says what the figure shows in one or two sentences; drop legend items the reader does not need (plain gray edges).
- **Numbering and badges match the text**: step numbers, "Challenge k · cost term" badges, subtitles in the abstract's decision wording; one panel may hold two steps if the user wants fewer boxes.
- **Labels inside the figure use the text's notation** (update them when symbols change).
- **Check rendered size, not source size**: rendered font = source font x scale, where scale = target width / canvas width. Measure with `pdftotext -bbox` (glyph height); aim for >= 6.5-7 pt. A single-column figure drawn 11 cm wide renders at ~0.76x.
- **`\resizebox{\linewidth}` adds a blank line** (~12 pt) below the figure because the box fills the line and the following space breaks it; use `0.99\linewidth`. Keep `\useasboundingbox` tight to the legend. Compare the figure-to-caption gap with other figures (about 14 pt).
- After enlarging fonts, re-render and fix collisions by shortening notes ("11 pairs -> 3 edges"), not by shrinking fonts back.
- Render every changed figure and look at it before reporting.

## Outsider-reviewer pass

Run the shared reviewer pass (`academic-writing/references/reviewer-pass.md`). Design-specific items to look for, reported in the same three tiers:

1. **Blocks understanding** (must fix): undefined term, reasoning gap, contradiction with another section, inconsistent counting (ordered vs. unordered pairs), unclear semantics of an action (does "run cleanup" mean an extra round?).
2. **Makes the reader re-read** (should fix): forward reference without a pointer, undefined notation (clip), unclear unit or order ("from shortest to longest" by what?), a mentioned variant with no reason.
3. **Understandable** (keep): list explicitly, so the user sees what not to touch.

Add questions a reviewer might raise but that should not be answered in the text (avoid inviting new doubts); never add defensive sentences.

## Verification checklist

- [ ] Overview is idea + numbered steps tied to challenges, not a component list or section preview.
- [ ] Each subsection: problem -> intuition -> (goal) -> mechanism -> bound; online variant first; no reasoning gaps.
- [ ] Equation audit done, no model element added, every kept equation has a verdict; every remaining symbol explained at first use; one symbol per quantity.
- [ ] Standard terms used; no word in two senses; borrowed metrics cited; term table consistent across text, figures, overview, implementation, appendix.
- [ ] Implementation facts confirmed by the user, not guessed; parameters without given values stay symbolic.
- [ ] Figures: semantic colors, in-figure legend, matching numbers/labels, rendered font >= 6.5-7 pt, no `\linewidth` whitespace, rendered and inspected.
- [ ] Every factor's physical meaning, direction, and range stated at first appearance in the main text; every statistic and threshold has its reason there.
- [ ] Mechanisms that avoid work read cost -> waste -> remedy; mechanism names state what they do; fixed terms not split.
- [ ] Shared checklist (`shared-workflow.md`) done for main and appendix.

See `examples.md` for an anonymized before/after.
