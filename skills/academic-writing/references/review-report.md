# Review report format

Use for Review mode on a section or a full paper. Quote the exact sentence for every finding and give a drop-in replacement; no generic advice.

1. **Executive summary.** Three to five sentences on the one or two most serious problems for persuasiveness and structure. Each must appear with an ID in item 2.
2. **Logic and evidence gaps.** One entry per problem: location and quote -> analysis -> concrete fix. IDs L1, L2, ...; grouped by severity A (fatal), B (important), C (minor) as defined in [semantic fidelity](semantic-fidelity.md), largest effect first within a group. Numerical mismatches are graded by their effect on the conclusion.
3. **Convention violations** (see [conventions](conventions.md)): acronyms not defined at first use; external work without a first-mention citation; headings with abbreviations as "old heading -> new heading"; build-level errors (see [LaTeX](latex.md)) as a table "location | problem | fix".
4. **Paragraph restructuring.** For each paragraph with a buried lead, excess background, or no lead-support-close shape: name the defect, then give a rewrite in lead -> support -> close order that removes 20-30% of the words. State the word counts of original and rewrite and the cut ratio. A cut outside 20-30% is allowed when a logic fix needs added qualifiers, conditions, or sources, or when the original repeats heavily; give a one-sentence reason tied to an L-number. Never drop a needed condition or evidence to hit the ratio. Numbers in the rewrite match the original; a number taken from elsewhere in the paper (e.g., an online result replacing an oracle result) names its source.
5. **Register and word choice.** One sentence stating the scope read (e.g., abstract, body, appendix, captions), then a table "location | original | problem type | academic replacement"; merge repeated words into one row listing all locations.

When the user writes Chinese, the report prose is Chinese; quotes and replacements stay in English. User rules still apply: no rewrite is applied to files without confirmation.
