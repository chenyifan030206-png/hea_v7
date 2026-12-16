# HEA_v7 English translation Skill

请先审核 `SKILL.md` 和 `references/terminology.csv`。整目录为一套自包含的 Agent Skill，入口有 YAML front matter。将目录完整放入你所用客户端支持的 Skills 目录（如项目的 `.agents/skills/`，具体按 Codex 版本配置），或直接要求代理读取 `SKILL.md`；不需要安装依赖。未对你的 GitHub 仓库做任何写入。

- `SKILL.md`: 主执行规范；按作者锁定的原文逐节翻译。
- `references/section-guide.md`: 每章节细则及项目案例。
- `references/terminology.csv`: 主词表，术语、语料匹配情况、页码和证据等级。
- `references/corpus-report.md`: 文献蒸馏报告、词频、选词和写作示例。
- `references/corpus_manifest.csv`, `phrase_counts_by_paper.csv`, `phrase_summary.csv`, `phrase_page_index.csv`: 可复核统计。
- `references/sources.md`: DOI、网页、开源 Skill、源文件 blob SHA 与工作限制。
- `scripts/corpus_audit.py`: Python + pdftotext 复现词频（输入目录应只含本批 PDF）。
- `scripts/lint_translation.py`: 只读风险词和 LaTeX 引用键检查，不能替代人工审阅。

状态 READY FOR AUTHOR REVIEW。词表中 C 为项目定义，D 为编辑选择/须核证定义，不冒称均来自顶刊。不要把尚未批准的术语选择写回已批准英文图件或标题。最终翻译前先明确中文稿的 commit 及目标期刊，审核 T1–T5 名称及拼写统一方案。
