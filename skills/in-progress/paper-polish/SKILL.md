---
name: paper-polish
description: "Bring a LaTeX paper project to a submittable state: tighten layout, regenerate figures from data, fix prose, compile, and page-check the PDF."
disable-model-invocation: true
---

# Paper Polish

Revise the paper project in the current directory **in place**. Do not stop at a list of suggestions or sample code: the deliverable is changed sources, regenerated figures, a rebuilt PDF, and a report.

Extra instructions from the user ("check only", "layout only", "figures only", a specific section) narrow the scope and win over anything below. When the user asks for a check with no edits, modify nothing and produce the report from what you find.

## Ground rules

- Keep the research question, method, core results, and required sections. Never swap the algorithm, edit data, or invent a conclusion.
- One source of truth for numbers: raw data, then the CSV the plotting script writes, then prose, captions, and tables. When they disagree, fix the later ones to match the script and data. If the script itself contradicts the data, or a claim is scientifically wrong, fix it and list the issue separately in the report.
- Never invent references, experiments, personal experience, or AI conversations.
- Aim for clear, compact, readable. Never shrink fonts, figures, or line spacing just to cut pages, and never delete results to shorten.
- Do not change raw audio or other experimental inputs.

## 1. Survey before editing

- Find the LaTeX root, the build command (XeLaTeX or latexmk), every plotting script, the data it reads, and the outputs it writes. Confirm the toolchain is installed and note its versions.
- Read the sources, scripts, and data before changing anything. Run the current build once to record a baseline.
- If the project is a git repository, leave unrelated working-tree changes alone.

## 2. Fix in dependency order

1. **Data and scripts first.** Run the analysis and plotting pipeline in its documented order to regenerate outputs. The CSV the script writes is the numeric benchmark for everything downstream.
2. **Figures.** Regenerate every figure from raw data through its script; never rescale or retouch existing bitmaps. Full rules in [references/figures.md](references/figures.md).
3. **LaTeX layout.** Page setup, spacing, floats, tables, captions. Full rules in [references/latex.md](references/latex.md).
4. **Prose.** Rewrite as a real science or maths lab report; keep the author's genuine student voice. Full rules in [references/language.md](references/language.md).

## 3. Verify, repair, repeat

- Rebuild with XeLaTeX or latexmk until cross-references settle. Run `python scripts/check_texlog.py <path-to-.log>` (from this skill's directory, or the full path to it) for errors, warnings by category, overfull boxes, unresolved references, and duplicate labels. Expect zero errors, zero unresolved references or citations, zero duplicate labels, and zero overfull boxes.
- Render every page to an image and inspect each one: figure sharpness, overlap inside figures, table breaks, caption placement, and blank gaps left by queued floats. Anything wrong sends you back to step 2. A clean compile is not a pass. The only acceptable blank space is the natural slack on the last page.
- Cross-check numbers explicitly across raw data, the script CSV, figure annotations, tables, captions, and prose. Do not assume they agree.
- Check font embedding in the final PDF (for example with `pdffonts`).
- Sync the root-level PDF, README, page count, figure and table counts, and reproduction steps with the rebuilt results.

## 4. Report

Follow [references/report.md](references/report.md) and write in the user's language.
