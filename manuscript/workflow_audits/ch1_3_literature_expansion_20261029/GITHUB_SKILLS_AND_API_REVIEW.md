# GitHub 文献检索 Skills 及开放文献接口审查（2026-10-29）

数据来源：GitHub 仓库元数据在本日通过 GitHub 工具实查，并阅读对应SKILL.md/README。星数为快照值，随时间变化；**高星不能证明科学正确性或API实际可运行**。

| Repo | 2026-10-29 Stars | License | 技术特点 | 吸收/限制 |
|---|---:|---|---|---|
| https://github.com/K-Dense-AI/scientific-agent-skills | 55,142 | MIT | literature-review 原始资料筛查、追溯、DOI校验、PRISMA、原始文献阅读；大量科学工具 | 借鉴核验门槛和筛选流程；不复制未经本地审核的网络/付费组件 |
| https://github.com/Imbad0202/academic-research-skills | 54,380 | CC BY-NC 4.0 | 论文研究-写作-同行评议，文献证据与人工批准门槛 | 借鉴思路，不复制源代码/原文模板，以免许可冲突 |
| https://github.com/Master-cai/Research-Paper-Writing-Skills | 7,904 | MIT | 写作结构、段落衔接、claim-evidence和审稿视角 | 强于写作而非文献网络搜索；与现有论文润色Skill互补 |
| https://github.com/LitLLM/LitLLM | 52 | Apache-2.0 | Semantic Scholar/OpenAlex/arXiv召回，引用图BFS，LLM相关性排序 | 仅参考文献召回设计；LLM排序不能提升真实性等级 |
| https://github.com/ZhijianWei/literature-review-skill | 4 | 未标明 | 先OpenAlex/Crossref结构化检索，再去重和阅读摘要/全文 | 可借鉴CSV先行，工具适用性优于高星加权；缺少完整科学实验核验 |
| https://github.com/Goutham-Eda/reproducible-lit-review | 1 | MIT | 6步审计，种子->引文网络->短名单->证据定位->可证伪结论 | 停止准则合理；只有1星，不能称成熟高星产品 |

**结论**：采用高星 K-Dense/Imbad 的治理思路，辅以小型专用检索技能的DOI去重/引用网络方法；原创编写项目专用 `.agents/skills/hea-v7-literature-discovery/SKILL.md`，不安装第三方整包，不执行未知仓库的外部脚本、不引入非商业源码。

## 官方来源 / 2026年接口变化

- Crossref: https://www.crossref.org/documentation/retrieve-metadata/rest-api/tips-for-using-the-crossref-rest-api/ 。用途：正式DOI元数据、作者、期刊、卷页；使用 `/works/{doi}` 和带过滤的 `/works`。
- OpenAlex: https://help.openalex.org/api/authentication/ 。2026-10-29 基本请求可免key，但大规模/光标翻页需要或强烈建议免费的 OPENALEX_API_KEY；不得公开密钥。
- Semantic Scholar: https://api.semanticscholar.org/api-docs/graphs 。paper DOI detail、references和citations双向扩展；记录限流/错误。
- Unpaywall: https://data.unpaywall.org/products/api 。 `/v2/{doi}?email=...` 仍有效；`/v2/search` **2026-09-18已停止服务**，不要调用。
- OpenAI Codex Skill发现规则: https://learn.chatgpt.com/docs/build-skills 。根目录 `.agents/skills/<name>/SKILL.md` 自动被Codex扫描；本分支合并或在此分支启动Codex即为项目级安装，不需复制外部全库。
- Elsevier引用伦理: https://www.elsevier.com/about/policies-and-standards/publishing-ethics 。文献必须与被支持论点相符，避免多余/不当引用；同一文献必要的多次引用合法，旧编号保持不变。

## 安全与质量控制
1. 不以跨站 web 搜索结果生成虚构PDF、作者、页码。
2. 仅获取合法OA/作者手稿及用户已有全文；不直接上载未明确可再分发的期刊PDF。
3. DOI提取器所得的字串可能包含换行截断、引用编号等，不允许不经出版商核对就进入正式Bib。
4. 尤其不能把本研究暂无直接结构证据的纳米共格析出当成已验证机制。
