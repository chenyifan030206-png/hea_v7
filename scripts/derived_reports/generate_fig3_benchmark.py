"""Read-only derived script: generate Fig. 3 benchmark selection score plot from frozen benchmark CSV.
No retraining. No model modification. Outputs to derived/audit directories only."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np; import pandas as pd; import os

ROOT = r"C:\Users\user\Desktop\科研小论文\hea_v7"
BENCH_CSV = os.path.join(ROOT, "reports/feature_optimized_mainline_v2/03_full_benchmark_results.csv")
SEL_CSV   = os.path.join(ROOT, "reports/feature_optimized_mainline_v2/05_selected_models.csv")
FIG_DIR   = os.path.join(ROOT, "manuscript/latex/figures/fig3")
DOCS_DIR  = os.path.join(ROOT, "docs/final_material_pool_gap_closure")
os.makedirs(FIG_DIR, exist_ok=True); os.makedirs(DOCS_DIR, exist_ok=True)

bench = pd.read_csv(BENCH_CSV)
sel = pd.read_csv(SEL_CSV)

TASKS = [
    ("performance_hv_regression","HV regression","R2",["ridge","elasticnet","random_forest","extra_trees","hist_gradient_boosting"]),
    ("performance_hv_high_cls","HV-high","PR_AUC",["logistic_l2","random_forest","extra_trees","hist_gradient_boosting"]),
    ("performance_ys_high_cls","YS-high","PR_AUC",["logistic_l2","random_forest","extra_trees","hist_gradient_boosting"]),
    ("performance_uts_high_cls","UTS-high","PR_AUC",["logistic_l2","random_forest","extra_trees","hist_gradient_boosting"]),
    ("performance_elong_good_cls","EL-good","PR_AUC",["logistic_l2","random_forest","extra_trees","hist_gradient_boosting"]),
    ("phase_risk_internal","phase-risk","macro_PR_AUC",["ovr_extra_trees","ovr_random_forest"]),
]
MODEL_LABELS = {
    "ridge":"Ridge","elasticnet":"ElasticNet","random_forest":"RF","extra_trees":"ET",
    "hist_gradient_boosting":"HGB","logistic_l2":"LogReg-L2",
    "ovr_extra_trees":"ovr-ET","ovr_random_forest":"ovr-RF",
}

plt.rcParams.update({"font.family":"serif","font.serif":["Times New Roman","Times","DejaVu Serif"],
    "font.size":8,"axes.titlesize":8.5,"axes.labelsize":7.5,"xtick.labelsize":6.5,"ytick.labelsize":6.5,
    "figure.facecolor":"white","axes.facecolor":"white","savefig.dpi":300,"savefig.bbox":"tight"})

fig, axes = plt.subplots(2, 3, figsize=(10, 6.5))
axes = axes.flatten()
plot_rows = []

for idx, (task_id, task_label, primary, model_order) in enumerate(TASKS):
    ax = axes[idx]
    pcol = primary
    tdf = bench[(bench["task"]==task_id)&(bench["status"]=="evaluated")].copy()
    if tdf.empty: continue
    tdf[pcol] = pd.to_numeric(tdf[pcol], errors="coerce")
    tdf = tdf.dropna(subset=[pcol])
    if tdf.empty: continue
    # Group by model+subset, aggregate mean/std across seeds
    grp = tdf.groupby(["model","subset_id","feature_count"], dropna=False).agg({pcol:["mean","std"]}).reset_index()
    grp.columns = ["model","subset_id","feature_count","metric_mean","metric_std"]
    grp["stability_penalty"] = grp["metric_std"].fillna(0)
    grp["parsimony_bonus"] = 1.0/np.maximum(grp["feature_count"],1)
    grp["selection_score"] = grp["metric_mean"] - 0.15*grp["stability_penalty"] + 0.02*grp["parsimony_bonus"]
    best_per_model = grp.loc[grp.groupby("model")["selection_score"].idxmax()]

    sel_row = sel[sel["task"]==task_id]
    sel_model = sel_row.iloc[0]["model"] if len(sel_row)>0 else None

    # Order models per the designed order
    scores = []
    for m in model_order:
        row = best_per_model[best_per_model["model"]==m]
        if len(row)>0:
            scores.append((m, row.iloc[0]["selection_score"], row.iloc[0]["metric_mean"],
                          row.iloc[0]["stability_penalty"], row.iloc[0]["parsimony_bonus"], row.iloc[0]["feature_count"]))

    names = [MODEL_LABELS.get(s[0],s[0]) for s in scores]
    vals = [s[1] for s in scores]
    colors = ["#D97A7A" if s[0]==sel_model else "#B0C4DE" for s in scores]
    edge_colors = ["#8B0000" if s[0]==sel_model else "#6C757D" for s in scores]
    edge_widths = [1.5 if s[0]==sel_model else 0.5 for s in scores]

    x = np.arange(len(names))
    bars = ax.bar(x, vals, color=colors, edgecolor=edge_colors, linewidth=edge_widths, width=0.65)
    for i, (name, val) in enumerate(zip(names, vals)):
        ax.text(i, val+0.002, f"{val:.3f}", ha="center", fontsize=5.5, color="#333")

    ax.set_xticks(x); ax.set_xticklabels(names, fontsize=6, rotation=15)
    ax.set_ylabel("Selection score", fontsize=7, color="#555")
    ax.set_title(task_label, fontsize=8.5, fontweight="bold")
    ax.spines[["top","right"]].set_visible(False)
    ax.set_ylim(min(vals)*0.95, max(vals)*1.06)

    for i, s in enumerate(scores):
        rank = i+1
        plot_rows.append({"task":task_label,"model":s[0],"model_label":names[i],
            "primary_metric_mean":round(s[2],4),"stability_penalty":round(s[3],5),
            "parsimony_bonus":round(s[4],5),"selection_score":round(s[1],4),"rank":rank,
            "selected_frozen_model":(s[0]==sel_model)})

fig.tight_layout(pad=2)
for fmt, dpi in [("pdf",300),("png",300)]:
    fig.savefig(os.path.join(FIG_DIR,f"fig3_model_benchmark.{fmt}"),dpi=dpi,bbox_inches="tight")
plt.close(fig)

pd.DataFrame(plot_rows).to_csv(os.path.join(DOCS_DIR,"fig3_model_benchmark_plot_data.csv"),index=False)
print(f"Fig. 3 saved. {len(plot_rows)} rows in plot data CSV.")
