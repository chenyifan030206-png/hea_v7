# Fig. 5 / Fig. 6 / Fig. 7 数据准备状态

## Fig. 5
- benchmark data available: yes
- feature optimization before/after data available: partial
- final performance data available: yes
- OOF parity/residual data available: yes
- missing data: error quantile/high-error definition 未在 OOF 表中统一确认。

## Fig. 6
- raw SHAP values available: yes
- matched feature values available: yes
- top feature summary available: yes
- OOD/calibration/Track B data available: partial
- missing data: 未发现 Fig. 6 原始 SHAP / matched feature-value 层面的阻断性缺口；仍需后续绘图时确认列匹配和样本对齐。

## Fig. 7
- candidate pool available: yes
- candidate scores/ranking available: yes
- shortlist available: yes
- CAND composition/role data available: yes for shortlist + CAND-center reference from project boundary。
- candidate-space constraints available: partial，若没有单独 constraint/space 构建文件，需要从 ranking/score columns 和 framework/audit 中追踪。
