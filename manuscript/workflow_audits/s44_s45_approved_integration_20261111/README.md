# S4.4-S4.5 author-approved formal integration

Date: 2026-11-11. Scope: engineering integration of the author's pasted, locked two-paragraph S4.4 ending and seven-paragraph S4.5 opening. No language rewriting or new mechanism discussion.

## Execution and deliverables

- Read current GitHub root/manuscript README and AGENTS on PR43 and PR46 branches, and the Chinese materials-writing Skill on `docs/cn-materials-writing-skill-20261111`. Exact commits and file hashes: `RULES_READ.csv`; retrieved rules: `live_rules/`.
- Local source is authoritative. Backups and original index/HEAD hashes are retained locally in `backups/` and `BASELINE.json`; source-preservation baseline and independent sparse worktree: `WORKTREE.json`.
- Changed official Results only in S4.4 ending/title and S4.5. Removed three superseded heatmap paragraphs and three pure placeholders. Preserved S4.1-S4.3 bytes, preceding S4.4 scientific paragraphs and Table5 bytes. All headings remain English; no third-level headings.
- Fig9 uses the author's actual latest 10654 x 6990 PNG, unchanged bytes, with (a) scores, (b) hardness, (c) tensile and (d) XRD. Wrapper now spans two columns; original figure label retained.
- Six independently identified references appended; existing Gerdt DOI/key reused. Original 122 BibTeX records retained; final database 128 records, 71 actually cited. No manual `.bbl` edits.
- Official XeLaTeX/latexmk/BibTeX build succeeded: 21 physical pages. Table5 and S4.5 begin on physical16; Fig9 is on physical17. Full page renders and two detail renders actually inspected.

See `FORMAL_SOURCE_CHANGES.diff`, `APPROVED_SECTION_4_5.tex`, `FINAL_CITATION_NUMBERS.csv`, `BUILD_QA.json`, `PDF_QA.md`, `CITATION_EVIDENCE_REVIEW.csv`, `SOURCE_TRACE_MAP.csv`, and `PROTECTED_ARTIFACT_CHECK.json`.

## Honest review boundaries

Author confirmation of current C/D hardness summaries does not close missing original ten-point/SD provenance. Citation identity is not full-text confirmation: Huang, Song and Lin remain abstract-level; Fan journal tables/abstract were inspected. Specific evidence limitations are preserved in `OPEN_ISSUES.md`. Author-approved prose is not silently changed to resolve those issues. Publication is an unmerged Draft for independent review, not final scientific acceptance.

No model training, SHAP recalculation, candidate screening, ranking updates, experimental source changes or figure redraw. No automatic merge.
