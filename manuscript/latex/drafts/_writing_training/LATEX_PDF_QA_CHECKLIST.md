# LaTeX PDF QA Checklist

Use this checklist after every section edit.

## A. Citation checks

- [ ] All citation keys exist in `references.bib`.
- [ ] No undefined citations remain after build.
- [ ] Citation order is visually correct in PDF.
- [ ] No `[4,5,3]`-style disorder.
- [ ] No missing spaces before citations.
- [ ] No citation cluster after every sentence.

## B. Typography and symbol checks

- [ ] No excessive English hyphenation caused by long method names.
- [ ] L1$_2$ displays correctly.
- [ ] \(\gamma^\prime\) or `$\gamma'$` displays correctly.
- [ ] Greek symbols and subscripts are formatted consistently.
- [ ] English technical terms do not dominate Chinese paragraphs.

## C. Manuscript-mainline checks

- [ ] No old CAND manuscript-facing terms.
- [ ] No REP-CAND manuscript-facing terms.
- [ ] No final innovation seal wording.
- [ ] Section titles match the final title map.
- [ ] Figure captions match VC mainline.
- [ ] Tables use VC labels, not old internal IDs.

## D. Layout checks

- [ ] No new severe overfull boxes caused by edited text.
- [ ] Underfull boxes are reviewed if they affect readability.
- [ ] Paragraph breaks look intentional in PDF.
- [ ] Long English strings do not split awkwardly across lines.

## E. File-scope checks

- [ ] Only the intended section file was modified.
- [ ] `references.bib` was not edited unless explicitly requested.
- [ ] Protected data, model, candidate, SHAP and figure artifacts were not modified.
- [ ] Build byproducts are expected and not confused with scientific artifact changes.

