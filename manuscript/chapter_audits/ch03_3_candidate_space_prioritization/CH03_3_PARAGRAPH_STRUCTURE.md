# Methods 3.3 Paragraph Structure

## P1 Virtual Candidate-Space Motivation

- paragraph function: 说明为什么 task model outputs 需要进入 constrained virtual candidate space。
- logic start: Methods 3.2 已产生 feature-optimized task models。
- logic end: 需要定义候选成分空间才能执行 prioritization。
- evidence needed: planning file, final model composition, final seal report。
- citation needs: `Wen2019_HEAML`, `Giles2022_RHEA`, `Lookman2019_ActiveLearning`。
- table/figure link: no Results figure; may point to protocol flow only。
- forbidden claims: 不写 CAND discovery result；不写 optimum alloy。

## P2 Composition Constraints And Experimental Feasibility

- paragraph function: 定义 FeCoNiCrAlTi constrained composition space 和实验可行性边界。
- logic start: virtual candidates 必须处于可解释、可制备、与验证路线相容的成分范围。
- logic end: 成分空间是 validation-oriented design space，而非无限制全局搜索。
- evidence needed: candidate scores/ranking columns, candidate-space constraints artifact or SI table。
- citation needs: internal artifact facts 不需 citation；HEA design context 可用 `Miracle2017_CriticalReview`, `George2019_NatRev`。
- table/figure link: SI candidate-space constraints table。
- forbidden claims: 不写全局成分空间最优；不写 nominal equals actual coating composition。

## P3 Conversion Of Model Outputs Into Evidence-Role Signals

- paragraph function: 说明 model outputs 如何转成 benefit/safety/phase/applicability signals。
- logic start: 不同 task models 具有不同证据角色。
- logic end: 预测输出进入 evidence-role signals，而不是实验真值。
- evidence needed: `02_final_model_composition.csv`, `03_performance_synthesis.csv`, `05_candidate_scores.csv`。
- citation needs: `Dunn2020_Matbench`, `Lookman2019_ActiveLearning`。
- table/figure link: Table 1 / SI score component map。
- forbidden claims: 不写 model performance proves coating validation；不写 phase fraction prediction。

## P4 Collaborative Prioritization Protocol

- paragraph function: 说明 hardness/strength benefit、ductility safety、phase-compatibility support、applicability indicators 和 feasibility 如何协同。
- logic start: 单一分数不足以承载 validation-priority selection。
- logic end: 协同优先级判断输出 claim-bounded priority order。
- evidence needed: `05_candidate_scores.csv`, `05_candidate_ranking.csv`, final seal report。
- citation needs: `Lookman2019_ActiveLearning`, `Ling2017_MLMaterialsDesign`。
- table/figure link: SI full candidate scoring/ranking details。
- forbidden claims: 不在 Methods 主文展开 full final ranks；不写 CAND ranking proves performance。

## P5 CAND Role Assignment And Shortlist Boundary

- paragraph function: 定义 CAND manuscript roles，而不做 Results presentation。
- logic start: prioritization output 需要转化为实验验证角色。
- logic end: primary、near-neighbor、perturbation、boundary、center reference roles are assigned。
- evidence needed: `05_candidate_shortlist.csv`, Fig. 7 v4 design note, role table draft。
- citation needs: project artifact facts only; no external citation required。
- table/figure link: CAND role planning table; final Table 2 belongs mainly to Results 4.4。
- forbidden claims: 不写 CAND-center 为 shortlist candidate；不写 CAND 已验证。

## P6 Claim-Boundary And No-Optimum Wording

- paragraph function: 明确 CAND 是 validation-priority compositions，不是 optimum alloys。
- logic start: ranking and warning labels can be overread as deterministic proof。
- logic end: warning labels and applicability-domain indicators define claim boundaries。
- evidence needed: final seal report, global claim boundary register, candidate warning labels。
- citation needs: no citation unless adding methodological claim。
- table/figure link: claim-boundary note or SI。
- forbidden claims: 不写 global optimum、best alloy、experimentally validated candidate。

## P7 Transition To Laser Cladding Validation Route In 3.4

- paragraph function: 从 prioritization protocol 过渡到 Methods 3.4。
- logic start: Methods 3.3 输出 nominal validation-priority compositions。
- logic end: Methods 3.4 定义 316L laser cladding and characterization route。
- evidence needed: planning file, laser cladding route references。
- citation needs: `Gong2023_LaserCladdingOverview`, `Liu2025_MLCladdingStrengthDuctility`, `Feng2025_CoatingML`。
- table/figure link: no Fig. 7 here; validation route belongs 3.4/Fig. 1。
- forbidden claims: 不写 coating validation completed；不写 actual coating composition 已知。
