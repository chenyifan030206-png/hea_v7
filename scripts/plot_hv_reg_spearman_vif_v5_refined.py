"""
HV regression Spearman-VIF v5 refined.
Fixes:
  1. Al+Ti removed from VIF panel (deterministic composite).
  2. VIF axis capped at 30; ">=30" labels for values at or above cap.
  3. Lower triangle: Circle patches bounded within each cell (r_min=0.05, r_max=0.36).
  4. Lower triangle: white cell backgrounds with light grey edges.
"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
from matplotlib.colors import LinearSegmentedColormap, Normalize
from matplotlib.patches import Rectangle, Circle
import numpy as np
import pandas as pd
from pathlib import Path

ROOT = Path(r"C:\Users\user\Desktop\科研小论文\hea_v7")
IN_DIR = ROOT / "manuscript/workflow_audits/s3_2_hv_reg_spearman_vif_template_20260605"
OUT_DIR = IN_DIR

# ---- Read pre-computed CSVs ----
rho   = pd.read_csv(IN_DIR / "spearman_rho_hv_reg.csv", index_col=0)
qval  = pd.read_csv(IN_DIR / "spearman_q_fdr_hv_reg.csv", index_col=0)
vif_df = pd.read_csv(IN_DIR / "vif_safe_hv_reg.csv")
mapping = pd.read_csv(IN_DIR / "selected_descriptor_mapping_hv_reg.csv")

features = list(rho.index)
n = len(features)

# ---- Display labels ----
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
fig = plt.figure(figsize=(7.2, 4.75))
gs = GridSpec(nrows=2, ncols=3,
              width_ratios=[0.28, 4.65, 1.55],
              height_ratios=[4.45, 0.28],
              wspace=0.045, hspace=0.22,
              left=0.06, right=0.97, top=0.92, bottom=0.13)

ax_left = fig.add_subplot(gs[0, 0])
ax_mat  = fig.add_subplot(gs[0, 1])
ax_vif  = fig.add_subplot(gs[0, 2])
ax_cb   = fig.add_subplot(gs[1, 1])

# ---- Left panel: blank ----
ax_left.axis("off")
ax_left.set_xlim(0, 1)
ax_left.set_ylim(n - 0.5, -0.5)

# ---- Matrix axes ----
ax_mat.set_xlim(-0.5, n - 0.5)
ax_mat.set_ylim(n - 0.5, -0.5)
ax_mat.set_xticks(range(n))
ax_mat.set_yticks(range(n))
ax_mat.set_xticklabels(display_labels, rotation=90, ha="center", va="bottom", fontsize=7)
ax_mat.set_yticklabels(display_labels, fontsize=7)
ax_mat.tick_params(length=0)
ax_mat.xaxis.tick_top()
ax_mat.xaxis.set_label_position("top")
ax_mat.tick_params(axis="x", top=True, bottom=False, labeltop=True, labelbottom=False, pad=2, length=0)

# ---- Lower triangle: cell backgrounds + bounded Circle bubbles ----
r_min = 0.05
r_max = 0.36

for i in range(n):
    for j in range(i):
        r = rho.iloc[i, j]

        # Cell background
        rect = Rectangle((j - 0.5, i - 0.5), 1.0, 1.0,
                         facecolor="white", edgecolor="#e6e6e6",
                         lw=0.6, zorder=0)
        ax_mat.add_patch(rect)

        if not np.isfinite(r):
            continue

        # Bounded Circle patch
        radius = r_min + (r_max - r_min) * abs(r)
        circ = Circle((j, i), radius=radius,
                      facecolor=cmap(norm(r)), edgecolor="none",
                      alpha=0.95, zorder=2)
        ax_mat.add_patch(circ)

        # Significance stars (FDR q-value)
        qv = qval.iloc[i, j]
        if np.isfinite(qv):
            if qv < 0.001:
                stars = "***"
            elif qv < 0.01:
                stars = "**"
            elif qv < 0.05:
                stars = "*"
            else:
                stars = ""
            if stars:
                ax_mat.text(j, i, stars, ha="center", va="center",
                            fontsize=5.0, color="#111111", zorder=3)

# ---- Upper triangle: colored heatmap cells with rho values ----
for i in range(n):
    for j in range(i, n):
        r = rho.iloc[i, j]

        if np.isfinite(r):
            face = cmap(norm(r))
        else:
            face = "#EEEEEE"

        rect = Rectangle((j - 0.5, i - 0.5), 1.0, 1.0,
                         facecolor=face, edgecolor="white",
                         lw=0.8, zorder=1)
        ax_mat.add_patch(rect)

        if i < j and np.isfinite(r):
            txt_c = "white" if abs(r) > 0.65 else "#222222"
            ax_mat.text(j, i, f"{r:.2f}", ha="center", va="center",
                        fontsize=5.4, color=txt_c, zorder=3)
        elif i == j and np.isfinite(r):
            ax_mat.text(j, i, "1.00", ha="center", va="center",
                        fontsize=5.3, color="white", zorder=3)

for s in ax_mat.spines.values():
    s.set_visible(False)

# ---- VIF panel: exclude Al+Ti (deterministic composite), cap at 30 ----
VIF_CAP = 30.0

# Build VIF lookup, excluding exact composite features
vif_lookup = vif_df.set_index("feature")
# Identify features to show in VIF: finite VIF values only (excludes NaN / ref. / deterministic)
vif_show_features = []
vif_show_values = []
for f in features:
    if f not in vif_lookup.index:
        continue
    row = vif_lookup.loc[f]
    v = row["VIF"]
    if np.isfinite(v) and row.get("vif_status", "computed") == "computed":
        vif_show_features.append(f)
        vif_show_values.append(v)

n_vif = len(vif_show_features)

ax_vif.set_ylim(n_vif - 0.5, -0.5)
ax_vif.set_yticks(range(n_vif))
ax_vif.set_yticklabels([short_label(f) for f in vif_show_features], fontsize=7)
ax_vif.set_title("VIF", fontsize=10, pad=8)
ax_vif.set_xlabel("Value", fontsize=8)
ax_vif.tick_params(axis="x", labelsize=7)
ax_vif.grid(axis="x", color="#DDDDDD", linewidth=0.6)
ax_vif.axvline(5, color="#888888", linestyle="--", linewidth=0.8)
ax_vif.axvline(10, color="#AAAAAA", linestyle=":", linewidth=0.8)

ax_vif.set_xlim(0, 33)

for yi, (f, v_raw) in enumerate(zip(vif_show_features, vif_show_values)):
    v_plot = min(v_raw, VIF_CAP)
    v_label = f">={VIF_CAP:.0f}" if v_raw >= VIF_CAP else f"{v_raw:.1f}"

    if v_raw < 5:
        clr = "#BFC5CC"
    elif v_raw < 10:
        clr = "#D9A441"
    else:
        clr = "#C44E52"

    ax_vif.hlines(yi, 0, v_plot, color="#C8CDD3", linewidth=1.0)
    ax_vif.scatter(v_plot, yi, s=24, color=clr, edgecolor="white", linewidth=0.4, zorder=3)
    ax_vif.text(v_plot + 0.35, yi, v_label, va="center", fontsize=5.8)

for s in ["top", "right"]:
    ax_vif.spines[s].set_visible(False)

# ---- Colorbar ----
sm = plt.cm.ScalarMappable(norm=norm, cmap=cmap)
cb = plt.colorbar(sm, cax=ax_cb, orientation="horizontal")
cb.set_label("Spearman rank-correlation coefficient", fontsize=8)
cb.ax.tick_params(labelsize=7)

# ---- Save ----
for fmt in ["pdf", "svg", "png"]:
    fname = f"fig_hv_reg_spearman_vif_template_v5_refined.{fmt}"
    fig.savefig(OUT_DIR / fname, bbox_inches="tight")

# ---- README ----
readme = """# HV regression Spearman-VIF v5 refined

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
"""
(OUT_DIR / "README_v5_refined.md").write_text(readme)

print(f"V5 refined figure saved to {OUT_DIR}", flush=True)
