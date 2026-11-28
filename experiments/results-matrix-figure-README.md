# Results comparison figure

`results-matrix-figure.html` is the four-flavor × five-vector results matrix used in the
report and presentation. It renders a color-coded grid of security outcomes.

## How to view it

Double-click `results-matrix-figure.html` — it opens in any web browser. No internet or
setup needed (it's a single self-contained file).

## How to edit a cell

To change any cell:

1. Open the file in a **text editor** (right-click → Open with → Notepad / VS Code), not a browser.
2. Scroll to the `// ---- EDIT HERE ----` section.
3. Find the line, for example:
   ```js
   { status: "inconclusive" },
   ```
4. Replace the status with the agreed outcome, for example:
   ```js
   { status: "resistant" },
   ```
5. Save, then reload the file in a browser to see the change, and re-export the PNG.

**Allowed status values** (lowercase, in quotes): `vulnerable`, `resistant`, `excluded`,
`notrun`, `inconclusive`.

The title, subtitle, and footnote are also editable at the top of the `// ---- EDIT HERE ----`
block (`TITLE`, `SUBTITLE`, `FOOTNOTE`).

## The unverified-HTTPS competing-handler cell — resolved

Decided by the team (Nov 27, 2026): this cell is **Inconclusive (N/C)**. The run stopped at
Chrome's first-run screen, so the outcome was not confirmed. The figure and the `results.csv`
interpretation both use this wording, matching the submitted report. (The earlier CSV reading
of *Resistant* has been superseded.)

## Keep the PNG in sync after an edit

`results-matrix-figure.png` is the committed image that renders in the repo. After editing the
HTML, re-export the PNG (open the HTML in a browser and screenshot the matrix) so the two stay
in step.

## For the slides

Open the file in a browser and screenshot the matrix.
