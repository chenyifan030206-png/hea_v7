# HEA_v7 新聊天交接 | R05/R07 机制句修改（2026-12-15）

## 入口与状态
- 以 PR #72 的批准材料及压缩稿 V3 为叙事基准；原始证据交付 PR #74，固定提交 fd9513cd4b1c8e2caa810dd14b3bee15d0f6ad1f。
- 本轮为 ChatGPT 直接写作，未启动本地 Codex，未重新审计实验真实性。候选完整正文：R05_mechanism_evidence/PROPOSED_SECTION_3_5_MECHANISM_ZH.tex。正文草案提交 6ccbae7de7389b21d846cdd5f8da0d91da550107。
- 原始正文：../sections/04_results_discussion.tex（相对于 condensed_20261209 下的 revision_20261215）；以标题 Experimental validation and strength--ductility mechanisms 定位。历史称 4.5，当前压缩稿为 3.5。不要回到历史实验数值或旧成分。
- 本轮仅增加独立草稿和本交接，不修改活动主稿、批准 R01–R04、正式 BibTeX、冻结模型、实验数据或图文件；未合并、未编译。作者审定后才回填。
- 先读候选正文，再按具体待改句查 R05 的 MECHANISM_CLAIMS.csv、codex_acquisition/EVIDENCE_CARDS.csv、EXPERIMENTAL_EVIDENCE.md、C_LOCAL_EDS_CHECK.csv 和 R07_references/codex_review/REFERENCE_DECISIONS.csv；不再开展通篇真实性复审。证据卡是此前全文定位工作的记录，本轮未独立重取 PDF。

## 写作主线
保留原稿顺序 D→B→C→A：D 低初始阻力、连续枝晶和广泛塑性；B 强化收益高但应力增长范围有限；C 近邻名义成分扰动与凝固形貌、前期承载及损伤容纳变化；A 兼顾较高初始强度、持续承载及韧窝主导断裂。图9先建立 T1/T3 排序与实验响应，T2 解释为阈值支持，之后 Fig.10–13 逐级解释。
采用原有语言和章节结构，尽量只改机制句。正文不要写审计过程、重复否定、抽象空话。文献引用按作者、材料、方法、发现组织；原文发现与本研究的形貌解释自然衔接。

## 本轮落实
- Varvenne 2016（E15）：用失配体积统计及弹性性质解释随机 FCC 固溶体热激活滑移，不把原子半径离散度当作失配体积。
- Wang 2020（E06）：保留原 Table 2 的 Ti 名义 2.44、枝晶 0.96、枝晶间 15.78 at.%；仅为外部对照。
- Zhao 2024（E04）和 Ren 2023（E02）：凝固过冷与溶质输运作为形貌背景，不给 A–D 指定温度梯度或凝固速率。
- Liu 2023（E14）应力松弛；Guo 2025（E01）原位 SXRD、TEM、位错储存与动态回复；Wang 2018（E05）变形后胞壁位错受阻。以论文实见解释 A 的细尺度组织与持续承载，不将其位错结构作为本研究实测，不作 Hall–Petch 定量。
- Choo 2021（E18）原位 XCT 缺陷取向/连通性；Rice–Tracey（E12）孤立孔长大；Pardoen–Hutchinson（E13）孔间韧带局部变形及聚合。结合已有断口描述，不指定最初起裂位置。
- C 局部总谱新增 Ti 5.09、5.81、3.73 at.%（面扫、长线、短线）；来自三个不同空间范围，不合并均值或反推整层成分。B/C 名义 Fe→Co 1 at.% 的验证角色保持。
- D 热图全线归一化 0–1；B/C/A 起点后约 6.96 μm，其中 C 读图估计。颜色是各窗口、各通道独立稳健标准化信号，不能跨样品比较绝对浓度。
- 保留 S15 正式汇总、图引用及性能对比。当前批准稿名义成分为 A Fe22Co21Ni32Cr16Al4Ti5；B Fe25Co19Ni23Cr23Al4Ti6；C Fe24Co20Ni23Cr23Al4Ti6；D Fe20Co16Ni34Cr24Al4Ti2。注意不同历史版本数值不可混用。

## R07 引用处理
本轮正文未采用尚无原文支撑的 Kou2015_SolidificationCracking、PartiallyMeltedPowder2023_DED、Fan2021_StrengthHardnessHEA、Zheng2021_CETDeformationHEA、Zhao2024_LDEDCrCoNiHardening 等具体机制归因；以形貌和已定位文献解释替代。Kocks–Mecking 2003 仅转录、1981 原文未得，不引用未核公式。学校六项仍按 R07/SCHOOL_SIX_PROTECTION_CANDIDATES.csv 保留在文献池，不能因本轮正文局部移位而删正式 BibTeX。He2022、Cui2025 两项以及 Jie2026 的原引机制位置已在候选段落移出；Jie2026 可在适当的独立熔覆层拉伸对照中使用，但不移植 TiN 强化。其余学校文献保留待定位，不能硬塞不对应的机制。
R07 的 71 键建议尚未执行全稿删减；以实际最终引用为准，不强行凑 50。正式文献库不改。R04 批准文本不覆盖：后续若作者授权，可将 SHAP 讨论中“尺寸失配提高位错阻力”改为 Varvenne 的统计失配体积及弹性参数，熔点离散度保持描述符归因而非实际凝固区间，VEC 仅用于相形成倾向；Laves/σ 不从 SHAP 归因为实际形成机制。

## 下一聊天任务
直接打开完整候选稿，以原文表达为准进行最终语句打磨，优先去除同义重复并加强段落间逻辑；不重复核验实验结果真实性，不要求本地 Codex 执行。现有未补原图/逐压痕/原始计数项目只在涉及具体新增命题时查询；不阻断已确定的机制写作。作者批准后再整合 R01–R04 与 R05，完成 R07 引用取舍及 R09 编译、交叉引用、摘要与结论一致性（B/C 延伸率增量 8.09 个百分点，需作者确认批准摘要的对应单位）。
