# LaTeX layout and build checklist

## Layout at the intended page and column size

- Honor the required class, margins, typography and spacing. For an unspecified journal style, use black for titles, headings, body, equations, tables and running heads. Skip decorative banners, colored headings, conclusion cards and contents-page covers.
- Check paragraph, display, caption and float spacing (including `\textfloatsep`, `\intextsep` and `\floatsep`). Leave useful whitespace. Fix distracting gaps from queued floats without forcing every page to fill.
- Keep each float near its first mention with its caption. Choose placement from rendered pages, using options such as `[t]`, `[tb]`, `[htbp]` or a local `\FloatBarrier`. Avoid blanket `[H]`, `\newpage` or `\clearpage`.
- Prefer `booktabs` where allowed. Align decimals and units. Group or split long tables with repeated headers rather than shrinking the type.

## Check the final build

Use the project's documented engine and bibliography steps. For a final build, create a marker file immediately before compiling in a clean output directory. Capture the actual build status even if compilation fails. With multiple passes, stop on any failing step and rerun until citations and references settle.

Example in a disposable project copy, using a POSIX shell and the absolute path to this skill in `SKILL_DIR`:

```sh
mkdir build && touch build/start || exit 1
status=0
latexmk -xelatex -halt-on-error -outdir=build main.tex || status=$?
python "$SKILL_DIR/scripts/check_texlog.py" build/main.log \
  --build-exit-code "$status" --pdf build/main.pdf --since build/start
```

Adapt the paths and command to the project. The checker requires a complete output summary, a zero build status and log and PDF files newer than the marker in this example. It checks the PDF header only. Open and render the actual file before accepting it. Never reuse an earlier PDF as evidence of this build.

For a log-only audit, run `python "$SKILL_DIR/scripts/check_texlog.py" main.log`. This cannot establish the build status or PDF freshness. The default rejects errors, incomplete logs, missing glyphs, unresolved references or citations (including summaries), duplicate labels and overfull boxes. Review other warnings by category. Use `--all` to fail on any warning.

## Inspect every rendered page

- Confirm page count and font embedding (for example, with `pdfinfo` and `pdffonts`). Render every page and check for missing symbols, clipping, poor figure resolution, overlapping labels, table breaks, misplaced captions and float gaps.
- Read across column and page breaks. No float should interrupt a sentence or separate an equation from the definitions immediately following it.
- Rebuild and recheck after repairs. In audit mode, report the page and problem without editing.
