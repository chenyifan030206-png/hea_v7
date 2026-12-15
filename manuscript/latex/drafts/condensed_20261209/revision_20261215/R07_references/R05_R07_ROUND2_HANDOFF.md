# R07 定向引用精简与 R05 第二轮交付

2026-12-15。以 PR #75 的 R05 第二轮稿及 R01–R04 批准稿组装候选正文；仅在独立 R07 草案中调整批准 R04 的机制背景句与引用位置，未覆盖批准稿或活动主稿。Introduction、Methods、Framework、Abstract、Conclusions 沿用原/批准版本。

## 实际引用统计（按 TeX 的 cite 键；非编译后的文献表）
- 初步组合：主文 57 键 / 65 次，主文与 SI 合计 62 键 / 77 次。
- 本轮：主文 51 键 / 56 次；SI 5 键 / 5 次；合计去重 56 键 / 61 次。
- 重复键：Varvenne2016_StrengtheningFCC（主文 2，SI 0）；Kaspar2023_LaserCladdedAlCoCrFeNiTi（主文 2，SI 0）；Gerdt2025_AlCoCrFeNiTiLDED（主文 2，SI 0）；Liu2023_DED_PBF_Microstructure（主文 2，SI 0）；Sohail2025_FeNiCoAlTaML（主文 2，SI 0）。机制段内部 17 键、17 次。保留 Introduction 与机制段中服务不同论点的必要复引。
- 本轮移出组合文本的键：Rickman2019_MaterialsInformaticsHEA、CompositionHardnessHEA2023、Zhang2025_ElementalNumericHEA、He2025_BCCFCC_RHEA、Zhao2024DescriptorPhaseMap、Yue2025_TiSpinodalCladding。只删引用位置或不再使用的背景句，未删除 BibTeX。
- 学校六篇：Jie2025_FeMnCoCrPorosity（已引用）；Wang2026_FeCoCrNiAlTiCrackMitigation（已引用）；He2022_FeCrNiMnAlCET（保留池，待有原文对应论点再安排）；Cui2025_FeCoNiCrMoNanoEutectic（保留池，待有原文对应论点再安排）；Cui2025_FeCoNiCrMoCET（保留池，待有原文对应论点再安排）；Jie2026_TiNStrengthDuctility（已引用）。已定位 Jie 2026 的独立熔覆层拉伸对照放在 A 讨论末段。三篇待定位学校文献不强行挂在不相干机制句；如果全部安排进主文，组合去重最多 59 篇。
- 统计范围：Introduction、R01 approved abstract、R02 approved framework、R03 approved methods、R07 proposed full Results、原结论、R03 proposed SI + R07 proposed SI SHAP。未编译，未检查图注外置文件及正式 bib 的最终解析；不把引用键数声称为出版参考文献数。

## 修改策略
3.1 数据分布、阈值及标签共现属于本研究结果，删除无直接支撑功能的背景引用。3.3 保留 SHAP 定义及 VEC 原始文献，将位错、凝固物理移至 3.5 的实验组织讨论。SI 保留独立物理及方法文献，合并重复解释，不机械重复正文引用。R05 保留 D→B→C→A，减少重复总结及同义表述，Guo 2025 集中在 A，Zhao 2024 集中在 C，Ren 2023 集中在 D。没有重审实验真实性或启动本地 Codex。

## 交接
优先审阅 PROPOSED_RESULTS_DISCUSSION_R05_R07.tex（完整结果章节），PROPOSED_SI_SHAP_R07.tex（补充 SHAP），PROPOSED_CITATION_COUNTS.csv（逐键计数）。R05 独立稿仍保留作为局部正文入口。作者批准后再回填、编译及最终确认学校引用与摘要单位。
