# Writing conventions

## Acronyms
- Define every acronym at its first use in the body with the full form, e.g., "approximate nearest neighbor search (ANNS)". Universal ones (CPU, GPU, API, HTTP) need no definition.
- An acronym defined in the abstract is defined again at its first use in the body, and never re-expanded afterward.
- Drop an acronym used only once; write the full form instead.
- After definition, use the acronym consistently; do not alternate between full form and acronym.
- A table row label or caption is not a definition: an acronym first seen in a table ("Fresh AKNN") is defined at its first mention in the body text ("a fresh approximate $k$-nearest-neighbor (AKNN) search").
- Modifiers stay lowercase in running text ("fresh AKNN search"); only the first word of a table row or label is capitalized.

## First-mention citation
- Cite every prior method, model, dataset, benchmark, algorithm, or published finding at its first mention, in the same sentence. A bare system name (HNSW, DiskANN, LAION) without a citation at first mention is a violation, and so is a citation deferred to the second or third mention.
- Prior work referred to as a class is cited as a class ("dynamic indexes~\cite{a,b}"), not by singling out one paper as the only competitor.

## Headings without abbreviations
- Check every heading: `\section`, `\subsection`, `\subsubsection`, `\paragraph`, and run-in headings such as `\niparagraph{...}` or a leading `\textbf{...}`.
- Replace author shorthand ("Obs I" -> "Observation I"), field acronyms ("OOD", "ANNS", "kNN" -> "Out-of-Distribution", "Approximate Nearest Neighbor Search"), and symbols or variable names used as headings.
- Exceptions: universal acronyms (CPU, GPU, API) and the paper's own system name. Even then, a reader of the table of contents alone must understand the heading.
- If the full form makes the heading too long, rewrite the heading to state the same point; do not keep the abbreviation.
