# PDF QA Report

## Rendered Pages

Rendered from `manuscript/latex/main_elsevier.pdf`:

- `pdf_pages/page-03.png`
- `pdf_pages/page-04.png`
- `pdf_pages/page-05.png`
- `pdf_pages/page-06.png`

## Section 2 QA

- Section 2 title displays normally as `2. Multi-objective collaborative screening framework`.
- `\label{sec:framework}` caused no duplicate-label warning.
- Citations render as numeric references.
- Terms including `T1--T4`, `T5`, `Fe--Co--Ni--Cr--Al--Ti`, and `role-defined validation compositions` render normally.
- No abnormal blank page, large unexpected whitespace, or overlap was observed around Section 2.

## Fig.1 QA

- Fig.1 wrapper was not modified.
- Fig.1 appears on the page immediately after the page where Section 2 starts.
- Fig.1 remains close to the first Section 2 reference.
- Fig.1 caption appears below the figure and remains consistent with the framework description in the text.
- No figure overlap or missing-figure behavior was observed.

## Section 2 / Fig.1 / Section 3 Pagination

- Section 2 starts on the next page after the Introduction, at the top of the left column.
- Section 3 begins later on the same page as Section 2, in the right column, after the Section 2 text ends.
- Fig.1 appears on the following page, before Section 3 continues.
- This is natural float and two-column pagination. No layout error was observed.

## Recommendation

No layout modification is recommended. Do not move Fig.1 or apply layout hacks unless a later final-layout pass explicitly requests float tuning.
