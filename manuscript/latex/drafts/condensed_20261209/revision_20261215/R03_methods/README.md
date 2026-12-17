# R03 方法部分（2026-12-15）

状态：AUTHOR_APPROVED_MAIN / ARCHIVED / SI_PLAN_PENDING_REVIEW / INTEGRATION_PENDING。
基线 V3 d9ffc7803ccf95f64b83e4c95cdd2371e964538a；上一提交 c99989032e67130dbc4f8a443641f8ff79cdb1a2。作者确认五小节正文，2.1 由 R02 提供。APPROVED_METHODS_ZH.md 保存作者文字及图表公式占位；APPROVED_METHODS_BODY.tex 为待回填文本，保留原5个 subsection 标题标签、2张原表、6个原 equation 块、Fig.2/3 原输入，恢复全部原引用键（10 个）及交叉引用，未改原图表/公式。仅为引用、单位与符号的 LaTeX 转换；作者已删除2.4最后一句 Fig.5/Fig.6 导引，保留该删除。候选成分表回链恢复原标签。Saito 引用紧邻分类评价指标（回填时保留引用，不新增科学论述）。

统一执行：R02 先合并 2.1；R03 仅替换原 Data collection and task definition 起至方法文件末尾的五小节，不能覆盖2.1与 section 标题。SI 先核对当前活动版本，按 SI_MIGRATION_PLAN.md 的锚点插入增量文件；若后续修订引入同内容，去重后经作者审核。SI_PROPOSED_COMPLETE.tex 仅作审阅快照，不能覆盖后续版本。保持 R01/R02 不变、正式主稿不变。最终核对原有 citation keys、公式和标签、图表顺序、主文/SI互引，运行 latexmk，报告字数、编译、完整性与差异。当前未编译或回填活动源文件。

统计：WORD_COUNTS.csv 仅汉字、不含占位；全稿精简后需复核统计口径（原表公式无汉字，不计标题英文）。
