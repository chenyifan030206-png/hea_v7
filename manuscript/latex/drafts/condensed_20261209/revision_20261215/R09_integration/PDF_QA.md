# R09 integration and 400 DPI build

Status: `COMPLETE_400DPI_REVIEW`. This is a review build, not publication or scientific approval.

The source authority is Issue #73 and the R09 instruction at `dbe0d2de569372314154963e43c5b3a2b4df69d7`. The implementation uses A as the source baseline, B only for evidence context, and C for the full Results and SI SHAP text. Source identities are recorded in INPUT_MANIFEST.csv. C Results/SI SHAP blobs are 7e0c90f5d89e431fc14f1a51b898e4203a225fc1 / a42b5de80e4b2a56862516dc3ee347af27026e83. The unchanged R06 mechanism matches before technical B/C path and file-existence redirects. R04 to C 3.2/3.3 differences are recorded separately. Introduction, Conclusions, titles and other frontmatter are unchanged. Main Figure 1 appears once. Supplementary Data S1--S18 are untouched.

Local inputs relative to the author's `manuscript/latex/figures/`: Fig. 6 `fig6/fig6.png` (5308 x 4114); Fig. 7 `fig7/HEA_v7_Fig7_v2_review(1)/HEA_v7_Fig7_R04_v2/Fig7_composite_v2_800dpi.png` (5669 x 6267); B/C `sem/B/bcombo.png` and `sem/C/ccombo.png`. Checked full layouts, panel sequence and scales visually; no scientific image edits. SI uses the pinned old six-task composite (blob a94ef7d214159cd55293420a58a5001cc1795a7e), not either main composite. Source hashes are in IMAGE_400DPI_MANIFEST.csv.

## Build

From manuscript/latex, measure each entry with XeLaTeX `-no-pdf -interaction=nonstopmode -halt-on-error -output-directory=<build> -jobname=measure_<doc> "\def\Rmeasure{1}\input{<entry>}"`. `make_images.py` reads actual TeX boxes and uses Pillow LANCZOS for bitmaps, Poppler for the single vector PDF (Fig. 3), without enlargement or page rasterization. Generated graphicx mappings preserve measured display dimensions. `build-review.ps1` records the XeLaTeX/latexmk/BibTeX chain with main then SI, repeated until stable. Two cycles completed. Bootstrap missing xr labels resolved; final logs and all console passes are in the local build directory. Shared el­sarticle and CJK configuration unchanged; PDF fonts embedded (including SimSun), existing xeCJK default monospace-family warning once per document.

| Output | Pages | Bytes | Figures | Tables | References |
|---|---:|---:|---:|---:|---:|
| HEA_v7_review_400dpi.pdf | 19 | 34762485 | 13 | 3 | 49 |
| HEA_v7_SI_400dpi.pdf | 10 | 3518651 | 2 | 6 | 5 |

SHA-256 main: b32559a162da1ba91a4940d99c7afebf298687607838c4951026e7d949b11200.
SHA-256 SI: 4b7b50b0f8f54bd1d8ca7484f3fe7ac3545056dc8f309db2df1797d4965b4270.
V3 comparison: main 24 pages / 179415708 bytes, SI 6 pages / 4120154 bytes. No V3 regeneration. Not a comparative latency benchmark.

`pdfimages -list`: all 15 placed image objects report 400 x 400 ppi; 11 main and 1 SI alpha masks are auxiliaries, not additional science figures. `pdftotext`, AUX and `pdffonts` verify searchable text, labels and embedded fonts. Final errors, unresolved references or citations, duplicate labels, missing images/glyphs and overfull boxes: zero. 15 main underfull boxes, no SI underfull boxes. Main bibliography 49, SI bibliography 5, union 54. All are resolved in the existing unchanged library.

## Visual review

All 29 pages rendered at 144 DPI; QA contact sheets and full-page renders are local. Main pp1--6: frontmatter, chapter transition, Fig. 1--3, Tables 1--2 and equations (1)--(6). Pp7--11: Fig. 4--9, Table 3; figures float later than their first callouts, but retain order. Pp12--16: SEM/EDS D, B, C, A and Conclusions. Pp17--19: continuing references. SI pp1--6: S1--S3, six tables and original Spearman group; pp7--8: S4 and S5 formula/analysis transition; p9: legacy full SHAP composite; p10: phase discussion and references. No page rasterization, missing panels or obvious clipping/overlap.

## Remains open

- Four school references (He2022_FeCrNiMnAlCET, Cui2025_FeCoNiCrMoNanoEutectic, Cui2025_FeCoNiCrMoCET, Jie2026_TiNStrengthDuctility) lack approved placement in the pinned text. Jie2025 and Wang2026 are present. No forced citations.
- 8.09 percent vs percentage points, Fig. 4 phase-count grouping, Fig. 6 macro AP aggregation, Fig. 7/Data S12 LOESS/PCHIP and panel metadata, and EDS robust deviation/scan units remain provenance or author-review items, not corrected by inference.
- This is not a publisher-resolution or font-size certification. Final review PDFs and source package (which includes local B/C derivatives) stay local, not on GitHub.
