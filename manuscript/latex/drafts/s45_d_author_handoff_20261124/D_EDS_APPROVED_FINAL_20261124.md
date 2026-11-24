# D 合金 EDS 图文勘误 — 作者批准版
日期：2026-11-24
基线：Draft PR #54，commit 85d9b41638284517e4621453e39e27b0c1a2c1a4。
本文件是作者最新批准的 EDS 局部正文修订，优先于本交接目录内此前所有 EDS 修订候选及指令。ChatGPT 已完成科学审核；Codex 仅回填、排版、编译、记录及推送，不做科学审核或二次润色。

## 1. 正文精确替换

文件：manuscript/latex/sections/04_results_discussion.tex

在 D 的第三自然段中，从“结合 Fig.~\ref{fig:alloy_d_microstructure_fracture_eds}(c) 中同视场的 SEM 与 EDS 面扫”开始，至紧接“激光重熔多主元合金的原位衍射研究表明”之前为止，替换成以下完整 LaTeX 文本（不要另起段落）。这是作者最后确认的文字，仅将文献标记、化学式和图号转换为现有 LaTeX 格式。

### BEGIN APPROVED TEXT

结合 Fig.~\ref{fig:alloy_d_microstructure_fracture_eds}(c) 中同视场的 SEM 与 EDS 面扫，可以进一步辨认枝晶主体与枝晶间的元素分布差异。Fe、Cr 在整个测区内保持广泛分布，Ni、Co 信号在枝晶主体内相对较高，而 Ti 沿枝晶间曲折的凝固轮廓呈现较明显的局部富集特征。这种分布与柱状枝晶生长过程中固液界面两侧的溶质重新分配有关。随着初生枝晶向液相内部生长，不同元素在固液两相中的分配行为使剩余液相的化学组成逐渐偏离初生固溶体，最终在枝晶之间保留局部成分差异。低 Ti 的 CoCrFeNiTi\(_{0.1}\) 激光熔覆合金中，枝晶区与枝晶间的 Ti 含量分别为 0.96 at.\% 和 15.78 at.\%，同时 Fe、Cr 向枝晶主体分配，说明较低的整体 Ti 含量下仍可发生显著的枝晶间 Ti 富集~\cite{Wang2020_CoCrFeNiTiCladding}。D 的 EDS 线扫进一步反映了不同元素在凝固组织中的分布差异。如 Fig.~\ref{fig:alloy_d_microstructure_fracture_eds}(d) 所示，Ti 信号在局部区域的增强伴随着 Fe、Cr 信号的降低，Ni、Co 在部分 Ti 信号较高的区域也有所增强。结合面扫中 Ti 沿枝晶间轮廓的分布特征，可以看出凝固过程中 Ti 向部分枝晶间区域发生分配，并伴随其他元素的局部重新分布，使枝晶主体与枝晶间形成不同的化学环境。

### END APPROVED TEXT

保留第三段之前的 SEM 形貌描述，以及其后自“激光重熔多主元合金的原位衍射研究表明”起的全部文字，不改 D1–D7 引用映射。D3 文献的 0.96 和 15.78 at.% 为已批准文献数据；不增加本研究线扫的坐标、信号数值、距离转换或额外机制推论。

删除源码中此前两行待审核注释（% Pending author review (Fig. 10(d), sealed paragraph 3): 及下一行 % Al、Ni 和 Co 并未随末端 Ti 信号共同增强，与面扫中枝晶间 Ti 的选择性增强相对应。）。历史审计中原句继续保留。

## 2. Fig. 10(d) 图注事实勘误
保持现有图注其他部分原样，只将：
(d) EDS line-scan profiles along the indicated scanning path.
替换为：
(d) heatmap of relative EDS signal variations along the normalized scan position, expressed as within-channel robust deviations from the median.
依据：作者上传的最终组图 (d) 的实际色标为 Within-channel robust deviation from median (a.u.)，横坐标为归一化位置；图注不再声称存在图示扫描轨迹。不修改 Dcombo.png。

## 3. 执行与保护
接续 PR #54 当前工作分支 codex/s45-d-formal-integration-20261124。先读取本文件完整内容及当前工作树；不 checkout、不 merge 交接分支，不 reset 或覆盖未提交工作。执行上述两处指定替换及删除两行已解决注释，不再进行任何文字修改或科学审核。保留七段结构、所有其他正文、BibTeX、图件和数据，保留 A/B/C 及总结的源文件留位。按现有 XeLaTeX/BibTeX 流程编译，报告机械编译结果；更新现有工作记录，注明该修改来自 ChatGPT 审核及作者批准。推送到现有 Draft PR #54，不合并，不创建重复 PR。返回实际 diff、PDF 路径、编译日志结果、exact commit SHA 和 PR 链接，由 ChatGPT 复核。完成后停止。