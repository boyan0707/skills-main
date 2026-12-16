# LaTeX layout checklist

What "tight but readable" means for a course paper, and what counts as a clean build.

## Page and spacing

- Check margins, line spacing, paragraph spacing, display-math spacing, caption spacing, and float parameters (`\textfloatsep`, `\intextsep`, `\floatsep`, `\abovecaptionskip`). Tighten slightly; stay readable.
- If the course fixes the template's margins or font size, leave them alone.

## Floats and pages

- Do not apply `[H]`, `\newpage`, or `\clearpage` as a blanket fix. Pick float placement (`[t]`, `[tb]`, `[htbp]`, `\FloatBarrier`) from how the pages actually fill, so each figure or table sits near its first mention and its caption.
- No large blank gaps caused by queued floats, except the natural slack on the last page.
- Long tables: side by side, grouped, or split across pages with repeated headers (`longtable`). Never squeeze below readability.

## Tables

- `booktabs` style throughout: no vertical rules, no double rules.
- Consistent units and decimal places within and across tables; align numbers by decimal point.
- No duplication of what the prose already states. Move detail to the text or cut it.

## Captions

- State the panel content, symbols, and necessary experimental conditions. Keep detailed discussion in the prose, not the caption.
- Remove repetition across in-figure text, caption, and body.

## Build

- Run XeLaTeX or latexmk until cross-references stabilise.
- Zero errors, zero unresolved references or citations, zero duplicate labels, zero overfull boxes.
- Confirm fonts are embedded in the final PDF.
- Report counts from `scripts/check_texlog.py`, not from the build's exit code.
