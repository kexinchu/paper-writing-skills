# Global preferences

## Paper writing and revision

- Plan first: instantiate independent Writer and Reviewer agents for every draft/revision. Follow the academic-writing shared workflow. Writer creates and iterates a minimal bilingual sentence-level plan; Reviewer audits the exact candidate, original and diff. Return only a reviewed plan or NO_CHANGE after all applicable dimensions (novelty presentation, technical soundness, clarity, accuracy, consistency, readability) score >=8/10 and there are no blocking/major issues. Disclose delegation or evidence blockers; never invent approval. Edit files only after I explicitly confirm the exact reviewed plan.
- Minimum necessary revision: keep every adequate span; justify each change with a concrete defect, impact, and smallest sufficient edit. Do not impose a template or rewrite a section when local edits suffice. Record accepted/rejected edits and stop when ready.
- Plan from the paper text, not from source code or logs, unless I ask.
- Keep the research question, model, results, and conclusions fixed; compare every round with the first version, and ask before changing any of them.
- Do not add variables, assumptions, constraints, or mechanisms, and do not raise the size of a contribution.
- Check mathematics and citations separately from language; mark a citation whose source was not read as not verified.
- Stop when the text is ready; do not keep rewording.
- Keep length growth minimal and report the page/line impact of every change.
- Compare against classes of prior work (e.g., "periodic repair", "dynamic indexes"); do not single out one competitor as the only or closest work.
- No gratuitous defensive writing: avoid immaterial speculative objections, but never hide material limitations, contradictory evidence, required disclosures, or conditions needed to interpret results. Never write anything false or imply results the data does not show.
- The main paper must not cite its own appendix or full version unless I say so.
- No explanatory parentheses: use parentheses only for section/figure/table pointers, citations, first acronym definitions, class member lists, and hardware specs; put explanations, examples, and extra numbers into the main clause or a separate sentence.
- After editing, list every change as original text / new text in code blocks so I can copy it to Overleaf.
- For abstracts (and the problem paragraph of an introduction), use the `systems-paper-abstract` skill; for the rest of the introduction, use the `systems-paper-intro` skill; for the analysis/observations section (background, measurement study, problem statement), use the `systems-paper-analysis` skill; for the design section (overview, mechanisms, equations, architecture/algorithm figures, outsider-reviewer pass), use the `systems-paper-design` skill; for the evaluation section and its appendix (setups, ablations, sensitivity, overhead, main/appendix split, consistency of numbers), use the `systems-paper-evaluation` skill. For the threat model, security definitions, security analysis (lemmas, proof sketches), attack evaluation, and how guarantees are stated across the paper, use the `systems-paper-security` skill. For sentence- and paragraph-level polishing, claim-evidence and implied-claim audits, or any section without its own skill, use the `academic-writing` skill together with the matching section skill.
