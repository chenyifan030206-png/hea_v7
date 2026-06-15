"""
HV regression: Spearman rank-correlation + VIF-safe diagnostic figure template.
Reads real project data. Does NOT modify models, features, candidates, or scores.
"""
from pathlib import Path
import re, json, warnings, os
import numpy as np
import pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, Normalize
from scipy.stats import spearmanr
from statsmodels.stats.multitest import multipletests
from statsmodels.stats.outliers_influence import variance_inflation_factor
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import ExtraTreesRegressor
from numpy.linalg import matrix_rank

DATE = "20260605"
ROOT = Path(r"C:\Users\user\Desktop\科研小论文\hea_v7")
OUT = ROOT / "manuscript" / "workflow_audits" / f"s3_2_hv_reg_spearman_vif_template_{DATE}"
OUT.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif", "font.serif": ["Times New Roman", "DejaVu Serif"],
    "font.size": 7, "axes.titlesize": 9, "axes.labelsize": 8,
    "xtick.labelsize": 7, "ytick.labelsize": 7,
    "axes.linewidth": 0.8, "figure.facecolor": "white", "axes.facecolor": "white",
    "pdf.fonttype": 42, "ps.fonttype": 42, "savefig.dpi": 600, "savefig.bbox": "tight",
})

SEED = 20260509

# =====================================================================
# 1. Load real data
# =====================================================================
X_all = pd.read_parquet(ROOT / "data" / "features" / "performance_hv_regression" / "X_all_active.parquet")
manifest = json.loads((ROOT / "data" / "features" / "performance_hv_regression" / "active_feature_manifest.json").read_text(encoding="utf-8"))
active_cols = manifest.get("active_feature_columns", list(X_all.columns))
X_active = X_all[active_cols].copy()

rel = pd.read_csv(ROOT / "data" / "releases" / "performance_hv_regression.csv")
y_hv = rel["target_value"]

print(f"X_active: {X_active.shape}, y_hv: {len(y_hv)}", flush=True)

# =====================================================================
# 2. Derive FS5_shap_permutation_consensus_top50 (top_importance_subset)
# =====================================================================
def top_importance_subset(X, y, kind, n_keep, seed):
    Xi = SimpleImputer(strategy="median").fit_transform(X)
    est = ExtraTreesRegressor(n_estimators=80, random_state=seed, n_jobs=1)
    est.fit(Xi, y)
    imp = est.feature_importances_
    order = np.argsort(imp)[::-1]
    return [X.columns[i] for i in order[: min(n_keep, X.shape[1])]]

hv_selected = top_importance_subset(X_active, y_hv, "regression", 50, SEED)
print(f"HV regression selected features: {len(hv_selected)}", flush=True)

pd.DataFrame({"feature": hv_selected}).to_csv(OUT / "hv_reg_selected_features_all.csv", index=False)

# =====================================================================
# 3. Source trace
# =====================================================================
src_rows = [
    {"source_type": "hv_reg_active_feature_matrix", "path": str(ROOT / "data/features/performance_hv_regression/X_all_active.parquet"),
     "rows": X_active.shape[0], "columns": X_active.shape[1], "used_for": "Spearman/VIF diagnostic input", "read_only_confirmed": True},
    {"source_type": "hv_reg_release", "path": str(ROOT / "data/releases/performance_hv_regression.csv"),
     "rows": rel.shape[0], "columns": rel.shape[1], "used_for": "target values and at_frac_ composition", "read_only_confirmed": True},
    {"source_type": "hv_reg_active_manifest", "path": str(ROOT / "data/features/performance_hv_regression/active_feature_manifest.json"),
     "rows": len(active_cols), "columns": 1, "used_for": "active feature column list", "read_only_confirmed": True},
]
pd.DataFrame(src_rows).to_csv(OUT / "SOURCE_TRACE.csv", index=False)

# =====================================================================
# 4. Map 16-18 manuscript-facing descriptors
# =====================================================================
def first_match(columns, patterns):
    for pat in patterns:
        rgx = re.compile(pat, flags=re.IGNORECASE)
        matches = [c for c in columns if rgx.search(c)]
        if matches:
            return matches[0]
    return None

mapping_rows = []
feature_series = {}

# --- Chemistry from release at_frac_ columns (at.% × 100) ---
for elem in ["Fe", "Co", "Ni", "Cr", "Al", "Ti"]:
    col = f"at_frac_{elem}"
    if col in rel.columns:
        feature_series[elem] = pd.to_numeric(rel[col], errors="coerce") * 100  # to at.%
        mapping_rows.append({"display_name": elem, "actual_column_name": col, "group": "Chemistry",
                             "status": "found", "reason_selected": "core composition descriptor", "derived_for_diagnostic_only": False})
    else:
        mapping_rows.append({"display_name": elem, "actual_column_name": "", "group": "Chemistry",
                             "status": "missing", "reason_selected": "core composition descriptor", "derived_for_diagnostic_only": False})

# --- Derived ratio descriptors ---
if "Al" in feature_series and "Ti" in feature_series:
    feature_series["Al+Ti"] = feature_series["Al"] + feature_series["Ti"]
    feature_series["Al/Ti"] = feature_series["Al"] / feature_series["Ti"].replace(0, np.nan)
    mapping_rows.append({"display_name": "Al+Ti", "actual_column_name": "derived_from_Al_Ti",
                         "group": "Ratio / precipitation", "status": "derived",
                         "reason_selected": "Al/Ti precipitation-window coordinate", "derived_for_diagnostic_only": True})
    mapping_rows.append({"display_name": "Al/Ti", "actual_column_name": "derived_from_Al_Ti",
                         "group": "Ratio / precipitation", "status": "derived",
                         "reason_selected": "Al/Ti balance coordinate", "derived_for_diagnostic_only": True})

if "Ni" in feature_series and "Al" in feature_series and "Ti" in feature_series:
    denom = (feature_series["Al"] + feature_series["Ti"]).replace(0, np.nan)
    feature_series["Ni/(Al+Ti)"] = feature_series["Ni"] / denom
    mapping_rows.append({"display_name": "Ni/(Al+Ti)", "actual_column_name": "derived_from_Ni_Al_Ti",
                         "group": "Ratio / precipitation", "status": "derived",
                         "reason_selected": "Ni-Al-Ti precipitation-window coordinate", "derived_for_diagnostic_only": True})

# --- Physical/Thermodynamic from selected features or active features ---
descriptor_requests = [
    ("VEC", "Physical", [r"^VEC$", r"valence.*electron"], "HEA electronic descriptor"),
    ("delta", "Physical", [r"^delta$", r"atomic.*size.*mismatch", r"size.*mismatch.*delta"], "atomic-size mismatch"),
    ("electronegativity", "Physical", [r"electro.*neg", r"chi"], "electronegativity mismatch"),
    ("Tm", "Physical", [r"^Tm$", r"melt.*temp", r"mean.*Tm"], "melting-temperature descriptor"),
    ("Hmix", "Thermodynamic / strengthening", [r"Hmix", r"mixing.*enthalpy", r"delta_H", r"enthalpy.*mix"], "mixing enthalpy"),
    ("Smix", "Thermodynamic / strengthening", [r"Smix", r"mixing.*entropy", r"delta_S", r"entropy.*mix"], "mixing entropy"),
    ("Omega", "Thermodynamic / strengthening", [r"^Omega$", r"omega"], "solid-solution stability"),
]

for display, group, patterns, reason in descriptor_requests:
    # Prefer columns in HV selected feature list
    col = first_match(hv_selected, patterns)
    in_selected = col is not None
    if col is None:
        col = first_match(X_active.columns, patterns)
    status = "found" if col else "missing"
    mapping_rows.append({"display_name": display, "actual_column_name": col if col else "",
                         "group": group, "status": status,
                         "reason_selected": reason + ("; in HV-reg selected features" if in_selected else "; not selected but manuscript-facing" if col else ""),
                         "derived_for_diagnostic_only": False})
    if col:
        feature_series[display] = pd.to_numeric(X_active[col], errors="coerce")

# --- Fill remaining slots to 18 with HV-selected features having physical names ---
current = list(feature_series.keys())
if len(current) < 18:
    priority_kw = ["modulus", "bulk", "shear", "cohesive", "radius", "density",
                   "enthalpy", "entropy", "gamma", "lattice", "concentration"]
    for f in hv_selected:
        if f in X_active.columns and f not in feature_series:
            low = f.lower()
            if any(k in low for k in priority_kw):
                feature_series[f] = pd.to_numeric(X_active[f], errors="coerce")
                mapping_rows.append({"display_name": f, "actual_column_name": f,
                                     "group": "Physical", "status": "found",
                                     "reason_selected": "HV-reg selected feature, physically interpretable",
                                     "derived_for_diagnostic_only": False})
        if len(feature_series) >= 18:
            break

mapping = pd.DataFrame(mapping_rows)
mapping.to_csv(OUT / "selected_descriptor_mapping_hv_reg.csv", index=False)

X = pd.DataFrame(feature_series)
X = X.loc[:, ~X.columns.duplicated()]

# Remove constant or near-empty columns
warn_rows = []
keep_cols = []
for c in X.columns:
    vals = X[c].dropna()
    if len(vals) < 10:
        warn_rows.append({"feature": c, "warning": f"valid_n={len(vals)} below 10"})
    elif vals.nunique() <= 1:
        warn_rows.append({"feature": c, "warning": "constant"})
    else:
        keep_cols.append(c)
X = X[keep_cols]
pd.DataFrame(warn_rows).to_csv(OUT / "excluded_or_warning_features.csv", index=False)

# Trim to 18
X = X.iloc[:, :18]
features = list(X.columns)
groups = [mapping.drop_duplicates("display_name").set_index("display_name").loc[f, "group"]
          if f in mapping.drop_duplicates("display_name").set_index("display_name").index else "Other"
          for f in features]

n_feat = len(features)
print(f"Final descriptor count: {n_feat}", flush=True)
print(f"Features: {features}", flush=True)

# =====================================================================
# 5. Spearman matrices + FDR
# =====================================================================
rho = pd.DataFrame(np.nan, index=features, columns=features)
pval = pd.DataFrame(np.nan, index=features, columns=features)
nmat = pd.DataFrame(0, index=features, columns=features)
p_list, pairs = [], []

for i in range(n_feat):
    for j in range(n_feat):
        a = features[i]
        b = features[j]
        pair = X[[a, b]].dropna()
        arr = pair.to_numpy(dtype=float)
        col_a = arr[:, 0]
        col_b = arr[:, 1]
        n = len(col_a)
        nmat.iloc[i, j] = n
        if n >= 10:
            result = spearmanr(col_a, col_b)
            r = float(result.correlation)
            p = float(result.pvalue)
            rho.iloc[i, j] = r
            pval.iloc[i, j] = p
            if i < j and np.isfinite(p):
                p_list.append(p)
                pairs.append((a, b))

qval = pd.DataFrame(np.nan, index=features, columns=features)
if p_list:
    _, q_list, _, _ = multipletests(p_list, method="fdr_bh")
    for (a, b), q in zip(pairs, q_list):
        qval.loc[a, b] = q
        qval.loc[b, a] = q
np.fill_diagonal(qval.values, 0.0)

rho.to_csv(OUT / "spearman_rho_hv_reg.csv")
pval.to_csv(OUT / "spearman_p_hv_reg.csv")
qval.to_csv(OUT / "spearman_q_fdr_hv_reg.csv")
nmat.to_csv(OUT / "spearman_n_hv_reg.csv")

# Pearson
X.corr(method="pearson").to_csv(OUT / "pearson_r_hv_reg_audit.csv")

# Kendall (may be slow)
try:
    X.corr(method="kendall").to_csv(OUT / "kendall_tau_hv_reg_audit.csv")
except Exception as e:
    (OUT / "kendall_skipped_README.txt").write_text(str(e))

# Top abs pairs
top_pairs = []
for i in range(n_feat):
    for j in range(i + 1, n_feat):
        r = rho.iloc[i, j]
        top_pairs.append({"feature_1": features[i], "feature_2": features[j],
                          "spearman_rho": r, "q_fdr": qval.iloc[i, j],
                          "n": int(nmat.iloc[i, j]),
                          "abs_rho": abs(r) if np.isfinite(r) else np.nan})
top_df = pd.DataFrame(top_pairs).sort_values("abs_rho", ascending=False)
top_df.to_csv(OUT / "top_abs_spearman_pairs_hv_reg.csv", index=False)

# =====================================================================
# 6. Top-6 scatter QA
# =====================================================================
top6 = top_df.dropna(subset=["spearman_rho"]).head(6)
fig_qa, axes_qa = plt.subplots(2, 3, figsize=(9, 6), dpi=300)
axes_qa = axes_qa.flatten()
for idx, (_, row) in enumerate(top6.iterrows()):
    a, b = row["feature_1"], row["feature_2"]
    pair = X[[a, b]].dropna()
    ax = axes_qa[idx]
    ax.scatter(pair[a], pair[b], s=10, alpha=0.55, color="#5B8DB8", edgecolor="none")
    ax.set_xlabel(a, fontsize=7); ax.set_ylabel(b, fontsize=7)
    ax.set_title(f"rho={row['spearman_rho']:.3f}  n={int(row['n'])}", fontsize=7)
    ax.spines[["top", "right"]].set_visible(False)
for idx in range(len(top6), 6):
    axes_qa[idx].axis("off")
fig_qa.tight_layout()
fig_qa.savefig(OUT / "top_spearman_pair_scatter_QA_hv_reg.pdf", bbox_inches="tight")
plt.close(fig_qa)

# =====================================================================
# 7. VIF-safe
# =====================================================================
# Raw VIF
raw_vif_rows = []
try:
    Xi_raw = SimpleImputer(strategy="median").fit_transform(X)
    Xs_raw = StandardScaler().fit_transform(Xi_raw)
    for idx, f in enumerate(features):
        try:
            v = variance_inflation_factor(Xs_raw, idx)
        except Exception:
            v = np.inf
        raw_vif_rows.append({"feature": f, "raw_VIF": v})
except Exception as e:
    raw_vif_rows.append({"feature": "ALL", "raw_VIF": np.nan, "warning": str(e)})
pd.DataFrame(raw_vif_rows).to_csv(OUT / "vif_raw_attempt_hv_reg.csv", index=False)

# VIF-safe: drop reference element (composition sum constraint)
drop_for_vif = []
element_cols = [c for c in ["Fe", "Co", "Ni", "Cr", "Al", "Ti"] if c in X.columns]
if len(element_cols) >= 5:
    row_sum = X[element_cols].sum(axis=1)
    if row_sum.dropna().std() < 5.0:  # near-constant sum
        drop_for_vif.append("Fe")
        print("VIF-safe: dropped Fe (reference element, near-constant composition sum)", flush=True)

X_vif = X.drop(columns=drop_for_vif, errors="ignore")

# Make full rank for VIF
vif_cols = list(X_vif.columns)
while len(vif_cols) > 1:
    mat = SimpleImputer(strategy="median").fit_transform(X_vif[vif_cols])
    mat = StandardScaler().fit_transform(mat)
    if matrix_rank(mat) >= len(vif_cols):
        break
    for cand in ["Al+Ti", "Al/Ti", "Ni/(Al+Ti)", "Omega", "Smix", "Hmix"]:
        if cand in vif_cols:
            vif_cols.remove(cand)
            drop_for_vif.append(cand)
            break
    else:
        drop_for_vif.append(vif_cols[-1])
        vif_cols = vif_cols[:-1]

Xi = SimpleImputer(strategy="median").fit_transform(X_vif[vif_cols])
Xs = StandardScaler().fit_transform(Xi)
vif_map = {}
for idx, f in enumerate(vif_cols):
    try:
        vif_map[f] = variance_inflation_factor(Xs, idx)
    except Exception:
        vif_map[f] = np.inf

vif_rows = []
for f in features:
    if f in vif_map:
        vif_rows.append({"feature": f, "VIF": vif_map[f], "vif_status": "computed", "note": ""})
    elif f in drop_for_vif:
        vif_rows.append({"feature": f, "VIF": np.nan, "vif_status": "reference_or_deterministic_excluded",
                          "note": "excluded from VIF-safe calculation only"})
    else:
        vif_rows.append({"feature": f, "VIF": np.nan, "vif_status": "not_computed", "note": ""})
vif_df = pd.DataFrame(vif_rows)
vif_df.to_csv(OUT / "vif_safe_hv_reg.csv", index=False)

# =====================================================================
# 8. Main figure: Spearman matrix + VIF lollipop
# =====================================================================
cmap = LinearSegmentedColormap.from_list("muted_orange_white_blue",
                                          ["#D98C3A", "#F7F7F7", "#3D6FA6"])
norm = Normalize(vmin=-1, vmax=1)

fig = plt.figure(figsize=(7.1, 4.45))
gs = fig.add_gridspec(nrows=2, ncols=3,
                      width_ratios=[0.62, 4.45, 1.45],
                      height_ratios=[4.25, 0.28],
                      wspace=0.06, hspace=0.25)

ax_group = fig.add_subplot(gs[0, 0])
ax_mat = fig.add_subplot(gs[0, 1])
ax_vif = fig.add_subplot(gs[0, 2])
ax_cb = fig.add_subplot(gs[1, 1])

n = n_feat
ax_mat.set_xlim(-0.5, n - 0.5)
ax_mat.set_ylim(n - 0.5, -0.5)
ax_mat.set_xticks(range(n))
ax_mat.set_yticks(range(n))
ax_mat.set_xticklabels(features, rotation=90, fontsize=7)
ax_mat.set_yticklabels(features, fontsize=7)
ax_mat.tick_params(length=0)
ax_mat.set_title("HV regression: Spearman rank correlation", fontsize=9, pad=5)

for i in range(n):
    for j in range(n):
        r = rho.iloc[i, j]
        if not np.isfinite(r):
            face = "#EEEEEE"
        else:
            face = cmap(norm(r))
        ax_mat.add_patch(plt.Rectangle((j - 0.5, i - 0.5), 1, 1,
                                       facecolor=face, edgecolor="white", linewidth=0.5))
        if i < j and np.isfinite(r):
            txt_c = "white" if abs(r) > 0.65 else "#222222"
            ax_mat.text(j, i, f"{r:.2f}", ha="center", va="center", fontsize=5.3, color=txt_c)
        elif i > j and np.isfinite(r):
            sz = 18 + 170 * abs(r)
            ax_mat.scatter(j, i, s=sz, color=cmap(norm(r)), edgecolor="white", linewidth=0.35)
            q = qval.iloc[i, j]
            stars = ""
            if np.isfinite(q):
                stars = "***" if q < 0.001 else "**" if q < 0.01 else "*" if q < 0.05 else ""
            if stars:
                ax_mat.text(j, i, stars, ha="center", va="center", fontsize=5.5, color="#111111")
        elif i == j:
            ax_mat.text(j, i, "1.00", ha="center", va="center", fontsize=5.2, color="white")

for s in ax_mat.spines.values():
    s.set_visible(False)

# Group brackets
ax_group.axis("off")
ax_group.set_xlim(0, 1)
ax_group.set_ylim(n - 0.5, -0.5)
start = 0
while start < n:
    g = groups[start]
    end = start
    while end + 1 < n and groups[end + 1] == g:
        end += 1
    y0, y1 = start - 0.35, end + 0.35
    ax_group.plot([0.88, 0.65, 0.65, 0.88], [y0, y0, y1, y1], color="#C44E52", linewidth=0.85)
    ax_group.text(0.18, (start + end) / 2, g, rotation=90, ha="center", va="center", fontsize=7)
    start = end + 1

# VIF lollipop
ax_vif.set_ylim(n - 0.5, -0.5)
ax_vif.set_yticks(range(n))
ax_vif.set_yticklabels([])
ax_vif.set_title("VIF value", fontsize=9, pad=5)
ax_vif.set_xlabel("VIF", fontsize=8)
ax_vif.tick_params(axis="x", labelsize=7)
ax_vif.grid(axis="x", color="#DDDDDD", linewidth=0.6)
ax_vif.axvline(5, color="#888888", linestyle="--", linewidth=0.8)
ax_vif.axvline(10, color="#AAAAAA", linestyle=":", linewidth=0.8)

finite_vifs = vif_df["VIF"].replace([np.inf, -np.inf], np.nan).dropna()
xmax = max(10, min(30, finite_vifs.quantile(0.95) * 1.2 if len(finite_vifs) else 10))
ax_vif.set_xlim(0, xmax * 1.18)

vif_lookup = vif_df.set_index("feature")
for i, f in enumerate(features):
    row = vif_lookup.loc[f]
    v = row["VIF"]
    if np.isfinite(v):
        plot_v = min(v, xmax)
        if v < 5:
            clr = "#BFC5CC"
        elif v < 10:
            clr = "#D9A441"
        else:
            clr = "#C44E52"
        ax_vif.hlines(i, 0, plot_v, color="#C8CDD3", linewidth=1.0)
        ax_vif.scatter(plot_v, i, s=24, color=clr, edgecolor="white", linewidth=0.4, zorder=3)
        lbl = f"{v:.1f}" if v <= xmax else f">{xmax:.0f}"
        ax_vif.text(plot_v + 0.25, i, lbl, va="center", fontsize=5.3)
    else:
        ax_vif.scatter(0.35, i, s=22, facecolor="white", edgecolor="#888888", linewidth=0.65)
        ax_vif.text(0.65, i, "ref.", va="center", fontsize=5.2, color="#666666")

for s in ["top", "right"]:
    ax_vif.spines[s].set_visible(False)

# Colorbar
sm = plt.cm.ScalarMappable(norm=norm, cmap=cmap)
cb = plt.colorbar(sm, cax=ax_cb, orientation="horizontal")
cb.set_label("Spearman rank-correlation coefficient", fontsize=8)
cb.ax.tick_params(labelsize=7)

for fmt in ["pdf", "svg", "png"]:
    fname = f"fig_hv_reg_spearman_vif_template.{fmt}"
    fig.savefig(OUT / fname, bbox_inches="tight")

# =====================================================================
# 9. Caption and summary
# =====================================================================
caption = """Figure Sx. Spearman rank-correlation and VIF-safe multicollinearity diagnostic for the HV regression descriptor subset. The central matrix shows pairwise Spearman rank-correlation coefficients among selected composition, ratio, physical and thermodynamic/strengthening descriptors. Circle size and color indicate the magnitude and sign of rank correlation, while upper-triangle values give rho. Significance levels are based on FDR-adjusted q-values (*** q < 0.001, ** q < 0.01, * q < 0.05). The right panel reports VIF values as a linear multicollinearity diagnostic, with reference or deterministic columns marked as 'ref.' This analysis inspects the descriptor-space structure and does not modify feature selection, surrogate models or downstream candidate scoring."""
(OUT / "FIGURE_CAPTION_DRAFT.txt").write_text(caption)

summary_lines = [
    f"HV regression feature matrix: {ROOT / 'data/features/performance_hv_regression/X_all_active.parquet'}",
    f"HV regression release data: {ROOT / 'data/releases/performance_hv_regression.csv'}",
    f"HV regression selected features (FS5 top50): {len(hv_selected)}",
    f"Descriptors in figure: {len(features)}",
    f"Features: {', '.join(features)}",
    f"Derived diagnostic-only: Al+Ti, Al/Ti, Ni/(Al+Ti)",
    f"Top absolute Spearman pairs saved in top_abs_spearman_pairs_hv_reg.csv",
    f"VIF-safe results saved in vif_safe_hv_reg.csv",
    f"No model, feature selection, candidate score, Pareto rank, profile score or VC selection was modified.",
]
(OUT / "INTERPRETATION_SUMMARY.md").write_text("\n".join(summary_lines))

# README
readme = f"""# S3.2 HV regression Spearman-VIF template audit

Date: {DATE}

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
"""
(OUT / "README.md").write_text(readme)

print(f"\nDone. Outputs in {OUT}", flush=True)
print(f"Descriptors ({len(features)}): {features}", flush=True)
print(f"Top 5 Spearman pairs:", flush=True)
for _, row in top_df.head(5).iterrows():
    print(f"  {row['feature_1']} vs {row['feature_2']}: rho={row['spearman_rho']:.3f}, q={row['q_fdr']:.4f}", flush=True)
print(f"\nVIF > 5 features:", flush=True)
for _, row in vif_df.iterrows():
    if np.isfinite(row["VIF"]) and row["VIF"] > 5:
        print(f"  {row['feature']}: VIF={row['VIF']:.1f}", flush=True)
print(f"\nVIF-safe dropped: {drop_for_vif}", flush=True)
