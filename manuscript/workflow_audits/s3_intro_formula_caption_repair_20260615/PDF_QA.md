# PDF QA

Rendered pages:
- `pdf_pages/repair_page-03.png`
- `pdf_pages/repair_page-04.png`
- `pdf_pages/repair_page-05.png`
- `pdf_pages/repair_page-06.png`
- `pdf_pages/repair_page-07.png`
- `pdf_pages/repair_page-08.png`
- `pdf_pages/repair_page-09.png`

Checks:
- Page 3: Introduction conflict block is removed. No `<<<<<<<`, `=======`, or `>>>>>>>` markers appear in the rendered Introduction.
- Page 7: S3.3 micro-PR-AUC equations render within the text column. Eq. micro-PR-AUC is split cleanly; micro precision and micro recall have separate equation numbers.
- Page 8: Fig.3 caption is manuscript-facing and no longer contains internal audit terminology. Phase-risk panel displays the micro-PR-AUC comparator values, including ovr-RF 0.924, ovr-ET 0.894, ovr-KNN 0.878, ovr-LogReg 0.791, ovr-LinSVC 0.777, and ovr-GNB 0.564.
- Page 8: Table 2 caption reads as a selected task-wise surrogate model summary, and the table no longer claims to list the full benchmark model space.
- Page 9: S3.5 remains a placeholder and Section 4 begins normally. No float overlap or missing figure/table behavior was observed.

Text extraction checks:
- No conflict markers in PDF text.
- No forbidden Fig.3 internal caption terms in PDF text.
- No phase-risk `macro average` wording in PDF text.
- `micro-averaged PR-AUC`, `micro-PR-AUC`, `Task-wise benchmark comparison for surrogate-model selection`, and `Selected task-wise surrogate models used for downstream evidence-line construction` appear in PDF text.

