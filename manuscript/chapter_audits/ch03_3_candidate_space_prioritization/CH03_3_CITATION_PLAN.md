# Methods 3.3 Citation Plan

Policy: 只使用 `manuscript/latex/bib/references.bib` 中已存在的 verified keys。内部 CAND artifact facts 不需要外部 citation，但必须给出 artifact path。

## ML-Assisted HEA Screening

- Claim function: ML-assisted HEA design can support candidate screening and prioritization.
- Verified keys: `Wen2019_HEAML`, `Zhou2019_PhaseML`, `Giles2022_RHEA`。
- Use in: P1/P3。
- Boundary: 不引用为本项目候选已验证。

## Active Learning / Prioritized Materials Design

- Claim function: prioritized or adaptive materials design motivates narrowing large composition spaces.
- Verified keys: `Lookman2019_ActiveLearning`, `Ling2017_MLMaterialsDesign`, `ZhangLing2018_SmallData`。
- Use in: P1/P4。
- Boundary: 支持 prioritization logic，不支持 global optimum。

## Multi-Objective Or Multi-Property Materials Design

- Claim function: multi-property trade-off requires evidence-role prioritization.
- Verified keys available for related background: `Gludovatz2014_CantorToughness`, `Li2016_TRIPHEA`, `Zhang2014_Progress`, `Dunn2020_Matbench`。
- TODO: 如果主规划助手要求直接 multi-objective optimization citation，需要补 verified reference。

## Candidate Artifact Facts

- Claim function: CAND identities, ranks, roles, warning labels, and score components.
- Citation: no external citation; use project artifacts:
  - `05_candidate_scores.csv`
  - `05_candidate_ranking.csv`
  - `05_candidate_shortlist.csv`
- Boundary: artifact facts can support method traceability and later Results 4.4, not optimum-alloy claim。

## Laser Cladding Route As Transition To 3.4

- Claim function: laser cladding is a relevant validation route.
- Verified keys: `Gong2023_LaserCladdingOverview`, `Liu2025_MLCladdingStrengthDuctility`, `Feng2025_CoatingML`。
- Use in: P7 only as transition。
- Boundary: 不写 completed coating validation。

## Citation Readiness

- HEA ML screening: ready。
- prioritized materials design: ready。
- multi-property trade-off background: ready but indirect。
- direct multi-objective optimization citation: TODO only if required。
- CAND artifact facts: ready via internal artifacts, no external citation needed。
