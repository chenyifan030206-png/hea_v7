# Wrong / Right Example Bank — HEA_v7

## 1. Figure reference
- **Wrong:** `图 3 展示了 benchmark 结果`
- **Right:** `Fig.~\ref{fig:model_benchmark} 展示了 benchmark 结果` or `\Figref{fig:model_benchmark} displays...`

## 2. Table reference
- **Wrong:** `表 2 总结了模型池`
- **Right:** `Table~\ref{tab:frozen_surrogate_models} 总结了模型池` or `\Tabref{tab:frozen_surrogate_models} summarizes...`

## 3. Equation reference
- **Wrong:** `式 2 中定义了 selection score`
- **Right:** `式~\eqref{eq:selection_score} 中定义了 selection score`

## 4. Citation
- **Wrong:** `[23]`
- **Right:** `\cite{Saito2015_PrecisionRecall}`

## 5. Caption label
- **Wrong:** `\caption{Figure 1: Framework overview...}` (elsarticle adds "Figure 1:" prefix)
- **Right:** `\caption{Framework overview...}` — elsarticle auto-generates "Fig. 1." prefix via `\captionsetup[figure]{name=Fig.,labelsep=period}`

## 6. Table caption with abbreviations
- **Wrong:** `\caption{...RF, random forest; ET, ExtraTrees; LogReg-L2, L2-regularized logistic regression...}`
- **Right:** `\caption{Task-wise benchmark model space and selected surrogate models.}` + `\begin{flushleft}\footnotesize RF, random forest; ET, ExtraTrees;...\end{flushleft}`

## 7. Label position
- **Wrong:** `\label{fig:x}\caption{...}`
- **Right:** `\caption{...}\label{fig:x}`

## 8. Figure font
- **Wrong:** Default Arial/Calibri from image generator
- **Right:** Times New Roman / LaTeX serif equivalent, upright roman

## 9. Table format
- **Wrong:** Screenshot PNG of a table
- **Right:** LaTeX `\begin{tabular}` with `booktabs`

## 10. PR-AUC formula
- **Wrong:** Only `Precision = TP/(TP+FP)` and `Recall = TP/(TP+FN)` without the integral/summation
- **Right:** `PR-AUC = \sum (R_m - R_{m-1}) P_m` with precision/recall defined for each operating point

## 11. Hyperlink color
- **Wrong:** Blue links treated as permanent requirement
- **Right:** `\usepackage[hidelinks]{hyperref}` — links active but black; QA blue mode optional

## 12. Float placement
- **Wrong:** Every float forced with `[H]` from float package
- **Right:** `[!t]` / `[!b]` / `[!htbp]` as appropriate; final layout pass after full text

## 13. Inline math with `\mathrm`
- **Wrong:** `(\mathrm{model}) combination` — `\mathrm` outside math mode → error
- **Right:** `\((\mathrm{model})\) combination` — properly wrapped in `\(...\)`

## 14. Equation with markdown artifacts
- **Wrong:** `\begin{equation} S_{\mathrm{sel}} ======= \overline{M} \end{equation}`
- **Right:** `\begin{equation} S_{\mathrm{sel}} = \overline{M} \end{equation}`
