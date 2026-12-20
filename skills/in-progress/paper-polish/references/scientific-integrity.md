# Scientific integrity checklist

## Trace the central claims

Before restructuring or redrawing, pick the 3 to 5 claims that carry the abstract and conclusions, or fewer if the paper has fewer. Keep a short working record for each. In an audit, keep it outside the project.

| Claim and observable | Evidence and exact location | Conditions and limits | Status |
| --- | --- | --- | --- |
| What was measured, computed or proved? | Equation and proof step, script and data row, or cited passage | Assumptions, domain, units, sampling and uncertainty | Verified, conflicting or unverified, with reason |

- Define the event and reference frame. For example, an axis reaching 90° to angular momentum does not establish a 180° body rotation.
- Separate observed examples from a general result. Test zero inputs, singular directions and boundary cases. Check that “unique”, “any” and “always” have proofs. A sampled grid can miss an exact direction.
- Read the cited passage for the actual claim, including qualifiers. If only the title or abstract is available, mark any unsupported detail unverified.

## Follow the evidence for this paper

- **Theory**: trace hypotheses through each critical step to the claimed domain. Record exclusions introduced by division, limits or approximations.
- **Simulation**: check governing equations, parameters, initial and boundary conditions, solver, tolerances, versions, event detection and convergence. Numerical agreement alone says nothing about measurement precision.
- **Experiment**: preserve original records, calibration and processing steps. Trace exclusions, transformations, sample sizes and uncertainty to the reported values.

Retain the original method. For example, a SciPy DOP853 run cannot reproduce a Simulink ode45 implementation just because a baseline agrees. With authorization to extend, present the independent calculation separately, including solver differences, error metrics and assumptions. Without it, flag the gap. Adding a theorem also requires explicit authorization.

## Reconcile results

1. Follow the documented pipeline from inputs to outputs. Identify shared intermediate results. Two checks on one trajectory verify post-processing only. State which calculations used genuinely independent inputs or methods.
2. Where practical, generate table rows, plots and repeated LaTeX values from one verified run. Keep units, percentage conversions, precision and rounding consistent. Compare the rendered abstract, body, figures, captions and tables with that run.
3. If sources disagree, record both values, locations and likely causes. Check versions, parameters, transformations and rounding before deciding. A CSV has no automatic priority. Correct a demonstrable transcription error only within scope. Leave unresolved or substantive changes to the author and report which claims they affect.
