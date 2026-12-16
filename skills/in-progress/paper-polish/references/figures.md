# Figure checklist

Regenerate every figure from raw data through the plotting scripts. Never scale or decorate existing raster images.

## Style

- Take the restraint of Nature and Science figure guidance, not their templates: no long titles, heavy borders, gridlines, shadows, decoration, or repeated legends.
- One sans-serif family throughout; final printed font size readable at the paper's actual insert width.
- Multi-panel figures: consistent bold lowercase panel letters.
- Colorblind-safe palette; line style, marker shape, or hatching keeps series distinguishable in grayscale.
- Consistent axis names, units, significant digits, line widths, and marker sizes.

## Content

- Add information only where the data support it: reference values, sample size, ratios, distributions, raw versus corrected results. Never add error bars, significance markers, or statistics without a basis.
- Use direct labels and zoomed insets for key peaks, outliers, and fit detail.
- No overlap among legends, ticks, annotations, and insets. Check at final insertion size.
- Figure text and annotations must match the CSV the script wrote, and the captions, tables, and prose must match the same numbers.

## Output

- Vector PDF and 300 dpi PNG from the same script run.
- Fonts embedded, math symbols render correctly.
- Keep the project's reproducible output paths; do not change raw data or raw audio.
- Consulting Nature's figure guide or SciencePlots for style is fine, but do not cite them or add unrelated references.
