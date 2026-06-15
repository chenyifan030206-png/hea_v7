# S3.2 HV regression Spearman-VIF template audit

Date: 20260605

## Objective
Generate task-specific Spearman rank-correlation + VIF-safe diagnostic figure
for the HV regression selected-feature subset as a template for the other 5 task lines.

## Key outputs
- selected_descriptor_mapping_hv_reg.csv: mapping of display names to actual columns
- spearman_rho_hv_reg.csv: Spearman rho matrix
- spearman_q_fdr_hv_reg.csv: FDR-adjusted q-values
- vif_safe_hv_reg.csv: VIF-safe values with exclusion notes
- fig_hv_reg_spearman_vif_template.pdf/png/svg: main figure
- top_abs_spearman_pairs_hv_reg.csv: top absolute Spearman pairs
- top_spearman_pair_scatter_QA_hv_reg.pdf: QA scatter for top 6 pairs

## Protection
- No models, feature selections, candidate scores, T1-T5, Pareto ranks,
  profile scores, or VC selections were modified.
- Al+Ti, Al/Ti, Ni/(Al+Ti) are derived diagnostic-only variables.
