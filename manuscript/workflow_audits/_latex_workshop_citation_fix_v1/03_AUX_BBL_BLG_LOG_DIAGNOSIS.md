# 03_AUX_BBL_BLG_LOG_DIAGNOSIS.md — Auxiliary File State

## main_elsevier.aux

| Check | Result |
|---|---|
| Contains `\citation{...}` lines? | YES — all 18 keys present |
| Contains `\bibdata{bib/references}`? | YES — correct path |
| Contains `\bibcite{...}` resolved entries? | YES — all 18 keys resolved with numbers |
| Contains `\bibstyle{elsarticle-num}`? | YES |

The `.aux` file is from a successful xelatex→bibtex→xelatex build. It has full citation resolution.

## main_elsevier.bbl

| Check | Result |
|---|---|
| File exists? | YES |
| Contains `\begin{thebibliography}{10}`? | YES |
| All 18 `\bibitem{...}` entries present? | YES |
| DOI links present? | YES |
| Entries are well-formed? | YES |

The `.bbl` file is complete and correct.

## main_elsevier.blg

| Check | Result |
|---|---|
| File exists? | NO |

No `.blg` file for the default jobname. This means either:
- BibTeX was never run for the default jobname by LaTeX Workshop (most likely)
- Or the `.blg` was cleaned/deleted

## main_elsevier.log

| Check | Result |
|---|---|
| Compiler | XeTeX (from previous successful manual build) |
| Fatal errors? | None observed |
| Undefined citation warnings? | None after bibtex pass |

## Diagnosis

The auxiliary files (.aux, .bbl) are correct and complete — they contain resolved citations from a previous successful build. 

**However, when LaTeX Workshop runs `latexmk -pdf`, it:**
1. Uses pdflatex instead of xelatex (because of `-pdf` flag)
2. pdflatex fails on `xeCJK` / `\setCJKmainfont{SimSun}` — produces broken `.aux` or incomplete PDF
3. Even if pdflatex partially succeeds, the resulting `.aux` may differ from the xelatex-generated one
4. LaTeX Workshop may not run bibtex at all (its recipe is single-tool `latexmk`)
5. Net result: `[?]` citations in PDF

**Fix confirmed:** Replace LaTeX Workshop recipe with proper xelatex→bibtex→xelatex→xelatex chain.
