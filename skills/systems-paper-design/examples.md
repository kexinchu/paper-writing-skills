# Anonymized before/after

Fictional system ("Tidy") for an LSM-tree key-value store, continuing the examples in the abstract, intro, and analysis skills. All numbers are invented.

## Overview

Before (roadmap):
> Figure 3 shows the pipeline. Completed lookups pass through a bounded queue to scoring workers, which compute hotness and overlap. A coordinator admits the top ranges at each interval. Merge workers resume from cached blocks... Section 3.2 describes scoring, Section 3.3 merging, and Section 3.4 splitting.

After:
> Tidy compacts continuously and takes every compaction decision from the lookups it already serves. A completed lookup shows which ranges it touched and leaves their blocks in cache; later lookups show which merged files they still read. Tidy therefore decides which ranges to compact, how much to compact, and which outputs to keep while it serves.
>
> Figure 3 shows the four steps a range goes through. (1) **Select** (Challenge 1): ...; compaction thus goes where later lookups benefit (Section 3.2). (2) **Admit** (Challenge 2): ... (3) **Merge** (Challenge 2): ... (4) **Split** (Challenge 3): ...
>
> All four steps run in background threads; a lookup never waits for a whole merge, only for the swap of the file it is about to read (Section 3.5).

## Equation audit (excerpt)

| # | Equation | Use | Necessary? | Action |
|---|---|---|---|---|
| A | priority = overlap x hotness x weight | central | yes | display once, at the start |
| B | overlap_t(r; b0) = f_theta(x(r; b0)) | "a model predicts overlap" | no | words; drop f_theta, x, b0 |
| C | c_t(v), p_t(v) counters | implementation | no | one sentence |
| D | trend extrapolation, 3 lines | drift | no -> short inline formula | `w = clip(h + gamma*dh, 0, 1)` with each symbol explained |

Result: 7 displays -> 3; symbols 22 -> 14.

## Terminology table (excerpt)

| Concept | One term | Avoid |
|---|---|---|
| range admitted this interval | merge target | "target" for a file's destination block |
| lookup's in-memory list of blocks | probe list | "candidate" (used for ranges in the pool) |
| fraction of lookups that read a file | read rate | "net reads" |

## Figure fixes

- Panels colored blue/green/orange (green also = new files) -> gray panels; green only for new files, vermillion for hot keys, orange dashed for control signals.
- Caption "Red dots are hot keys, green boxes are merged files, ..." -> in-figure legend; caption: "Tidy overview. Steps 1-4 follow one range through compaction; each step addresses one challenge."
- Single-column algorithm figure drawn 11 cm wide rendered legend at 5.3 pt and left a 27 pt gap above the caption: switched `\resizebox{\linewidth}` -> `0.99\linewidth` (gap 15 pt), raised source fonts to 8-8.5 pt (rendered ~6.5 pt), shortened a colliding note.

## Outsider pass (excerpt)

- Blocks: "a split result set means compaction can help" lacked the reason -> added "...because the keys live in files the tree does not merge".
- Re-read: "examines candidates from shortest to longest" -> "in increasing key-range width".
- Understandable: priority definition, hotness example, fallback rule.
