# Introduction LaTeX Edit Log

## 编辑对象

- 主模板：`manuscript/latex/main_elsevier.tex`
- Introduction 文件：`manuscript/latex/sections/01_introduction.tex`
- 备份文件：`manuscript/latex/sections/01_introduction.tex.bak_before_intro_draft_v1`

## 编辑内容

- 将原占位符替换为中文 Introduction 初稿。
- 保留原有 `\section{Introduction}` 和 `\label{sec:introduction}`。
- 使用 `main_elsevier.tex` 中的 numbered citation 风格，即 `\cite{...}`。
- 正文共 6 段，按以下逻辑展开：
  1. 合金设计中的强度、延性和相稳定折中。
  2. HEA/MPEA 的高维成分机会和复杂性。
  3. FeCoNiCrAlTi 体系的析出强化机会与相风险。
  4. ML-assisted alloy design 的作用与单目标/黑箱化局限。
  5. 本文 multi-objective collaborative screening framework。
  6. VC validation compositions 与 laser-cladding validation 路线。

## 边界确认

- 未编辑其他 section 文件。
- 未编辑 `manuscript/latex/bib/references.bib`。
- 未修改数据集、模型、候选、SHAP、图件或实验 artifact。
- 未生成图件。
- 未重跑分析。
