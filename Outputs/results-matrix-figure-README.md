# Results comparison figure

The four-flavor × five-vector results matrix used in the report and presentation.
It renders a color-coded grid of security outcomes.

Three files go together:

- `results-matrix-figure.png` — the rendered image. This is what shows up in the repo
  view, in a README, and drops into the slides. (A `.html` file does NOT render on
  GitHub — it shows as code — so the PNG is the one people actually see.)
- `results-matrix-figure.html` — the editable source. Open it to change a cell.
- this README.

## How to view it

- Quick look: open `results-matrix-figure.png`.
- To edit: open `results-matrix-figure.html` in any web browser (no internet needed).

## How to edit a cell (e.g. the flagged one)

One cell — `unverifiedWeb × competing-handler routing` — is marked **Flagged (to confirm)**
pending a team decision. To change it, or any cell:

1. Open `results-matrix-figure.html` in a **text editor** (right-click → Open with →
   Notepad / VS Code), not a browser.
2. Scroll to the `// ---- EDIT HERE ----` section.
3. Find the line:
   ```js
   { status: "flagged", note: "to confirm" },
   ```
4. Replace it with the agreed outcome, for example:
   ```js
   { status: "resistant" },
   ```
5. Save, then reload the file in a browser to see the change.

**Allowed status values** (lowercase, in quotes): `vulnerable`, `resistant`, `excluded`,
`notrun`, `flagged`.

The title, subtitle, and footnote are also editable at the top of the `// ---- EDIT HERE ----`
block (`TITLE`, `SUBTITLE`, `FOOTNOTE`).

## Keep the PNG in sync after an edit

The PNG is a snapshot — it does NOT update automatically when the HTML changes. After
editing a cell, re-export the image: open the HTML in a browser and screenshot the
matrix (crop out this "how to edit" block), replacing `results-matrix-figure.png`.

## The flagged cell — what to decide

- The committed `results.csv` marks it **Resistant** (the link went to Chrome's first-run
  screen, so the competing app did not capture it).
- The submitted report hedged it as **N/C / not conclusive** (the run stopped at Chrome's
  setup screen, so the outcome wasn't fully confirmed).

Pick one and update the HTML (and re-export the PNG) to match the report.
