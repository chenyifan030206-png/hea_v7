# Introduction V2 PDF QA

## Build commands requested

Preferred sequence:

1. `xelatex -interaction=nonstopmode main_elsevier.tex`
2. `bibtex main_elsevier`
3. `xelatex -interaction=nonstopmode main_elsevier.tex`
4. `xelatex -interaction=nonstopmode main_elsevier.tex`

## QA targets

- no undefined citations;
- citation numbers visually ordered;
- no `[4,5,3]` disorder;
- spaces before citations;
- no excessive English hyphenation;
- L1$_2$ and \(\gamma^\prime\) render correctly;
- no forbidden terms in Introduction manuscript-facing text;
- Section 2 old-route residues reported only, not fixed.

## Build result

Because `main_elsevier.pdf` had previously been locked/open during compilation, the build was run with an alternate jobname:

1. `xelatex -interaction=nonstopmode -jobname=main_elsevier_intro_v2 main_elsevier.tex`
2. `bibtex main_elsevier_intro_v2`
3. `xelatex -interaction=nonstopmode -jobname=main_elsevier_intro_v2 main_elsevier.tex`
4. `xelatex -interaction=nonstopmode -jobname=main_elsevier_intro_v2 main_elsevier.tex`

Output:

- `manuscript/latex/main_elsevier_intro_v2.pdf`

## Citation QA

- Final build log showed no undefined citation warnings.
- Citation order in the rendered PDF text is visually ordered:
  - P1: `[1, 2, 3]`
  - P2: `[4, 5, 6]`
  - P3: `[7, 8, 9]`
  - P4: `[10, 11, 12]`
  - P5: `[13, 14, 15]`
  - P6: `[16, 17, 18]`
- No `[4,5,3]`-style disorder was observed.

## Layout QA

- No Introduction-specific overfull boxes were reported in the final log.
- Remaining overfull boxes were from existing Methods placeholder and table placeholder files.
- Bibliography underfull boxes remain due long English reference strings; not fixed in this task.
- `L1$_2$` and `\(\gamma^\prime\)` rendered as L12 / gamma-prime style in extracted PDF text; visual PDF inspection is still recommended for final typography.

## Forbidden-term QA

- No requested forbidden/internal term was found in `01_introduction.tex` manuscript-facing text.

## Whole-manuscript note

- `sections/02_collaborative_screening_framework.tex` did not contain old CAND / old-route terms in the source scan.
- The compiled PDF still contains old CAND placeholders outside Section 2, especially Table 2 and later placeholder section titles; these were reported only and not edited.
