# Semantic fidelity

## Claim ledger (internal, selective)
For high-risk claims record location, actor, action, object, polarity, modality, quantity and comparator, metric, baseline, workload, conditions, evidence pointer, attribution and causal direction. Use only fields that matter. For large manuscripts keep a section-local ledger and a manuscript-level glossary; never treat incomplete context as proof of inconsistency.

Example: At recall 0.95, system A reduces median latency by up to 28% relative to B on three datasets.
- Metric: median latency; baseline B; maximum observed reduction 28%; recall 0.95; scope three datasets; empirical claim.
- Safe: At recall 0.95, A achieves up to a 28% reduction in median latency over B on the three datasets.
- Unsafe: A reduces latency by 28% across workloads.

## Claim strength
Goal: aims to; capability: can; observation: observed/measured; hypothesis: may; proof: guarantees under specified assumptions. Preserve differences. Do not add uncertainty mechanically to established facts. Do not change association into causation or a sufficient condition into a necessary condition. Preserve implementation versus planned design.

## Basis of each claim
Mark every claim internally as *derived* (follows from stated definitions and assumptions), *measured* (a table or figure shows it), or *conjectured* (a plausible explanation no run isolates). The verb must match: "is bounded by" or "implies"; "measured", "is", or "reduces"; "may", "likely", or "is consistent with". A derivation does not show that a system behaves that way, and a measurement does not show that a property always holds. A conjecture never moves into an abstract, a title, or a contribution as a finding.

## Size of each contribution
Classify every contribution by what the paper supports, then use the wording of that class:

| Class | Test | Wording |
|---|---|---|
| New mechanism | no cited work has the same principle | "we propose" |
| Adaptation | a known technique, changed for this setting | "we adapt X to Y by ..." |
| Combination | known techniques whose joint use is the point | "we combine X and Y so that ..." |
| Finding | a measurement others have not reported | "we show", "we measure" |

For each, name the closest prior work, the one difference, and the evidence for that difference. If the ablation does not show that the difference helps, say so to the user before writing the claim. Do not raise a class on your own, and do not write "paradigm", "theory", "framework", or "fundamentally" for an adaptation or a combination. Naming the class plainly is not a weakness to hide: a reviewer who knows the prior work will find it.

## Evidence audit
Performance: metric, baseline, conditions. Scalability: varied scale and corresponding behavior. Correctness: stated invariant/proof or appropriately scoped testing. Novelty: verified comparison. Generality: tested scope or justified argument. Causal claims: mechanism and evidence suitable to inference. Statistical claims: preserve significance, uncertainty, sample size and test when stated. Missing evidence is a finding, not a license to add evidence.

## Causal and premise gaps
For every "because A, we propose B" chain, inside a paragraph and across paragraphs: does A's flaw actually lead to B, or only to a family of remedies of which B is one? Name any unstated assumption the chain needs. Report the gap; do not fill it with an invented reason.

## Numerical consistency
Cross-check numbers in the text, tables, and figures, and recompute them:
- Every headline number in the abstract, introduction, and conclusion (improvement, ratio, percentage) traces to a table or figure; recompute its range, ratio, or difference.
- Text that restates a table matches its value, unit, and configuration.
- Figure readings and labels match the table.
- Numbers implied by a definition are plausible (a threshold can reach the reported value under its own definition).
- The same quantity has the same value everywhere.
- The setup behind a headline number (threads, dataset, duration, stop condition) matches the claim it supports; a microbenchmark or oracle number used as an end-to-end result is an evidence gap.
Report a mismatch by quoting both places and both values, saying which is more likely correct or that the author must check. Never decide by guess which one is wrong.

## Deletion audit
Every revision that removes a phrase must account for the job it did: a purpose, a criterion, a contrast with prior work, a mapping to a baseline class, a result dimension, a condition. For each removed phrase, name that job and the new sentence that does it; if none does, restore the job in new words. Removing a repeated template ("To X, it Y" three times) must not remove the purposes it carried.

## Implied claims
Readers attach conditions and causes to a result from context, not only from its own sentence. Audit each result for:
- **Blanket defaults.** "Unless stated otherwise, all experiments use X" asserts X for every result that does not name an exception. If several experiments differ in a component's mode, state the mode per experiment (a setup-table column or group), not as a default with scattered exceptions.
- **Adjacency.** A functional or correctness test placed right before the results reads as the configuration of those results. State what each test establishes, or move or drop it if it carries no claim the paper needs.
- **Headings and captions.** A result under a heading that names one mechanism reads as caused by that mechanism. If other mechanisms were active, say so, and pair the result with the run that isolates the mechanism.
- **Unbacked forward claims.** "Separate runs also show ..." with no number, table, or figure in the same document is an unsupported claim: give the number or delete it.
- **Listed but unreported metrics.** A metric in a setup table must have a number in the text or a table of the same document.
- **Status words.** Describe the evaluated system as the system; never introduce version, revision, or prototype-history language that the paper does not need.
- **Reference curves.** A theoretical level or curve in a figure (blind guess, ideal) is described as a reference ("marks the probability when ..."), not as an outcome ("recovery stays at ...") unless a run measured it.
Fix an implied claim by stating the fact plainly, never by adding a disclaimer or a defensive sentence.

## Unfavorable facts
A true but unfavorable fact (a baseline that matches the system on one dataset, a tail percentile that rises, a parameter that needed tuning) is neither hidden nor highlighted. Keep it where the evidence requires it (its table cell, the scope of a claim), state it once in plain words, and do not lead with it, put it in a title, box, or abstract, explain it at length, or add a sentence that answers a question the reader would not ask. Removing such a fact is allowed only when the remaining text stays true.

## Findings format
`[B | §3, paragraph 2] Claim exceeds stated evidence. The experiment covers three datasets, but the claim is universal. Suggest restricting scope if the author confirms these are the only evaluated datasets.`
Severity uses three levels. **A (fatal)**: could cause rejection, e.g., a core claim without evidence, a method contradicting its own premise, an unfair main comparison, a wrong metric definition. **B (important)**: a reviewer will likely raise it and it needs an experiment or a changed argument, e.g., weak evidence, a setup that does not match the claim, an inconsistent key number. **C (minor)**: does not affect conclusions but should change, e.g., local wording, unstated statistical scope, inconsistent terms or symbols. Grade numerical mismatches by their effect on the conclusion. Never insert these annotations into final paper prose unless asked. Do not assert that a claim is false merely because the supporting context is unavailable.

## Terminology
Build a local map of canonical term → definition → aliases explicitly authorized by the manuscript. Preserve distinct entities (query/task, candidate/neighbor, latency/throughput). Check symbols, abbreviation expansions and cross-section consistency. Report ambiguous definitions rather than guessing.
