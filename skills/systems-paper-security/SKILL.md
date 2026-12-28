---
name: systems-paper-security
description: Write, rewrite, or review the security parts of a systems / database paper (VLDB, SIGMOD, USENIX Security, CCS, OSDI, etc.): threat model, security definitions and sharing/access conditions, lemmas and proof sketches, security analysis section, attack evaluation, and how guarantees are stated in the abstract, introduction, and conclusion. Use when the user wants a threat model or security section restructured, says a guarantee "sounds stronger than the proof", wants lemma names or proof labels fixed, wants attack results scoped to the configuration they ran under, or wants the security story compared with recent VLDB papers that have a security model. Pairs with systems-paper-design and systems-paper-evaluation.
---

# Systems Paper Security Sections

A method for the threat model, the security analysis, and the attack evaluation of a systems paper, so that a reviewer can check every guarantee against a numbered condition and a lemma, and every attack result against the configuration it ran under.

## Workflow (always in this order)

**Mandatory revision contract.** Apply `academic-writing/references/shared-workflow.md`, `minimal-revision.md`, `multi-agent-workflow.md`, and `quality-rubric.md` (all in the academic-writing references directory). Every draft/revision uses an independent Writer and Reviewer with a per-unit >=8 gate on all applicable dimensions and exact bilingual patch plan, then author confirmation. Section-specific instructions below are diagnostic for existing text; keep adequate spans and use the smallest justified edit. Never expand editing scope or bypass the independent quality gate. If new premises/structure need author approval, ask before proceeding; do not require a fresh outline for a mature local revision.

**Meaning checks.** Follow the shared G1 insight, G2 argument completeness and G3 lexical semantics checks in `academic-writing/references/insight-extraction.md`, `argument-completeness.md`, and `lexical-precision.md` (same references directory). For research-bearing passages distinguish its key point from the process, establish necessary intermediate premises at the reader's point of need, and audit exact technical terms; no fabricated insight, causal link, or stronger claim. Routine descriptive passages do not need a contribution. Independent Reviewer gates apply; repair only real defects.

1. **Read before planning.** Read the threat model, the security analysis, the design subsections that enforce the conditions, the attack experiments, and every place a guarantee is stated (abstract, intro, contributions, related work, conclusion). The paper text is the source of truth.
2. **Compare with exemplars when asked.** Use recent papers of the target venue that have a security model (for VLDB, e.g., SWAT, OasisDB) in addition to best papers. Learn how they state the attacker and the guarantee; do not copy their layout. Do not adopt parenthesized numbered lists of prior-work flaws or promotional adjectives.
3. **Diagnose, then plan sentence by sentence.** Table of problems with locations; then new text, reason, and the lemma/table behind each claim. Wait for confirmation before editing.
4. **Ask instead of guessing** what the attacker controls, which configuration an attack ran under (detector enabled or disabled, which threshold), and what a lemma assumes. Numbered questions, never placeholders.
5. **Plan dependent edits; propagate only after approval** every change of a condition, lemma name, or guarantee wording to the design, evaluation, abstract, intro, related work, and conclusion.
6. **Rebuild and report** with original/new text in code blocks.

Sentence-level wording, claim strength, implied claims, and the final semantic gate follow the `academic-writing` skill; this skill refines section-specific checks only; the shared revision contract, semantic fidelity and author consent remain mandatory. The shared steps and standing rules are in `academic-writing/references/shared-workflow.md`; run its reviewer pass on every draft.

## Threat model

- **Attacker by reference to prior attacks**: "As in prior prompt-cache attacks~\cite{...}, the attacker ..." then what it controls (number of tenants or accounts, queries, observed signals) and what it does not (server memory, other tenants' traffic).
- **What the defender wants, in one plain sentence tied to the observations** ("The conditions share the questions and documents that tenants submit (Observation I) but withhold the hits that can reveal private input (Observation II).").
- **Numbered conditions.** Define the sharing or access conditions as (i)-(iv) in one place, each a checkable predicate; the design refers to them by number ("conditions (i)-(iv)").
- **Explain the parameter's effect once** (e.g., what a larger threshold k buys and costs), as a plain sentence, not as a caveat.
- **One short example** of a permitted and a withheld case, if the conditions are not obvious.
- **No informal security goal stronger than the lemmas.** If a goal sentence says "the attacker learns nothing" while the lemma covers only one observable, delete or narrow the goal.

## Security analysis

- **Open with what the section establishes**: "This section establishes three results: ..." in plain words, in the order of the lemmas.
- **Name lemmas by content** ("Authorized reuse", "Too few holders"), so a cross-reference reads as a claim.
- **Label arguments honestly**: "Proof sketch." unless the proof is complete; "Reasoning." reads as informal.
- **State the inequality or condition in the lemma** (e.g., h + m − 1 < k) and define every symbol at first use.
- **Scope paragraph**: what the lemma determines (whether a hit is returned, hence the cached length) and what lies outside it, stated as a positive fact, not as a defensive disclaimer.
- **Proof check.** Run the mathematics read of `academic-writing/references/correctness-pass.md` on every lemma. Each assumption is stated in the threat model or the lemma and holds in the design as the paper describes it; an assumption found missing is reported, not added.
- One sentence per claim; split semicolon chains.
- **Proof wording.** Place "even if <component fails>" where it modifies the bound, not inside an "only if" condition. Replace vague outcomes ("stays protected", "bounds exposure") with the lemma's conclusion. Count in the lemma's terms ("ever insert", not "hold", when the lemma counts insertions).
- **Every outside guarantee has its sentence here.** Each guarantee the abstract or intro states maps to one lemma or one explicit sentence of the analysis, including the guarantee of a complementary safeguard (e.g., a flagged secret is withheld even when k tenants hold it).

## Attack evaluation

- **Report the observable, not the capability.** State what the experiment measured ("observes the same cached length for two different secrets"), not the capability it implies ("cannot tell two secrets apart").
- **Every attack result names its configuration** (detector enabled or disabled, threshold value, number of attacker tenants). A result obtained with the full system must not read as caused by one mechanism; a result with a mechanism disabled isolates that mechanism and says so.
- **Two kinds of evidence, kept apart**: an end-to-end attack (success rate over trials) and a controlled test of the guarantee (the observable does not depend on the secret). Report each in its own sentence.
- **Compare against the leaky baseline in the same sentence** ("recovered no secret under X, whereas it succeeded in 83.6%–95.0% of trials under global sharing").
- Use the field's metric names (attack success rate, trials) and define the success criterion once.

## Guarantees outside the security sections

- **Abstract**: effect and scope only ("an attacker with fewer than k tenants obtains no cross-tenant hit on text that only its victim holds"); no derivation; name the concrete cases a complementary safeguard covers.
- **Introduction**: the guarantee for the default parameter (e.g., k = 2) and what an attacker must control to break it; a separate short paragraph for complementary safeguards, one sentence each on which failure it covers that the other misses.
- **Related work**: contrast by class with "Unlike <class>, ..." and state the case the class misses that the paper covers.
- **Conclusion**: the same guarantee wording and scope as the abstract.
- Scope words exactly as in the lemma: "cross-tenant hit", "a prefix that only the victim holds", "fewer than k tenants". Never "no hit", "never leaks", or "secure".

## Verification checklist

- [ ] Attacker model references prior attacks and states what the attacker controls.
- [ ] Conditions numbered once and referenced by number in the design.
- [ ] No goal or guarantee sentence stronger than the lemmas, anywhere in the paper.
- [ ] Every guarantee in the abstract or intro has a lemma or an explicit sentence in the analysis.
- [ ] Attack results state the measured observable; reference curves are described as references.
- [ ] Lemmas named by content; "Proof sketch." label; every symbol defined.
- [ ] Each attack result names its configuration; no implied attribution to a single mechanism.
- [ ] Guarantee wording identical in abstract, intro, related work, and conclusion.
- [ ] Shared checklist (`shared-workflow.md`) done.
