# Codex instruction — finalize author-approved Section 3.5

Repository: chenyifan030206-png/hea_v7
Branch: review/s35-polish-20261028 (based on unmerged Draft PR #1).
Author-approved subsection already entered in the branch's active manuscript source at:
manuscript/latex/sections/03_materials_methods.tex
Standalone exact text:
manuscript/latex/drafts/ch03_s35_review_20261028/SECTION_3_5_REVISED_DRAFT.tex
Provenance:
manuscript/latex/drafts/ch03_s35_review_20261028/REVIEW_AND_SOURCE_QA.md

1. First read AGENTS.md, current manuscript/PROJECT_HANDOFF_LOG.md, .agents/skills/hea_manuscript_writer/SKILL.md, local_skills/hea-v7-literature-writing-audit/SKILL.md, its references/low_ai_academic_style.md and references/methods_quantitative_reproducibility_standard.md, plus manuscript/latex/drafts/_writing_training/HEA_V7_TOP_JOURNAL_WRITING_RULEBOOK.md and CODEX_SECTION_DRAFTING_PROTOCOL.md.
2. Preserve user-approved Chinese Methods language and four A-D nominal alloys, as well as Section 3.4 exactly as integrated in PR #1.
3. The user now confirms cladding on 316L 200×200×5 mm, laser 1800 W and scan 5 mm/s, 3 layers and thickness ≥6 mm; dogbone tensile specimens made by wire cutting, thickness 1.5 mm, width 2 mm, speed 0.8 mm/min. Keep XRD Cu Kalpha 40 kV, 40 mA, 2theta 10–90 degrees, step approx 0.01945 degrees; OM/SEM etching HCl:HNO3 3:1, twice 30s; EDS orientations; HV0.2 and fracture SEM. Do not invent unprovided settings or reproduce omitted line energy unless requested.
4. Carefully compare with formal local Windows manuscript at C:/Users/user/Desktop/科研小论文/hea_v7/manuscript/latex/sections/03_materials_methods.tex. Formal version has other accepted improvements absent from the older original GitHub master. Synchronize only the latest author-approved changes within Section 3.5, not a wholesale replacement of formal local text.
5. Use booktabs three-line Table 4, English caption and automatic label tab:validation_alloy_compositions; check exact table order in compiled PDF. Do not hardcode manual table numbering.
6. Original experiment archive records A n=20 and B n=10 valid hardness indents, not '10 per alloy'. C/D valid count pending. Keep actual valid counts per alloy as written.
7. Compile xelatex > bibtex > xelatex > xelatex or latexmk -xelatex on the local formal manuscript; verify 3.4/3.5 text unaffected outside scope, labels/citations, PDF floats, XRD/inequality notation, Chinese line breaking and no new overfull boxes.
8. Source-check any available original laser, XRD, EDS and tensile instrument metadata; record still-missing fields in an audit only (laser spot, powder feed, gas flow, hatch/overlap, instrument models, tensile gauge length and replicate n). Do not insert invented parameters.
9. Leave GitHub PR #1 unmerged. Produce separate reviewable 3.5 PR (stacked on PR #1 if needed), full diff and source trace, update project handoff log. Protect models, datasets, frozen candidate scores/ranks, graphics and experimental originals. Report build results and commit/PR URL accurately.
