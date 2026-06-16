"""Fig.3 no-dummy vertical benchmark redraw. Old style, no Dummy, no contribution stacking."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np, pandas as pd, os

ROOT = r"C:\Users\user\Desktop\科研小论文\hea_v7"
AUDIT = os.path.join(ROOT, "manuscript", "workflow_audits", "fig3_vertical_deconflicted_redraw_20260603")
FIG_DIR = os.path.join(ROOT, "manuscript", "latex", "figures", "fig3")
os.makedirs(AUDIT, exist_ok=True); os.makedirs(FIG_DIR, exist_ok=True)

DATA = os.path.join(AUDIT, "DECONFLICTED_VERTICAL_FIG3_DATA_NO_DUMMY.csv")
df = pd.read_csv(DATA)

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

qa_rows = []

fig, axes = plt.subplots(2, 3, figsize=(10.5, 7))
axes = axes.flatten()

for idx, task in enumerate(TASKS):
    ax = axes[idx]
    tdf = df[df["task"]==task].sort_values("selection_score", ascending=False)
    if tdf.empty: continue

    labels = [SHORT.get(m, str(m)[:12]) for m in tdf["display_label"]]
    scores = tdf["selection_score"].values
    is_fz = tdf["is_frozen_mainline_model"].values
    colors = [BAR_SEL if f else BAR_GREY for f in is_fz]

    assert (scores >= 0).all(), f"Negative score in {task}!"

    x = np.arange(len(labels))
    bars = ax.bar(x, scores, color=colors, edgecolor="none", width=0.65)
    for rect in bars:
        h = rect.get_height()
        ax.text(rect.get_x() + rect.get_width()/2, h + max(scores)*0.005,
                f"{h:.3f}", ha="center", fontsize=6, color="#333")

    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=7, rotation=35, ha="right", rotation_mode="anchor")
    ax.set_ylabel("Selection score", fontsize=8.5, color="#555")
    ax.set_title(task, fontsize=10, fontweight="bold")
    ax.spines[["top","right"]].set_visible(False)

    y_range = scores.max()-scores.min()
    pad = 0.03 if y_range < 0.05 else 0.08*y_range
    ax.set_ylim(max(0, scores.min()-pad*1.5), scores.max()+pad*2)

    has_dummy = any("Dummy" in str(l) for l in labels)
    has_neg = (scores < 0).any()
    n_bars = len(labels)
    x_match = (len(ax.get_xticks()) == n_bars)
    qa_rows.append({"panel":task,"n_bars":n_bars,"contains_dummy":has_dummy,
        "has_negative_score":has_neg,"xticks_match":x_match,"pass":"PASS" if not has_dummy and not has_neg else "FAIL"})

fig.tight_layout(pad=2.5)
NAME = "fig3_vertical_deconflicted_no_dummy_benchmark"
for fmt, dpi in [("pdf",300),("svg",300),("png",300)]:
    p = os.path.join(FIG_DIR, f"{NAME}.{fmt}")
    fig.savefig(p, dpi=dpi, bbox_inches="tight")
    fig.savefig(os.path.join(AUDIT, f"{NAME}.{fmt}"), dpi=dpi, bbox_inches="tight")
plt.close(fig)

pd.DataFrame(qa_rows).to_csv(os.path.join(AUDIT, "FIG3_PANEL_QA_CHECKLIST.csv"), index=False)
for q in qa_rows:
    print(f"  {q['panel']}: {q['n_bars']} bars, dummy={q['contains_dummy']}, neg={q['has_negative_score']} → {q['pass']}")
print(f"\n{NAME} saved.")
