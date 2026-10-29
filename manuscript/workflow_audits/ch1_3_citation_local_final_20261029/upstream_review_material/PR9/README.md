# Chapters 1–3 reference reuse, numeric order and PDF review

Audit date: 2026-10-29. Parent: PR #8 at commit 3e94842e967cd1ff7db16c40cdf64fadb50e9e0e (which itself stacks on PR #7).

**Implemented in GitHub source:** A truly independent original npj Computational Materials 2022 Giles paper replaces a later redundant Wen 2019 citation in Chapter2; an HEA data-processing review by Zhao et al. 2025 replaces the repeated Alvi 2025 citation in Chapter3. Giles entry formerly contained false authors and is corrected; Zhao entry added. No Chapter1 text, figures, tables, experiment data, model data or PDF binary was touched.

**Author's actual formal PDF:** The earlier Windows formal PDF is distinct; it contains `[12,10]`, `[16,14]`, and repeated `[11]`, `[14]`, `[18]`, `[22]`. It is **not the current GitHub section source**. The local editable formal TeX has NOT been supplied to this environment, so actual local formal manuscript was not overwritten. See `FORMAL_PDF_LOCAL_APPLY.md` and source-specific matrix.

Read these files in order:
1. `PDF_AND_CITATION_QA.md` — direct review of the archived formal/remote PDF renderings, source claims and audit grades.
2. `PREDICTED_CITATION_ORDER_FROM_SOURCE.csv` — every first-used citation key in the revised GitHub source: 29 unique keys, expected [1] through [29] without inversion. Predictions only until BibTeX compile.
3. `TWO_PDF_VERSIONS_REUSE_AND_REPLACEMENT_MATRIX.csv` — each repeated number, argument, correct/alternative paper and local scope.
4. `FORMAL_PDF_LOCAL_APPLY.md` — exact Codex instructions to reconcile the distinct Windows formal first-three-chapter source with high-quality newly sourced evidence.
5. `PROPOSED_FORMAL_NEW_SOURCES.bib` — verified candidate papers for LOCAL formal only; not automatically included in active project bibliography.

Preserve bibliography conventions: `elsarticle-num`, numbered by first appearance. Genuine repeated citations correctly reuse the old number, and group entries appear in increasing numeric order. The user requests new literature for later distinct claims, so prefer original well-matched evidence over recycling a single review. A citation change that misattributes a precise experimental observation is NOT allowed.

Compilation and PDF visuals: archived PR7 20-page PDFs were examined via their committed page PNGs and extracted text/bbl. The current new review branch has NOT been compiled or rendered. Any local formal integration must run full XeLaTeX/BibTeX passes and inspect every changed page plus reference numbers. GitHub LFS PDF pointer is not proof that modified source has an updated rendered PDF.
