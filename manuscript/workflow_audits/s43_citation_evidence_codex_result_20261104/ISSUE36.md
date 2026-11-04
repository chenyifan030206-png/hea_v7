## 给 Codex 的可执行任务（科研引用审核；不得正式回填）

**请先完整阅读：** [CODEX_EXECUTION_INSTRUCTIONS.md](https://github.com/chenyifan030206-png/hea_v7/blob/research/s43-citation-claim-gate-20261104/manuscript/workflow_audits/s43_citation_evidence_codex_request_20261104/CODEX_EXECUTION_INSTRUCTIONS.md)

**唯一作者原稿：** [AUTHOR_LOCKED_SECTION_4_3_WITH_BRACKET_GAPS.md](https://github.com/chenyifan030206-png/hea_v7/blob/research/s43-citation-claim-gate-20261104/manuscript/workflow_audits/s43_citation_evidence_codex_request_20261104/AUTHOR_LOCKED_SECTION_4_3_WITH_BRACKET_GAPS.md)

**三个填空论点：** [BRACKET_CLAIM_REGISTER.csv](https://github.com/chenyifan030206-png/hea_v7/blob/research/s43-citation-claim-gate-20261104/manuscript/workflow_audits/s43_citation_evidence_codex_request_20261104/BRACKET_CLAIM_REGISTER.csv)

**已有引用键清单：** [CITATION_KEYS_SOURCE_INVENTORY.csv](https://github.com/chenyifan030206-png/hea_v7/blob/research/s43-citation-claim-gate-20261104/manuscript/workflow_audits/s43_citation_evidence_codex_request_20261104/CITATION_KEYS_SOURCE_INVENTORY.csv)

### 必须实际完成的工作
1. 对原文**全部15个唯一 `\\cite` 键（29次出现）**逐条核实 DOI、作者、题名、期刊、全文具体研究方法、真实结果及句子论证匹配，不能仅查 DOI。L3/L4来源定位到图/表/段落。
2. 对 **G01/G02/G03 三处 `[]`**分别检索1–2篇有对应理论或具体实验支撑的高质量原始研究；与前三章及4.1–4.2重复 DOI/论点对照；缺证据时写 PENDING，不能虚构。
3. 用作者原稿（逐段保留）生成**完整4.3带核实引文的中文正文**，连同真实参考文献列表、逐句引文适配报告、未应用BibTeX草案、全文证据定位、三个填空的闭合状态上传独立 Draft PR，供作者及 ChatGPT 复核。
4. 核对 Lee 2022 是 breakdown/Ceteris Paribus 而非直接SHAP；Feng 2021 裂纹证据的加载类型；Guo 2025 LPBF原位分析与我们熔覆差异；Yue 2025 B2/Laves 的实验条件；Liang 2026 的 DOI/年；Ren 2023 的熔池溶质转移与熔点离散度的区别等重点科学范围。
5. 只提交研究审阅文件，**不修改正式 TeX/BibTeX/PDF/Figure 7、原始实验或冻结模型**，不得擅自改写已确认的作者表达；不编译、不合并。

**基线** PR #33 commit `3051ca2b90e9b0af4f4b2577fd0b5de53419c66d`。执行写作README与citation-evidence-gate Skills。

**完成标准：** GitHub 新 Draft PR + commit + 全文4.3 + 所有 citation key逐条审核表 + 三处[]闭合/待核状态 + 完整真实参考文献表 + source evidence（L3/L4）+ source protection验证。此 Issue 是任务入口，**本条不宣称 Codex 已执行或完成核验**。