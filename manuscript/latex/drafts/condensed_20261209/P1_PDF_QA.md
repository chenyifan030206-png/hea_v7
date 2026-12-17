# P1 PDF QA

Both outputs built from manuscript/latex with latexmk -cd- -xelatex,
independent jobnames and the shared draft build/review_p1_20261210 output
directory. Build SI first; the main preamble reads its AUX for Fig. S1.
The source-directory formal PDF and its build state were not used as outputs.

| Measure | Existing formal PDF / source | P1 main | P1 SI |
|---|---:|---:|---:|
| Physical pages | 30 | 29 | 7 |
| Figures | 13 | 13 | 1 |
| Tables | 5 | 3 | 13 |
| Numbered equations | 18 | 18 | 23 |
| Bibliography entries printed | 87 | 83 | 0 |

Main-only reduction reflects the approved Word content, one table merge and
one composition table removal. Four citations disappeared with superseded
prose; no BibTeX database entries changed. The main equation count is
unchanged because the approved condensed 3.3/3.4 source was not located.

Rendered and visually inspected all 29 main pages and all 7 SI pages.
Main page 1 title, affiliations, a/b/star, correspondence and email render;
Abstract V4 is intact. The six-column Table 1 is fully visible on p. 3.
Main Fig. 1–13 occur on pp. 3, 4, 5, 8, 9, 10, 12, 13, 14, 16, 18, 20, 23.
SI Fig. S1 is on S4. Page, section, formula and table numbering use the SI
prefix. Figures, captions, references and final Conclusions are present.
Final logs: no unresolved references, duplicate labels, lost glyphs,
missing graphics, fatal errors or overfull boxes; main has 20 existing-style
underfull notices and an xeCJK family warning, SI has none of those box notices.

P1_PROTECTED_ARTIFACTS_CHECK.csv verifies 428 SHA-256 matches after the build.
Formal PDF SHA-256 is
1faec8b7ea55964b114e6ef741fd1b08abaa27f1c59f34ac52a2dbf90f8542fa.
All PDF, image previews and raw build logs are kept in the local build path.
