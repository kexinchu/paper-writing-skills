---
name: drawio2tikz
description: Convert a draw.io (.drawio / diagrams.net) diagram back into TikZ. For diagrams produced by the tikz2drawio skill it reproduces the original TikZ byte-for-byte (identical PDF) and regenerates only the statements whose cells were edited, moved, added or deleted; plain draw.io files are converted generically. Use when the user edited a figure in draw.io and wants the TikZ/LaTeX back, or asks for "drawio to tikz".
---

# draw.io → TikZ (lossless for tikz2drawio diagrams)

Core script: `~/.claude/skills/drawio2tikz/scripts/tikzdrawio.py` (same file as in `tikz2drawio`).

## What happens to each TikZ statement
The diagram's root data (`tdData`, written by tikz2drawio) holds the original source of every
statement and a snapshot of every exported cell. Each statement is classified:
- **verbatim** – all its cells untouched → original source emitted unchanged
  (an unedited round trip is byte-identical ⇒ identical PDF).
- **shift** – all its cells moved by the same offset → original source wrapped in
  `\begin{scope}[shift={(dx,dy)}] … \end{scope}` (everything else identical).
- **regen** – a cell was edited (geometry, waypoints, colour, width, dash, arrows, text, font
  size, rotation, deletion) → regenerated with the *original TikZ options* plus overrides;
  untouched cells of that statement are re-emitted from their exact original geometry.
  Edge `shorten`s and arrow tips are preserved, so the PDF shows what draw.io shows.
- Statements that reference a moved/edited named node (e.g. `(model.east)`) are pinned to their
  drawn geometry so they do not silently follow (WYSIWYG).
- Cells added in draw.io become new `\node`/`\path` statements placed after the preceding cell's
  statement. Z-order changes (bring to front/back) reorder statements when safe.
- Dragging the whole diagram is ignored (not an edit). Compressed .drawio files are supported.

## Steps
1. **Never overwrite the user's original .tex unless explicitly asked.** Write to a new file
   (e.g. `FIG_from_drawio.tex`) and show the diff.
   ```bash
   T=~/.claude/skills/drawio2tikz/scripts/tikzdrawio.py
   python3 $T drawio2tikz FIG.drawio FIG_from_drawio.tex          # prints verbatim/shift/regen counts
   diff FIG.tex FIG_from_drawio.tex
   ```
   `--page N` selects a draw.io page (default 0).
2. Verify and report to the user:
   ```bash
   python3 $T verify FIG.tex FIG_from_drawio.tex [--main main.tex]   # IDENTICAL / PIXEL-IDENTICAL / DIFFERENT
   ```
   - No edits in draw.io ⇒ must print `IDENTICAL` (and `cmp` shows identical text).
   - With edits the PDF differs by design; render both and compare visually:
     `python3 $T render FIG.drawio dio.png --zoom 2` and `pdftoppm -r 288 -png` of the compiled
     TikZ (both at 4 px/bp when the drawio was made with the default `--scale 2`).
   Keep both files in the same directory (relative `\input`s) for `verify`; delete temporary copies.
3. Summarise which statements were regenerated (printed by the command) and any `note:` lines.

## Notes
- If the file was not produced by tikz2drawio (no `tdData`), conversion is generic
  (rectangles/ellipses/text/edges with colours, widths, dashes, arrows, rounding; 1px = 1bp,
  y flipped); it compiles with plain `tikz` + `arrows.meta`, but is not "lossless".
- Edited labels are converted HTML → LaTeX (`<b>`→`\textbf`, `<i>`→`\textit`, `<br>`→`\\`,
  `\(..\)`→`$..$`); untouched labels keep their original LaTeX exactly.
- For a quick fidelity check of a whole diagram: `drawio2tikz --regen-all` then `verify`.
