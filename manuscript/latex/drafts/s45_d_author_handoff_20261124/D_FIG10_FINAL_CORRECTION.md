# Fig. 10 D 合金图文定向勘误 — ChatGPT 审核交接
日期：2026-11-24
基线：PR #54，commit 85d9b41638284517e4621453e39e27b0c1a2c1a4。
本文件取代 D_EDS_TARGETED_REVIEW.md 的待确认状态。ChatGPT 已直接查看作者上传的 Dcombo(2).png（1467×2047）及 D2-X2 原始仪器线扫和 D2-M1 面扫，按项目写作 skills 完成图文复核。上一轮提出的成分、SHAP、引用、其他段落改写全部撤回。Codex 不负责科学审核，仅执行下列确切勘误、排版、编译和记录。

## 修改 1：第三段两句线扫描述（唯一正文修改）
在 PR #54 的 04_results_discussion.tex 中，找到从“D 的 EDS 线扫进一步呈现出与上述凝固分配规律相近的空间响应”起，到“而 Fe、Cr 在该位置同步降低。”止的连续文字。原位置后接“激光重熔多主元合金的原位衍射研究表明”。以以下完整 LaTeX 文本替换上述两句，其余第三段全部保持原样：

D 的 EDS 线扫进一步呈现出与上述凝固分配规律相近的空间响应。Fig.~\ref{fig:alloy_d_microstructure_fracture_eds}(d) 中，Ti 信号在扫描起始位置相对增强，进入中间区域后发生回落并伴随多次局部起伏，在接近扫描末端时再次显著提高，而 Fe、Cr 在该区段保持较低的信号水平。Ni、Co 信号则在接近扫描末端时先降低后回升，呈现出与 Ti 不同的空间分布特征。

删除此前的两行源文件待审核注释（% Pending author review ... 与下一行旧句），保留原句及修订依据在既有审计中。不恢复“Al、Ni 和 Co 并未随末端 Ti 信号共同增强”这一旧句。

## 修改 2：图注仅替换最后 (d) 子句
旧：(d) EDS line-scan profiles along the indicated scanning path.
新：(d) heatmap of within-channel robust deviations of EDS signals from their respective medians as a function of normalized scan position.

图注的 (a, a1)、(b, b1)、(c) 及开头一律不动。保持 Dcombo.png 原字节、布局、标注、色标及图号。

## ChatGPT 图像判读记录（仅内部记录，不写入正文）
- (d) 横坐标 0–1；色标明示 Within-channel robust deviation from median (a.u.)。独立通道的相对信号，不是元素浓度或跨通道可比较的绝对含量。
- 图中 Ti 在起始处增强、中部局部增强、末段约 0.92–1.00 持续较高；Fe、Cr 在末段低；Ni、Co 末段先降后回升；Al 也有波动。原始约22 μm 线扫中 Ni、Co 在约17–19 μm增强、约21 μm下降后回升，Ti在20–22 μm增强，支持该归一化图的主要变化趋势。不得将历史审计中的6.96 μm直接套用到最终图；不需在正文添加距离换算。
- (a/a1) 柱状枝晶及枝晶间形貌、(b/b1) 颈缩及韧窝撕裂棱、(c) Ti局部增强与正文主线相容。面扫和线扫没有逐点配准证据，不能把局部信号当作相鉴定或定量分配系数。本次不修改这些段落。

## 执行要求
在 PR #54 现有工作分支上继续；不 checkout 或 merge 本交接分支。只执行上述两处确切替换及删除已处理的待审核注释。七段其余文字、引用、数据、其他图注和章节保持不变；不自行润色或做科学审查，不启动 A/B/C。运行既有 XeLaTeX/BibTeX 编译流程，检查编译退出状态、引用解析和版面输出；更新现有审计和 handoff，仅记录实施内容及机械编译结果。推送到现有 Draft PR #54，不合并。返回实际 diff、PDF 路径、exact commit、PR链接及编译结果，由 ChatGPT 负责复核。