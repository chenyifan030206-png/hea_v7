# Data Provenance And Release QA Facts

## 数据来源 / release paths
- `data/releases/`：存在于 protected paths，未修改；具体 release inventory 需进一步读取。
- `data/features/`：存在于 protected paths，未修改；用于 feature matrix。
- `reports/feature_optimized_mainline_final_innovation_seal/`：当前 final innovation ML 主线 artifact 目录。

## release QA / cleaning facts
- `99_final_innovation_seal_report.md` 记录：dataset/, data/releases/, data/features/, sealed feature releases, sealed benchmark artifacts, sealed deployment artifacts, sealed candidate artifacts, sealed candidate ranking were not modified。
- `CH03_1_STATUS_SUMMARY.md` 记录：release statistics, thresholds, positive ratios, duplicate QA, phase-label QA 需要 SI 或 Results 4.1。

## inclusion / exclusion / forbidden data
- 当前 audit boundary 排除 bridge, NanoIndent, DFT/OQMD/AFLOW, DISMA, CALPHAD prior-only, trial-only data as mainline evidence。
- old C0/C1/C2/C3/R1 和 final_v3 是 legacy / old branch，不作为当前 final innovation CAND 主线。

## 缺口
- 当前未抽取完整 source -> inclusion/exclusion -> duplicate QA -> label QA 原始表。
- 当前未定位完整 release summary 文件，需后续只读展开。
