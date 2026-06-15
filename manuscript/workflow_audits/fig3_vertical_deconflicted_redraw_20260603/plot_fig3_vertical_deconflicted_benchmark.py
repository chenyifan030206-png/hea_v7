"""
Fig.3 vertical deconflicted benchmark — old style, vertical bars.
Already-deconflicted data from previous audit. Style from generate_fig3_benchmark_v2.py.
"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np, pandas as pd, os

ROOT = r"C:\Users\user\Desktop\科研小论文\hea_v7"
AUDIT = os.path.join(ROOT, "manuscript", "workflow_audits", "fig3_vertical_deconflicted_redraw_20260603")
FIG_DIR = os.path.join(ROOT, "manuscript", "latex", "figures", "fig3")
os.makedirs(AUDIT, exist_ok=True); os.makedirs(FIG_DIR, exist_ok=True)

DEC_DATA = os.path.join(ROOT, "manuscript", "workflow_audits", "fig3_deconflicted_benchmark_redraw_20260603", "DECONFLICTED_BENCHMARK_TABLE.csv")
dec_df = pd.read_csv(DEC_DATA)
dec_df = dec_df[dec_df["keep_in_fig3"] == True]

TASKS = ["HV regression","HV-high","YS-high","UTS-high","EL-good","phase-risk"]

SHORT = {"DummyRegressor":"Dummy","SVR":"SVR","Ridge":"Ridge","ElasticNet":"ElasticNet",
    "KNeighborsRegressor":"KNN","RandomForestRegressor":"RF","ExtraTreesRegressor":"ET",
    "GradientBoostingRegressor":"GBM","HGBRegressor":"HGB",
    "DummyClassifier":"Dummy","GaussianNB":"GNB","KNeighborsClassifier":"KNN",
    "LinearSVC":"LinSVC","LogisticRegression":"LogReg-L2","SVC":"SVC",
    "RandomForestClassifier":"RF","ExtraTreesClassifier":"ET",
    "GradientBoostingClassifier":"GBM","HGBClassifier":"HGB",
    "ovr-LogReg":"ovr-LogReg","ovr-LinearSVC":"ovr-LinSVC","ovr-KNN":"ovr-KNN",
    "ovr-GNB":"ovr-GNB","ovr-GBM":"ovr-GBM","ovr-RF":"ovr-RF","ovr-ET":"ovr-ET"}

plt.rcParams.update({
    "font.family":"serif","font.serif":["Times New Roman","Times","DejaVu Serif"],
    "font.style":"normal","font.weight":"normal",
    "mathtext.fontset":"dejavuserif","mathtext.default":"rm",
    "font.size":9,"axes.titlesize":10,"axes.labelsize":8.5,"xtick.labelsize":7,"ytick.labelsize":7.5,
    "figure.facecolor":"white","axes.facecolor":"white",
    "savefig.dpi":300,"savefig.bbox":"tight",
})
BAR_GREY = "#D0D5DC"
BAR_SEL  = "#C44E52"

fig, axes = plt.subplots(2, 3, figsize=(10.5, 7))
axes = axes.flatten()

for idx, task in enumerate(TASKS):
    ax = axes[idx]
    tdf = dec_df[dec_df["task"]==task].copy()
    tdf = tdf.sort_values("selection_score", ascending=False)
    if tdf.empty: continue

    labels = [SHORT.get(m, str(m)[:12]) for m in tdf["display_label"]]
    scores = tdf["selection_score"].values
    is_fz = tdf["is_frozen_mainline_model"].values
    colors = [BAR_SEL if f else BAR_GREY for f in is_fz]

    x = np.arange(len(labels))
    ax.bar(x, scores, color=colors, edgecolor="none", width=0.65)
    for i, s in enumerate(scores):
        ax.text(i, s + max(scores)*0.005, f"{s:.3f}", ha="center", fontsize=6, color="#333")

    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=7, rotation=30, ha="right")
    ax.set_ylabel("Selection score", fontsize=8.5, color="#555")
    ax.set_title(task, fontsize=10, fontweight="bold")
    ax.spines[["top","right"]].set_visible(False)
    y_range = max(scores)-min(scores) if max(scores)!=min(scores) else 0.01
    ax.set_ylim(min(scores)-y_range*0.1, max(scores)+y_range*0.15)

print(f"  {task}: {len(labels)} models")

fig.tight_layout(pad=2.5)
for fmt, dpi in [("pdf",300),("svg",300),("png",300)]:
    p = os.path.join(FIG_DIR, f"fig3_vertical_deconflicted_benchmark.{fmt}")
    fig.savefig(p, dpi=dpi, bbox_inches="tight")
    fig.savefig(os.path.join(AUDIT, f"fig3_vertical_deconflicted_benchmark.{fmt}"), dpi=dpi, bbox_inches="tight")
plt.close(fig)
print(f"\nFig.3 vertical saved.")
