# Label-Wise SHAP Figure QA

Date: 2026-06-16

Visual QA result:

- 3 x 3 panel grid confirmed.
- 9 phase-label panels confirmed.
- Each panel shows 10 ranked features from the source CSV.
- The former `unknown_phase` source label is displayed as `Unknown phase`.
- Common x-axis range is retained across panels.
- Feature names are readable.
- Bottom note retained: `Bars show label-wise mean absolute SHAP values for the frozen phase-risk multilabel surrogate.`

Protection checks:

- Source CSV was not modified.
- SHAP values were not recomputed.
- The figure was not inserted into LaTeX.
- Formal Fig.7, Fig.8, and Fig.9 image files were not modified.
