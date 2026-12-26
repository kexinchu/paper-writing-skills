# Section-aware editing

| Section | Diagnose | Preserve / avoid |
|---|---|---|
| Title | specific problem or insight | no inflated novelty |
| Abstract | problem chain, core idea, one design sentence per problem, key results | no numbers in the problem, no definitions or coined terms, no invented numerical results |
| Introduction | central idea, motivation, existing limitation, insight, contribution | no generic funnel or mandatory template |
| Background | prerequisite concepts in useful order | avoid tutorial digressions |
| Motivation | concrete bottleneck, evidence, consequence | avoid unsupported causal explanations |
| Overview | intuition and component relationships | avoid premature implementation details |
| Design | requirement, mechanism, invariant, trade-off | preserve state, ordering, assumptions |
| Threat model / Security analysis | attacker capabilities, numbered conditions, lemmas, scope | no informal goal stronger than the lemmas; see `systems-paper-security` |
| Implementation | actual implementation and reproducibility | distinguish planned from built |
| Evaluation | question, comparison, condition, result, interpretation | preserve metric and baseline; no invented explanation |
| Related work | comparison along meaningful axes | preserve citation scope; no unverified absence claims; run the citation read of `correctness-pass.md` |
| Discussion | limitations, applicability, costs | no unsupported generalization |
| Conclusion | key finding and lesson | no new evidence or promises |

Systems-paper diagnostics: Does the problem justify the design? What specifically differs from prior approaches? Which mechanisms address which constraints? Does the evaluation support each contribution? Report gaps separately. Do not redesign the work.

For biomedical or other empirical manuscripts, adapt to the actual genre: methods, results and discussion may have distinct reporting requirements. Preserve causal uncertainty, statistical conventions, population and experimental conditions. Do not assume a systems conference structure.

## Comparing with exemplars
Pick 2 recent best papers of the venue, plus 1-2 papers of the same genre (e.g., VLDB papers with a security model for a security paper). Learn how they make the problem and the idea clear; do not copy their section structure or paragraph layout. List what not to adopt (parenthesized numbered lists, promotional adjectives, rhetorical questions) next to what to adopt.

## Threat model and security analysis
- Number the sharing or access conditions ((i)-(iv)) where they are defined and refer to them by number in the design.
- Open the analysis with what it establishes ("This section establishes three results ..."); name lemmas by content ("Authorized reuse", "Too few holders"); label arguments "Proof sketch." unless they are full proofs.
- Do not add an informal security goal stronger than the lemmas; state the attacker model by reference to prior attacks ("As in prior prompt-cache attacks ...").
- For the full method, use the `systems-paper-security` skill.
