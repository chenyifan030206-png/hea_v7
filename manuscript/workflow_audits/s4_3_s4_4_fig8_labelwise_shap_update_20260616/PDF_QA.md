# PDF QA

Date: 2026-06-16

Checked output:

- `manuscript/latex/main_elsevier.pdf`
- Rendered pages saved under `pdf_pages/`.

Text QA:

- S4.3 contains the updated `context-conditioned strength-threshold response` wording.
- Phase-risk `Label-wise SHAP` wording remains present.
- S4.4 references Fig. 8(a) as the \(S_{1-4}\) response landscape.
- S4.4 references Fig. 8(b) as the Pareto rank overlay.
- S4.4 references Fig. 8(c) as the \(T_5\) applicability-boundary support landscape.
- Applicability-domain counts are described as coming from candidate registry and Table 3, not inferred from the map alone.
- Forbidden manuscript-facing terms were not found in PDF text: `best alloy`, `global optimum`, `AI-discovered alloy`, `dummy`, `greenleaf`, `protected`, `deconflicted`, `workflow audit`, `reordered`, `swapped`, `old panel`, `new panel`.

Visual QA:

- Fig. 8 page rendered correctly.
- Fig. 8 panel order in the PDF is: (a) \(S_{1-4}\) response landscape, (b) Pareto rank overlay, and (c) \(T_5\) applicability-boundary support.
- Fig. 8 caption matches the panel order.
- The S4.4 text follows the intended flow: response landscape, Pareto priority structure, applicability-boundary evidence, Table 3 / Fig. 9 validation-composition interpretation.
- Fig. 7 and Fig. 9 placements were not disturbed by this task.

Build status:

- Fatal errors: 0
- Undefined citations: 0
- Undefined references: 0
- Duplicate labels: 0
