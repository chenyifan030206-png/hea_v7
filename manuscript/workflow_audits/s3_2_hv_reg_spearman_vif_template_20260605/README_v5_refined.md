# HV regression Spearman-VIF v5 refined

Changes from v4:
- Al+Ti (deterministic composite) removed from VIF panel;
  retained in Spearman correlation matrix.
- VIF axis capped at 30; values >= 30 labelled as ">=30".
  VIF values are shown as a descriptor-space multicollinearity
  diagnostic; high VIF values are retained rather than suppressed;
  the plotting range is capped at 30 for readability.
- Lower triangle: each cell is a bounded 1x1 square with a Circle
  patch centered in the cell; radius linearly mapped from
  abs(rho) with r_min=0.05, r_max=0.36, strictly within bounds.
- Upper triangle rho heatmap retained.
- Top x-axis labels retained.
- No left-side group annotations or brackets.
- No data, model, feature selection, candidate scoring,
  T1--T5, Pareto, profile, or VC changes.
