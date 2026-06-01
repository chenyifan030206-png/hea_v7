"""
HEA_v7 Real-Data Plotting — Stage 1
Figure 1 insets + SHAP analysis drafts.
No retraining. No HPO. No fake data. Read-only frozen artifacts.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
from matplotlib.patches import FancyBboxPatch
import numpy as np
import pandas as pd
import joblib, json, os, warnings, shap

warnings.filterwarnings("ignore")

ROOT = r"C:\Users\user\Desktop\科研小论文\hea_v7"
PLOT_DIR = os.path.join(ROOT, "manuscript", "figures", "real_data_plots_v1")
AUDIT_DIR = os.path.join(ROOT, "manuscript", "workflow_audits", "_real_data_plotting_v1")
os.makedirs(PLOT_DIR, exist_ok=True)
os.makedirs(AUDIT_DIR, exist_ok=True)

# ============================================================
# UNIFIED PALETTE
# ============================================================
PAL = {
    "navy":   "#1A2E3F", "blue": "#3B6FA0", "teal": "#2C8C8C",
    "purple": "#8C6BB1", "orange":"#D9872B", "gold": "#E69F00",
    "gray":   "#6C757D", "lgray":"#D1D5DB", "bg":  "#F4F6F8",
    "red":    "#C94848", "white":"#FFFFFF", "dark":"#111827",
}
# ============================================================
# GLOBAL RC — SCI journal style
# ============================================================
plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["DejaVu Sans", "Arial"],
    "font.size": 7,
    "axes.titlesize": 8, "axes.labelsize": 7,
    "xtick.labelsize": 5.5, "ytick.labelsize": 5.5,
    "legend.fontsize": 5.5,
    "axes.linewidth": 0.5, "xtick.major.width": 0.4, "ytick.major.width": 0.4,
    "xtick.major.size": 2.5, "ytick.major.size": 2.5,
    "grid.linewidth": 0.3, "grid.alpha": 0.2,
    "lines.linewidth": 0.7,
    "figure.facecolor": "white", "axes.facecolor": "white",
    "savefig.dpi": 300, "savefig.bbox": "tight", "savefig.pad_inches": 0.05,
})

# ============================================================
# DATA PATHS
# ============================================================
PARETO_CSV = os.path.join(ROOT, "manuscript/workflow_audits/_rep_cand_v1_collaborative_screening/08_PARETO_FRONT_ASSIGNMENT.csv")
PROFILE_CSV = os.path.join(ROOT, "manuscript/workflow_audits/_rep_cand_v1_collaborative_screening/09_REFERENCE_PROFILE_SCALARIZATION.csv")
MODEL_DIR = os.path.join(ROOT, "models/feature_optimized_mainline_v2_refreeze_completion")
FEAT_DIR = os.path.join(ROOT, "data/features")

# VC compositions
VCS = {
    "VC-1":  (25,19,23,23,4,6),  "VC-2": (18,15,29,24,7,7),
    "VC-3":  (22,15,35,18,5,5),  "VC-4": (22,21,32,16,4,5),
    "VC-5":  (24,20,23,23,4,6),  "VC-6": (20,16,34,24,4,2),
    "VC-S1": (19,16,28,23,6,8),
}
ELEMENTS = ["Fe","Co","Ni","Cr","Al","Ti"]
TASK_LABELS = {
    "performance_hv_regression": "HV reg",
    "performance_hv_high_cls": "HV-high",
    "performance_ys_high_cls": "YS-high",
    "performance_uts_high_cls": "UTS-high",
    "performance_elong_good_cls": "EL-good",
    "phase_risk_internal": "phase-risk",
}
TASK_ORDER = ["performance_hv_regression","performance_hv_high_cls",
              "performance_ys_high_cls","performance_uts_high_cls",
              "performance_elong_good_cls","phase_risk_internal"]
FEATURE_COUNTS = [50, 120, 135, 137, 62, 148]
EVIDENCE_COLORS = [PAL["blue"]]*2 + [PAL["teal"]]*2 + [PAL["purple"]] + [PAL["orange"]]
EVIDENCE_LINES = ["Strengthening\nbenefit"]*2 + ["Strength\nthreshold"]*2 + ["Ductility\nsafety"] + ["Phase\ncompat."]

def save_all(fig, name, inset=False):
    suffix = "_inset" if inset else ""
    for fmt, dpi_val in [("pdf", 300), ("png", 900)]:
        path = os.path.join(PLOT_DIR, f"{name}{suffix}_v1.{fmt}")
        fig.savefig(path, dpi=dpi_val, bbox_inches="tight", facecolor="white", edgecolor="none")
    plt.close(fig)

def match_vc(df, cols=None):
    if cols is None:
        cols = ["Fe","Co","Ni","Cr","Al","Ti"]
    vc_rows = {}
    for vn, vt in VCS.items():
        m = df[(abs(df[cols[0]]-vt[0])<0.5)&(abs(df[cols[1]]-vt[1])<0.5)&
               (abs(df[cols[2]]-vt[2])<0.5)&(abs(df[cols[3]]-vt[3])<0.5)&
               (abs(df[cols[4]]-vt[4])<0.5)&(abs(df[cols[5]]-vt[5])<0.5)]
        if len(m) > 0:
            vc_rows[vn] = m.iloc[0]
    return vc_rows

print("=== HEA_v7 Real-Data Plotting Stage 1 ===\n")

# ============================================================
# A1: FEATURE SUBSET SIZE — lollipop chart
# ============================================================
def plot_feature_subsets():
    labels = [TASK_LABELS[t] for t in TASK_ORDER]
    counts = FEATURE_COUNTS
    y = np.arange(len(labels))

    # Figure 1 inset version (compact)
    fig, ax = plt.subplots(figsize=(3.0, 1.5))
    ax.hlines(y, 0, counts, colors=PAL["lgray"], linewidth=1.8, zorder=0)
    ax.scatter(counts, y, c=EVIDENCE_COLORS, s=40, zorder=5, edgecolors="white", linewidth=0.5)
    for i, c in enumerate(counts):
        ax.text(c + 3, i, str(c), va="center", fontsize=5.5, fontweight="bold", color=PAL["navy"])
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=5.5)
    ax.set_xlim(0, max(counts)*1.25)
    ax.spines[["top","right","left"]].set_visible(False)
    ax.tick_params(axis="y", length=0)
    ax.set_xlabel("Features", fontsize=6, color=PAL["gray"])
    save_all(fig, "fig1_feature_subset_size", inset=True)

    # Standalone version
    fig2, ax2 = plt.subplots(figsize=(4.5, 2.2))
    ax2.hlines(y, 0, counts, colors=PAL["lgray"], linewidth=2.2, zorder=0)
    ax2.scatter(counts, y, c=EVIDENCE_COLORS, s=70, zorder=5, edgecolors="white", linewidth=0.7)
    for i, (c, ev, lbl) in enumerate(zip(counts, EVIDENCE_LINES, labels)):
        ax2.text(c + 4, i, f"{lbl}  ({c})", va="center", fontsize=6.5, fontweight="bold", color=PAL["navy"])
        ax2.text(-20, i, ev, va="center", ha="right", fontsize=6, color=PAL["gray"])
    ax2.set_yticks([])
    ax2.set_xlim(0, max(counts)*1.28)
    ax2.spines[["top","right","left"]].set_visible(False)
    ax2.tick_params(axis="y", length=0)
    ax2.set_xlabel("Task-specific feature subset size", fontsize=7, color=PAL["gray"])
    ax2.set_title("Feature subsets after task-specific optimization", fontsize=8.5, fontweight="bold", color=PAL["navy"], pad=6)
    save_all(fig2, "fig1_feature_subset_size", inset=False)
    print("  A1: feature subset size — done")
plot_feature_subsets()

# ============================================================
# A2: PARETO PROJECTION — O1 vs O4
# ============================================================
def plot_pareto():
    full = pd.read_csv(PARETO_CSV)
    vc_rows = match_vc(full, ["Fe","Co","Ni","Cr","Al","Ti"])
    vc_ids = set(r.name for r in vc_rows.values())

    # Sample background, keep all VCs
    n_sample = min(20000, len(full))
    bg = full.drop(index=list(vc_ids)).sample(n=n_sample-len(vc_ids), random_state=20260511)
    df = pd.concat([bg, full.loc[list(vc_ids)]], ignore_index=False)
    is_front = df["pareto_front_rank"] <= 2
    # Re-match VCs in sampled df
    vc_in_sample = match_vc(df, ["Fe","Co","Ni","Cr","Al","Ti"])

    # Inset version
    fig, ax = plt.subplots(figsize=(3.2, 2.4))
    dom = df[~is_front]
    ax.scatter(dom["O1"], dom["O4"], c=PAL["lgray"], s=1.0, alpha=0.10, rasterized=True, linewidth=0)
    front = df[is_front]
    ax.scatter(front["O1"], front["O4"], c=PAL["teal"], s=2.5, alpha=0.50, rasterized=True, linewidth=0, label="Non-dominated")
    for vn, r in vc_in_sample.items():
        ax.scatter(r["O1"], r["O4"], c=PAL["gold"], s=50, edgecolors=PAL["navy"], linewidth=0.8, zorder=10)
        dy = -7 if vn in ["VC-S1","VC-6"] else 5
        ax.annotate(vn, (r["O1"], r["O4"]), textcoords="offset points", xytext=(4,dy),
                    fontsize=5, fontweight="bold", color=PAL["navy"])
    ax.set_xlabel("Strengthening benefit", fontsize=6, color=PAL["gray"])
    ax.set_ylabel("Phase compatibility", fontsize=6, color=PAL["gray"])
    ax.legend(loc="lower right", fontsize=4.8, framealpha=0.8, edgecolor=PAL["lgray"], handlelength=1.0, borderpad=0.3)
    ax.spines[["top","right"]].set_visible(False)
    save_all(fig, "fig1_pareto_projection", inset=True)

    # Standalone version
    fig2, ax2 = plt.subplots(figsize=(5.5, 4.2))
    ax2.scatter(dom["O1"], dom["O4"], c=PAL["lgray"], s=1.5, alpha=0.12, rasterized=True, linewidth=0)
    ax2.scatter(front["O1"], front["O4"], c=PAL["teal"], s=4, alpha=0.55, rasterized=True, linewidth=0, label="Pareto non-dominated")
    for vn, r in vc_in_sample.items():
        ax2.scatter(r["O1"], r["O4"], c=PAL["gold"], s=80, edgecolors=PAL["navy"], linewidth=1.0, zorder=10)
        dy = -9 if vn in ["VC-S1","VC-6"] else 6
        ax2.annotate(vn, (r["O1"], r["O4"]), textcoords="offset points", xytext=(5,dy),
                    fontsize=6.5, fontweight="bold", color=PAL["navy"])
    ax2.set_xlabel("Strengthening benefit (O1)", fontsize=7.5, color=PAL["gray"])
    ax2.set_ylabel("Phase compatibility (O4)", fontsize=7.5, color=PAL["gray"])
    ax2.legend(loc="lower right", fontsize=6, framealpha=0.85, edgecolor=PAL["lgray"], handlelength=1.5)
    ax2.spines[["top","right"]].set_visible(False)
    ax2.set_title("Pareto-guided prioritization", fontsize=9, fontweight="bold", color=PAL["navy"], pad=6)
    save_all(fig2, "fig1_pareto_projection", inset=False)
    print(f"  A2: Pareto ({len(vc_in_sample)}/7 VCs in sample) — done")
plot_pareto()

# ============================================================
# A3: REFERENCE-PROFILE CONSENSUS HEATMAP
# ============================================================
def plot_profile_consensus():
    prof = pd.read_csv(PROFILE_CSV)
    pareto = pd.read_csv(PARETO_CSV)
    vc_rows = match_vc(pareto, ["Fe","Co","Ni","Cr","Al","Ti"])

    # Build VC -> profile score matrix
    rows = []
    for vn, r in vc_rows.items():
        cid = r["candidate_id_or_row"]
        vp = prof[prof["candidate_id_or_row"]==cid]
        for _, pr in vp.iterrows():
            rows.append({"VC": vn, "profile": pr["profile_name"], "score": pr["profile_score"]})
    mat = pd.DataFrame(rows).pivot(index="VC", columns="profile", values="score")
    # Clean profile names
    name_map = {"balanced_strong_tough":"Balanced","high_strength":"High-strength",
                "ductility_safe":"Ductility-safe","phase_safe":"Phase-conserv.",
                "exploration_boundary":"Exploration"}
    mat = mat.rename(columns=name_map)
    col_order = ["Balanced","High-strength","Ductility-safe","Phase-conserv.","Exploration"]
    mat = mat.reindex(index=["VC-1","VC-2","VC-3","VC-4","VC-5","VC-6","VC-S1"], columns=col_order)

    # Inset version
    fig, ax = plt.subplots(figsize=(2.8, 1.9))
    im = ax.imshow(mat.values, cmap="YlOrBr", aspect="auto", vmin=0, vmax=1)
    ax.set_xticks(range(5)); ax.set_xticklabels(mat.columns, fontsize=4.5, rotation=18, ha="right")
    ax.set_yticks(range(7)); ax.set_yticklabels(mat.index, fontsize=5, fontweight="bold")
    # Grid
    for i in range(8): ax.axhline(i-0.5, color="white", linewidth=0.4)
    for j in range(6): ax.axvline(j-0.5, color="white", linewidth=0.4)
    cbar = plt.colorbar(im, ax=ax, shrink=0.80, pad=0.03)
    cbar.ax.tick_params(labelsize=4.5)
    cbar.set_label("Score", fontsize=5)
    save_all(fig, "fig1_profile_consensus", inset=True)

    # Standalone version
    fig2, ax2 = plt.subplots(figsize=(5.0, 3.0))
    im2 = ax2.imshow(mat.values, cmap="YlOrBr", aspect="auto", vmin=0, vmax=1)
    ax2.set_xticks(range(5)); ax2.set_xticklabels(mat.columns, fontsize=6.5, rotation=20, ha="right")
    ax2.set_yticks(range(7)); ax2.set_yticklabels(mat.index, fontsize=7, fontweight="bold")
    for i in range(7):
        for j in range(5):
            v = mat.values[i,j]
            if not np.isnan(v):
                ax2.text(j, i, f"{v:.2f}", ha="center", va="center", fontsize=5.5, fontweight="bold",
                        color="white" if v < 0.55 else PAL["dark"])
    for i in range(8): ax2.axhline(i-0.5, color="white", linewidth=0.6)
    for j in range(6): ax2.axvline(j-0.5, color="white", linewidth=0.6)
    cbar2 = plt.colorbar(im2, ax=ax2, shrink=0.82, pad=0.03)
    cbar2.set_label("Scalarization score", fontsize=6.5)
    cbar2.ax.tick_params(labelsize=5.5)
    ax2.set_title("Reference-profile consensus", fontsize=9, fontweight="bold", color=PAL["navy"], pad=6)
    save_all(fig2, "fig1_profile_consensus", inset=False)
    print("  A3: profile consensus heatmap — done")
plot_profile_consensus()

print("\n=== Figure 1 insets complete ===\n")
