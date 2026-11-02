# Section 4.1 — minimal citation correction and source-evidence audit

Base: Draft PR #17 head `55927864dca64b40015210510d07af8d60ed1ed3`, stacked on PR #16 and PR #12. Review date 2026-11-02. Authors' five-paragraph Section 4.1 remains intact; only three BibTeX citation groups and two short evidence/terminology phrases changed. No narrative reordering, statistical alteration, figure movement or 4.2–4.7 modification.

## Precisely applied modifications

| Location | Before | After | Source/necessity |
|---|---|---|---|
| Paragraph 1, data limits | `\cite{SmallDataMaterialsML2023,Alvi2025_UncertaintyAwareHEA}` | `\cite{SmallDataMaterialsML2023,Borg2020_MPEAPropertiesPhases}` | Alvi DOI already used Chapter2; Borg original Scientific Data literature dataset reports disparate/partially filled processing, microstructure and mechanical fields (L3, DOI 10.1038/s41597-020-00768-9) |
| Paragraph 3, measured property distribution | `\cite{CompositionHardnessHEA2023,Liu2025_MLCladdingStrengthDuctility}` | `\cite{CompositionHardnessHEA2023,Zhang2025_ElementalNumericHEA}` | Liu DOI already used Chapter1; Li JAC 2023 has direct regression + classification for HV; Zhang npj 2025 has L3 experimental phase classification and HV regression (DOI 10.1038/s41524-025-01560-2). Neither paper claims this work's independent YS/UTS/EL metrics |
| Paragraph 4, phase composition and competing phases | `\cite{Guo2025MLPhaseFramework,Wu2025GANPhasePrediction,B2AnalyticalParameterHEA2025}` | `\cite{He2025_BCCFCC_RHEA,Zhao2024DescriptorPhaseMap}` | He npj 2025 fulltext L3 shows BCC/FCC coexistence, separate model classification; Zhao J Mater Chem A 2024 publisher abstract L2 treats SS/IM and dual phases; do NOT imply their datasets are our nine-label co-occurrence registry |
| Paragraph 3, EL threshold density | `具有较充分的样本密度` | `仍有样本分布` | Existing source review confirmed 13 of 617 within ±1 percentage point of 27.5%; no standard supports 'adequate density'; retain only defensible presence |
| Paragraph 3, model terminology | `充分发挥多目标任务学习的优势` | `为后续多目标筛选提供依据` | Independent task-wise surrogates combined at decision stage, not verified jointly trained multi-task model |

## Full reference identity and claim-level evidence

1. **Xu et al. (2023)**, *npj Computational Materials* 9:42, DOI 10.1038/s41524-023-01000-z, Review (official Nature 2025 JIF13.1). Small data, imbalanced learning and materials source limitations; retained one high-quality methodological review exception. https://www.nature.com/articles/s41524-023-01000-z
2. **Borg et al. (2020)**, *Scientific Data* 7:430, DOI 10.1038/s41597-020-00768-9, original Data Descriptor (official Nature 2025 JIF7.2), PR14 C01 **L3**. Compiles diverse MPEA processing, chemistry, phases and mechanical observations with fields available only if published; direct support to Paragraph1. https://www.nature.com/articles/s41597-020-00768-9
3. **Li et al. (2023)**, *Journal of Alloys and Compounds* 967:171735, DOI 10.1016/j.jallcom.2023.171735, original published research; highlights explicitly mention hardness regression AND hardness classification. Publisher DOI/title verified, editorially retained for strongest direct claim fit. 2024 JCR JIF6.3 is cited by Wuhan University academic library; public third-party 2025 JIF values ~6.7, but an official publisher/Clarivate-named 2025 JIF certificate was not accessible: maintain `2025_JIF_OFFICIAL_PENDING`, do not claim official pass. https://www.sciencedirect.com/science/article/pii/S0925838823030384 ; https://topj.lib.whu.edu.cn/show.asp?cat=sci&id=10920
4. **Zhang et al. (2025)**, *npj Computational Materials* 11:75, DOI 10.1038/s41524-025-01560-2, original L3, official JIF13.1. Built numeric elemental descriptors; tested phase categories and HEA hardness regression, including experimental phase checks; no direct evidence of this work's actual YS/UTS/EL model quality. https://www.nature.com/articles/s41524-025-01560-2
5. **He et al. (2025)**, *npj Computational Materials* 11:105, DOI 10.1038/s41524-025-01597-3, original L3 (user PDF, PR14 C09), official JIF13.1; combined two binary phase classification tasks and validated BCC/FCC dual-solid solution alloys. Not proof of the current dataset's label chord counts or measured B2 in A–D. https://www.nature.com/articles/s41524-025-01597-3
6. **Zhao et al. (2024)**, *Journal of Materials Chemistry A* 12:2807–2819, DOI 10.1039/D3TA06402F, original paper with publisher-abstract L2, official RSC 2025 JIF9.2; interpretable descriptors compare single vs dual FCC/BCC and SS/IM phase categories. Not independently confirmed as fully multilabel phase-presence learning; no fabricated L3 claim. https://pubs.rsc.org/en/content/articlelanding/2024/ta/d3ta06402f ; https://www.rsc.org/publishing/journals/journal-of-materials-chemistry-a

## Existing citations reused without duplicate BibTeX entries

`He2025_BCCFCC_RHEA` and `Zhao2024DescriptorPhaseMap` already existed under these exact canonical keys in active `references.bib`, despite the earlier review's *new* proposal aliases (`He2025_BCCFCCDualPhaseRHEA` and `Zhao2024_InterpretablePhaseDescriptors`). Using existing keys avoids duplicate bibliography entries/numbering for the same DOI. Added **only two original publisher-verified bibliography entries**: `Borg2020_MPEAPropertiesPhases` and `Zhang2025_ElementalNumericHEA`. All unrelated 101 existing entries retain their previous bytes (aside from trailing newline normalization at append). 103 total BibTeX entries; globally zero duplicate keys, globally zero duplicate non-empty DOIs.

## Local scope/correctness checks

- Active Figure4 `\input{figures/fig4/fig4_data_task_role}` preserved exactly once.
- 4.1 has exactly 3 `\cite` groups with 6 distinct cited DOIs; **0 overlaps** against the 34 unique Chapter1–3 cited DOI identities, **0 missing BibTeX keys**.
- The entire Section4.2–4.7 substring is byte-for-byte equal to PR#17 ancestor; no changes above 4.1 heading.
- References assigned final numbers only after formal XeLaTeX → BibTeX → XeLaTeX → XeLaTeX build; **no actual LaTeX/PDF build or PDF screenshot verification occurred in this GitHub connector-only turn**. Do not invent numbered references or CI success.

## Still out of scope (not paper edits)

- **Figure4a v4 global unique-composition dedup before assigning task membership**, making group-specific median/quantile traces provisional; must correct and audit separately before final acceptance.
- Six training tasks map to five displayed legend groups (HV regression + HV-high share source): caption check still required.
- Current text describes 27.5% EL local evidence as '仍有样本分布' (observed presence, not robust density); 13/617 within ±1 percentage point was previously source counted, not re-digitized here.
- The current phase co-occurrence chord is from this project's own Fig4c source data, not inferred from external He/Zhao studies; neither proves an A–D B2/L12 nanophase or a phase fraction.
- No scientifically necessary change to unrelated approved wording, local tensile/HV data, or 4.5 PPT four-subsection structure.

## Future local formal build gate

Codex should fetch this branch on the user’s Windows formal manuscript, BACK UP newer local source first and apply only this small 4.1 citation+two-term diff and two new BibTeX records, rather than overwriting later sections or new local changes. Compile four-pass, inspect bibliography first-use numbering and physical Fig4/5 float positions, trace all new six keys, check no new warnings. Return exact PDF commit/PR CI status. This review branch is DRAFT and must not merge automatically.
