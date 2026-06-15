# HV regression Spearman correlation matrix ¡ª standalone square-cell version

- VIF panel completely removed; figure is Spearman matrix only.
- All cells are enforced as perfect squares via set_aspect('equal').
- Upper triangle: rho value heatmap (diverging orange/white/blue).
- Lower triangle: bounded Circle bubbles, radius scaled by |rho|
  (r_min=0.05, r_max=0.38), strictly within each cell.
- Significance stars use FDR-adjusted q-values (*** q<0.001, ** q<0.01, * q<0.05).
- No title, no left group labels, no red brackets.
- x-axis labels at top, rotated 90 deg.
- No data, correlation values, significance results, or feature sets were modified.
