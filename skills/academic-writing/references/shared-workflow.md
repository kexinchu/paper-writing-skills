# Shared workflow and standing rules

Every systems-paper-* skill and academic-writing follow this file. A section skill lists only its own steps and points here for the rest; where a section skill states a stricter rule, the section skill wins.

## Workflow (every section, every round)

1. **Read before planning.** Read the target text, the sections that state the same claims (abstract, intro, observations, design overview, evaluation, conclusion, appendix), and the figures and tables it uses; render figures and look at them. The paper text is the source of truth: do not read source code, logs, or result files unless the user asks, and do not audit paper numbers against them.
2. **Diagnose, then plan sentence by sentence.** A table of problems with locations, then for each change: the new text, the reason, and the table/figure/citation behind every number. Edit files only after explicit confirmation.
3. **Preserve first.** Say what the current text already does well and fix inside its shape; a whole-paragraph rewrite must name the problem a local edit cannot fix. Smallest fix for an inconsistency: remove the element that causes the conflict and keep the strongest evidence.
4. **Ask instead of guessing** experiment and implementation facts (modes, parameter values, set sizes, what a lock protects). Numbered questions to the user; never placeholders in the paper.
5. **Re-read the file right before every edit** and back it up to the scratchpad. The user edits by hand (locally or in Overleaf) between rounds; their version wins. If a replacement target no longer exists, stop, re-read, and adapt.
6. **Reviewer pass (mandatory)** on every draft and on every hand-edited version: `reviewer-pass.md`.
7. **Propagate** every changed word, symbol, number, or claim: grep all `.tex` files including figure sources, captions, table row names, the abstract, intro, observation boxes, evaluation, discussion, conclusion, and appendix; skip comment lines.
8. **Rebuild and report.** Compile main and appendix: 0 undefined refs/citations, 0 overfull boxes, no "??", titles on one line, the page/line impact of each change and where the conclusion and references start. Report every edit as file + original text + new text in code blocks so the user can copy it to Overleaf.

## Standing rules (all sections)

- **Minimal length growth.** Prefer the variant that adds no line; every added line needs a reason. Report the impact of each change.
- **No defensive sentences, and do not point at weaknesses.** Do not add sentences that expose a weakness the reader would not otherwise ask about. Beyond that, do not foreground true but unfavorable facts: do not lead with them, put them in a box or a title, repeat them, or explain them at length. Keep them where the data requires them (a table cell, a scoped claim), state them plainly, and move on. Never write anything false or imply results the data does not show.
- **No explanatory parentheses.** Parentheses only for section/figure/table/observation/challenge pointers, citations, first acronym definitions, class member lists ("general-purpose indexes (HNSW, IVF)"), and hardware specs. Explanations, examples, extra numbers, and alternative names go into the main clause or a separate sentence: "raises P99 by 5.2%, from 25.19 to 26.50 ms", not "raises P99 from 25.19 to 26.50 ms (5.2%)". Audit by listing every non-pointer parenthesis.
- **Prior work by class.** Compare against classes ("periodic repair", "dynamic indexes"), never one paper as the only or closest competitor.
- **No self-citation of the appendix or full version** from the main paper unless the user says so. Reviewers may not read the appendix: anything a reader needs to follow the main text (a symbol's meaning, a parameter's range and reason) is stated in the main text.
- **Respect hand edits.** A suggestion the user did not adopt is their decision; do not raise it again. Re-raise only factual, numeric, or grammatical errors, once.
- **One term per concept, one metric name per quantity.** Choose one name for each latency statistic ("average" or "mean", not both) and use it in text, table headers, axis labels, and legends; the same for every parameter and mode.
- **Data serves the conclusion.** Each number proves the claim of its paragraph; the rest stays in the table or figure.
- **Avoid AI-flavored phrasing**: see "Academic register" in `language-style.md`.
- **Figures**: ask whether the user regenerates them; if so, list the needed label or font changes instead of editing the notebook.
