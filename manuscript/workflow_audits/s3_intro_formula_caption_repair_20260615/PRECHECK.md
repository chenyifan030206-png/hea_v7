# Precheck
Date: 2026-06-15

## Conflict markers in sections/main/handoff/repository
manuscript/PROJECT_HANDOFF_LOG.md:451:<<<<<<< HEAD
manuscript/PROJECT_HANDOFF_LOG.md:452:=======
manuscript/PROJECT_HANDOFF_LOG.md:526:>>>>>>> 04f769c (version 2)
manuscript/latex/sections\01_introduction.tex:10:<<<<<<< HEAD
manuscript/latex/sections\01_introduction.tex:12:=======
manuscript/latex/sections\01_introduction.tex:14:>>>>>>> 04f769c (version 2)

## Fig.3 caption locator
manuscript/latex/figures/fig3\fig3_model_benchmark.tex:4:\caption{Task-wise deconflicted benchmark comparison for protected downstream surrogate models. Bars show the selection score computed under the frozen benchmark protocol on task-specific frozen feature subsets. Red bars indicate the protected frozen surrogate models used for downstream evidence-line construction; neutral bars indicate representative greenleaf model-family comparators after removing task-wise winning post-freeze challenger comparators from the manuscript-facing display. Dummy baselines are retained in the workflow audit but omitted from the manuscript-facing figure to avoid compressing the comparison scale. RF, random forest; ET, ExtraTrees; HGB, HistGradientBoosting; GBM, GradientBoosting; LogReg-L2, L2-regularized logistic regression; SVC, support-vector classifier; KNN, k-nearest neighbors; GNB, Gaussian naive Bayes; ovr, one-vs-rest.}

## S3 micro/macro labels
105:相较于总体准确率，PR-AUC 更直接反映目标正类在不同阈值下的识别能力，适用于高硬度、高强度或延性安全这类正类比例不均衡的筛选任务~\cite{Saito2015_PrecisionRecall}。对于 phase-risk，多标签主指标采用 micro-averaged PR-AUC。该指标将所有相标签下的 label--sample decisions 统一汇总后计算 precision--recall 响应：
112:\label{eq:micro_prauc}
126:\label{eq:micro_precision_recall}
130:候选模型池按照任务类型设置。HV regression 比较 Ridge、ElasticNet、random-forest regressor 和 ExtraTrees regressor；HV-high、YS-high、UTS-high 和 EL-good 比较 L2-regularized logistic regression、random-forest classifier 和 ExtraTrees classifier；phase-risk 比较 one-vs-rest ExtraTrees、one-vs-rest random forest、one-vs-rest K-nearest neighbors、one-vs-rest logistic regression、one-vs-rest linear SVC 和 one-vs-rest Gaussian naive Bayes 多标签方案，并以 micro-averaged PR-AUC 作为主选择指标。
134:图~\ref{fig:model_benchmark} 汇总了六个任务的 benchmark selection scores，并据此确定 frozen surrogate models。HV regression 入选 ExtraTrees regressor；HV-high、YS-high、UTS-high 和 EL-good 入选 random-forest classifier；phase-risk 入选 one-vs-rest random forest multilabel classifier。更新后的 phase-risk panel 采用 micro-averaged PR-AUC 作为多标签任务的主指标，并在相同 benchmark selection protocol 下比较六个 one-vs-rest comparator；其他五个任务的模型池和 benchmark results 保持不变。入选模型均属于树集成模型族，该类模型适用于处理非线性描述符响应和特征交互~\cite{Breiman2001_RandomForests,Geurts2006_ExtraTrees}。

## Table 2 old caption locator
142:\caption{Task-wise benchmark model space and selected surrogate models.}
