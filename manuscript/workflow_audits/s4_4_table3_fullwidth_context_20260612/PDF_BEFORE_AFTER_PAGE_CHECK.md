# PDF Before/After Page Check

## Rendered Pages

Rendered from the rebuilt `manuscript/latex/main_elsevier.pdf` using `pdftoppm -png -r 160`.

Saved QA images:

- `qa_page-12.png`
- `qa_page-13.png`
- `qa_page-14.png`
- `qa_page-15.png`
- `qa_page-16.png`
- `qa_page-17.png`
- `qa_page-18.png`

## Relevant Visual QA

- Fig.8 page: Fig.8 remains placed before the candidate-space/Pareto/applicability/profile discussion. No redraw was performed.
- Page before Table 3: S4.4 prose still follows the requested order: Fig.8 landscape, applicability/Pareto/profile context, then Table 3 summary.
- Table 3 page: Table 3 spans the full two-column text width and no longer appears as a narrow single-column table at the top of the page.
- Table 3 readability: caption, header, body rows, nominal compositions, and table note are readable at the rendered resolution.
- Composition breaks: nominal compositions remain on single lines in the table body.
- Fig.9 page: Fig.9 remains near Table 3 and continues to carry only the T1--T5 evidence matrix role.
- Overlap check: Table 3 does not overlap Fig.9, prose, or references.
- Reference area: references begin after the S4.5--S4.7 placeholders; no float/reference overlap observed in the checked pages.

## Remaining Layout Notes

The final log reports 26 underfull hbox warnings and 2 overfull vbox warnings. The overfull vbox warnings are on a pre-existing float-only page before the Table 3 page. No overfull hbox warning was reported for the repaired Table 3.
