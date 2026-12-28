# Exemplars: two ACL 2026 best papers

These show how two papers work in detail. For what is common at ACL, use `survey.md`.

Read in full (main text) on 2026-12-27. Award status checked on https://2026.aclweb.org/program/best_papers/. Both are final versions, which may use 9 pages of content. A third best paper, "Characterizing the Expressivity of Local Attention in Transformers", is formal theory and was not analyzed. Page shares are read off the PDF and approximate.

## A. The Imperfective Paradox in Large Language Models
Ma and Miyao. https://aclanthology.org/2026.acl-long.689/ (revision 2, 21 Oct 2026). Diagnostic study.

**Storyline.** Do models understand event meaning or rely on surface heuristics? "Was building" does not entail "built", while "was running" entails "ran". Models tend to assume that goals are reached; prompting trades this error for the opposite one; the authors argue that the failure arises at inference, not in encoding.

| Part | Pages | What it does |
|---|---|---|
| Abstract | ~170 words | Question, dataset, bias, failed fix, representation result, implication; no result numbers |
| 1 Introduction | 1.3 | Doubt, example (Table 1), theory, hypothesis with cause, gap, dataset, three bold numbered findings, implication |
| 2 Background | 1 | Two concepts with examples; related work as 2.3, ending in the gap |
| 3 Dataset | 1.3 | 2x2 design; Table 2 gives an example per condition; one box per condition with purpose and label |
| 4 Settings | 1 | Models; four prompts, each with the question it tests; three metrics, one with a warning on reading it |
| 5 Results | 4 | Opens with four questions, then one subsection each |
| 6 Conclusion | 0.4 | Findings without numbers, then direction |
| 7 Limitations | 0.8 | Five paragraphs with run-in heads |

Main-text floats: 4 figures, 3 tables. Appendix: verbs and templates, prompts, human evaluation, implementation, per-model results.

**Strong moves**
- The gazebo sentence appears in the introduction, Table 1, and Table 2, and its verb recurs in the results.
- The critical condition (Group C) is named in the text and in the table caption.
- Each prompt condition is introduced by what its failure would mean.
- Run-in heads carry the argument: "The Knowledge-Application Gap", "The Calibration Crisis".

**Weak points**
- Correlations over 4-5 points (r = -0.93, p = 0.07 in one case).
- The representation analysis uses BERT, then explains the behavior of other models.
- Strong adjectives; a dual-axis figure; "emergent" from five sizes of one family.

## B. Memory efficiency and resource-rational encoding in sentence processing
Xu, Dillon, and Futrell. https://aclanthology.org/2026.acl-long.1550/. Experiment series.

**Storyline.** What are working-memory constraints, how can we simulate them, and how do they shape representations? Add noise to a language model's value vectors, train with a penalty on precision, and vary one parameter. Three experiments ask what the model learns, whether it fits human reading times better, and how its prediction space changes.

| Part | Pages | What it does |
|---|---|---|
| Abstract | ~195 words | Consensus and need, approach, finding, "More importantly" deeper finding, implication; no result numbers |
| 1 Introduction | 1.4 | Limit, open question, three explicit questions, prior ad hoc approaches, approach, findings in experiment order |
| 2 Background | 1.5 | What prior work covers and omits; ends in "The current study" |
| 3 Framework | 1 | Equations, each choice with its reason |
| 4 Experiment 1 | 0.6 | What the constraint changes inside the model |
| 5 Experiment 2 | 2 | Setup, then three run-in heads that state results |
| 6 Experiment 3 | 1.3 | Two hypotheses, setup, results |
| 7 General discussion | 0.8 | Relation to retrieval accounts; link to quantization |
| 8 Conclusion | 0.3 | Finding, then value for two communities |
| Limitations | 0.8 | Architecture, linear distance, no predicted best value, one small model |

Main-text floats: 4 figures (three multi-panel, full width), no tables. Appendix: training details, further attention and representation plots.

**Strong moves**
- Experiment 2 finds fewer extreme predictions, offers a guess, and says Section 6 tests it.
- A non-monotonic attention result becomes the encoding/retrieval dissociation in the abstract, discussion, and conclusion.
- The same parameter is the x-axis or panel variable throughout.
- The conclusion says separately what psycholinguistics and engineering gain.

**Weak points**
- 23 footnotes in the main text; two measures without the expected improvement are discussed in a footnote.
- Long citation strings slow down the background.

## Side by side

| | A | B |
|---|---|---|
| Findings in the introduction | Numbered, bold claims | Prose, in experiment order |
| Hypothesis | Stated in the introduction | Research questions; hypotheses in Experiment 3 |
| Experiments linked by | A list of questions | Each result motivating the next |
| Memory hook | A named bias | One distinction |
| Related work | Inside background | Inside background |
| Numbers in the text | Several per paragraph | Few; mostly trends |

## Adding an exemplar
Verify the award on the conference site, read the full text and look at the rendered pages, fill the same table, list weak points as well, and update the tags in `SKILL.md`: a rule that a new paper contradicts loses its [both] tag. Do not turn a pattern seen in a few exemplars into a norm; count it first (`survey.md`).
