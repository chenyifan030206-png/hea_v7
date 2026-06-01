"""Figure 1 v2: Publication-quality real-data subfigure assets.
No composite. No giant titles. SCI-style compact panels."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np
import pandas as pd
import os

ROOT = r"C:\Users\user\Desktop\科研小论文\hea_v7"
ASSET_DIR = os.path.join(ROOT, "manuscript", "figures", "fig1_framework_assets_v2")
os.makedirs(ASSET_DIR, exist_ok=True)

# ============================================================
# STYLE — Publication-quality for ~183 mm two-column
# ============================================================
PAL = {
    "navy":  "#17324D", "blue": "#3E6FA8", "teal": "#2C8C8C",
    "purple":"#8C6BB1", "orange":"#D9872B", "gold": "#E69F00",
    "gray":  "#6C757D", "lgray":"#D1D5DB", "bg":  "#F4F6F8",
    "red":   "#C94848", "white":"#FFFFFF",
}
plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["DejaVu Sans", "Arial", "Helvetica"],
    "font.size": 7,
    "axes.titlesize": 8,
    "axes.labelsize": 7,
    "xtick.labelsize": 5.5,
    "ytick.labelsize": 5.5,
    "legend.fontsize": 5.5,
    "axes.linewidth": 0.5,
    "xtick.major.width": 0.4,
    "ytick.major.width": 0.4,
    "xtick.major.size": 2.5,
    "ytick.major.size": 2.5,
    "xtick.minor.width": 0.3,
    "ytick.minor.width": 0.3,
    "grid.linewidth": 0.3,
    "grid.alpha": 0.25,
    "lines.linewidth": 0.7,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "savefig.dpi": 300,
    "savefig.bbox": "tight",
    "savefig.pad_inches": 0.05,
    "image.interpolation": "none",
})

DPI = 300
PNG_DPI = 900

# VC compositions
VCS = {
    "VC-1":  ("Fe25Co19Ni23Cr23Al4Ti6",  (25,19,23,23,4,6)),
    "VC-2":  ("Fe18Co15Ni29Cr24Al7Ti7",  (18,15,29,24,7,7)),
    "VC-3":  ("Fe22Co15Ni35Cr18Al5Ti5",  (22,15,35,18,5,5)),
    "VC-4":  ("Fe22Co21Ni32Cr16Al4Ti5",  (22,21,32,16,4,5)),
    "VC-5":  ("Fe24Co20Ni23Cr23Al4Ti6",  (24,20,23,23,4,6)),
    "VC-6":  ("Fe20Co16Ni34Cr24Al4Ti2",  (20,16,34,24,4,2)),
    "VC-S1": ("Fe19Co16Ni28Cr23Al6Ti8",  (19,16,28,23,6,8)),
}
ELEMENTS = ["Fe","Co","Ni","Cr","Al","Ti"]

def save_all(fig, name):
    for fmt, dpi_val in [("svg", DPI), ("pdf", DPI), ("png", PNG_DPI)]:
        suffix = "_900dpi" if fmt == "png" else ""
        path = os.path.join(ASSET_DIR, f"{name}{suffix}.{fmt}")
        fig.savefig(path, dpi=dpi_val, bbox_inches="tight", facecolor="white", edgecolor="none")
    plt.close(fig)

# ============================================================
# ASSET 1 — Feature subset lollipop chart
# ============================================================
def asset1_feature_subsets():
    tasks = ["HV reg", "HV-high", "YS-high", "UTS-high", "EL-good", "phase-risk"]
    counts = [50, 120, 135, 137, 62, 148]
    roles = ["Strengthening\nbenefit"]*2 + ["Strength\nthreshold"]*2 + ["Ductility\nsafety"] + ["Phase\ncompat."]
    colors = [PAL["blue"]]*2 + [PAL["teal"]]*2 + [PAL["purple"]] + [PAL["orange"]]

    fig, ax = plt.subplots(figsize=(3.2, 1.8))
    y = np.arange(len(tasks))
    ax.hlines(y, 0, counts, colors=[PAL["lgray"]]*6, linewidth=1.5, zorder=0)
    ax.scatter(counts, y, c=colors, s=36, zorder=5, edgecolors="white", linewidth=0.5)
    for i, (c, role) in enumerate(zip(counts, roles)):
        ax.text(c + 3, i, str(c), va="center", fontsize=6, fontweight="bold", color=PAL["navy"])
    ax.set_yticks(y)
    ax.set_yticklabels(tasks, fontsize=6)
    ax.set_xlim(0, max(counts)*1.20)
    ax.set_xlabel("Feature subset size", fontsize=6.5, color=PAL["gray"])
    ax.spines[["top","right","left"]].set_visible(False)
    ax.tick_params(axis="y", length=0)
    ax.xaxis.set_major_locator(mticker.MultipleLocator(50))
    # Evidence-line grouping text
    for i, role in enumerate(roles):
        ax.text(-8, i, role, va="center", ha="right", fontsize=4.5, color=PAL["gray"])
    save_all(fig, "fig1_asset_feature_subsets_v2")
    print("  Asset 1: feature subsets — done")
asset1_feature_subsets()

# ============================================================
# ASSET 2 — Pareto prioritization scatter (real data)
# ============================================================
def asset2_pareto():
    pareto_path = os.path.join(ROOT, "manuscript", "workflow_audits",
        "_rep_cand_v1_collaborative_screening", "08_PARETO_FRONT_ASSIGNMENT.csv")
    full = pd.read_csv(pareto_path)

    # Find VC matches in FULL data first (each VC = 1 row)
    vc_rows = {}
    vc_ids = set()
    for vc_name, (vc_str, vc_tuple) in VCS.items():
        m = full[(abs(full["Fe"]-vc_tuple[0])<0.5) & (abs(full["Co"]-vc_tuple[1])<0.5) &
                 (abs(full["Ni"]-vc_tuple[2])<0.5) & (abs(full["Cr"]-vc_tuple[3])<0.5) &
                 (abs(full["Al"]-vc_tuple[4])<0.5) & (abs(full["Ti"]-vc_tuple[5])<0.5)]
        if len(m) > 0:
            vc_rows[vc_name] = m.iloc[0]
            vc_ids.add(m.index[0])

    # Sample background, but keep all VCs
    n_sample = min(25000, len(full))
    df = full.drop(index=list(vc_ids)).sample(n=n_sample - len(vc_ids), random_state=20260510)
    # Append VC rows
    df = pd.concat([df, full.loc[list(vc_ids)]], ignore_index=False)

    is_front = df["pareto_front_rank"] <= 2

    fig, ax = plt.subplots(figsize=(3.4, 2.6))

    # Dominated — tiny light gray
    dom = df[~is_front]
    ax.scatter(dom["O1"], dom["O4"], c=PAL["lgray"], s=1.2, alpha=0.12,
               rasterized=True, linewidth=0)

    # Pareto front — teal
    front = df[is_front]
    ax.scatter(front["O1"], front["O4"], c=PAL["teal"], s=3, alpha=0.55,
               rasterized=True, linewidth=0, label="Non-dominated")

    # VC points — gold
    for vc_name, r in vc_rows.items():
        ax.scatter(r["O1"], r["O4"], c=PAL["gold"], s=55, edgecolors=PAL["navy"],
                   linewidth=0.9, zorder=10)
        offset = (5, 5) if vc_name != "VC-S1" else (5, -8)
        ax.annotate(vc_name, (r["O1"], r["O4"]), textcoords="offset points",
                    xytext=offset, fontsize=5.5, fontweight="bold", color=PAL["navy"],
                    zorder=11)

    ax.set_xlabel("Strengthening benefit", fontsize=6.5, color=PAL["gray"])
    ax.set_ylabel("Phase compatibility", fontsize=6.5, color=PAL["gray"])
    ax.legend(loc="lower right", fontsize=5, framealpha=0.85, edgecolor=PAL["lgray"],
              handlelength=1.2, borderpad=0.4)
    ax.spines[["top","right"]].set_visible(False)

    save_all(fig, "fig1_asset_pareto_projection_v2")
    print(f"  Asset 2: Pareto ({len(vc_rows)}/7 VCs matched) — done")
asset2_pareto()

# ============================================================
# ASSET 3 — VC composition matrix (real data)
# ============================================================
def asset3_vc_matrix():
    comps = np.array([[25,19,23,23,4,6],[18,15,29,24,7,7],[22,15,35,18,5,5],
                       [22,21,32,16,4,5],[24,20,23,23,4,6],[20,16,34,24,4,2],
                       [19,16,28,23,6,8]], dtype=float)

    fig, ax = plt.subplots(figsize=(2.6, 2.0))
    im = ax.imshow(comps, cmap="cividis", aspect="auto", vmin=0, vmax=40)

    ax.set_xticks(range(6))
    ax.set_xticklabels(ELEMENTS, fontsize=5.5, fontweight="bold")
    ax.set_yticks(range(7))
    ax.set_yticklabels(["VC-1","VC-2","VC-3","VC-4","VC-5","VC-6","VC-S1"],
                       fontsize=5.5, fontweight="bold")

    # Small cell text
    for i in range(7):
        for j in range(6):
            val = comps[i,j]
            color = "white" if val > 22 else PAL["navy"]
            ax.text(j, i, f"{val:.0f}", ha="center", va="center", fontsize=5,
                    fontweight="bold", color=color)

    # Thin white grid
    for i in range(8):
        ax.axhline(i-0.5, color="white", linewidth=0.6)
    for j in range(7):
        ax.axvline(j-0.5, color="white", linewidth=0.6)

    cbar = plt.colorbar(im, ax=ax, shrink=0.82, pad=0.03)
    cbar.set_label("at.%", fontsize=5.5)
    cbar.ax.tick_params(labelsize=5)
    ax.set_title("Nominal VC composition (at.%)", fontsize=7, fontweight="bold",
                 color=PAL["navy"], pad=4)

    save_all(fig, "fig1_asset_vc_composition_matrix_v2")
    print("  Asset 3: VC composition matrix — done")
asset3_vc_matrix()

# ============================================================
# ASSET 4 — Profile consensus (REAL DATA)
# ============================================================
def asset4_profile_consensus():
    prof_path = os.path.join(ROOT, "manuscript", "workflow_audits",
        "_rep_cand_v1_collaborative_screening", "09_REFERENCE_PROFILE_SCALARIZATION.csv")
    df = pd.read_csv(prof_path)

    # Match VCs
    vc_matches = {}
    for vc_name, (vc_str, vc_tuple) in VCS.items():
        m = df[(abs(df["candidate_id_or_row"].apply(
            lambda x: float(str(x).split("_")[-1]) if "_" in str(x) else np.nan
        ))) if False else df.apply(
            lambda r: True, axis=1  # will filter below
        )]
        # Use Fe/Co/Ni/Cr/Al/Ti if present; else match by ID
        pass

    # Strategy: match VCs using original Pareto data composition, then find their profile scores
    pareto_path = os.path.join(ROOT, "manuscript", "workflow_audits",
        "_rep_cand_v1_collaborative_screening", "08_PARETO_FRONT_ASSIGNMENT.csv")
    pareto = pd.read_csv(pareto_path)

    # Build VC -> candidate_id_or_row mapping
    vc_ids = {}
    for vc_name, (vc_str, vc_tuple) in VCS.items():
        m = pareto[(abs(pareto["Fe"]-vc_tuple[0])<0.5) & (abs(pareto["Co"]-vc_tuple[1])<0.5) &
                   (abs(pareto["Ni"]-vc_tuple[2])<0.5) & (abs(pareto["Cr"]-vc_tuple[3])<0.5) &
                   (abs(pareto["Al"]-vc_tuple[4])<0.5) & (abs(pareto["Ti"]-vc_tuple[5])<0.5)]
        if len(m) > 0:
            vc_ids[vc_name] = m.iloc[0]["candidate_id_or_row"]

    # Get profile scores for VCs
    rows = []
    for vc_name, cid in vc_ids.items():
        vc_profs = df[df["candidate_id_or_row"] == cid]
        for _, r in vc_profs.iterrows():
            rows.append({"VC": vc_name, "profile": r["profile_name"], "score": r["profile_score"]})

    prof_df = pd.DataFrame(rows)
    if len(prof_df) == 0:
        print("  Asset 4: profile consensus — NO VC MATCHES, skipped")
        return

    # Pivot to matrix
    mat = prof_df.pivot(index="VC", columns="profile", values="score")
    # Ensure all 7 VCs
    for vc in VCS.keys():
        if vc not in mat.index:
            mat.loc[vc] = np.nan
    mat = mat.reindex(["VC-1","VC-2","VC-3","VC-4","VC-5","VC-6","VC-S1"])
    mat = mat[["balanced_strong_tough","high_strength","ductility_safe","phase_safe","exploration_boundary"]]

    fig, ax = plt.subplots(figsize=(3.2, 2.0))
    im = ax.imshow(mat.values, cmap="cividis", aspect="auto", vmin=0, vmax=1)
    ax.set_xticks(range(5))
    ax.set_xticklabels(["Balanced","High-str.","Duct. safe","Phase safe","Explor."],
                       fontsize=5, rotation=20, ha="right")
    ax.set_yticks(range(7))
    ax.set_yticklabels(mat.index, fontsize=5.5, fontweight="bold")

    for i in range(7):
        for j in range(5):
            val = mat.values[i,j]
            if not np.isnan(val):
                color = "white" if val < 0.5 else PAL["navy"]
                ax.text(j, i, f"{val:.2f}", ha="center", va="center", fontsize=4.8,
                        fontweight="bold", color=color)

    # Grid lines
    for i in range(8):
        ax.axhline(i-0.5, color="white", linewidth=0.5)
    for j in range(6):
        ax.axvline(j-0.5, color="white", linewidth=0.5)

    cbar = plt.colorbar(im, ax=ax, shrink=0.82, pad=0.03)
    cbar.set_label("Profile score", fontsize=5.5)
    cbar.ax.tick_params(labelsize=5)
    ax.set_title("Reference-profile consensus", fontsize=7, fontweight="bold",
                 color=PAL["navy"], pad=4)

    save_all(fig, "fig1_asset_profile_consensus_v2")
    print(f"  Asset 4: profile consensus ({len(prof_df)} rows, {len(vc_ids)} VCs) — done")
asset4_profile_consensus()

# ============================================================
# ASSET 5 — Dataset coverage (REAL task statistics)
# ============================================================
def asset5_dataset_coverage():
    stats_path = os.path.join(ROOT, "manuscript", "workflow_audits",
        "_ml_gap_closure_execution_v1", "02_TASK_STATISTICS_FINAL_TABLE.csv")
    stats = pd.read_csv(stats_path)
    # Filter to our 6 tasks
    tasks_map = {
        "performance_hv_regression": "HV reg",
        "performance_hv_high_cls": "HV-high",
        "performance_ys_high_cls": "YS-high",
        "performance_uts_high_cls": "UTS-high",
        "performance_elong_good_cls": "EL-good",
        "phase_risk_internal": "phase-risk",
    }
    stats = stats[stats["task"].isin(tasks_map.keys())].copy()
    stats["task_label"] = stats["task"].map(tasks_map)

    fig, ax = plt.subplots(figsize=(3.0, 1.5))
    tasks = [tasks_map[t] for t in tasks_map.keys()]
    totals = []
    positives = []
    for t in tasks_map.keys():
        r = stats[stats["task"] == t]
        if len(r) > 0:
            totals.append(r["total_n"].values[0])
            positives.append(r["positive_n"].values[0] if "positive_n" in r.columns and pd.notna(r["positive_n"].values[0]) else 0)
        else:
            totals.append(0)
            positives.append(0)

    y = np.arange(len(tasks))
    # Total bar
    ax.barh(y, totals, height=0.55, color=PAL["lgray"], edgecolor="white", linewidth=0.3)
    # Positive subset (classification tasks)
    colors_bar = [PAL["blue"]]*2 + [PAL["teal"]]*2 + [PAL["purple"]] + [PAL["orange"]]
    for i, (t, p, c) in enumerate(zip(tasks, positives, colors_bar)):
        if p > 0:
            ax.barh(i, p, height=0.55, color=c, edgecolor="white", linewidth=0.3)
    ax.set_yticks(y)
    ax.set_yticklabels(tasks, fontsize=5.5)
    ax.set_xlabel("Samples", fontsize=6, color=PAL["gray"])
    ax.spines[["top","right","left"]].set_visible(False)
    ax.tick_params(axis="y", length=0)
    # Small count labels
    for i, t in enumerate(totals):
        ax.text(t + 15, i, str(t), va="center", fontsize=5, color=PAL["gray"])
    ax.set_title("Task data coverage", fontsize=7, fontweight="bold", color=PAL["navy"], pad=4)

    save_all(fig, "fig1_asset_dataset_coverage_v2")
    print("  Asset 5: dataset coverage — done")
asset5_dataset_coverage()

# ============================================================
# ASSET 6 — Model workbench compact icon panel
# ============================================================
def asset6_model_workbench():
    fig, ax = plt.subplots(figsize=(3.2, 1.6))
    ax.axis("off")
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 3)

    models = [
        ("HV reg", "ExtraTrees", 2.5, PAL["blue"]),
        ("HV-high", "RandomForest", 2.0, PAL["blue"]),
        ("YS-high", "RandomForest", 1.6, PAL["teal"]),
        ("UTS-high", "RandomForest", 1.2, PAL["teal"]),
        ("EL-good", "RandomForest", 0.8, PAL["purple"]),
        ("phase-risk", "MultiOutput\n  (RandomForest)", 0.4, PAL["orange"]),
    ]
    for task, est, y, c in models:
        import matplotlib.patches as mpatches
        rect = mpatches.FancyBboxPatch((0.3, y-0.22), 2.2, 0.38,
            boxstyle="round,pad=0.04", facecolor=c, alpha=0.12, edgecolor=c, linewidth=0.7)
        ax.add_patch(rect)
        ax.text(0.5, y-0.01, task, fontsize=5.5, fontweight="bold", color=PAL["navy"], va="center")
        ax.text(1.5, y-0.01, est, fontsize=5.5, color=c, va="center")

    # Evidence line grouping
    groups = [("Strengthening\nbenefit", 2.25, PAL["blue"]),
              ("Strength\nthreshold", 1.4, PAL["teal"]),
              ("Ductility\nsafety", 0.6, PAL["purple"]),
              ("Phase\ncompat.", 0.2, PAL["orange"])]
    for label, ymid, c in groups:
        ax.text(3.2, ymid, label, fontsize=4.5, color=c, va="center", fontweight="bold")

    ax.text(4.8, 2.6, "Frozen Pipeline", fontsize=5.5, fontweight="bold", color=PAL["navy"])
    ax.text(4.8, 2.2, "Imputer(median)", fontsize=5, color=PAL["gray"])
    ax.text(4.8, 1.85, "-> Estimator", fontsize=5, color=PAL["gray"])
    ax.text(4.8, 1.45, "3-fold CV", fontsize=5, color=PAL["gray"])
    ax.text(4.8, 1.05, "Provenance:", fontsize=5, color=PAL["gray"])
    ax.text(4.8, 0.7, "get_params()", fontsize=5, color=PAL["gray"])
    ax.text(4.8, 0.35, "from saved Pipeline", fontsize=5, color=PAL["gray"])

    save_all(fig, "fig1_asset_model_workbench_v2")
    print("  Asset 6: model workbench — done")
asset6_model_workbench()

print("\nAll v2 assets generated.")
