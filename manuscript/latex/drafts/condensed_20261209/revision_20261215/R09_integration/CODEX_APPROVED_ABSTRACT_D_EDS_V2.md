# 作者批准的摘要 V2 与 D-EDS 两句修改：Layout V3 最小回填
2026-12-15。作者已确认两处修改。批准档案固定提交 e81e27513294c85cad5aca7c2cb7523e3c34408e（PR #72）；活动稿基准 PR #76 / 4c310b285d974adaac6384b858f694f533659b16，分支 codex/condensed-r01-r09-400dpi-20261215。V3 已完成 19 页主文、10 页 SI、主文49条参考文献，15 个科学图像对象 400×400 PPI。仅进行以下两处科研正文更新，不重做 R01–R09 或布局 V3。

## 输入与目标
相对仓库根 P = manuscript/latex/drafts/condensed_20261209/；R = P/revision_20261215/。
- R/R01_abstract/APPROVED_ABSTRACT_V2.tex：完整 abstract 环境，覆盖 P/main_elsevier.tex 的唯一 abstract 环境；原 R01 批准文件留档。摘要的纯汉字数 409→281（减少31.3%，不等同于含数字英文的总字数）。
- R/R06_discussion/D_EDS_SENTENCE_PATCH_V2.json：包含精确 old/new 字符串及目标路径；仅在 P/sections/04_results_discussion.tex 中替换一次，要求旧字符串出现一次。若新字符串已出现一次且旧字符串不存在则跳过，其他情况定位冲突，不自行改写。两篇原 cite 键均保留，禁止硬编码 [40,41]。R/R06_discussion/APPROVED_SECTION_3_5_V2.tex 是完整作者批准对照稿，**不要整节覆盖活动稿**，否则会还原 V3 提前入队的 figure 环境及 400 DPI 路径。
- 不改 R07、Introduction、Methods、Conclusions、SI正文、图注、图表、模型、数据、正式BibTeX、正式主稿和批准历史档案。
## 执行
1. fetch 两个分支及固定提交，在 PR #76 当前 V3 工作区（若有本地未提交变动，先保存并在独立工作区处理）读取上述三个档案；不 merge PR #72 或整分支。保留 V3 PDF/源文件和当前高分辨率原图；不重新运行 apply_layout.py、apply_layout_v3.py 或 integrate.py。
2. 一次性执行两处替换，验证 diff 只涉及唯一 abstract 环境和 D 组织/EDS 段的两个句子。核对新摘要的 B/C 延伸率从 0.60% 增至 8.69%，以及两篇引用键 Ren2023_RapidSolidification 和 Wang2020_CoCrFeNiTiCladding；不得重新改写批准原文。检查其他文本、公式、表格及图件锚点/参数不变。
3. 在新的 build/review_400dpi_text_v2 目录使用 V3 已验证的 XeLaTeX/latexmk/BibTeX 及 graphics 映射编译。因仅正文长度改变，实际图件物理尺寸应不变；核对后复用 V3 400 DPI 资产，不重新降采样。若尺寸确实改变，仅由高分辨率原图派生受影响图件。沿用 V3 的排版设置、原 CJK/Times 字体配置、图件路径及冻结参数。新 jobname 时同步 externaldocument 目标，必要时增量构建 SI 以保持两文档互引有效。不得调用旧脚本回填源文件。
4. 由于摘要缩短，后续分页可能变化；重点检查第1页摘要与引言，Fig.10 D 组织段及所有图表与文字的位置。仅在出现实际回归时做最小局部排版修复，记录变更，不重新启动全面布局试验。确认主文49条文献不变、引用键及图表标签无缺失、无重叠/裁切/缺字、13张主文科学图有效分辨率约400 DPI；SI如重编译亦检查2张图。页数以实际构建为准，不强制19页。
5. 交付 HEA_v7_review_400dpi_layout_v3_text_v2.pdf、必要时对应 SI、最小 diff、编译日志及 QA，更新 PR #76、Issue #73 和 PROJECT_HANDOFF_LOG。受限 B/C 图件和嵌入其内容的 PDF 继续本地交付，不擅自上传；云端提交文本、脚本及审阅记录。保持 Draft，不合并，不覆盖原 V3。
