# Correctness pass

Fluent text hides wrong mathematics and wrong citations. Run three separate reads, in this order, and report each under its own heading. Never fold the first two into polishing. Run a read only when the changed text touches its subject; say which reads were run and which were skipped.

The checks use the paper text and the cited papers. They do not open source code, logs, or result files (see `shared-workflow.md`).

## Read 1: mathematics
For every equation, bound, lemma, and algorithm step in scope:
1. **Symbols.** Each is defined before use and has one meaning. Both sides have the same unit.
2. **Derivation.** Redo each step from the stated definitions. "Thus", "clearly", and "it follows that" are claims to check. Name the step that fails or the assumption it needs.
3. **Numbers.** Substitute one small example and recompute. Include any example the paper gives.
4. **Edge cases.** Try zero, one, equality, an empty set, and the largest allowed value. Look for division by zero, a wrong sign, or a result outside its range.
5. **Direction.** Increase each input and check that the output moves the way the prose says.
6. **Use.** The rule that the design and implementation sections describe is the rule the equation states. A bound proved for one variant does not cover another.

7. **Formal claims vs. engineering heuristics.** Propositions, lemmas, and theorems must contain only strictly provable safety properties or invariants; runtime-dependent heuristics (such as starvation mitigation, retry policies, or capacity headroom) belong in separate engineering prose, not inside formal claims. Whenever a formal claim is narrowed, re-check all earlier prose and algorithm pseudocode for matching wording and priority order.

Verdict per item: *holds*, *fails* (show the counterexample), or *not checked* (say what is missing). Do not repair a failing equation by adding a variable, an assumption, or a constraint; report it and give the author the options.

## Read 2: facts and citations
For every sentence that attributes something to a cited work, fill one row:

| Sentence | Role of the citation | What the source says (quote, section or table) | Verdict |
|---|---|---|---|

- **Role**: origin of a method or data set, reported result, criticism of the work, or support for a general statement.
- **Verdict**: *supported*, *narrower in the source* (other data set, condition, metric, or "may" instead of "does"), *contradicted*, or *not verified*.
- Read the source itself. A title, an abstract, a search snippet, or memory does not support a claim about results or limitations. If the source cannot be opened, the verdict is *not verified*: say so and never guess the quote.
- Check criticisms first ("X ignores", "X requires"): a wrong description of a reviewer's own paper costs the most.
- A group citation must support the sentence for every member. Split the group when it does not.
- Fix by narrowing the sentence to what the source says, or ask for another source. Never swap in a citation that was not read.

## Read 3: language
Only after reads 1 and 2 have no open *fails* or *contradicted* item, apply `language-style.md`. Afterward compare equations, numbers, and citation positions with the version that passed reads 1 and 2; any difference reopens that read.
