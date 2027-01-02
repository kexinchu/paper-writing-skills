# Research storyline and reader reconstruction

Use for contribution-bearing abstracts, introductions, motivation/analysis, design overviews, and evaluations that explain an operating regime. Integrate these checks into G1 (Insight), G2 (Argument Completeness), and G3 (Lexical Semantics); do not introduce a fourth gate or new score. For a local polish, assess only the affected role and relevant dependencies; KEEP an argument that is already clear. Do not force a common narrative onto unrelated contributions or routine methods.

## 1. Identify the research idea before naming the system
Write a compact, evidence-bounded account of:
- **Objective and stakes:** what is difficult or what decision matters, to whom and under what condition?
- **Existing approach and rationale:** what does a relevant class actually do, and why is it reasonable in its original regime?
- **Changed condition / unresolved tension:** which measured workload property, resource limit, interface or semantic distinction changes the trade-off? If there is a genuine assumption mismatch, state the precise implicit or explicit assumption and its evidence. Do not invent an assumption, disparage the prior work, or turn a modest improvement into a paradigm shift.
- **Insight:** what property or relationship explains the opportunity? State it independently of the system name and implementation, with its actual scope. Distinguish a measured pattern, supported explanation and conjecture.
- **Design principle:** what decision, abstraction or execution boundary should change, why, and at what cost? Explain the link from insight to principle rather than treating a list of mechanisms as a contribution.
- **Instantiation and evidence:** which mechanisms realize the principle, what is genuinely new versus borrowed, and which experiment or proof supports each claim? Separate overall system gains from isolated mechanism gains.

This is a diagnostic map, not a prescribed paragraph sequence. Other valid narratives include characterizing a new phenomenon, correcting a model, establishing a bound, or improving a real residual bottleneck without any broken assumption. If evidence does not support a unifying insight, preserve distinct observations; do not fabricate a common cause. If context is missing, name the missing evidence rather than changing the research story.

## 2. Build reader-question dependencies across units
For a section-level draft or substantive review, map the sequence as question -> answer -> evidence -> next unresolved question. A motivation may establish significance, then opportunity, then why a straightforward approach fails, then a defensible opportunity or criterion, then how the mechanism could exploit it. Use the questions that the actual paper raises, not these words as headings.

Each observation should serve an identifiable argument role (premise, contrast, alternative explanation, mechanism evidence, boundary condition, or complementary independent requirement). Check the relationship between observations as well as the reasoning inside each observation. If several findings support the same principle, identify the supported shared relationship; keep genuinely parallel findings parallel. An empirical discovery may be presented before its explanation; explicitly distinguish measured result from a proposed causal account. Do not pretend an exploratory study was prospectively hypothesized.

## 3. Progressive disclosure and minimal examples
- In an abstract or opening motivation, describe the phenomenon and stakes in field-standard words before internal machinery. Name only concepts needed to state the supported contribution. Define specialized terms at first need, before relying on them; leave thresholds, data structures, queue names, and implementation knobs to the section where they solve a concrete question. Preserve definitions, constraints and assumptions necessary for correctness or interpreting earlier results.
- Prefer one minimal running example when the idea is difficult to grasp. Show a meaningful contrast with only the facts needed to establish it; reuse the same entities, symbols, conditions and action throughout motivation and design if appropriate. Label constructed examples and diagrams illustrative rather than measured. Do not add an example where the existing text is clear, substitute analogy for proof, or generalize from an example's special case.
- An abstract, intro or motivation figure explains the problem or insight; an architecture figure explains mechanism and state flow. Choose by communication purpose, not mandatory figure count. Align caption with the exact claim and make conceptual time/space drawings unmistakably schematic.
- Keep a sentence's main job clear; separate mechanism, enabling condition, optimization and measured outcome when their links are hard to follow. Do not impose short-sentence quotas or split necessary qualifications from claims. Prefer exact standard names; an intuitive coined term can help if it identifies a distinct concept and is defined precisely, but avoid metaphor in formal semantics, gratuitous jargon, and synonym churn.

## 4. Evaluation as an answer, not a tour of plots
For every substantive evaluation question, connect the reported experiment to a claim or design choice, state the setup and comparator needed to interpret it, explain what the result means, and distinguish measured cause from plausible explanation. For mechanism attribution, identify the matched ablation rather than assigning the full system gain to one feature. If evidence shows a crossover, failure case, load sensitivity or resource trade-off, report where gains hold/shrink/end and why only to the extent supported. Keep material limitations and conditions with the relevant claim, including in the abstract if their omission would mislead; do not manufacture negative results or prescribe a new experiment without identifying it as a suggestion.

## 5. Independent reader reconstruction
Reviewer first reads the original and candidate in context without Writer rationale, then reconstructs in their own words as applicable:
1. The problem and why it matters.
2. The concrete existing practice and why it is insufficient here (not simply "prior work is inefficient").
3. The evidence-bounded insight, expressed without listing components.
4. Why the principle follows, how the mechanisms implement it, and what those mechanisms contribute.
5. The evidence, assumptions, scope, and important operating limits.

Compare this read-back with the manuscript and available evidence. Diagnose exact spans where an essential link is absent, terms arrive too early, observations fail to connect, or evidence is mistaken for proof. Map to existing G1/G2/G3 and nine scores, with minimal patch or research blocker. A reader may correctly reconstruct an argument with another narrative order; do not reject for style, force a fresh outline after every edit, require every item in a single paragraph, or add content already supplied in context. Good read-back is a comprehension test, not a substitute for proof, actual novelty verification or experimental validation.

## Pre-writing architecture checklist (whole-paper framing)
Before drafting or restructuring a full paper, verify five structural questions (diagnostic aids, not mandatory prose templates):
- **Structural decoupling:** Which two dimensions did prior work couple together, and what new execution or abstraction boundary appears once they are separated?
- **Paradigm-exclusive leverage:** For the headline optimization, why can the strongest baseline not capture the same gain if the technique is bolted onto it directly?
- **2x2 positioning before prose:** Can prior work classes (including concurrent preprints) and this system be placed in a clean two-axis design space where moving from an adjacent cell hits a concrete wall?
- **Explicit failure regime:** Under which operating regime (low concurrency, small/large scale, hardware limit) does this design degrade or lose to a baseline, and where is that boundary stated plainly?
- **Three-pass skeleton test:** Reading only the abstract, figures/tables, section headings, and the first sentence of each paragraph, can a venue reviewer reconstruct the complete causal story in three minutes?

## Synthetic calibration examples (not manuscript excerpts or measured results)
- **A mechanism list:** "We use a queue, coalescing, and worker threads." If the notes establish that software dispatch is costly for tiny independent requests, state that dispatch granularity matters, then explain how aggregating independent requests amortizes dispatch. If notes only list operations, flag absent research evidence; do not claim batching solves contention.
- **Parallel findings:** two ablations independently isolate different overheads. Introduce their common design objective if supported; do not claim a shared causal mechanism merely to join them.
- **Counterfactual guarantee:** a validation heuristic checks a finite set of cases. Agreement in sampled cases supports only the scoped observation/heuristic, not agreement over all possible states or a universal safety guarantee. Preserve any theorem's exact assumptions and counted population.
- **Operating regime:** a method wins under sparse demand and loses near saturation in a controlled sweep. State both regimes and matching resource constraints. Without utilization or causal evidence, do not invent why saturation changes the result.
