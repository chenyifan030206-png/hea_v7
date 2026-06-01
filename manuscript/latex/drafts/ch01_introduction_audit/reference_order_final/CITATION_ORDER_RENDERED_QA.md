# Citation Order Rendered QA

## Rendered Introduction citation sequence

PDF text extraction from `main_elsevier_reference_order_final.pdf` shows:

- P1: `[1]`, `[2]`, `[3, 4, 5]`
- P2: `[6, 7]`, `[8]`, `[9, 10]`
- P3: `[11]`, `[12]`, `[13]`
- P4: `[14]`, `[15]`, `[16]`
- P5: `[17, 18]`, `[3, 4, 5]`

## QA result

- no visible `?` citation markers
- no `[4,5,3]`-style disorder
- no cite-key reordering in `01_introduction.tex` was required
- citation clusters remain claim-specific
- no unrelated references were grouped to force numeric order

## Rendering notes

The Introduction source forms `L1$_2$` and `\(\gamma^\prime\)` render in extracted PDF text as L12 and gamma-prime style, with no visible citation-related corruption.

