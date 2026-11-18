# PR #51 科学审核与 A 组 4.5 机制逻辑链（2026-11-18）

**Status:** REVIEWED FOR SCIENTIFIC STORY / AUTHOR APPROVAL REQUIRED. 研究分支工作稿，仅供后续整合；不替代或修改正式 `.tex` / `references.bib`。
**Source:** PR #51 exact commit `8ec236e0a3dfaa515b3a6dc605856ebec65a56a3`；本目录 README、LITERATURE_POOL.csv、CLAIM_EVIDENCE_MATRIX.csv、QUOTED_EVIDENCE_NOTES.md、A1-M1_native_text.txt、A1-X_native_text.txt；GitHub master claim/literature protocols、SHAP V4；D memo PR #49。通过出版社官网/DOI 页面二次核对 [R1]–[R9] 的核心摘要/正文信息。

## 一、研究判定（优先级从高到低）

**A 的主问题：** 为什么 A 的 YS=665.19 MPa、UTS=1040.35 MPa 均为 A–D 最高，仍保留 EL=26.61% 和典型韧窝断口？A 并非延伸率最大（D 42.83%），也非硬度最大（B 472.60 HV0.2）；其重要性是高屈服承载＋最大抗拉承载＋仍可持续塑性变形的组合。

**主导机制链：** 组成描述符与角色化筛选（SHAP 是全局归因） → 实际涂层成分与 FCC 主导 XRD（A1-M1/X 的金属归一化 VEC≈8.10、Al+Ti≈7.49/7.55 at.%） → 柱状枝晶与枝晶内部定向细密亚结构（SEM 可见）＋可能的局部元素信号起伏（EDS 原生 cps） → 多组元固溶错配背景＋细密凝固亚结构可能提供位错障碍/储存位置（文献推理；A 未量化位错） → 高初始变形阻力及屈服后仍能承载 → 韧窝/撕裂韧带型塑性断裂（用户已标注断口）。

**优先解释的三层级：**
(1) 直接事实：柱状枝晶、细密定向条纹、FCC 主峰、原生积分谱、实际拉伸/硬度、韧窝；
(2) 已有同类实验支持的解释：化学胞与位错胞可能重叠，胞壁位错/溶质差异能提高阻力且在 FCC 中保留变形，B2 竞争相边界会改变损伤；
(3) 本实验未直接鉴定：A 条纹恰好就是位错胞壁、位错密度、纳米共格析出相、层错/孪晶、精确胞间距和位错强化比例。不得将任何一项写成 A 的实测结果，也不需在主文反复进行防御说明。

## 二、段落推进（每段回答一个新问题）

P1 **机械现象和核心问题**：A 的硬度 376.77±8.98 HV0.2（10压痕SD）、Rp0.2=665.19、UTS=1040.35、EL=26.61%，与 B 的最高硬度却 EL 0.60%、D 的最高 EL 但较低 YS/UTS 区别。A 的 Δσ_eng=UTS−YS=375.16 MPa，为四组绝对工程应力增量最大；不等于瞬时加工硬化率/均匀伸长。无需外部论文引用自身数据。
P2 **从 SEM 形貌进入微观障碍**：A1-09 柱状枝晶＋A1-02 定向细密条纹及胞状—枝晶状亚结构；Yu [R1] 激光熔覆 FeCoCrNiAlTi SEM/EBSD/XRD/EDS 提供同体系凝固形貌对照，Zhang [R2] 对 LPBF CoCrFeMnNi 区分化学胞与位错胞的共存和热循环演化。不能称 A SEM 识别出位错胞壁。A 和 D 倍率不同，不能据此判定“D 没有细胞组织”。
P3 **EDS/XRD 跨尺度化学和相结构**：A1-M1 金属归一化 Al+Ti=7.4895at.%, VEC=8.0992；A1-X 为7.5518at.%, VEC=8.0954；均根据原报告 wt.% 排除 C 后六金属归一化，不是仪器直接的 at.%；XRD 以 FCC (111)/(200)/(220) 为主。A1-X 原生 cps 有随位置起伏，但尚未与 A1-02 条纹做到同视场化学定量配准。Schneiderman [R3] 用原位同步辐射与 EDS 证明两个 FCC 凝固区域也可成分不同；Kaspar [R4] 用同族激光熔覆中的 Al/Ti–相竞争建立化学背景。无需在此段重复“无纳米相”。
P4 **强化：从固溶错配到细密亚结构**：SHAP 全局重要性显示 YS 的半径 std、熔点 std、模量 std；UTS 的半径 std、VEC、模量 std、Fe+Co+Ni、Al+Ti；是统计敏感坐标，不是 A 个体的正/负 SHAP 或强化分量。Shi [R5] 对 FeCoNiAlTi 用 TEM＋原位中子衍射将胞状结构的强化贡献分解为其合金 YS 的 >64%；Wang [R6] 的 LPBF 316L 原位衍射、TEM 与拉伸支持层级胞状组织/位错、持续强塑性。仅用于推理 A 的条纹可能参与强化，不将 >64% 或其位错密度移植到 A。
P5 **塑性维持与损伤：为什么不是 B 的早断**：A 的 FCC 主导基体和局部亚结构可能共同形成分布式滑移障碍/位错储存位点，推动屈服后承载；断口显示大量 dimples、tearing ridges，支持微孔聚合主导的延性断裂。Chen [R7] 对 LDED CoCrNi 多组元加入量对照发现部分 B2 胞壁析出与应力集中/解理裂纹相关，解释为何“强化相越多越好”不成立；Gerdt [R8] 激光沉积同类 Al–Co–Cr–Fe–Ni–Ti 体系的 FCC/B2 与拉伸延性冲突提供同系对照。A 的 XRD 主峰不足以将一切微量 BCC/B2 排除。A 并未实测析出/孪晶/位错机制。
P6 **与筛选和 D/B/C 合并**：A 作为延性安全＋相兼容方向代表，实测获得最高 YS/UTS 与次高 EL；D 是更低初始阻力与最高 EL 的角色；B 的较高硬度与早期断裂、C 的 1 at.% Fe→Co 局部扰动响应都说明硬度、阈值模型与屈服后承载不等价。模型 T2 是高强阈值支持，不直接预测实验 UTS 的屈服后演化；T3 排序与 EL 排序吻合，实验组织提供解释路径。按作者最终 A–D 版本写，不使用 master 旧七 VC/旧表。无需对旧稿产生静默修订。

## 三、文献最小集合（按证据距离排序）

[R1] Yu H et al., Coatings 2024, 14, 1068; 10.3390/coatings14081068 — 同 FeCoCrNiAlTi 激光熔覆，SEM/EDS/XRD/EBSD、柱状至等轴形态变化，少量 BCC 与 FCC 并存（其合金的发现，不是 A 测值）。

[R2] Zhang C et al., Materials Characterization 2023, 196, 112586; 10.1016/j.matchar.2022.112586 — LPBF CoCrFeMnNi，化学胞与低位错密度胞在空间上可重叠，热循环有不同演化；全文图号尚需校核，引用中不指定未经查实的图号。

[R3] Schneiderman B et al., Scientific Reports 2021, 11, 5921; 10.1038/s41598-021-85430-z — 原位同步辐射、SEM/EDS、固化模型；同为 FCC 的枝晶与枝晶间可成分不同，且腐蚀会影响显影。

[R4] Kaspar J et al., High Entropy Alloys and Materials 2023, 1, 361–378; 10.1007/s44210-023-00023-x — 同 Al–Co–Cr–Fe–Ni–Ti 成分体系，CALPHAD＋激光熔覆与相竞争。已有正式 BibTeX key `Kaspar2023_LaserCladdedAlCoCrFeNiTi`。

[R5] Shi J Q et al., International Journal of Plasticity 2024, 181, 104081; 10.1016/j.ijplas.2024.104081 — SLM FeCoNiAlTi，TEM＋原位中子衍射；作者的胞状强化分量 >64% 屈服强度；现已从出版社摘要核实这一数量级，但详细公式/原图仍待核对，A 不引用它作自身定量。

[R6] Wang Y M et al., Nature Materials 2018, 17, 63–71; 10.1038/nmat5021 — LPBF 316L，TEM/原位同步辐射/拉伸，层级胞状组织与高强、高延性协调；期刊正式年 2018（online 2017）。

[R7] Chen L et al., Journal of Alloys and Compounds 2025, 1011, 178461; 10.1016/j.jallcom.2025.178461 — LDED CoCrNi 多元素合金，3B 样品 YS689.3、UTS1004.3、EL30.2%，胞界 B2 的局部形成可能造成应力集中和解理，具体化学与 A 不同；出版社摘要核验，图号未验。

[R8] Gerdt L et al., Journal of Thermal Spray Technology 2025, 34, 920–927; 10.1007/s11666-024-01902-4 — LDED 并经两步热处理的 Al–Co–Cr–Fe–Ni–Ti，同系 FCC/B2 竞争相、拉伸强延变化（热处理状态与本项目沉积态有别）；出版社正文支持 B2 含量高时延性下降。

**备选不抢主线：** Xiong et al., Metals 2026, 16, 183, DOI10.3390/met16020183：as-built 细胞组织与 500–900°C 时效后纳米相要分开表述；需要解释沉积态/时效态差异时插入。Sun et al., Materials 2024, 17,1851 DOI10.3390/ma17081851：胞间低角度不能当一般晶粒尺寸强化；适合 SI 或审稿答复。

## 四、PR #51 的审核意见

- **通过：** 21 DOI 不重复、5 篇相关正文和图注部分核验、所有源保护、竞争假说明确、真实 A EDS 与 SHAP 均有追溯记录、无造图造数据。
- **需要纠正标记：** `DOI_DUPLICATION_CHECK.csv` 中 Guo2025、Ren2023、Mooraj2024 标为 `already_cited=True`，但在审阅当前 master 的 `manuscript/latex/bib/references.bib`（96条）时未找到这3条对应 key 或 DOI；“先前某个文献池已引用”与“当前正式 BibTeX 存在”不是同一状态。本文不修改既有记录，后续增补 BibTeX 时要区分。
- **还需核实：** PR 未能将本地 A1-02 不同字节版本与聊天附件一一配准；不得将 DOI 缩写年份当成期刊卷期年；文献原图对照尚未全完成；一些性能数字仅在出版社摘要中确认。这些不影响以局部 SEM、EDS、XRD 与拉伸建立正文科学解释。
- **主稿版本风险：** 当前 master `04_results_discussion.tex` 仍含七 VC 的历史表与旧章节，不应据此覆盖本次 A–D 实验结论。本文是独立研究稿。
- **引用使用：** 已有正式 BibTeX 仅 [R4] 可直接用 `\cite{Kaspar2023_LaserCladdedAlCoCrFeNiTi}`；其余需要生成 BibTeX 候选、检查 DOI/作者/卷期并在得到作者认可后并入正式 `references.bib`，随后按已有数值编号顺序引用。不要制造正式参考文献编号。
