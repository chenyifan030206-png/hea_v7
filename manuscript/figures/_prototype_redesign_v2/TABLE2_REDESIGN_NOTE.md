# Table 2 Redesign Note

Table 2 should be a LaTeX `booktabs` table rather than a PNG table figure.

Recommended table logic:

- Include CAND identifiers and nominal at.% composition in compact columns.
- Include CAND-center as a center reference composition if used in the manuscript logic.
- Use one concise manuscript role column, such as `high-priority validation`, `reserve / boundary`, or `center reference`.
- Avoid repeating long validation-status text in every row.
- State in the caption that listed values are nominal powder compositions and require EDS/EPMA confirmation after laser cladding.
- Keep score details, warning fields, and full candidate-pool ranking in Supplementary tables.

Suggested main columns:

1. Candidate
2. Fe
3. Co
4. Ni
5. Cr
6. Al
7. Ti
8. Manuscript role
9. Experimental use

This format keeps the main table editable, compact, journal-compatible, and less visually noisy than a rasterized table.
