# LaTeX-safe editing

Treat LaTeX as source code with prose spans. Read relevant macros and surrounding source before edits when available. Preserve commands, labels, citation keys, references, environments, mathematics, comments, escaped characters and bibliography entries unless explicitly authorized. Edit human-readable arguments only when understood; unknown macros are protected. Preserve custom spacing and formatting unless necessary. Never move citations in ways that change attribution. Do not reformat the entire file.

Before returning, inspect diff for changed math, numeric values, keys, macro names, delimiters, environment boundaries and unrelated edits. Check brace and environment balance with awareness of comments and verbatim; simple counts are not a parser. Use the project's existing build command only when available and appropriate, and report actual results. Do not install packages or invoke shell escape just to check prose. If no build was run, say so for file edits. Preserve Markdown code fences, links, math and identifiers analogously.

## Build-level errors
When the LaTeX source is available, check errors that show up in the PDF as "??", "[?]", or broken typesetting:
- Every `\cite{...}` key exists in the .bib file; every `\ref`, `\autoref`, `\cref` has a matching `\label`; an external-document reference (`xr`, `\externaldocument`) is actually used and has the right prefix.
- Math mode: `--` inside math renders as two minus signs, so write ranges as `2.2--4.8$\times$`, not `$2.2--4.8\times$`; check missing `$` and wrong sub/superscript scope.
- Leftover markup: `\todo`, author-comment macros, `\showcommentstrue`-type switches, empty required fields (artifact URL), notes about page limits.
- With only the PDF, say that this check is limited and report only visible "??", "[?]", and layout errors.
- Point a section reference to the subsection label, not a `\phantomsection` label placed mid-section for another purpose.

## Page limit and floats
Floats amplify small edits. Two added lines before a float-heavy section can push a section heading out of its column and reorder every table after it (observed: three added lines in the abstract moved the body 13 lines past the page limit). After any edit that overflows, compare heading and float positions before and after (`pdftotext -bbox`), test candidate cuts in a copy of the source, and report the measured result of each option. Cuts that only remove sentences the edit itself made redundant may be applied and listed separately; any other content cut is the user's decision.

**Zero-loss page-tightening priority.** When over the page limit by a few lines, apply layout fixes before cutting technical substance: (1) fix table font size and column widths that trigger `Underfull \vbox` float gaps; (2) merge fragmented short paragraphs; (3) trim orphan tail lines (1–3 words on a paragraph's last line, found via `pdftotext -layout` or bounding boxes); (4) only as a last resort cut evaluation substance or add negative `\vspace`. Report each proposal with the paragraph or float, the change, and the measured line saving. On a two-column first page, check whether the abstract and metadata leave a partial left column; the intro then starts in the right column.

## Venue submission check (PVLDB example)
Run before submission; report each item as pass/fail with its location.
- **Page limit & column balance**: PVLDB allows 12 pages excluding references; appendices count toward the limit, so a separate appendix goes to supplemental material. Check where the conclusion ends, where references start, and whether the final reference page is column-balanced.
- **Heading hierarchy**: use consistent two-level inline headings (e.g., `\noindent\textbf{}` and `\noindent\emph{}` for nested sub-items) instead of mixing `\paragraph{}` with ad-hoc spacing.
- **Supplemental material**: in a public archival repository; the availability URL (`\vldbavailabilityurl`) set, the TODO comments next to it removed. Suggest a DOI (e.g., Zenodo) for archival. PVLDB reviewing is single-blind, so authors/affiliations stay on page 1 and the repository need not be anonymized.
- **Comments switch** off (`\showcommentsfalse` or the template's equivalent) and its explanatory comment correct; no visible TODO, author comments, or non-English text in the PDF.
- **Bibliography**: 0 BibTeX warnings; conference entries have publisher and address, journal entries volume, number, and pages; DOIs where available; protect acronyms and proper nouns with braces (`{DiskANN}`, `{CXL}`, `{I/O}`); check whether cited arXiv preprints now have published venues; inspect long URLs for `Underfull \hbox`; verify `.bbl` matches `.bib`. Verify added fields against the publisher's page; mark unverified ones to the user.
- **Fonts**: no Type 3 fonts (`pdffonts`); matplotlib figures need `rcParams['pdf.fonttype'] = 42` when regenerated.
- **Accessibility**: every figure has `\Description{...}` if the template requires it.
- **Source hygiene** before any public upload (arXiv): remove commented-out old text, non-English comments, and unused `\externaldocument` lines.
- Letter paper, 0 overfull boxes, 0 undefined references, no references to the appendix from the main paper.
