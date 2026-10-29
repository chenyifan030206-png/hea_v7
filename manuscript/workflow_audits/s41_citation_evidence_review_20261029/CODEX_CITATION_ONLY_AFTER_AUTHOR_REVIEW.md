# Codex next step — implement ONLY approved 4.1 bibliography substitutions

Status: citation review complete but **no prose/BibTeX application authorized in this PR**. Start from Draft PR #16 commit `c74c82604679347733f3d3889764ed89720e223e` and preserve all newer local formal manuscript changes. Keep this review PR stacked, unmerged.

Read `README.md`, `AUDIT_REPORT_AND_CITATION_DECISIONS.md`, `CURRENT_SEVEN_CITATIONS_AUDIT.csv`, `NEW_PAPERS_BIB_PROPOSALS_UNAPPLIED.bib`, plus project writing/discovery/citation-evidence Skills before making a future branch.

Priority citations without full prose edits:
- Paragraph1: original `SmallDataMaterialsML2023,Alvi2025_UncertaintyAwareHEA` → proposed `SmallDataMaterialsML2023,Borg2020_MPEAPropertiesPhases` (Xu is a deliberate high-JIF review exception; alternate original-only route Borg alone).
- Paragraph3: original `CompositionHardnessHEA2023,Liu2025_MLCladdingStrengthDuctility` → proposed `CompositionHardnessHEA2023,Zhang2025_ElementalNumericHEA` conditional on verified official 2025 JIF of JAC; otherwise Zhang only. The external papers do not validate our YS/UTS/EL threshold counts or jointly trained multitask models.
- Paragraph4: original `Guo2025MLPhaseFramework,Wu2025GANPhasePrediction,B2AnalyticalParameterHEA2025` → proposed `He2025_BCCFCCDualPhaseRHEA,Zhao2024_InterpretablePhaseDescriptors`. The new papers support competing/mixed phases and experimentally checked class prediction; they do NOT establish true multi-label *record* cooccurrence, which is internal Fig4c only. Oñate may be added conditionally if JAC 2025 official JIF check passes and B2-specific evidence is needed.

Keep original author-approved five paragraphs verbatim, except cite command keys after separate author approval. Do not alter body science or change figures. Report as independent blockers: 4.1 Fig4a wrong overlapping task dedup; EL-good ±1 percentage point only 13/617, so '较充分' needs empirical definition; current '多目标任务学习' technically suggests joint task training, while models are independently trained. Do not hide those via added refs. Any minimal wording corrections require author authorization.

When approved: add only four verified BibTeX entries not present already (check DOI duplicates), replace only three cite groups, then locally compile XeLaTeX -> BibTeX -> XeLaTeX -> XeLaTeX, check actual citation order and PDF page/float. Verify no changes to 4.2–4.7, frozen models, data and all original experiments. Return full author-base text diff and one-to-one source proof. Keep PR draft/unmerged.
