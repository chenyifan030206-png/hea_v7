# HEA7-DBCA-1210 PDF QA

From the worktree's `manuscript/latex`, ran latexmk with `-cd- -xelatex -interaction=nonstopmode -file-line-error -halt-on-error` and separate output jobnames in `drafts/condensed_20261209/build/review_20261210/`. Main bibliography produced by BibTeX. SI initially built before main to expose the SI labels, then rebuilt against the actual latest main AUX; its cross-referenced Fig. S1 remained on S4. Full console and engine logs remain next to the two local PDFs. Original 30-page PDF not used as output.

| Build | Pages | Unresolved citations / refs | Duplicate labels | Missing glyphs / images | Fatal errors / overfull | Underfull hbox |
|---|---:|---:|---:|---:|---:|---:|
| Main | 24 | 0 / 0 | 0 | 0 / 0 | 0 / 0 | 17 |
| SI | 11 | 0 / 0 | 0 | 0 / 0 | 0 / 0 | 2 |

Main has one non-fatal xeCJK typewriter-family warning. Wrapper console also reports Perl locale fallback. No template, geometry, font scaling, crop, or margin change. B/C image approvals are not a build-pass criterion for local review.

| Main physical pages | Visual checks |
|---|---|
| 1–2 | Title/author block, two-region Abstract V4 and keywords; Intro, §2 and Methods transition. |
| 3–4 | Fig. 1/Table 1 and Fig. 2; subsection continuity, math and descriptor labels. |
| 5–7 | Fig. 3, Table 2 and core equations (1)–(18); no caption or formula cutoff. |
| 8–12 | Fig. 4–8, one figure on each of these pages. Captions complete, panels visible, little bottom text on large Fig. 4/6 pages but no blank pages. |
| 13–14 | Table 3 and Fig. 9 on p. 13; local experimental sequence continues normally. |
| 15–16 | Fig. 10 (D) and 11 (B), complete full-width montage and caption; scale marks visible at zoom. |
| 17–19 | C prose on p. 17, Fig. 12 (C) on p. 18, Fig. 13 (A) on p. 19. Initial batched render output p. 18 blank; independently rerendered p. 18 at 120 dpi and verified that the PDF contains the complete image/caption and continuous two-column text. |
| 20–24 | Chapter 4 ending and complete five conclusions on p. 20. References pp. 21–24, entries 1–75; no clipping. |

| SI physical pages | Visual checks |
|---|---|
| S1–S3 | S1 task/phase tables and added distribution statistics; S2 descriptor equations/tables readable; titles, numbering and breaks intact. |
| S4–S5 | Fig. S1 full-page panel layout, ongoing S2 evaluation equations and model settings. |
| S6–S7 | Feature and OOF tables, SHAP definitions; Fig. S2 and Table S10 complete; small figure labels read at zoom. |
| S8–S9 | Windows, AD, weight and penalty tables, sensitivity formulas and traceable ranks. |
| S10–S11 | S3.6 mapping, S4 mechanical table/three formulas and both EDS/descriptor tables, S4.4 and supplementary data index all visible. |

Mechanical layout review does not certify instrumentation, pixel-level microscopy registration or publication rights. See the execution and data-trace records for pending items.
