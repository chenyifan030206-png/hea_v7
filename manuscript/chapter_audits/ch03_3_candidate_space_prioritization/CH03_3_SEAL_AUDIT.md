# Methods 3.3 Seal Audit

## Section Function

Methods 3.3 应说明 virtual FeCoNiCrAlTi candidate space 如何构建，以及 feature-optimized task model outputs 如何被转换为 validation-priority CAND list。该节承担 method-level protocol 功能，不承担 Results 4.4 的候选发现结果展示功能。

## Seal Status

**YELLOW**

## One-Sentence Judgment

Methods 3.3 的逻辑链和主线 artifact 可追溯，但完整中文底稿前仍需确认 candidate-space constraints 的写法、Table 2/Fig. 7 是否完全留给 Results 4.4，以及 full ranking details 的 SI 计划。

## Logic Validity

- 必要性：Methods 3.2 说明 task models 后，Methods 3.3 必须说明这些模型如何进入 constrained candidate-space prioritization。
- 主线一致性：使用 `feature_optimized_mainline_final_innovation_seal` 下的 `05_candidate_scores.csv`、`05_candidate_ranking.csv`、`05_candidate_shortlist.csv`。
- CAND 角色清楚：`CAND_00006` 为 primary candidate，`CAND_06220` 为 near-neighbor，`CAND_00595` 和 `CAND_12941` 为 perturbation/boundary-probe candidates，`CAND_00002` 为 boundary candidate，`CAND-center` 为 center reference composition。
- `CAND-center` 未出现在 checked shortlist 中，因此只能作为中心参考成分，不能写成 screened shortlist candidate。
- warning labels 包括 `not_optimum`、`requires_human_review`、`out_of_domain`、`unavailable_single_model` 等，应作为 claim-boundary evidence，而不是 failure labels。

## Weak Or Unreasonable Points

- candidate-space construction 的约束来源需要在正式写作前进一步定位：例如 composition grid、Fe/Co/Ni/Cr/Al/Ti ranges、step size、hard constraints 是否有独立 artifact。
- score formula 和 ranking details 不宜进入 Methods 主文过细展开；完整 ranking 应进入 SI。
- Fig. 7 v4 已存在，但它是 Results 4.4 候选发现图，不应在 Methods 3.3 中作为结果图展示。
- Table 2 若列出 final CAND compositions，应属于 Results 4.4 / CAND summary，不宜作为 Methods 3.3 的方法表。
- 需要避免旧 C0/C1/C2/C3/R1 或旧 final_v3 候选混入当前 Framework_v2_final 主线。

## Overlap With 3.2 / 3.4 / Results 4.4

- 与 3.2：3.3 不能重复 feature subsets、model families、hyperparameters、SHAP provenance；只接收 model outputs as signals。
- 与 3.4：3.3 只说明 validation-priority output，不能展开 laser cladding parameters、EDS/EPMA、XRD、HV、TEM 等实验方法。
- 与 Results 4.4：3.3 不能报告 CAND discovery figure、score-space visualization、final ranking narrative 或候选优劣结果。

## Missing Evidence

- candidate-space construction constraints 的完整 artifact 或 SI 表。
- full candidate pool / ranking details 的 SI plan。
- Table 2 booktabs plan 未在 checked paths 中确认。
- `V4_REPORT.md` 缺失；但 `FIG7_V4_DESIGN_NOTE.md` 和 Fig. 7 v4 图像文件存在。
- `source_snapshots/references.bib` 和 `08_CLAIM_BOUNDARY_AND_FORBIDDEN_WORDING.md` 缺失；可用 `manuscript/latex/bib/references.bib` 和 global claim boundary register 替代。

## Whether Writing Data Are Prepared

- Skeleton-level writing data：prepared。
- Full Chinese draft data：partial only。
- Main blockers：candidate-space constraints source、SI full ranking plan、Fig. 7/Table 2 placement confirmation。

## Final Recommendation

Methods 3.3 可以进入中文骨架写作，但不应进入完整 Methods prose。主文应聚焦 constrained virtual composition space、evidence-role signal conversion、applicability-aware collaborative prioritization 和 CAND role assignment boundary；Fig. 7、Table 2、full ranking 和 final CAND presentation 应保留给 Results 4.4 或 SI。
