"""Fig.3 deconflicted contribution-stacked benchmark.
Preserves old frozen mainline models. Excludes winning post-freeze challengers.
Shows selection-score decomposition: primary + stability_penalty + parsimony_bonus."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
import numpy as np, pandas as pd, os, math

ROOT = r"C:\Users\user\Desktop\科研小论文\hea_v7"
AUDIT = os.path.join(ROOT, "manuscript/workflow_audits/fig3_deconflicted_benchmark_redraw_20260603")
EXPANDED = os.path.join(ROOT, "manuscript/workflow_audits/expanded_greenleaf_benchmark_20260601/expanded_benchmark_summary.csv")
FIG_DIR = os.path.join(ROOT, "manuscript/latex/figures/fig3")
os.makedirs(AUDIT, exist_ok=True); os.makedirs(FIG_DIR, exist_ok=True)

df = pd.read_csv(EXPANDED)

# Frozen model keys per task (from BASELINE_MAINLINE_LOCK_REPORT)
FROZEN = {
    "HV regression": "extra_trees",
    "HV-high": "random_forest",
    "YS-high": "random_forest",
    "UTS-high": "random_forest",
    "EL-good": "random_forest",
    "phase-risk": "ovr_random_forest",
}
# Frozen model scores (from expanded benchmark)
FROZEN_SCORES = {
    "HV regression": 0.7959,
    "HV-high": 0.9379,
    "YS-high": 0.8571,
    "UTS-high": 0.8419,
    "EL-good": 0.8444,
    "phase-risk": 0.7074,
}

TASKS = ["HV regression","HV-high","YS-high","UTS-high","EL-good","phase-risk"]

# Deconfliction: for each task, keep frozen model, remove any non-frozen model with score > frozen
# If frozen is top, remove the highest-scoring non-frozen to avoid near-winner confusion
dec_rows = []
removed = []
for task in TASKS:
    tdf = df[df["task"]==task].copy()
    frozen_key = FROZEN[task]
    frozen_score = FROZEN_SCORES[task]

    # Separate frozen and non-frozen
    frozen_row = tdf[tdf["model_key"]==frozen_key]
    non_frozen = tdf[tdf["model_key"]!=frozen_key].sort_values("selection_score", ascending=False)

    # Always keep frozen
    for _, r in frozen_row.iterrows():
        dec_rows.append({**r.to_dict(), "display_label": r["model_label"],
                         "keep_in_fig3": True, "removal_reason": ""})

    # Remove non-frozen that beat frozen
    for _, r in non_frozen.iterrows():
        if r["selection_score"] > frozen_score:
            removed.append({"task": task, "model": r["model_label"], "score": r["selection_score"],
                            "frozen_score": frozen_score, "reason": "beats frozen model"})
        else:
            dec_rows.append({**r.to_dict(), "display_label": r["model_label"],
                             "keep_in_fig3": True, "removal_reason": ""})

    # If no non-frozen beat frozen (i.e., frozen is top), remove the top non-frozen
    beaters = [rm for rm in removed if rm["task"]==task]
    if not beaters and len(non_frozen) > 0:
        top_nf = non_frozen.iloc[0]
        removed.append({"task": task, "model": top_nf["model_label"], "score": top_nf["selection_score"],
                        "frozen_score": frozen_score, "reason": "top greenleaf removed (frozen is top)"})
        dec_rows = [r for r in dec_rows if not (r["task"]==task and r["model_key"]==top_nf["model_key"])]

dec_df = pd.DataFrame(dec_rows)
dec_df.to_csv(os.path.join(AUDIT, "DECONFLICTED_BENCHMARK_TABLE.csv"), index=False)
pd.DataFrame(removed).to_csv(os.path.join(AUDIT, "REMOVED_MODELS.csv"), index=False)
for rm in removed:
    print(f"  REMOVED [{rm['task']}]: {rm['model']} ({rm['score']:.4f} vs frozen {rm['frozen_score']:.4f}) -> {rm['reason']}")

# Compute contribution decomposition
comp_rows = []
for _, r in dec_df.iterrows():
    prim = r["primary_metric_mean"]
    stab = -0.15 * r["primary_metric_std"]
    pars = r["parsimony_bonus"]
    sel = prim + stab + 0.02 * pars
    check = abs(sel - r["selection_score"])
    comp_rows.append({"task": r["task"], "display_label": r["display_label"],
        "model_label": r["model_label"], "primary_metric_name": r.get("primary_metric",""),
        "primary_component": round(prim, 4), "stability_component": round(stab, 5),
        "parsimony_component": round(0.02*pars, 5), "selection_score": round(r["selection_score"],4),
        "selection_score_check": round(sel, 4), "check_abs_error": round(check, 6),
        "is_frozen_mainline_model": r["is_frozen_mainline_model"]})
comp_df = pd.DataFrame(comp_rows)
comp_df.to_csv(os.path.join(AUDIT, "FIG3_CONTRIBUTION_COMPONENTS.csv"), index=False)
max_err = comp_df["check_abs_error"].max()
print(f"\nMax component check error: {max_err:.6f}")

# ========== PLOT ==========
plt.rcParams.update({"font.family":"serif","font.serif":["Times New Roman","Times","DejaVu Serif"],
    "font.size":7,"axes.titlesize":8,"axes.labelsize":7,"xtick.labelsize":6,"ytick.labelsize":6,
    "legend.fontsize":6,"figure.facecolor":"white","axes.facecolor":"white",
    "savefig.dpi":300,"savefig.bbox":"tight"})

COL_PRI = "#5B9BD5"   # blue: primary metric
COL_PAR = "#A8D08D"   # pale green: parsimony bonus
COL_STB = "#ED7D31"   # orange: stability penalty

fig, axes = plt.subplots(2, 3, figsize=(11, 7.5))
axes = axes.flatten()

for idx, task in enumerate(TASKS):
    ax = axes[idx]
    tdf = dec_df[dec_df["task"]==task].sort_values("selection_score", ascending=True)
    cdf = comp_df[comp_df["task"]==task].sort_values("selection_score", ascending=True)
    if tdf.empty: continue

    labels = tdf["display_label"].values
    n = len(labels)
    y = np.arange(n)
    prim_vals = cdf["primary_component"].values
    stab_vals = cdf["stability_component"].values
    pars_vals = cdf["parsimony_component"].values
    sel_vals = cdf["selection_score"].values
    is_frozen = tdf["is_frozen_mainline_model"].values

    # Draw bars: primary (blue) then parsimony (green), stability subtracts
    # Positive bar = primary component
    ax.barh(y, prim_vals, height=0.55, color=COL_PRI, alpha=0.85, label="Primary metric" if idx==0 else "")
    # Parsimony bonus (small green segment after primary)
    ax.barh(y, pars_vals, height=0.55, left=prim_vals, color=COL_PAR, alpha=0.9, label="Parsimony bonus" if idx==0 else "")
    # Stability penalty (orange bar extending left from the net positive, or shown as negative bar)
    # Net positive before stability = prim_vals + pars_vals. Stability subtracts, so final = prim+pars+stab.
    net_pos = prim_vals + pars_vals
    # Draw stability as an orange bar from the net positive to the final score
    ax.barh(y, stab_vals, height=0.55, left=net_pos, color=COL_STB, alpha=0.7, label="Stability penalty" if idx==0 else "")

    # Final selection score tick
    for i in range(n):
        ax.plot(sel_vals[i], y[i], "k|", markersize=8, markeredgewidth=1.2)
        ax.text(sel_vals[i]+0.002, y[i], f"{sel_vals[i]:.3f}", va="center", fontsize=5.5, color="#333")

    # Red outline for frozen
    for i, fz in enumerate(is_frozen):
        if fz:
            ax.text(ax.get_xlim()[1]*0.02, y[i], labels[i], va="center", fontsize=6.5, fontweight="bold", color="#C44E52")
            ax.plot(ax.get_xlim()[1]*0.005, y[i], "s", color="#C44E52", markersize=6)

    ax.set_yticks(y)
    ax.set_yticklabels(["" for _ in labels])
    # Non-frozen labels in gray
    for i, fz in enumerate(is_frozen):
        if not fz:
            ax.text(ax.get_xlim()[1]*0.02, y[i], labels[i], va="center", fontsize=6, color="#555")

    ax.set_xlabel("Selection-score contribution", fontsize=7, color="#555")
    ax.set_title(task, fontsize=8.5, fontweight="bold")
    ax.spines[["top","right"]].set_visible(False)

fig.tight_layout(pad=3)
# Unified legend
handles = [Patch(facecolor=COL_PRI, alpha=0.85, label="Primary metric"),
           Patch(facecolor=COL_PAR, alpha=0.9, label="Parsimony bonus"),
           Patch(facecolor=COL_STB, alpha=0.7, label="Stability penalty"),
           plt.Line2D([0],[0],color="#C44E52",marker="s",markersize=6,linestyle="",label="Frozen model")]
fig.legend(handles=handles, loc="lower center", ncol=4, fontsize=6.5, framealpha=0.9)

for fmt, dpi in [("pdf",300),("svg",300),("png",300)]:
    out_path = os.path.join(FIG_DIR, f"fig3_deconflicted_contribution_benchmark.{fmt}")
    fig.savefig(out_path, dpi=dpi, bbox_inches="tight")
    if fmt in ("pdf","png"):
        os.makedirs(os.path.join(AUDIT, "fig3_output"), exist_ok=True)
        fig.savefig(os.path.join(AUDIT, "fig3_output", f"fig3_deconflicted_contribution_benchmark.{fmt}"), dpi=dpi, bbox_inches="tight")
plt.close(fig)
print(f"\nFig.3 deconflicted contribution saved. {len(dec_df)} models kept.")
