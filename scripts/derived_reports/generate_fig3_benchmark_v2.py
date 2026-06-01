"""Fig. 3 v2: Benchmark selection score. Serif fonts, upright roman labels, clean two-tone styling.
Read-only from frozen benchmark CSV. No retraining."""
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
    ("performance_hv_regression","HV regression","R2",
     ["ridge","elasticnet","random_forest","extra_trees"]),
    ("performance_hv_high_cls","HV-high","PR_AUC",
     ["logistic_l2","random_forest","extra_trees"]),
    ("performance_ys_high_cls","YS-high","PR_AUC",
     ["logistic_l2","random_forest","extra_trees"]),
    ("performance_uts_high_cls","UTS-high","PR_AUC",
     ["logistic_l2","random_forest","extra_trees"]),
    ("performance_elong_good_cls","EL-good","PR_AUC",
     ["logistic_l2","random_forest","extra_trees"]),
    ("phase_risk_internal","phase-risk","macro_PR_AUC",
     ["ovr_extra_trees","ovr_random_forest"]),
]
MODEL_LABELS = {
    "ridge":"Ridge","elasticnet":"ElasticNet","random_forest":"RF","extra_trees":"ET",
    "logistic_l2":"LogReg-L2","ovr_extra_trees":"ovr-ET","ovr_random_forest":"ovr-RF",
}
# Note: HGB (hist_gradient_boosting) is in model_space() but status="failed" for all 130 rows
# in the benchmark CSV. It is listed in the model pool Table 2, but has no valid selection score
# and therefore does not appear in the Fig. 3 bar chart.

plt.rcParams.update({
    "font.family":"serif","font.serif":["Times New Roman","Times","DejaVu Serif"],
    "font.style":"normal","font.weight":"normal",
    "mathtext.fontset":"dejavuserif","mathtext.default":"rm",
    "font.size":9,"axes.titlesize":10,"axes.labelsize":8.5,"xtick.labelsize":7.5,"ytick.labelsize":7.5,
    "legend.fontsize":7,"figure.facecolor":"white","axes.facecolor":"white",
    "savefig.dpi":300,"savefig.bbox":"tight",
})

BAR_GREY  = "#D0D5DC"
BAR_SEL   = "#C44E52"

fig, axes = plt.subplots(2, 3, figsize=(10.5, 7))
axes = axes.flatten()
plot_rows = []

for idx, (task_id, task_label, primary, model_order) in enumerate(TASKS):
    ax = axes[idx]
    tdf = bench[(bench["task"]==task_id)&(bench["status"]=="evaluated")].copy()
    tdf[primary] = pd.to_numeric(tdf[primary], errors="coerce")
    tdf = tdf.dropna(subset=[primary])
    # Group by model+subset, aggregate mean/std across seeds
    grp = tdf.groupby(["model","subset_id","feature_count"], dropna=False).agg({primary:["mean","std"]}).reset_index()
    grp.columns = ["model","subset_id","feature_count","metric_mean","metric_std"]
    grp["stability_penalty"] = grp["metric_std"].fillna(0)
    grp["parsimony_bonus"] = 1.0/np.maximum(grp["feature_count"],1)
    grp["selection_score"] = grp["metric_mean"] - 0.15*grp["stability_penalty"] + 0.02*grp["parsimony_bonus"]
    best_per_model = grp.loc[grp.groupby("model")["selection_score"].idxmax()]

    sel_row = sel[sel["task"]==task_id]
    sel_model = sel_row.iloc[0]["model"] if len(sel_row)>0 else None

    scores = []
    for m in model_order:
        row = best_per_model[best_per_model["model"]==m]
        if len(row)>0:
            scores.append((m, row.iloc[0]["selection_score"], row.iloc[0]["metric_mean"],
                          row.iloc[0]["stability_penalty"], row.iloc[0]["parsimony_bonus"],
                          int(row.iloc[0]["feature_count"])))

    names = [MODEL_LABELS.get(s[0],s[0]) for s in scores]
    vals = [s[1] for s in scores]
    colors = [BAR_SEL if s[0]==sel_model else BAR_GREY for s in scores]

    x = np.arange(len(names))
    bars = ax.bar(x, vals, color=colors, edgecolor="none", width=0.65)

    # Use ax.bar_label with point-based padding — uniform across all panels
    bar_labels = [f"{v:.3f}" for v in vals]
    ax.bar_label(bars, labels=bar_labels, padding=2.5, fontsize=7,
                 fontfamily="serif", color="#333")

    ax.set_xticks(x)
    ax.set_xticklabels(names, fontsize=7.5, rotation=0)
    ax.set_ylabel("Selection score", fontsize=8.5, color="#555")
    ax.set_title(task_label, fontsize=10, fontweight="bold", pad=10)
    ax.spines[["top","right"]].set_visible(False)

    # y-limit: fixed-percentage headroom, minimum floor for narrow-range panels
    y_range = max(vals) - min(vals) if max(vals) != min(vals) else 0.01
    ypad = max(y_range * 0.18, 0.008)
    ax.set_ylim(min(vals) - ypad, max(vals) + ypad)

    for i, s in enumerate(scores):
        plot_rows.append({"task_label":task_label,"model":s[0],"model_label":names[i],
            "primary_metric_mean":round(s[2],4),"stability_penalty":round(s[3],5),
            "parsimony_bonus":round(s[4],5),"selection_score":round(s[1],4),
            "rank":i+1,"selected_frozen_model":(s[0]==sel_model)})

fig.tight_layout(pad=3.5, h_pad=2.5, w_pad=2.5)
for fmt, dpi in [("pdf",300),("png",300)]:
    fig.savefig(os.path.join(FIG_DIR,f"fig3_model_benchmark.{fmt}"),dpi=dpi,bbox_inches="tight")
plt.close(fig)
print("Fig. 3 v2 saved. {} panels, {} bars.".format(len(TASKS), len(plot_rows)))
pd.DataFrame(plot_rows).to_csv(os.path.join(DOCS_DIR,"fig3_model_benchmark_plot_data.csv"),index=False)
print("Plot data: {} rows. HGB excluded (all 130 rows status=failed in benchmark).".format(len(plot_rows)))
