# Review report format

Use for Review mode on a section or a full paper. Quote the exact sentence for every finding and give a drop-in replacement; no generic advice.

1. **Executive summary.** Three to five sentences on the one or two most serious problems for persuasiveness and structure. Each must appear with an ID in item 2.
2. **Logic and evidence gaps.** One entry per problem: location and quote -> analysis -> concrete fix. IDs L1, L2, ...; grouped by severity A (fatal), B (important), C (minor) as defined in [semantic fidelity](semantic-fidelity.md), largest effect first within a group. Numerical mismatches are graded by their effect on the conclusion.
3. **Convention violations** (see [conventions](conventions.md)): acronyms not defined at first use; external work without a first-mention citation; headings with abbreviations as "old heading -> new heading"; build-level errors (see [LaTeX](latex.md)) as a table "location | problem | fix".
4. **Minimal repair plan.** For each actual defect, propose the smallest sufficient fix, with location, reason, exact original/new text, faithful Chinese translation of new text, evidence where relevant and scope level. Keep a clear paragraph unchanged. A paragraph restructure requires why local edits cannot fix it; do not impose a compression quota or mandatory paragraph skeleton. Report length impact; preserve all technical conditions, claims and evidence.
5. **Register and word choice.** One sentence stating the scope read (e.g., abstract, body, appendix, captions), then a table "location | original | problem type | academic replacement"; merge repeated words into one row listing all locations.

For revision tasks, include independent Reviewer original/candidate scores per unit, G1 insight/G2 argument/G3 lexical verdicts with rationale, issue IDs and acceptance status using `quality-rubric.md` and `multi-agent-workflow.md`. Pure Review mode reports findings without applying them. When the user writes Chinese, the report prose is Chinese; quotes and replacements stay in English. User rules still apply: no rewrite is applied to files without confirmation.
