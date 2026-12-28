# Example: minimal revision with independent review (synthetic)

Original:
The scheduler overlaps GPU computation with SSD reads.
The mechanism reduces latency.

Context: the paper reports reduced median latency, not tail latency, under fixed recall; no evidence for reduction under all workloads.

Writer V1: keep sentence 1. Replace only "reduces latency" with "reduces median latency at fixed recall" if the corresponding table supports that scope. Provide faithful Chinese translation, exact source and L1/L2 justification. No new mechanism.

Reviewer independently reads the candidate and original, then reviews the patch. Example finding R1: the baseline is not stated nearby; if needed, require the exact comparator from the paper, not a guessed one. Novelty presentation may be N/A if this is only an evaluation result. Scores must be based on the supplied context, not this example's assumptions. If comparator is missing and essential, BLOCKED. Otherwise Writer resolves R1 locally and Reviewer rechecks. If all applicable dimensions pass and the removal/replacement is justified, return approved plan and wait for author confirmation. No global rewrite.

No-change variant: if the original already states the correct metric, scope and comparator and no other defect exists, return NO_CHANGE after independent review. A more ornate paraphrase fails minimality, even if fluent.
