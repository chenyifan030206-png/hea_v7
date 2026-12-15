# Codex 统一整合与 400 DPI 审阅 PDF 构建指令

## 任务边界与版本
作者已要求 R06/R07 完成后进入整合编译。Codex 只执行确定的文本回填、图件接入、构建和必要的排版/引用修复；不重写科研正文，不重做文献/实验真实性审核，不启动训练/HPO/筛选。只在独立 worktree/新分支操作，保存本地未提交文件，禁止 reset --hard、clean -fd、合并或覆盖正式主稿。根 README、AGENTS、manuscript/README、PROJECT_HANDOFF_LOG、work-logging-gate 与 Issue #73 为工作约束；旧历史机制假设不覆盖最新作者批准的 A–D 主线。
远端仓库 chenyifan030206-png/hea_v7。先 fetch 并按固定 SHA 读取 GitHub 内容，不依赖本地旧稿，不合并整个 PR：
- A：PR #72 基线 ab23f76b7c3cb1ce0222afa01245522f671d06c9，R01–R04、R06 和 R07 统计基准。
- B：PR #74 fd9513cd4b1c8e2caa810dd14b3bee15d0f6ad1f，仅查必要的证据和待办，不用于覆盖正文。
- C：PR #75 050b7baab0bd62b624eec6a6cdf5443d97e6c2a0，最新 R07 组合稿和作者确定版 R05/06 记录。若存在作者后来明确批准的 R07 更新，先核对其准确 SHA/差异，记录并优先使用；不得以未确认的更晚分支替代。
相对目录 P = manuscript/latex/drafts/condensed_20261209/；R = P/revision_20261215/。A 中 R06 批准正文 blob b88ccc5957c228248d2eb0f84cfb9e650730fa77；C 中 R07 Results blob 7e0c90f5d89e431fc14f1a51b898e4203a225fc1、R07 SI SHAP blob a42b5de80e4b2a56862516dc3ee347af27026e83。本指令按作者最新要求将 C 的 R07 组合候选用于本轮整合审阅构建；不是学校引用全数落位或投稿验收完成的证明。

## 阶段 0：一次预检，建立单一工作区
1. 记录本地仓库 status、HEAD、未跟踪的作者最终图件位置及源文件 SHA-256。只用新 worktree（例如基于 A 创建 codex/condensed-r01-r09-400dpi-20261215；分支已存在则新命名而不是覆写）。实际编译 CWD 固定为工作区 manuscript/latex，保留相对路径。创建独立构建目录 P/build/review_400dpi_20261215/；输出图件放 P/assets_400dpi/ 或同一独立构建工作区的受控目录，原图只读。不要整仓复制/上传原始数据。
2. 一次性读取每项 README、批准文件及图件清单。通过 git show SHA:path 或等价命令导出需要的文件，记录源 commit/blob/hash；不 cherry-pick #74/#75 全部提交。现有本地作者最终 800 DPI Fig.6/7，以及 B/C SEM 组图，必须核对文件身份、面板顺序、标注、实际像素尺寸与路径；不能使用聊天预览图。先复制归档的原始完整 Fig.7（R04/SI_figures/fig7_original.png，原 Git blob a94ef7d214159cd55293420a58a5001cc1795a7e）作为 SI 独立源，避免与新版主文 Fig.7 混用。
3. 输出 INPUT_MANIFEST.csv、保护哈希、缺件表；没有缺件时继续，不逐项询问。缺最终图则继续其余整合，优先定位实际作者文件；若确实缺失，只可构建明确标记的 PARTIAL 审阅件（有占位或版本不一致的不得标为最终，也不得虚称全图 400 DPI）。不覆盖原始文件、不制造图件。

## 阶段 1：一次性回填正文（不逐项启动完整编译）
- R01：A:R01_abstract/APPROVED_ABSTRACT.tex 含完整 abstract 环境，只替换 P/main_elsevier.tex 现有唯一 abstract 环境；保留 frontmatter、关键词、题名。作者原文“提高 8.09 %”保留，另记待确认百分点口径。
- R02+R03 合并一次操作 P/sections/03_materials_methods.tex：保留唯一 Materials and Methods section 及 sec:materials-methods 标签，紧接 A:R02_section_structure/APPROVED_FRAMEWORK.tex，再接 A:R03_methods/APPROVED_METHODS_BODY.tex（五个小节）。APPROVED_METHODS_HEADER.tex 仅核对，不重复插入。删除主入口对旧 sections/02_collaborative_screening_framework 的唯一活动 input，保留旧文件。Fig.1 只能出现一次；Fig.2/3、两表、六个 equation 块及标签按批准稿保留。
- R04+R05+R06+R07：先比较 C:R07_references/PROPOSED_RESULTS_DISCUSSION_R05_R07.tex 的 3.5 与 A:R06_discussion/APPROVED_SECTION_3_5.tex，已知当前两者一致（比较归一化尾部换行及正文哈希）；核对 3.2/3.3 与 A:R04_figures_6_7/APPROVED_SECTIONS_3_2_3_3.tex 的差异只属于已记录 R07 引用/关联句精简。通过即一次性采用 C 的完整 Results 文件替换 P/sections/04_results_discussion.tex；不要先回填 R04、R06 再被完整 Results 覆盖，也不把 R05 证据表或更早候选句写入正文。若有明确的后续 R07 批准清单，则在已批准 R04/R06 基线上一次性构建并记录最终差异。保留 Fig.4–13、表、labels、D→B→C→A 和所有作者定稿数值。允许后续图路径技术重定向，不得改 3.5 文字。
- Introduction 与 Conclusions 保留 A 的当前 V3 源文件；不因为整合自动重新润色结论。自动编号应为 1 Introduction；2 Materials and Methods（2.1–2.6）；3 Results and Discussion（3.1–3.5）；4 Conclusions。检查所有活动嵌套输入的硬编码旧节号，必要的纯编号/路径修复单列。
- 图6/7 使用 A:R04_figures_6_7/figure_wrappers/fig6.tex、fig7.tex 的批准图注与 label，仅对独立稿图路径重定向；不要覆盖共享图源，不改图5。R04 其余原稿图形保持现有内容。

## 阶段 2：一次性组装 SI（以增量而非旧快照叠加）
以 A 的 P/supplementary_information.tex 原 S1–S3 为底稿。读 R03_methods/SI_MIGRATION_PLAN.md，依标签/小节锚点唯一插入 R03_methods/SI_additions/S2_candidate_models.tex（Model-family sensitivity check 前）、S3_pareto_definition.tex（Weight perturbation and ranking stability 前）、S4_mechanical_calculations.tex（原 S3 之后）。若已存在相同段/标签，只核对不重复插入。SI_PROPOSED_COMPLETE.tex 仅用于对账，不用它覆盖已整合 SI。然后追加 C:R07_references/PROPOSED_SI_SHAP_R07.tex 一次作为 S5；不要再追加 A:R04 的 SI_SHAP.tex。采用 A:R04_figures_6_7/figure_wrappers/fig7_supplementary_original.tex 的图注/标签，配套原整张 Fig.7 独立图件。保留原 S1–S26 公式及表、Data S1–S18 全部记录，新增编号由 LaTeX 自动生成；原数据不重算。SI 建立独立 BibTeX 引用表（共享只读 bib/references，elsarticle-num）；main 与 SI 独立编号，汇总按键去重。检查 main-/si- 外部引用前缀和对应标签。

## 阶段 3：一次引用与结构静态校验
递归展开真正活动的 input/include，忽略注释，统计所有 cite 及 bib 键、label、图表、公式；不把未输入旧文件的引用纳入。R07 已知组合直接键主49/SI5/并集54；如四篇学校文献另有已批准落位，预计58。当前远端只证实两篇学校文献在正文，四篇尚待安排（He2022_FeCrNiMnAlCET、Cui2025_FeCoNiCrMoNanoEutectic、Cui2025_FeCoNiCrMoCET、Jie2026_TiNStrengthDuctility）；六篇在文献池均保留。仅执行已有明确批准的落位，不编造引用、不使用 nocite 强行计数、不删 bib、不重新修改 3.5。若无新批准记录，按54键方案编译并在 QA 登记缺四篇最终引用，不阻断审阅 PDF；外置图注等实际计数以最终 aux/bbl 为准。检查所有引用键存在，未定义、重复 label、重复输入为零。R05 审查未闭合项只登记，禁止重新审计实验结果、重新计算模型或修改冻结数值。

## 阶段 4：400 DPI 图件派生与排版
本次为 400 DPI 审阅 PDF，不是替换高分辨率原档。主文与 SI 的全部实际插入图件均按最终物理尺寸统一处理：统计图、SEM、EDS、XRD、框架图、全组图以及 PDF/SVG 矢量图均可在独立 400 DPI 审阅版中栅格化；正文文本、公式、表格、图注及页码保持可搜索矢量/字体内容，绝对禁止整页 PDF 栅格化。若有 TikZ 等原生图，仅对图形本身输出独立栅格，不栅格化正文。高分辨率源、原始矢量、比例尺、科学标注、图内文字均不更改。
1. 收集全部实际 includegraphics（含递归图件 wrapper、SI、扩展名自动解析）。以原尺寸/原边界框测量一次布局：使用 graphicx draft 模式或在图像包含处记录已应用 width、height、keepaspectratio、trim/clip、scale、旋转等参数后的实际显示盒宽高；需要时仅运行一次轻量布局 pass（不产出正式审阅件）。不要简单把文件元数据改为 400 DPI。
2. 对每个实际展示实例按最终物理尺寸计算像素：W_px = round(400 × W_pt/72.27)，H_px 同理（若测量为 PDF bp 用72）。以原始图直接一次降采样，Pillow LANCZOS 等高质量滤波；矢量/PDF 按实际可见边界框直接400 DPI栅格输出，明确页码、crop/trim、透明度、色彩与坐标方向。保持宽高比；同一源若存在不同展示尺寸，则按需要生成各自副本避免有效 DPI 偏离；透明通道/ICC 尽量保留，PNG 或无损压缩优先，禁止强锐化、降噪、改变 SEM 像素内容或重复降采样。
3. 保留原排版宽高/比例；如已将 trim 物理裁进衍生图，移除重复裁剪参数并校验可见区域一致；不要重复 trim。使用独立图件路径重定向。若原始有效 DPI <400，不用插值伪造细节；优先找作者高分辨率原图，否则报告真实有效 DPI，保留低分辨率源并标记400 DPI一致性未完全达到。图件生成缓存以源 SHA256、展示尺寸、变换参数、算法为键，命中即复用。
4. 输出 IMAGE_400DPI_MANIFEST.csv：figure/panel、主文或SI、源路径/哈希、原像素、最终物理宽高、输出像素、预计/实际有效 x/y DPI、文件大小、重采样方法、状态。以 PDF pdfimages -list 及实际图像放置矩阵复核，而非仅文件 DPI 标签；主图有效 DPI 目标400、正常整数取整允许约±2%（必要时一次尺寸修正，仅重新生成异常图）。smask/透明蒙版等同图辅助对象单独解释，不当成新科学图。禁止通过整页重采样或 Ghostscript 全局粗暴压缩达标。原图物理显示若不够清楚，报告，不缩小字号/改科学内容。

## 阶段 5：单一构建链与收敛
保留 elsarticle [final,5p,times]、XeLaTeX、BibTeX、原 CJK 字体与风格；检查本机实际 Times New Roman/中文字体，缺字体记录并采用现有已批准配置，不能悄悄替换导致版式大变。构建目录和 jobname 唯一：HEA_v7_review_400dpi、HEA_v7_SI_400dpi；更新双方 externaldocument 到同一新 build 目录下对应无后缀 aux 路径，保留前缀。禁止读取 V3 老 aux。
从 manuscript/latex 使用 latexmk -xelatex -interaction=nonstopmode -halt-on-error -file-line-error -outdir=<new build dir> -jobname=<job> <独立主文或SI入口>，按本机 latexmk/BibTeX 路径行为调整（所有实际命令写日志）。首轮 main/SI 依次生成自身 aux/bbl；随后 main→SI 交替增量重编译，直到双方 aux 外部标签、引用和页码稳定、没有 unresolved rerun 警告。BibTeX 仅在相关 aux 引用集合变化时运行；不逐项全量 clean 重编译、不并行写同一构建目录、不人工编辑 bbl。第一次因对方 aux 尚不存在的外部引用警告只能作为 bootstrap；最终必须收敛。若 latexmk 在互引初次 bootstrap 阶段停止，先单次 XeLaTeX 生成双方 aux，再进入 latexmk 链。正常两轮以上交叉收敛，限定合理上限如5轮交叉增量，仍不收敛只定位具体 label/路径并报告。只在环境/构建缓存损坏时做一次独立目录 clean，禁止清理作者目录。
最终生成 MAIN 和 SI 两个原生 PDF，另可按原页合并为一个仅供阅读的 REVIEW_COMBINED_400dpi.pdf（不代替独立投稿文件，不将页面转为图像，书签/链接若有损失记录）。不得把多个未最终版本误当同一交付。

## 阶段 6：验收、回读与交付
- PDF实际页数、文件字节、有效图像 DPI、各页100%/200%渲染、图6/7、SEM比例尺、EDS图例、SI原Fig.7、断行/裁切/图文重叠检查。pdfinfo、pdfimages -list、pdffonts；用 PyMuPDF/Poppler 检查文本可选择。编译日志零 fatal、零缺图、零未定义 citation/reference、零重复 label、零缺字；有 overfull/underfull 逐条区分可接受与需修复，不以删科研内容解决。记录新旧 PDF 大小/页数及同机可测渲染时间；原 V3基线若已有真实报告，复用，不再编译一遍原版。400 DPI不保证符合所有目标期刊图件规范，不能宣称正式投稿图已优化；高分辨率版本保留。
- 对比批准文本哈希（排除必要图路径、章节编号、已批准 R07 变动），确认 Fig.1一次、正文 Fig.1–13、SI原Fig.7一组、SI S1–S5、主文4章，D→B→C→A，原数值、图注和正文对应。确认全链 bib 统计及学校六篇状态；列出摘要百分点、Fig.4相数据口径、Fig.6 macro AP、Fig.7/S12元数据、缺件/低分辨率等历史待办，不重新启动科学审核或偷偷修数字。
- 最后一次保护哈希核对：正式主稿、活动正式图、模型、排名、数据、BibTeX、原批准归档不变。输出实际编译的 PDF、SI、可选合订本、独立 TeX入口与最小依赖清单、INTEGRATION_MAP.csv、IMAGE_400DPI_MANIFEST.csv、CITATION_FINAL.csv、BUILD_LOG、PDF_QA.md、PROTECTION.csv、尚未解决问题清单。更新 PROJECT_HANDOFF_LOG 与 Issue #73 阶段记录，R08/R09只有实际验收通过才标记完成。上传独立 Draft PR，未合并；大 PDF/派生图优先使用现有允许的 artifact/LFS策略，若无法上传则记录本地真实路径和哈希，不能声称远端已交付。最终回复准确 commit、实际主文/SI页数/MB、有效DPI范围、引用数、保护状态及 blocker。状态按实际 COMPLETE_400DPI_REVIEW / PARTIAL_400DPI_REVIEW / BUILD_BLOCKED；不是正式投稿通过。不要另派多轮审查任务。
