# Codex 4.5 实验验证概述：扩充文献池与独立审查任务（一键复制）

仓库：`chenyifan030206-png/hea_v7`
指定研究分支：`research/s45-experiment-overview-litpool-20261111`
文献池：`manuscript/material_pool_repository/literature_pools/s4_5_experimental_overview_20261111/`
**本轮只允许新增和修订本研究文献池内的研究文件，禁止写正式稿、BibTeX、图件和冻结数据。保持未合并。**

## 先阅读并遵从
1. `docs/cn-materials-writing-skill-20261111` 分支 `local_skills/cn-materials-top-journal-writing/README.md`、`SKILL.md`、六份 `references/` 写作规范，特别是 figure_to_argument、citation_and_literature、rubric_and_gates。
2. 项目根 `README.md`、`manuscript/README.md`、`manuscript/PROJECT_HANDOFF_LOG.md` 及 AGENTS（如存在）；已批准4.4来自 `codex/s44-approved-manuscript-integration-20261109`。
3. 本文献池四份文件，附件 `10.08.pptx` 页2–8的框架与用户最新 Fig9(a–d) 图版。PPT旧C/D硬度不能混用。

## 科学任务
A. 按 `FIG9_EVIDENCE_AND_PARAGRAPH_CHAIN.md` 审核4.4截断位置、新4.4标题及不设置4.5三级标题的段落链；指出每段承担的图证据及应该留给后续SEM/断口部分的问题。
B. 审查7篇初池材料的真实性、DOI/作者/年/材料/工艺、XRD/SEM/TEM、拉伸/压缩条件、实际结果与不能迁移的机制，给每篇至少一项真实主图Fig编号、正文定位和可用中文论点。标明可全文还是摘要核实，不能冒充全文阅读。
C. 新增至少4篇（若确实找不到可如实少于4篇）更直接的激光熔覆/DED高熵合金相关研究，优先高水平期刊与可全文核对文章；聚焦BCC/B2与FCC相的条件性性能取舍、实际硬度与宏观拉伸不等同、多任务性能排序与激光加工迁移。
D. 对已经在Introduction/4.1–4.4引用的文献DOI双重去重，避免重复论点，标出每篇对新正文的唯一论证作用。提供可靠出版商或正式机构论文链接，不生成虚假引用。
E. 仅读查询最终 `T_4` 源生成脚本，确认 phase-risk 标签与权重来源，准确区分 T4 score、相含量、先前配置的风险惩罚和 reference-profile 权重，不根据记忆写0.90。
F. 核对Fig9最终图版硬度A376.77±8.98/B472.60±3.19/C402.54±24.15/D311.58±16.82、拉伸Rp/UTS/EL、图中FCC型主要衍射峰及一致性范围。不得从PPT旧图更新为旧C/D硬度。

## 输出至同一独立研究分支并推动现有Draft PR
- `CODEX_VERIFIED_LITERATURE_POOL.csv`
- `CODEX_CLAIM_FIGURE_EVIDENCE.md`
- `CODEX_DEDUP_AND_T4_SOURCE_AUDIT.md`
- `CODEX_451_PARAGRAPH_GATE.md`
- `CODEX_OPEN_ISSUES.md`
所有论点需附证据来源、具体主图/测试条件，给出可直接放进中文正文的一句总结性论点。不要把筛选分数的排序相符写成预测绝对精度，也不要把FCC衍射主峰写成“所有样品100%单相FCC”。

完成后提交 commit、更新 Draft PR 并停止，提供准确 SHA、PR、核查状态和待审问题。由 ChatGPT 另行独立审核后才开始4.5正文写作。
