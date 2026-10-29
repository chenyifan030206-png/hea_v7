# Audit of physical PDF reference order and duplicate-use replacements

Date 2026-10-29. Source lineage: PR #7 compiled baseline (commit 23141552ddb8424596dc549f417fad95ca05ec5a), PR #8 DOI corrections (head 3e94842e967cd1ff7db16c40cdf64fadb50e9e0e), this review branch.

## What was physically reviewed
- Actual compiled PDF page raster images from `manuscript/workflow_audits/s41_final_integration_20261028/pdf_remote/page-03.png` through `page-09.png` (Introduction and Sections 2–3), and `pdf_formal` counterpart; corresponding `remote_PDF_EXTRACTED.txt`, `formal_PDF_EXTRACTED.txt`, `.bbl` and `.aux`, all saved by Codex's previous run. The GitHub `main_elsevier.pdf` is an LFS pointer for 65,601,533-byte binary; the binary was NOT directly mounted in this audit. The archived commit-pinned rendered pages and extracted PDF text were used instead. Never imply a new full PDF compilation was performed.
- Crucial version distinction: REMOTE-GitHub snapshot and more recent local Windows FORMAL snapshot have different Introduction and Chapter2 content. Formal PDF is the source of author's example `[12,10]` and `[16,14]`.

## Confirmed old PDF anomalies
- Formal Introduction: `[12,10]` is descending within one group; later `[11]` repeats Kaspar after a higher first-use number; laser paragraph contains `[16,14]` descending, repeated `[11]`, and `[14,17]`. Formal Framework reuses Wen `[18]` after `[22]` and Formal Methods reuses Alvi `[22]`.
- Remote PR7 PDF: Chapter2 reuses Wen `[14]` after introducing Alvi `[19]` and Chapter3 reuses Alvi `[19]` after `[20]`. This is normal Elsevier numeric reuse, but the author prefers DIFFERENT directly relevant support where appropriate.
- Elsevier numbered reference format: numbered by first appearance and listed in first-use order. Repeats keep the ORIGINAL number, and groups should be sorted in increasing order. Replacing true repeated citations solely to conceal old numbers is not mandatory publisher policy. See official https://www.elsevier.support/publishing/answer/how-should-i-prepare-the-references-in-my-manuscript.

## Implemented source changes on this branch (REMOTE GitHub source ONLY)
1. Chapter2 replaced second use of `Wen2019_HEAML` (previous Intro single-target hardening paper) with `Giles2022_RHEA`, DOI 10.1038/s41524-022-00926-0. The sentence now specifically says single-strength-target HEA screening. Giles et al., npj Computational Materials 8,235 (2022), is high-quality verified original and also provided as user PDF `s41524-022-00926-0.pdf`.
2. Chapter3 replaced repeated `Alvi2025_UncertaintyAwareHEA` for heterogeneous literature data with `Zhao2025_HEAMachineLearningReview`, DOI 10.1007/s44210-025-00055-5. Zhao, Zhang, Liaw and Yang, High Entropy Alloys & Materials 3 (2025), 41–100, directly discuss missing values, source data quality and ML pipeline. The earlier Alvi citation stays in Chapter2 for a different argument.
3. `references.bib`: corrected PREEXISTING `Giles2022_RHEA` entry with fake authors (Spencer L. Giles/Volker Deringer) to actual authors Stephen A. Giles, Debasis Sengupta, Scott R. Broderick, Krishna Rajan and added vol8/article235. Added properly grounded Zhao 2025 review. No other bibliographic keys or DOIs modified in this PR.

## First-use sequence re-audited (source-predicted, NOT newly rendered)
- Source-scan of all `\cite{...}` groups in PR8-based Chapters1–3 yields **29 unique first-used citation keys**, across 22 cite groups. Chapter1 references occupy predicted [1]–[18]; Chapter2 adds [19]–[21]; Chapter3 adds [22]–[29].
- Predicted groups, in source order: Ch1 `[1] [2] [3,4,5] [6,7] [8] [9,10] [11] [12] [13] [14] [15] [16] [17,18]`; Ch2 `[19] [20] [21]`; Ch3 `[22] [23] [24] [25] [26,27] [28,29]`.
- **0 ascending-order violations** within multi-key citation groups, **0 backward reference steps** in first three current GitHub chapters, **0 unresolved cite keys**, **0 duplicate DOI among those 29 citations**. Numeric numbers are predictions from source order using known `elsarticle-num` bibliography behavior; NEW XeLaTeX/BibTeX PDF rendering has NOT been run and actual numbers cannot be certified until compiled.
- This result concerns the active PR8 GitHub textual mainline, NOT the different local Windows formal source. The formal PDF local citation and paragraph replacement plan remains pending in `FORMAL_PDF_LOCAL_APPLY.md`.

## High quality new candidates for formal local PDF (do NOT misattribute facts)
- Wu Qi et al. J Alloys Compd 2022 DOI 10.1016/j.jallcom.2022.166751 (already in PR8 bibliography): AlTi codoping and L12/B2 competition.
- Zhuang et al. Applied Surface Science 2025 DOI 10.1016/j.apsusc.2025.163085: Ti-dependent laser-clad AlCoCrFeNiTi_x B2 phase morphology, not Kaspar 2023 exact result.
- Zhu et al. MSEA 2025 DOI 10.1016/j.msea.2024.147626: Al-sensitive columnar/equiaxed/cellular subgrains in L-DED AlxCoCrFeNi, different alloy condition.
- Mao et al. J Alloys Compd 2026 DOI 10.1016/j.jallcom.2026.186141: laser-power-driven columnar/equiaxed transition in FeCoNiAlTi DED, not original post-homogenization observation.
- New articles' key/DOI/source map is in `TWO_PDF_VERSIONS_REUSE_AND_REPLACEMENT_MATRIX.csv` and publisher-checked candidate Bib in `PROPOSED_FORMAL_NEW_SOURCES.bib`. These alternatives are NOT silently substituted in local formal source because that editable Windows source is not accessible to the GitHub connector.

## Remaining independent risks and protection
- If any original paper alone directly supports a particular precise measured observation (e.g. Kaspar's post-homogenization morphology), it must not be falsely attributed to another research group solely to eliminate an old citation number. Revise the sentence to match a different paper or keep a legitimate repeated reference, with reason.
- Full PDF recompile and physical page visual QA required once edited local formal `tex` is mounted; paper numbering may change globally. No changes to Chapter1 source, 4.1 manuscript, 3.4/3.5, raw data, frozen models/candidate scores, figures, tables or PDF binary in this PR.
