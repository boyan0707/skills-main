---
name: paper-polish
description: "Audit or revise a LaTeX paper within the author's scope, check claims against evidence, rebuild, and inspect every PDF page."
disable-model-invocation: true
---

# Paper Polish

## 1. Set the brief before editing

Identify the target requirements, available sources and two **independent** choices. Follow the user's explicit choices. Ask only when ambiguity would change the research or a required deliverable.

- **Manuscript**: `journal`, `course`, `mcm` or `preserve`. Infer from the template, rubric, contest rules or draft. With weak evidence, use `preserve`. Read [language.md](references/language.md) for what to keep. Target requirements override general style preferences.
- **Permission**: choose the narrowest scope that fits the request. A genre never grants permission to change the science. Respect narrower limits such as figures only or a single section throughout, including delivery.

| Permission | Allowed work |
| --- | --- |
| `audit` | Inspect and report only. Write nothing to the project. Use a disposable copy outside it for any builds, reruns or renders. |
| `layout` | Change presentation only. Keep wording, data, algorithms, results and interpretations intact. |
| `polish` (ordinary revision) | Edit prose, figures and layout in place. Preserve the research question, method, substantive results and conclusions. Flag scientific conflicts for the author. |
| `extend` | Only with explicit authorization, carry out the specified new research. Distinguish additions and independent calculations from the original work. |

Locate the root file, build command, template, scripts, inputs and generated outputs. Record tool versions and a baseline build where possible. Preserve unrelated edits and all original inputs, including raw audio. With only DOCX or PDF, auditing is possible but editing requires conversion or reconstruction. Establish that scope before proceeding. Without original code, label new calculations as independent.

## 2. Check the science before choosing figures or layout

Use [scientific-integrity.md](references/scientific-integrity.md) to trace the 3 to 5 central claims to evidence and limits. Resolve provenance before propagating numbers. Keep unresolved conflicts visible. Never invent data, references, personal experiences or AI exchanges.

## 3. Work within scope

For an audit, apply these as checks and return findings. For edits, change the actual sources, then regenerate the affected outputs.

1. Rerun the documented analysis where available. Verify inputs, units, rounding and repeated values across derivations, calculations, tables, plots, captions and prose.
2. Choose a consistent visual style before redrawing. Follow [figures.md](references/figures.md) for data-backed plots, original images and print checks.
3. Apply [language.md](references/language.md) to structure and prose. Keep required sections and qualifications.
4. Follow [latex.md](references/latex.md) for layout and the final build. Never cut results or sacrifice readability to fit a page count.

## 4. Verify and deliver

Check the compiler status, complete log and fresh PDF together. Confirm embedded fonts, render and inspect **every page**, and repeat affected checks after each fix. Recheck the values in the rendered paper.

For a full revision, deliver the updated sources, current PDF and a source archive tested in an empty directory. Follow [report.md](references/report.md) for packaging and the brief reply in the user's language. Lead with the finished PDF link and absolute path when produced. Mark missing checks as unverified.
