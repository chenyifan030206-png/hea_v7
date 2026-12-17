# V2 编译与逐页检查

从独立 worktree 的 `manuscript/latex` 调用 `latexmk -cd- -xelatex -interaction=nonstopmode -file-line-error -halt-on-error -outdir=drafts/condensed_20261209/build/review_v2_20261210 -jobname=...`。先用 V1 的主稿 AUX 引导 SI，之后编译实际 V2 主稿（含 BibTeX），再以实际 V2 主稿的 AUX 稳定重建 SI。两个 AUX 最终均来自 V2；主稿到 Fig. S1 的引用显示 S1，目标位于 S4。保持 Elsevier 双栏主稿与独立单栏 SI。

| 成品 | 物理页数 | 未定义引用/文献、重复标签、缺图/字形、致命错误 | Overfull | Underfull hbox |
| --- | ---: | --- | ---: | ---: |
| 主稿 | 24 | 0 | 0 | 17 |
| SI | 11 | 0 | 0 | 2 |

主稿保留一个原有 xeCJK typewriter family 警告；构建环境有 Perl locale fallback，不影响输出。与 V1 相比，无新增溢出。主稿 75 条实际文献，顺序不变。完整 XeLaTeX/BibTeX 日志、控制台记录、各页渲染图及第 20 页高分辨率图保留在本地 V2 输出目录，不上传实验图或 PDF。

| 物理页 | 实际版面检查 |
| --- | --- |
| 主稿 1–2 | 首页 Abstract V4、关键词、标题作者与双栏正文完整；Introduction、框架和 Methods 承接正常。 |
| 主稿 3–4 | Fig. 1、Table 1、Fig. 2 及公式完整。 |
| 主稿 5–7 | Fig. 3、Table 2 及 Methods 多行公式均在栏内。 |
| 主稿 8–12 | Fig. 4–8 按顺序显示，面板及图注无裁切。 |
| 主稿 13–14 | Table 3、Fig. 9 位于第 13 页；第 14 页正文接续。 |
| 主稿 15–19 | Fig. 10 D、Fig. 11 B、Fig. 12 C、Fig. 13 A 分别位于 15、16、18、19 页；第 17 页为 C 讨论。组图及标签、比例尺随已有本地审阅原图正常显示。 |
| 主稿 20 | Conclusions 概述和（1）–（4）完整位于右栏。Fe 化学式在 Co/Ni 元素间安全断行；上下标、单位、百分号正常，栏底无裁切。 |
| 主稿 21–24 | 参考文献连续，最后一条为 75。 |
| SI S1–S3 | 数据表、描述符和筛选公式可读，编号正常。 |
| SI S4–S6 | Fig. S1、评价公式、模型和性能表完整。 |
| SI S7–S9 | Fig. S2、SHAP 表、成分窗口与筛选规则跨页正常。 |
| SI S10–S11 | S4 力学表、派生公式、成分/描述符表、S4.4 及数据索引完整。 |

本地主稿 SHA-256：`66b48178de8a3566cd98b09f22d52f937bbd3613487fb5c6085f5bd7a17aebb2`。本地 SI SHA-256：`d5f32126d030b19ba58120a2536bc338efb6c30c98543b7883526c1c9d5c0143`。
