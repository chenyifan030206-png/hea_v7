# Section 3 Render QA

Date: 2026-06-15

Rendered pages:
- `pdf_pages/section3_page-04.png`
- `pdf_pages/section3_page-05.png`
- `pdf_pages/section3_page-06.png`
- `pdf_pages/section3_page-07.png`
- `pdf_pages/section3_page-08.png`
- `pdf_pages/section3_page-09.png`

## Findings

Section 3 start:
- Section 3 starts in the right column after the Section 2 text flow.
- No blank page or explicit break was observed.

Section 3.1:
- Title, subsection heading and Chinese text render normally.

Table 1:
- `tab:task_releases` renders as a full-width table.
- Table rows and escaped percent sign render correctly.

Fig.2:
- Fig.2 renders normally through the active wrapper.
- Caption remains aligned with the descriptor-feature content.

Section 3.2 equations:
- Spearman pruning equation renders in-column.
- No equation overflow was observed.

Section 3.3:
- Selection score, seed stability, \(R^2\), PR-AUC and micro-PR-AUC equations render normally.
- The micro-PR-AUC precision/recall equation does not exceed the column.

Fig.3:
- Fig.3 renders normally.
- The phase-risk panel remains the micro-PR-AUC updated version from the previous Fig.3 task.
- Fig.3 was not regenerated in this task.

Table 2:
- `tab:frozen_surrogate_models` renders normally below Fig.3.

Section 3.4:
- Pareto and profile text render normally.
- Inline math symbols and at.\% expressions render correctly.

Section 3.5:
- Section 3.5 remains a placeholder.
- No real laser-cladding processing parameters or experimental results were introduced.
- The placeholder is visually readable; the small overfull hbox warning does not produce visible column overflow.

Section 4 transition:
- Section 4 starts in the right column on the same rendered page after Section 3.5.
- No abnormal blank area or float overlap was observed.

