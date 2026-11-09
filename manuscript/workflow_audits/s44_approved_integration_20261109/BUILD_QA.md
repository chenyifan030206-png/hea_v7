# Actual formal build QA

Executed in formal manuscript/latex: latexmk -xelatex -interaction=nonstopmode -file-line-error -halt-on-error main_elsevier.tex. Exit0; latexmk ran BibTeX and repeated XeLaTeX to convergence, then xdvipdfmx wrote the new actual PDF. No temporary jobname, no auxiliary cleanup, no PDF lock. No manually edited bbl. Complete compiler/BibTeX logs, aux, generated bbl and dependency fls copied into this audit.

PDF pages:20; SHA256:f4fdd98075548f8d8a04765cd83eab601371310c1d2036268fbc425b6fde683c;65 rendered references;122 entries in liveBib pool after4 additions. Six approved keys resolve to60,61,62,63,64,65 in given order; final paired citation64,65 ascending. No missing or duplicate DOI/key introduced. Original118Bib entries retained byte-for-byte as prefix.

Fatal0; undefinedcitations0; undefinedreferences0; duplicatelabels0; overfullhbox0; missingcharacters0. Underfullhbox17 (baseline20); overfullvbox2 (baseline2),5.6866pt on existingFig7float page. No unrelated layout edits. SimSun italic shape for new Chinese subsection title is unavailable and falls back to regular; glyphs display correctly. Existing xeCJK monospaced-family warning, Perl locale fallback and PDFdestination page1/page2 warnings also occurred; no missing figure or BibTeX parsing error. Duplicate PDF destinations are not duplicate LaTeX labels; no claim that all warnings vanished.

Pre-existing frontmatter placeholders and later4.5–4.7/Conclusions placeholders remain unchanged. Old PDF21 pages was not reused. NewPDF20pages because the4-row table and shorter approved4.4 replace the larger historical7VCsummary. No global font, margin, leading or float-spacing change.
