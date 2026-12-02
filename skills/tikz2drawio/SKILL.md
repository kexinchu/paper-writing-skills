---
name: tikz2drawio
description: Convert a TikZ figure (.tex with a tikzpicture, standalone or \input-ed by a paper) into a 1:1 draw.io (.drawio) diagram in which every line, arrow, node and box is a separate editable/movable cell, while embedding enough information that the drawio2tikz skill can convert it back to TikZ producing an identical PDF. Use when the user wants to edit a TikZ figure in draw.io / diagrams.net, or asks for "tikz to drawio".
---

# TikZ → draw.io (lossless, editable)

Core script (self-contained, Python ≥3.8 + pdflatex; numpy/Pillow optional for checks):
`~/.claude/skills/tikz2drawio/scripts/tikzdrawio.py` (identical copy in the `drawio2tikz` skill).

## How it works (why the round trip is exact)
1. The tikzpicture is split into top-level statements (`\draw…;`, `\node…;`, `\foreach…`, scopes …).
   Simple `\foreach` loops are unrolled so each iteration's shapes are addressable.
2. An instrumented copy is compiled **with the real document preamble** (fonts matter for node
   sizes). TeX hooks log every `\pgfusepath` soft path and every node's anchors; markers in the
   uncompressed PDF give resolved colours, widths, dash patterns and arrow tips. Geometry is
   exact (not estimated). The instrumented rendering is checked against the original; if loop
   unrolling changes anything it falls back to atomic loops automatically.
3. Each path / node becomes its own draw.io cell: rectangles & rounded boxes → vertices, circles
   → ellipses, polylines → edges with waypoints + arrowheads, curves → `stencil(...)` shapes,
   node text → HTML labels (LaTeX math → MathJax `\(..\)`, `\ref` resolved from the .aux,
   simple user macros expanded). Font family/size/colour follow the PDF.
4. The original statement sources + a snapshot of every exported cell are stored in the diagram's
   root data (`tdData`). Never strip it — drawio2tikz needs it for the byte-identical path.

## Steps
1. Locate the .tex. **Never modify the user's source file**; write outputs next to it or where asked.
2. Run:
   ```bash
   python3 ~/.claude/skills/tikz2drawio/scripts/tikzdrawio.py tikz2drawio FIG.tex FIG.drawio
   ```
   - The main document (for the preamble) is found automatically by following `\input/\include`
     chains upward; pass `--main paper/main.tex` or `--preamble pre.tex` if that fails
     (warning "no main document found"). A standalone file (`\documentclass` inside) needs nothing.
   - `--scale 2` (default): draw.io px per bp. 1 means 1px = 1pt-ish (small to edit).
   - `--keep DIR` keeps the probe build for debugging.
3. Always verify, and report the results to the user:
   ```bash
   T=~/.claude/skills/tikz2drawio/scripts/tikzdrawio.py
   python3 $T drawio2tikz FIG.drawio /tmp/rt.tex && cmp FIG.tex /tmp/rt.tex          # byte-identical
   python3 $T drawio2tikz FIG.drawio FIG_regen.tex --regen-all                         # stress test
   python3 $T verify FIG.tex FIG_regen.tex [--main main.tex]                          # PDF / pixel identity
   python3 $T render FIG.drawio preview.png --zoom 2                                    # visual check
   ```
   `verify` must compile both files with the same preamble, so put the regenerated file in the
   same directory as the original (relative `\input`s) and delete it afterwards.
   `--regen-all` rebuilds *every* statement from draw.io geometry; on supported figures it is
   pixel-identical at 600 dpi, which proves the draw.io cells match the TikZ 1:1.
   `render` is an offline approximation of draw.io (no MathJax: math shows as raw TeX there only);
   view the PNG to confirm layout.
4. Tell the user how to edit: open `FIG.drawio` in draw.io / diagrams.net (desktop, web, or the
   VS Code Draw.io extension), edit freely, save (compressed or not), then use `drawio2tikz`.
   Keep "Edit → Edit Data" of the background (root `tdData`) intact.

## Limitations to mention when relevant
- One tikzpicture per file (the first is converted).
- `\foreach` with options other than `count=`, or `\foreach … in \macro`, stays one statement
  (still editable cell-by-cell; edits regenerate the loop as explicit statements).
- `label=`/`pin=` nodes, `pic`s, shadings, patterns and clipping are only partially mapped;
  exotic node shapes are shown as rectangles (round trip is still exact while unedited).
- Arrowhead appearance in draw.io approximates TikZ tips (classic/block/open with matching size).
