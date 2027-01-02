---
name: systems-paper-evaluation
description: Write, rewrite, or review the evaluation section and its appendix of a systems or database paper (VLDB, SIGMOD, OSDI, SOSP, EuroSys, NSDI, ATC, MLSys, etc.), including experiment-setup paragraphs, ablations, sensitivity and workload-change studies, overhead/scalability results, tables, figure captions/legends, and the split between main text and appendix. Use when the user wants an evaluation subsection planned or polished, says a result "is hard to follow" or "the numbers don't match", wants an outsider-reviewer pass over evaluation or appendix, wants appendix material deduplicated against the main paper, or needs a self-contained appendix / supplementary material / full-version appendix with no references to the main paper. Pairs with systems-paper-design (the section before) and systems-paper-analysis.
---

# Systems Paper Evaluation Section

A method for evaluation sections whose every claim a reviewer can trace to one controlled experiment and one number in a table or figure: conclusion-first paragraphs, complete setups, consistent metrics, numbers that agree everywhere they appear, and an appendix that adds detail without repeating the main text.

## Workflow (always in this order)

**Mandatory revision contract.** Apply `academic-writing/references/shared-workflow.md`, `minimal-revision.md`, `multi-agent-workflow.md`, and `quality-rubric.md` (all in the academic-writing references directory). Every draft/revision uses an independent Writer and Reviewer with a per-unit >=8 gate on all applicable dimensions and exact bilingual patch plan, then author confirmation. Section-specific instructions below are diagnostic for existing text; keep adequate spans and use the smallest justified edit. Never expand editing scope or bypass the independent quality gate. If new premises/structure need author approval, ask before proceeding; do not require a fresh outline for a mature local revision.

**Meaning checks.** Follow the shared G1 insight, G2 argument completeness and G3 lexical semantics checks in `academic-writing/references/insight-extraction.md`, `argument-completeness.md`, and `lexical-precision.md` (same references directory). For research-bearing passages distinguish its key point from the process, establish necessary intermediate premises at the reader's point of need, and audit exact technical terms; no fabricated insight, causal link, or stronger claim. Routine descriptive passages do not need a contribution. Independent Reviewer gates apply; repair only real defects. Use `academic-writing/references/research-storyline.md` for applicable section-level framing and independent reader reconstruction; it refines G1/G2/G3, not the authorized revision scope.

**Shared workflow.** Follow `academic-writing/references/shared-workflow.md` for the steps every section shares (read first, plan and wait for confirmation, ask instead of guessing, re-read and back up before editing, mandatory reviewer pass, propagate, rebuild, report original/new text) and for the standing rules (minimal length growth, no gratuitous defensive sentences; preserve material limitations, no explanatory parentheses, prior work by class, no appendix citation, respect hand edits, one metric name). The steps below are the ones specific to this section.

1. **Read** the whole subsection, its tables and figures, the design subsection it evaluates, and the Discussion and appendix parts that quote the same results. The numbers written in the paper are authoritative; when a fact is missing from the text, ask.
2. **One subsection at a time**, diagnosis table first.
3. **Experiment facts to ask about**: which admission/scheduling mode, which baseline configuration, which queries replace the distribution, which vectors are deleted, which parameter value a point is measured at. Skip the item and ask again rather than write a placeholder.
4. **Plan dependent edits; propagate only after approval** every changed number or claim (see Consistency sweep).
5. **Outsider-reviewer pass** after each subsection and over the appendix, using the setup checklist below; also check main/appendix redundancy.

Sentence-level wording, claim strength, and the final semantic gate follow the `academic-writing` skill; this skill refines section-specific checks only; the shared revision contract, semantic fidelity and author consent remain mandatory.

## Writing

- **Operating regime, not only best-case gains.** When the supplied results exhibit a crossover or failure case, answer where gains hold, shrink or reverse and under which workload/resource/quality conditions. Distinguish a demonstrated mechanism from a plausible explanation; do not extrapolate from one sweep or hide a weaker real-world configuration behind the headline. If the scope lacks the evidence, flag it or propose a separate test rather than fabricate a result. Use substantive question- or claim-based headings when helpful, not a forced title template.

- **Two levels of conclusion-first.** The section lead states each study's headline number in one sentence each ("Ranking by repair priority adds 0.4--0.9 points ..., continuation cuts acquisition time by 31.5\% ..."). Alternative lead: when every subsection title already states its conclusion and the headline numbers already appear in the abstract, intro, and conclusion, the lead may instead pose one question per subsection, in subsection order, each with its section pointer and no numbers (as BOSS and AnyBlox open their evaluations). Write the questions in running text, not an `itemize`, vary their openers ("How much", "Where", "Does", "What"), and keep a framing sentence before them that says what the analysis already established and what the evaluation measures. Each paragraph opens with its claim ("A larger allowance buys little recall at a high cost."), then setup, numbers, and the reason.
- **Numbers serve the claim; a paragraph is not a data listing.** Every number in a paragraph must prove that paragraph's claim; the table or figure holds the rest. Audit each result paragraph for:
  - *Insight, reason, evidence, implication*: the lead is what the result means for the design question ("Only continuous repair keeps both recall and latency steady"; "More maintenance CPU does not buy the recall that continuous repair sustains"), not the result itself ("X achieves the highest recall"). Follow it with the reason taken from an observation or design section ("as Observation III predicts", "because searches only record traces"), then the minimal numbers, then what it implies. Trimming numbers from a result-restating paragraph does not fix it; a paragraph whose lead could be replaced by its table caption is still a data listing.
  - *No claim*: the lead only restates data ("Heavier writes lower recall", "X ends with 0.978, 0.937, and 0.965") or describes each dataset in turn. State what the result means (who wins, at what cost, why), then the one or two numbers that prove it.
  - *Orphan numbers*: a number with no stated purpose ("preparing training data takes 1.1 hours"; "the queue never exceeds 69 entries"). Attach it to a claim ("The model is worth its offline cost: ..."; "Scoring keeps up with serving: ...") or drop it.
  - *Too many numbers for one claim*: four pairs in one sentence bury the decisive one. Keep the number that proves the claim ("20x the allowance buys 1.6 points for 16x the CPU") and leave the rest to the table.
  - *Make the reader's arithmetic explicit*: if the claim is a difference or recovery, give the difference ("regained 5.4 points versus 2.1"), not six raw values side by side.
  - *Lead must match its numbers* ("about 3%" over a 2.6--4.6% range fails).
  - *Unambiguous mapping*: "the savings shrink to under 1% and 4.3--4.5%" must say which method, which metric, and which query set each number belongs to.
  - The claim must still be one the data supports for that setup. If the intended point (e.g., "still effective under heavier writes") has no same-setup comparison, say so to the user and ask for the comparison run instead of writing the point; never borrow a number from another setup or a figure shape that may be an artifact.
- **One variable per ablation.** Say which step changes and that the rest stays fixed ("Each study changes one step of Figure N and keeps the others fixed"; "Both rankings run inside the system's pipeline").
- **Claims as strong as the data, no stronger.** Describe the shape the figure shows ("lowers recall gradually rather than steadily"); do not narrate a plateau or trend caused by an artifact (e.g., an exhausted reserve set). Attribute each sweep to the mode it actually ran under.
- **Tested reason or conjecture.** A reason for a result is stated as fact only if a run isolates it (an ablation, a counter, a breakdown). Otherwise write "likely" or "is consistent with", or ask for the run. An ablation in which the removed part makes no measurable difference does not support that part: tell the user.
- **Metrics.** Define each recall/latency metric once (e.g., fixed-reference full-run recall vs. checkpoint recall), use the same symbol in table headers and text, and give differences in one unit ("points").
- **Appendix parameter paragraphs.** Define every symbol at first use; explain each derivation in one plain sentence (what the bound buys, why the threshold is that value); replace vague phrases ("offered search clock") with the concrete number.
- **Offline studies.** State the policies compared, where ground truth comes from, the x and y axes, and the operating point (e.g., "the smallest efSearch that reaches recall 90\%").
- Follow the paper's banned-term list and one term per concept.
- **Favorable framing without hiding.** Lead each paragraph with what the result shows for the system; a baseline's or the system's weaker number appears where the comparison requires it, plainly, and is not repeated or explained at length.
- **Two-tier fair evidence and proactive cost disclosure.** Separate controlled equal-resource or equal-read mechanism validation from end-to-end system comparisons, and report key resource overhead (memory footprint, extra workers, CPU cost) transparently alongside headline gains rather than hiding it or burying it in defensive caveats.

## Evidence provenance (every result says how it was produced)

A reader must be able to tell, for each number, what ran. Before planning, build a per-experiment table from the text and ask the user to fill every cell the text does not state:

| Experiment | System mode as run | Each optional component: live / disabled / replaced by labels or scripted results | Data source | Platform |

Data source is one of: end-to-end serving, engine run on traces, offline component test, microbenchmark, functional test.

- **No blanket defaults when modes differ.** "Unless stated otherwise, ... with detection" makes every unmarked result claim that mode. Put the mode in the setup table (a column, or row groups such as "full system, detection live" / "detection disabled" / "offline component tests") and state it again in the paragraph or caption of any result whose interpretation depends on it.
- **Tests that are not results.** Functional and regression tests placed before the evaluation read as the configuration of the evaluation. Keep one only if it carries a claim the paper needs and its role is stated; otherwise drop it from the main text.
- **Mechanism attribution.** A result under a heading that names one mechanism must come from a run in which that mechanism is the only difference, or the paragraph says the run is end-to-end and points to the isolating run ("with detection disabled, the paired tests show the threshold alone ...").
- **Workload knobs.** Say how a swept fraction is constructed (e.g., which share of requests is drawn from which labeled dataset) and, separately, whether the component under test judged those inputs live.
- **Every claim has its number in the same document.** "Separate runs also show ..." needs its number in the main text when the main text may not cite the appendix; otherwise delete it. A metric listed in the setup table needs a number in the text or a table.
- **Offline vs. serving words.** Do not describe an offline component test with serving words ("coverage across serving templates"); say the input was extracted and submitted directly.
- **No version language.** The evaluation describes the system as evaluated; no "prototype version", "before the revision", or code-history caveats unless the user asks.
- **Lead and abstract numbers keep their condition.** If a headline number comes from a run with a component disabled, the lead sentence says so in a plain clause ("With detection disabled and \(k=2\), ...").

## Setup checklist (every experiment must answer)

1. Which mode of the system runs (e.g., fixed vs. feedback admission), and is each optional component live, disabled, or replaced by labels? Is the data end-to-end serving, an engine run on traces, an offline component test, or a microbenchmark?
2. Which baseline configuration (CPU-matched vs. best recall) and why it is the right one for this comparison?
3. Workload rates, thread/worker counts, duration; is this a separate run from the main comparison (e.g., 30-minute staged runs, a four-hour stress run)?
4. For workload changes: what changes, when, at what rate, on which data (which queries, which vectors deleted)?
5. Mean over how many seeds vs. single run?

## Consistency sweep (where errors actually happened)

- **After any table edit, grep the text for its old numbers**: section leads, paragraph text, Discussion, abstract/intro, appendix. (An updated P99 left a stale range in the text; a new default contradicted a sentence about a pinned setting.)
- **Never mix seed means and single runs in one comparison.** A default row replaced by a three-seed mean next to old single-run sweep rows made a sweep non-monotone; drop the rows, rerun, or use the sweep's own default.
- **Discussion and limitations follow the evaluation**: when a workload-change result is rewritten, update the Discussion sentence that cites it.

## Appendix

**1. Decide how it is read first.** At VLDB the appendix is a separate file and must not reference the main paper: no `xr`/`\externaldocument`, no `\ref{M-...}`, no "main paper", "main Table/Section/Figure". Name a main-text experiment in words ("the five-hour comparison"); internal appendix refs are fine. The main paper does not cite the appendix either (unless the user says so).

**2. Self-contained definitions.**
- An opening paragraph gives the defaults: workload rates, workers/threads, the system's default mode (e.g., fixed admission and its allowance), what each baseline is (e.g., "NGFix represents periodic repair"), every metric with its unit, and the CI vs. single-run convention. The roadmap names appendix sections by topic, not by main sections.
- Restate each mechanism in one or two sentences before its first use: scoring formula, cleanup and what "used" means, grouped vs. node-level repair, feedback rules, model-free ranking, symbols such as $\psi$, $\omega$, $B_r$, $K_r$.
- Check: list every term in table headers, row names, and labels like "Rule 2"; each must be defined inside the appendix. A sentence that only makes sense with the main paper open ("as on LAION-10M" when that figure is not in the appendix) is a hidden reference.

**3. No duplication, but every paragraph still has a claim.** Open with a qualitative claim ("Predicted priority selects nearly as well as exact priority"); leave the exact numbers in the table instead of repeating main-text numbers. Removing a main-text pointer ("Table X lists the runs behind main Section Y") usually leaves a paragraph with no claim; add one.

**4. Term sweep across main text, appendix, table headers, and row names.** One name per parameter or concept (beam width / search width / Width / search budget -> efSearch; phase -> round; Pair-wise -> Node-level; Saved-only / Saved only; "100 repairs" vs. "100 queries / epoch" -> "100 targets / epoch"). Propagate to the main text when the user agrees.

**5. Table hygiene.** Units for every header ($\Delta$Average in ms) and definitions for abbreviations (NDC); fix typos ("Racall", "Threshold."); thousands separators; row names that say which policy they belong to; related columns adjacent (move a non-recall column out of the middle of recall columns); captions that do not repeat the text or the global conventions ("one run"); no explanatory parentheses in cells ("(reference)"). After edits, check overfull boxes; shorten row or header names before shrinking fonts.

**5a. Absolute values and changes in one table.** When a table must show both a state's absolute value and its change from a reference row, give each state two rows: the absolute values, then a smaller-font row labeled in the row itself ("\quad vs.\ Before") with percentages ("+39\%"). Define a small-font macro for the change rows (`\newcommand{\rel}[1]{{\footnotesize #1}}`). Do not use a $\Delta$ row explained in the caption: readers skip captions, and $\Delta$ in ms next to a multiplier in the text reads as two different quantities. The text may keep multiples ("reaches 2.2x its pre-repair level") as long as they equal the table's percentages. When columns are percentiles, check that the change pattern is plausible before publishing (a larger average change than P99 change needs the absolute values shown).

**6. Outsider pass, appendix additions** to the setup checklist: Is this word defined in the appendix? Where does this parameter come from ("12M-node T2I-10M" needs "after insertions")? Which configuration does this row belong to? Are these two names the same thing? Does this sentence need the main paper to make sense?

**7. Defensive sentences.** Delete sentences that expose weaknesses a reader would not ask about ("split over samples rather than query IDs", "timing repetitions, not seeds", "the program accepts no ground truth") as long as the remaining text stays true.

**8. Figures.** Legends use the paper's names (dataset abbreviations, "write share 5\%"); fix the plotting notebook rather than explaining an old legend name in the caption. Ask whether the user regenerates figures themselves.
