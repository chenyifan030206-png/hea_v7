"""
Intrinsic-only SHAP plotting v2.
Reads audit CSVs. No model loading. No fit. No HPO.
Only intrinsic features (composition, physical_descriptor, active_thermo, mechanism_proxy).
Uses manuscript-facing feature labels.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np
import pandas as pd
import os

ROOT = r"C:\Users\user\Desktop\科研小论文\hea_v7"
AUDIT_DIR = os.path.join(ROOT, "manuscript/workflow_audits/_shap_interpretation_protocol_v1")
FIG_DIR = os.path.join(ROOT, "manuscript/figures/shap_intrinsic_v2")
os.makedirs(FIG_DIR, exist_ok=True)

# ============================================================
# PALETTE & STYLE
# ============================================================
PAL = {
    "navy":  "#1A2E3F", "blue": "#3B6FA0", "teal": "#2C8C8C",
    "purple":"#8C6BB1", "orange":"#D9872B", "gold": "#C8963E",
    "gray":  "#6C757D", "lgray":"#D1D5DB", "bg":  "#F4F6F8",
    "white": "#FFFFFF", "dark": "#111827",
    "comp":  "#4A7FB5", "phys": "#3B6FA0", "thermo":"#6B8E9E",
    "mech":  "#B8864E",
}
GROUP_COLORS = {
    "composition":       "#4A7FB5",
    "physical_descriptor":"#3B6FA0",
    "active_thermo":     "#5A8A8A",
    "mechanism_proxy":   "#B8864E",
}
GROUP_ORDER = ["composition","physical_descriptor","active_thermo","mechanism_proxy"]
GROUP_LABELS = {"composition":"Composition","physical_descriptor":"Physical desc.",
                "active_thermo":"Thermo. heuristic","mechanism_proxy":"Mechanism proxy"}

plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["DejaVu Sans","Arial"],
    "font.size": 7, "axes.titlesize": 8, "axes.labelsize": 7,
    "xtick.labelsize": 5.5, "ytick.labelsize": 5.5, "legend.fontsize": 5.5,
    "axes.linewidth": 0.5, "xtick.major.width": 0.4, "ytick.major.width": 0.4,
    "figure.facecolor": "white", "axes.facecolor": "white",
    "savefig.dpi": 300, "savefig.bbox": "tight",
})

TASKS = ["HV-high","YS-high","UTS-high","EL-good"]
TASK_COLORS = [PAL["blue"], PAL["teal"], PAL["teal"], PAL["purple"]]

def save_all(fig, name):
    for fmt, dpi_val in [("svg",300),("pdf",300),("png",900)]:
        suf = "_900dpi" if fmt=="png" else ""
        path = os.path.join(FIG_DIR, f"{name}{suf}.{fmt}")
        fig.savefig(path, dpi=dpi_val, bbox_inches="tight", facecolor="white", edgecolor="none")
    plt.close(fig)

# Load data
intrinsic_df = pd.read_csv(os.path.join(AUDIT_DIR, "SHAP_INTRINSIC_DESCRIPTOR_SUMMARY.csv"))
label_df = pd.read_csv(os.path.join(AUDIT_DIR, "MANUSCRIPT_FEATURE_LABEL_MAP.csv"))
label_map = dict(zip(label_df["raw_feature_name"], label_df["short_label"]))
group_map = dict(zip(label_df["raw_feature_name"], label_df["feature_group"]))

# Filter intrinsic only
df = intrinsic_df[intrinsic_df["is_intrinsic"] == True].copy()
df["short_label"] = df["feature"].map(label_map)
df["group"] = df["feature"].map(group_map)
# Fill missing labels
df["short_label"] = df["short_label"].fillna(df["feature"].str[:22])

# ============================================================
# FIGURE A: Intrinsic-only comparative dot heatmap
# ============================================================
def make_figA():
    # Select top intrinsic features by cross-task frequency
    # For each task, take top 8 intrinsic, then find features appearing in >=2 tasks
    top_per_task = {}
    for t in TASKS:
        tdf = df[(df["task"]==t) & (df["intrinsic_rank"].notna())].nsmallest(12, "intrinsic_rank")
        top_per_task[t] = set(tdf["feature"])

    # Features appearing in >=2 tasks, plus all top-3 from each task
    all_candidates = set()
    for t in TASKS:
        tdf = df[(df["task"]==t) & (df["intrinsic_rank"].notna())].nsmallest(3, "intrinsic_rank")
        all_candidates.update(tdf["feature"])
    for f in set().union(*top_per_task.values()):
        count = sum(1 for t in TASKS if f in top_per_task[t])
        if count >= 2:
            all_candidates.add(f)

    # Limit to 14 features
    candidates = list(all_candidates)
    # Sort by max mean_abs_SHAP across tasks
    max_shap = {}
    for f in candidates:
        vals = df[df["feature"]==f]["mean_abs_SHAP"]
        max_shap[f] = vals.max() if len(vals)>0 else 0
    candidates = sorted(candidates, key=lambda f: max_shap[f], reverse=True)[:14]

    # Build matrix
    mat = np.zeros((len(candidates), len(TASKS)))
    for i, f in enumerate(candidates):
        for j, t in enumerate(TASKS):
            row = df[(df["feature"]==f)&(df["task"]==t)]
            mat[i,j] = row["mean_abs_SHAP"].values[0] if len(row)>0 else 0

    # Normalize per column
    col_max = mat.max(axis=0); col_max[col_max==0] = 1
    mat_norm = mat / col_max

    # Short labels
    feat_labels = [df[df["feature"]==f]["short_label"].values[0] if len(df[df["feature"]==f])>0 else f[:20] for f in candidates]
    feat_groups = [df[df["feature"]==f]["group"].values[0] if len(df[df["feature"]==f])>0 else "physical_descriptor" for f in candidates]

    fig = plt.figure(figsize=(5.2, 3.0))
    gs = fig.add_gridspec(1, 2, width_ratios=[0.08, 0.92], wspace=0.02)
    # Group strip
    ax_g = fig.add_subplot(gs[0])
    for i, g in enumerate(feat_groups):
        ax_g.add_patch(plt.Rectangle((0,i-0.4),1,0.8, color=GROUP_COLORS.get(g,PAL["gray"]), ec="white", lw=0.3))
    ax_g.set_xlim(0,1); ax_g.set_ylim(-0.5,len(candidates)-0.5)
    ax_g.axis("off")

    # Main heatmap
    ax = fig.add_subplot(gs[1])
    # Bubble plot
    for i in range(len(candidates)):
        for j in range(len(TASKS)):
            v = mat[i,j]
            vn = mat_norm[i,j]
            if v > 0:
                size = 20 + 100 * vn
                color = GROUP_COLORS.get(feat_groups[i], PAL["gray"])
                ax.scatter(j, i, s=size, c=color, alpha=0.85, edgecolors="white", linewidth=0.3, zorder=3)
                if vn > 0.15:
                    ax.text(j, i, f"{v:.3f}", ha="center", va="center", fontsize=4.2, fontweight="bold",
                           color="white" if vn > 0.45 else PAL["dark"])

    ax.set_xticks(range(len(TASKS)))
    ax.set_xticklabels(TASKS, fontsize=7, fontweight="bold")
    ax.set_yticks(range(len(candidates)))
    ax.set_yticklabels(feat_labels, fontsize=5.5)
    ax.set_xlim(-0.5, len(TASKS)-0.3)
    ax.set_ylim(-0.5, len(candidates)-0.5)
    ax.spines[["top","right","left","bottom"]].set_visible(False)
    ax.tick_params(left=False, bottom=False)
    ax.set_title("Intrinsic descriptor sensitivity of frozen surrogate models", fontsize=8.5, fontweight="bold", color=PAL["navy"], pad=6)
    # Grid
    for j in range(len(TASKS)):
        ax.axvline(j, color=PAL["lgray"], linewidth=0.3, alpha=0.5, zorder=0)
    for i in range(len(candidates)):
        ax.axhline(i, color=PAL["lgray"], linewidth=0.3, alpha=0.5, zorder=0)

    # Legend for groups
    leg_groups = [("composition",GROUP_COLORS["composition"]),
                  ("physical_descriptor",GROUP_COLORS["physical_descriptor"]),
                  ("active_thermo",GROUP_COLORS["active_thermo"]),
                  ("mechanism_proxy",GROUP_COLORS["mechanism_proxy"])]
    handles = [plt.Line2D([0],[0],marker="o",color="w",markerfacecolor=c,markersize=6,label=GROUP_LABELS.get(g,g)) for g,c in leg_groups]
    ax.legend(handles=handles, loc="upper left", bbox_to_anchor=(1.02,1.0), fontsize=5, framealpha=0.8, edgecolor=PAL["lgray"])
    save_all(fig, "shap_intrinsic_comparative_overview_v2")
    print("  Figure A: comparative overview — done")
make_figA()

# ============================================================
# FIGURE B: HV-high intrinsic-only top-8
# ============================================================
def make_figB():
    tdf = df[(df["task"]=="HV-high") & (df["intrinsic_rank"].notna())].nsmallest(8, "intrinsic_rank").copy()
    tdf = tdf.sort_values("mean_abs_SHAP", ascending=True)
    names = [tdf["short_label"].values[i] if pd.notna(tdf["short_label"].values[i]) else tdf["feature"].values[i][:20] for i in range(len(tdf))]
    groups = [tdf["group"].values[i] if pd.notna(tdf["group"].values[i]) else "physical_descriptor" for i in range(len(tdf))]
    vals = tdf["mean_abs_SHAP"].values
    colors = [GROUP_COLORS.get(g, PAL["gray"]) for g in groups]

    fig, ax = plt.subplots(figsize=(4.2, 2.4))
    y = np.arange(len(names))
    ax.barh(y, vals, height=0.55, color=colors, alpha=0.85, edgecolor="white", linewidth=0.3)
    for i, (v, g) in enumerate(zip(vals, groups)):
        ax.text(v + 0.0005, i, f"{v:.4f}", va="center", fontsize=5.5, color=PAL["gray"])
    ax.set_yticks(y)
    ax.set_yticklabels(names, fontsize=5.8)
    ax.set_xlabel("Mean |SHAP|", fontsize=6.5, color=PAL["gray"])
    ax.invert_yaxis()
    ax.spines[["top","right"]].set_visible(False)
    ax.set_title("HV-high intrinsic descriptor sensitivity", fontsize=8.5, fontweight="bold", color=PAL["navy"], pad=5)
    # Legend
    leg_items = [("composition",GROUP_COLORS["composition"]),
                 ("physical_descriptor",GROUP_COLORS["physical_descriptor"]),
                 ("active_thermo",GROUP_COLORS["active_thermo"]),
                 ("mechanism_proxy",GROUP_COLORS["mechanism_proxy"])]
    handles = [plt.Rectangle((0,0),1,1,color=c,alpha=0.85,label=GROUP_LABELS.get(g,g)) for g,c in leg_items]
    ax.legend(handles=handles, loc="lower right", fontsize=4.8, framealpha=0.8, edgecolor=PAL["lgray"])
    save_all(fig, "shap_HV_high_intrinsic_top8_v2")
    print("  Figure B: HV-high top-8 — done")
make_figB()

# ============================================================
# FIGURE C: SI per-task intrinsic-only top-8 (YS, UTS, EL)
# ============================================================
def make_figC():
    for task_label, task_color in [("YS-high", PAL["teal"]), ("UTS-high", PAL["teal"]), ("EL-good", PAL["purple"])]:
        tdf = df[(df["task"]==task_label) & (df["intrinsic_rank"].notna())].nsmallest(8, "intrinsic_rank").copy()
        tdf = tdf.sort_values("mean_abs_SHAP", ascending=True)
        names = [tdf["short_label"].values[i] if pd.notna(tdf["short_label"].values[i]) else tdf["feature"].values[i][:20] for i in range(len(tdf))]
        groups = [tdf["group"].values[i] if pd.notna(tdf["group"].values[i]) else "physical_descriptor" for i in range(len(tdf))]
        vals = tdf["mean_abs_SHAP"].values
        colors = [GROUP_COLORS.get(g, PAL["gray"]) for g in groups]

        fig, ax = plt.subplots(figsize=(4.0, 2.2))
        y = np.arange(len(names))
        ax.barh(y, vals, height=0.55, color=colors, alpha=0.85, edgecolor="white", linewidth=0.3)
        for i, v in enumerate(vals):
            ax.text(v + 0.0005, i, f"{v:.4f}", va="center", fontsize=5.5, color=PAL["gray"])
        ax.set_yticks(y)
        ax.set_yticklabels(names, fontsize=5.5)
        ax.set_xlabel("Mean |SHAP|", fontsize=6.5, color=PAL["gray"])
        ax.invert_yaxis()
        ax.spines[["top","right"]].set_visible(False)
        ax.set_title(f"{task_label} intrinsic descriptor sensitivity", fontsize=8, fontweight="bold", color=PAL["navy"], pad=5)
        suffix = task_label.replace("-","_")
        save_all(fig, f"shap_{suffix}_intrinsic_top8_v2")
        print(f"  Figure C: {task_label} top-8 — done")
make_figC()

print("\nIntrinsic-only SHAP plotting v2 complete.")
