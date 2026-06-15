"""
HV regression Spearman-VIF v2: upper-triangle heatmap + lower-triangle rank scatter.
Reads pre-computed rho, qval, VIF from v1 audit. Reuses real feature matrix for scatters.
"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
from matplotlib.colors import LinearSegmentedColormap, Normalize
import numpy as np
import pandas as pd
from pathlib import Path
import os

ROOT = Path(r"C:\Users\user\Desktop\科研小论文\hea_v7")
IN_DIR = ROOT / "manuscript/workflow_audits/s3_2_hv_reg_spearman_vif_template_20260605"
OUT_DIR = IN_DIR  # same directory, v2 files

# ---- Read pre-computed CSVs ----
rho   = pd.read_csv(IN_DIR / "spearman_rho_hv_reg.csv", index_col=0)
qval  = pd.read_csv(IN_DIR / "spearman_q_fdr_hv_reg.csv", index_col=0)
vif   = pd.read_csv(IN_DIR / "vif_safe_hv_reg.csv")
mapping = pd.read_csv(IN_DIR / "selected_descriptor_mapping_hv_reg.csv")

features = list(rho.index)
n = len(features)

# Display labels: shorten long names
def short_label(name):
    replacements = {
        "shear_modulus_GPa_weighted_std": "shear modulus",
        "metallic_radius_weighted_mean": "metallic radius",
        "atomic_radius_weighted_mean": "atomic radius",
        "bulk_modulus_GPa_weighted_std": "bulk modulus",
        "electronegativity": "electroneg.",
    }
    return replacements.get(name, name)

display_labels = [short_label(f) for f in features]

# Group assignment from mapping
group_lookup = mapping.drop_duplicates("display_name").set_index("display_name")["group"].to_dict()
# For features not matching display names exactly, try fuzzy
groups = []
for f in features:
    g = group_lookup.get(f, None)
    if g is None:
        # try matching by actual column name
        match = mapping[mapping["actual_column_name"] == f]
        if len(match) > 0:
            g = match.iloc[0]["group"]
        else:
            g = "Other"
    groups.append(g)

# ---- Load real feature data for scatter ----
import json, re
from sklearn.impute import SimpleImputer

X_all = pd.read_parquet(ROOT / "data/features/performance_hv_regression/X_all_active.parquet")
manifest = json.loads((ROOT / "data/features/performance_hv_regression/active_feature_manifest.json").read_text(encoding="utf-8"))
active_cols = manifest.get("active_feature_columns", list(X_all.columns))
X_active = X_all[active_cols].copy()
rel = pd.read_csv(ROOT / "data/releases/performance_hv_regression.csv")

# Build the same feature_series as v1
feature_series = {}
for elem in ["Fe", "Co", "Ni", "Cr", "Al", "Ti"]:
    col = f"at_frac_{elem}"
    if col in rel.columns:
        feature_series[elem] = pd.to_numeric(rel[col], errors="coerce") * 100

if "Al" in feature_series and "Ti" in feature_series:
    feature_series["Al+Ti"] = feature_series["Al"] + feature_series["Ti"]
    feature_series["Al/Ti"] = feature_series["Al"] / feature_series["Ti"].replace(0, np.nan)
if "Ni" in feature_series and "Al" in feature_series and "Ti" in feature_series:
    denom = (feature_series["Al"] + feature_series["Ti"]).replace(0, np.nan)
    feature_series["Ni/(Al+Ti)"] = feature_series["Ni"] / denom

# Map display names to actual columns for remaining features
for _, row in mapping.iterrows():
    dn = row["display_name"]
    ac = row["actual_column_name"]
    if dn not in feature_series and ac and ac in X_active.columns:
        feature_series[dn] = pd.to_numeric(X_active[ac], errors="coerce")
    elif dn not in feature_series and ac and ac in rel.columns:
        feature_series[dn] = pd.to_numeric(rel[ac], errors="coerce")

X = pd.DataFrame({k: v for k, v in feature_series.items() if k in features})
X = X.loc[:, ~X.columns.duplicated()]

# ---- Rank-normalize each feature to [0, 1] ----
X_rank = X.rank(pct=True)  # percentile ranks

# ---- Style ----
plt.rcParams.update({
    "font.family": "serif", "font.serif": ["Times New Roman", "DejaVu Serif"],
    "font.size": 7, "axes.titlesize": 9, "axes.labelsize": 8,
    "xtick.labelsize": 7, "ytick.labelsize": 7,
    "axes.linewidth": 0.8, "figure.facecolor": "white", "axes.facecolor": "white",
    "pdf.fonttype": 42, "ps.fonttype": 42, "savefig.dpi": 600, "savefig.bbox": "tight",
})

cmap = LinearSegmentedColormap.from_list(
    "muted_orange_white_blue", ["#D98C3A", "#F7F7F7", "#3D6FA6"])
norm = Normalize(vmin=-1, vmax=1)

# ---- Build figure ----
fig = plt.figure(figsize=(7.6, 4.75))
gs = GridSpec(nrows=2, ncols=3,
              width_ratios=[0.52, 4.65, 1.55],
              height_ratios=[4.45, 0.28],
              wspace=0.045, hspace=0.22,
              left=0.05, right=0.97, top=0.92, bottom=0.13)

ax_group = fig.add_subplot(gs[0, 0])
ax_mat   = fig.add_subplot(gs[0, 1])
ax_vif   = fig.add_subplot(gs[0, 2])
ax_cb    = fig.add_subplot(gs[1, 1])

# ---- Matrix axes ----
ax_mat.set_xlim(-0.5, n - 0.5)
ax_mat.set_ylim(n - 0.5, -0.5)
ax_mat.set_xticks(range(n))
ax_mat.set_yticks(range(n))
ax_mat.set_xticklabels(display_labels, rotation=90, ha="center", va="bottom", fontsize=7)
ax_mat.set_yticklabels(display_labels, fontsize=7)
ax_mat.tick_params(length=0)

# Move x labels to top
ax_mat.xaxis.tick_top()
ax_mat.xaxis.set_label_position("top")
ax_mat.tick_params(axis="x", top=True, bottom=False, labeltop=True, labelbottom=False, pad=2, length=0)

# ---- Upper triangle: heatmap with rho values ----
for i in range(n):
    for j in range(i, n):
        r = rho.iloc[i, j]
        if i == j:
            face = "#4A6FA5"  # diagonal blue
            ax_mat.add_patch(plt.Rectangle((j - 0.5, i - 0.5), 1, 1,
                           facecolor=face, edgecolor="white", linewidth=0.5))
            ax_mat.text(j, i, "1.00", ha="center", va="center", fontsize=5.2, color="white")
        elif np.isfinite(r):
            face = cmap(norm(r))
            ax_mat.add_patch(plt.Rectangle((j - 0.5, i - 0.5), 1, 1,
                           facecolor=face, edgecolor="white", linewidth=0.5))
            txt_c = "white" if abs(r) > 0.62 else "#222222"
            ax_mat.text(j, i, f"{r:.2f}", ha="center", va="center", fontsize=5.4, color=txt_c)
        else:
            ax_mat.add_patch(plt.Rectangle((j - 0.5, i - 0.5), 1, 1,
                           facecolor="#EEEEEE", edgecolor="white", linewidth=0.5))

# ---- Lower triangle: rank scatter ----
for i in range(n):
    for j in range(i):
        r = rho.iloc[i, j]
        if not np.isfinite(r):
            ax_mat.add_patch(plt.Rectangle((j - 0.5, i - 0.5), 1, 1,
                           facecolor="#F5F5F5", edgecolor="white", linewidth=0.2))
            continue

        # Get rank data
        a_name = features[i]
        b_name = features[j]
        pair = X_rank[[a_name, b_name]].dropna()
        if len(pair) < 10:
            ax_mat.add_patch(plt.Rectangle((j - 0.5, i - 0.5), 1, 1,
                           facecolor="#F5F5F5", edgecolor="white", linewidth=0.2))
            continue

        rx = pair.iloc[:, 1].to_numpy(dtype=float)  # column j (x-axis)
        ry = pair.iloc[:, 0].to_numpy(dtype=float)  # column i (y-axis)

        # Scale to cell coordinates [j-0.45, j+0.45] × [i-0.45, i+0.45]
        sx = j - 0.42 + 0.84 * rx
        sy = i - 0.42 + 0.84 * (1.0 - ry)  # flip y: high rank → top of cell

        scatter_color = cmap(norm(r))
        ax_mat.scatter(sx, sy, s=2.0, color=scatter_color, alpha=0.35, edgecolor="none", linewidth=0)

        # q-value stars (small, centered in cell)
        q = qval.iloc[i, j]
        if np.isfinite(q):
            stars = "***" if q < 0.001 else "**" if q < 0.01 else "*" if q < 0.05 else ""
            if stars:
                ax_mat.text(j, i - 0.38, stars, ha="center", va="bottom", fontsize=4.8, color="#333333")

for s in ax_mat.spines.values():
    s.set_visible(False)

# ---- Group brackets ----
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
    ax_group.plot([0.88, 0.65, 0.65, 0.88], [y0, y0, y1, y1],
                  color="#C44E52", linewidth=0.85)
    ax_group.text(0.18, (start + end) / 2, g, rotation=90,
                  ha="center", va="center", fontsize=7)
    start = end + 1

# ---- VIF lollipop ----
ax_vif.set_ylim(n - 0.5, -0.5)
ax_vif.set_yticks(range(n))
ax_vif.set_yticklabels([])
ax_vif.set_title("VIF", fontsize=9, pad=5)
ax_vif.set_xlabel("Value", fontsize=8)
ax_vif.tick_params(axis="x", labelsize=7)
ax_vif.grid(axis="x", color="#DDDDDD", linewidth=0.6)
ax_vif.axvline(5, color="#888888", linestyle="--", linewidth=0.8)
ax_vif.axvline(10, color="#AAAAAA", linestyle=":", linewidth=0.8)

vif_lookup = vif.set_index("feature")
finite_vifs = vif_lookup["VIF"].replace([np.inf, -np.inf], np.nan).dropna()
xmax = max(10, min(30, finite_vifs.quantile(0.95) * 1.2 if len(finite_vifs) else 10))
ax_vif.set_xlim(0, xmax * 1.18)

for i, f in enumerate(features):
    if f not in vif_lookup.index:
        continue
    row = vif_lookup.loc[f]
    v = row["VIF"]
    status = row.get("vif_status", "computed")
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

# ---- Colorbar ----
sm = plt.cm.ScalarMappable(norm=norm, cmap=cmap)
cb = plt.colorbar(sm, cax=ax_cb, orientation="horizontal")
cb.set_label("Spearman rank-correlation coefficient", fontsize=8)
cb.ax.tick_params(labelsize=7)

# ---- Save ----
for fmt in ["pdf", "svg", "png"]:
    fname = f"fig_hv_reg_spearman_vif_template_v2_scatter.{fmt}"
    fig.savefig(OUT_DIR / fname, bbox_inches="tight")

# ---- Display label mapping ----
pd.DataFrame({"feature": features, "display_label": display_labels, "group": groups}) \
    .to_csv(OUT_DIR / "display_label_mapping_hv_reg_v2_scatter.csv", index=False)

# ---- Caption ----
caption = """Figure Sx. Spearman rank-correlation diagnostic for the HV regression descriptor subset (v2, rank-scatter version). Upper triangle: Spearman rho values colour-coded by magnitude and sign. Lower triangle: pair-wise rank-normalized scatter plots, with point colour encoding the Spearman rho value. Significance stars based on FDR-adjusted q-values (*** q<0.001, ** q<0.01, * q<0.05). Right panel: variance inflation factor (VIF) as a linear multicollinearity diagnostic. Dashed and dotted lines mark VIF=5 and VIF=10. Features marked 'ref.' were excluded from VIF calculation due to near-deterministic composition constraints."""
(OUT_DIR / "FIGURE_CAPTION_DRAFT_v2_scatter.txt").write_text(caption)

# ---- README ----
readme = f"""# HV regression Spearman-VIF v2 (scatter version)

Upper triangle: Spearman rho heatmap with numeric values.
Lower triangle: rank-normalized pair-wise scatter plots.
Right panel: VIF lollipop.

Reads pre-computed rho/qval/VIF from v1 audit.
Feature data from the real HV regression active feature matrix.
No model modification.
"""
(OUT_DIR / "README_v2_scatter.md").write_text(readme)

print(f"V2 figure saved to {OUT_DIR}", flush=True)
