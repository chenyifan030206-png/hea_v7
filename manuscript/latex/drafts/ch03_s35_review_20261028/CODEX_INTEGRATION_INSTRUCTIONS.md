# Follow-on Codex task: integrate revised Section 3.5 after author textual approval

Read the project \`AGENTS.md\`, latest \`manuscript/PROJECT_HANDOFF_LOG.md\`, both HEA manuscript writer/literature audit skills, \`low_ai_academic_style.md\`, \`methods_quantitative_reproducibility_standard.md\`, and \`CODEX_SECTION_DRAFTING_PROTOCOL.md\` first.

Review branch: \`review/s35-polish-20261028\` (based on unmerged PR #1 head). User-facing revised draft: \`manuscript/latex/drafts/ch03_s35_review_20261028/SECTION_3_5_REVISED_DRAFT.tex\`. Audit: \`manuscript/latex/drafts/ch03_s35_review_20261028/REVIEW_AND_SOURCE_QA.md\`.

The source of the previous polished Section 3.5 is the 21-page formal P08 PDF extracted as \`manuscript/workflow_audits/s34_final_integration_20261028/formal_PDF_EXTRACTED.txt\`; the older GitHub active 3.5 is a placeholder. Before merging any new 3.5, try to obtain the local formal 3.5 \`.tex\` and original lab instrument/experimental source records. Do not overwrite the formal-local version with a reconstructed PDF text without diffing.

Required QA: four nominal compositions; plate geometry; power/speed/line energy; XRD, metallography, SEM/EDS, HV0.2, tensile and fracture metadata; identify every missing reproducibility parameter. **Resolve hardness count discrepancy**: A n=20, B n=10 in archived 2026-07-20 CSV, while prior formal text said 10 for every alloy. Verify C/D from originals before writing a universal count.

Produce a minimal diff inside Section 3.5 only; preserve Section 3.4 equations and Table 3; create Table 4 using booktabs and automatic label; use four A-D only; no coherent nanoprecipitation or synthetic experiments; compile latex and visually inspect table floats, Chinese line breaks, symbols, labels and citations; update auditable source map and handoff. No frozen asset changes. PR #1 must not be silently merged or overwritten. 
