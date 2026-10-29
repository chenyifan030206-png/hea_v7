# 第四章文献素材池：发现、证据审核与规划

执行日期：2026-10-29。任务输入固定于 planning/ch4-reference-pool-20261029，commit `f0653285b20a2d14c051d8d3d16167b71725060e`；其论文基线为 PR12 `cfe8ef97eb56f9719300d48b4ed93224938845a4`。本地正式源只读，不使用旧分支覆盖。

## 实际成果与口径

- 原有27篇加新增10篇，37个不重复且经Crossref身份复核的DOI；与本地实际前三章34篇的DOI交集为0。
- 35篇原始研究、1篇原始数据描述文章、1篇综述。Ma2024（C02）单独排除，不计入原始研究或可用素材数量。
- **严格通过2025官方JIF>=6门槛的非综述为21篇**，其中8篇新增。另15篇尚缺明确年份的官方JIF证据，保留为待核候选，绝不冒称37篇全部达标。
- 21篇完成特定论点的L3全文核验，其中12篇为A优先级；没有将图注阅读升级成独立定量复核，L4=0。全文可取不等于整篇所有结论均获认证。
- 12份用户原始PDF种子；709条去重引文关系（反向672、正向37）。正向追溯是有界结果，不是完整被引网络。

## 主要文件

`VERIFIED_LIBRARY.csv` 为完整分级台账，`pool_eligible` 区分正式可审素材与待核候选。`FULLTEXT_EVIDENCE_REVIEW.csv` 提供材料、工艺、状态、图表/章节定位及适用边界。`CLAIM_TO_SOURCE.csv` 为4.1–4.5及预留节的论点对应；`PENDING_VERIFICATION.csv` 逐项覆盖G01–G12。`BIB_PROPOSALS_UNAPPLIED.bib` 仅为待审核草案，包含明确的待核标记，不是正式参考文献库。

阅读 `CITATION_POOL_REVIEW.md` 了解GO/NO-GO；`EXCLUDED_AND_HELD.csv` 查看综述排除及JIF待核项；`REPLACEMENT_FOR_CH1_3_DUPLICATES.csv` 仅登记未来可能替换的论点，未修改正文。

## 获取与复核

Crossref书目、OpenAlex种子信息、Semantic Scholar正向关系和出版社全文分别获取。GitHub认证仅用于固定仓库API；公共文献HTTP不携带GitHub令牌。公开页面/全文/返回JSON只存本地`.local_sources/`，不提交版权PDF、全文摘录或原始响应。用户PDF路径与SHA256见 `SOURCE_SEEDS.csv`。

OpenAlex正向查询遭遇429，已保留失败记录并使用Semantic Scholar及出版社登记的反向关系交叉核对。不得将失败当作零被引。Elsevier官方期刊指标页面访问受限，过期或无年份指标不计入2025门槛；未采用仿冒域名sciencedirectelsevier.com的指标。

## 保护和停止边界

未修改任何LaTeX正文、正式BibTeX、PDF、图表、模型、候选、排序或实验数据；未训练、筛选、计算SHAP或编译PDF。1127份本轮保护文件哈希不变；另复核上一轮734份保护清单（含349份实验文件）。Fig2 PNG相对上一轮不同，但本轮开始时已经如此，本轮保持不变。

管理员工件：仅本审计目录、交接日志新增条目及独立静态CI工作流。独立Draft PR保持未合并。下一步是作者审查素材池及未决证据，不自动开始第四章撰写或新增实验。
