# Main Build QA

## Build Result

`main_elsevier.pdf` generated successfully from `main_elsevier.tex`.

## Citation QA

- Undefined citation warnings: none in final `main_elsevier.log`.
- BibTeX missing database entries: none in `main_elsevier.blg`.
- Duplicate-key warnings: none detected in `main_elsevier.blg`.
- Visible citation question marks in extracted PDF text: none detected.
- Introduction citation sequence in PDF text: ordered as `[1]`, `[2]`, `[3, 4, 5]`, `[6, 7]`, `[8]`, `[9, 10]`, `[11]`, `[12]`, `[13]`, `[14]`, `[15]`, `[16]`, `[17, 18]`, `[3, 4, 5]`.

## Remaining Non-Citation Layout Issues

The final log still reports layout warnings:

- Chinese bold font fallback: `TU/SimSun(0)/b/n` unavailable, regular SimSun substituted.
- Overfull hboxes in placeholder sections/tables.
- Table 1 and Table 2 placeholders are too wide.

The extracted PDF text shows that the bibliography and later placeholder sections are visually/textually interleaved around the wide placeholder tables. This appears to be a layout/table-placeholder problem, not an undefined-citation problem.

## Recommended Follow-up

Before writing Section 2, clean the old placeholder tables and section placeholders, especially:

- `manuscript/latex/tables/table1_task_role_claim_boundary.tex`
- `manuscript/latex/tables/table2_cand_shortlist.tex`
- later section placeholders using old candidate-route wording.

