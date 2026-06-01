"""Plot true feature-level SHAP prototype for HV regression."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.colors import Normalize


ROOT = Path(__file__).resolve().parents[4]
OUT_DIR = ROOT / "manuscript" / "figures" / "_prototype_redesign_v4"
SHAP_DIR = ROOT / "reports" / "derived_shap_for_manuscript_v1"
SHAP_PATH = SHAP_DIR / "hv_regression_shap_values.csv"
FEAT_PATH = SHAP_DIR / "hv_regression_feature_values.csv"
IMP_FEAT_PATH = SHAP_DIR / "hv_regression_imputed_feature_values.csv"
SUMMARY_PATH = SHAP_DIR / "hv_regression_shap_summary.csv"


GROUP_ZH = {
    "X_comp": "composition-related",
    "X_feconicralti_mechanism": "FeCoNiCrAlTi mechanism-inspired",
    "X_phys_basic": "physical/basic descriptors",
    "X_thermo_active": "thermodynamic descriptors",
    "X_processing_context": "processing/context descriptors",
}


def set_style() -> None:
    plt.rcParams.update(
        {
            "font.family": "sans-serif",
            "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
            "font.size": 7,
            "axes.titlesize": 8,
            "axes.labelsize": 7.5,
            "xtick.labelsize": 6.5,
            "ytick.labelsize": 6.5,
            "legend.fontsize": 6.5,
            "figure.dpi": 150,
            "savefig.dpi": 600,
            "axes.linewidth": 0.8,
            "svg.fonttype": "none",
            "pdf.fonttype": 42,
            "ps.fonttype": 42,
        }
    )


def save(fig: plt.Figure, base: Path) -> None:
    base.parent.mkdir(parents=True, exist_ok=True)
    for ext in [".svg", ".pdf", ".png"]:
        kwargs = {"bbox_inches": "tight"}
        if ext == ".png":
            kwargs["dpi"] = 600
        fig.savefig(base.with_suffix(ext), **kwargs)


def add_label(ax: plt.Axes, label: str) -> None:
    ax.text(-0.08, 1.05, label, transform=ax.transAxes, fontsize=10, fontweight="bold", va="top")


def despine(ax: plt.Axes) -> None:
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)


def rolling_trend(x: np.ndarray, y: np.ndarray, bins: int = 18) -> tuple[np.ndarray, np.ndarray]:
    order = np.argsort(x)
    xs, ys = x[order], y[order]
    chunks = np.array_split(np.arange(len(xs)), bins)
    tx, ty = [], []
    for idx in chunks:
        if len(idx) < 5:
            continue
        tx.append(np.nanmedian(xs[idx]))
        ty.append(np.nanmedian(ys[idx]))
    return np.asarray(tx), np.asarray(ty)


def load() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    shap_df = pd.read_csv(SHAP_PATH)
    feat_df = pd.read_csv(IMP_FEAT_PATH if IMP_FEAT_PATH.exists() else FEAT_PATH)
    summary = pd.read_csv(SUMMARY_PATH)
    return shap_df, feat_df, summary


def plot_beeswarm_like(ax: plt.Axes, shap_df: pd.DataFrame, feat_df: pd.DataFrame, top_features: list[str]) -> None:
    rng = np.random.default_rng(20260512)
    cmap = plt.get_cmap("RdBu_r")
    for i, feature in enumerate(reversed(top_features)):
        sv = shap_df[feature].to_numpy(float)
        fv = feat_df[feature].to_numpy(float)
        norm = Normalize(vmin=np.nanpercentile(fv, 2), vmax=np.nanpercentile(fv, 98))
        jitter = rng.normal(0, 0.075, size=len(sv))
        y = np.full_like(sv, i, dtype=float) + jitter
        ax.scatter(sv, y, c=fv, cmap=cmap, norm=norm, s=8, alpha=0.62, linewidth=0)
    ax.axvline(0, color="#374151", lw=0.8)
    ax.set_yticks(np.arange(len(top_features)), list(reversed(top_features)))
    ax.set_xlabel("SHAP value for HV prediction")
    ax.set_title("Global feature-level SHAP distribution", loc="left", fontweight="bold")
    ax.grid(axis="x", color="#d8dee9", alpha=0.55, linewidth=0.55)
    despine(ax)
    sm = plt.cm.ScalarMappable(cmap=cmap, norm=Normalize(0, 1))
    cbar = plt.colorbar(sm, ax=ax, fraction=0.025, pad=0.012)
    cbar.set_ticks([0, 1])
    cbar.set_ticklabels(["low", "high"])
    cbar.set_label("feature value")
    cbar.outline.set_linewidth(0.5)


def plot_lollipop(ax: plt.Axes, summary: pd.DataFrame, top_features: list[str]) -> None:
    sub = summary.set_index("feature_name").loc[top_features].iloc[::-1]
    y = np.arange(len(sub))
    ax.hlines(y, 0, sub["mean_abs_shap"], color="#cbd5e1", lw=2.2)
    ax.scatter(sub["mean_abs_shap"], y, color="#1f6f8b", edgecolor="#111827", linewidth=0.4, s=26, zorder=3)
    ax.set_yticks(y, sub.index)
    ax.set_xlabel("mean(|SHAP|)")
    ax.set_title("Ranked contribution", loc="left", fontweight="bold")
    ax.grid(axis="x", color="#d8dee9", alpha=0.55, linewidth=0.55)
    despine(ax)


def plot_dependence(ax: plt.Axes, shap_df: pd.DataFrame, feat_df: pd.DataFrame, feature: str, color_feature: str | None = None) -> None:
    x = feat_df[feature].to_numpy(float)
    y = shap_df[feature].to_numpy(float)
    cf = feat_df[color_feature].to_numpy(float) if color_feature and color_feature in feat_df.columns else x
    sc = ax.scatter(x, y, c=cf, cmap="RdBu_r", s=12, alpha=0.62, linewidth=0.15, edgecolor="white")
    tx, ty = rolling_trend(x, y)
    ax.plot(tx, ty, color="#7A2E2E", lw=1.25, label="model-response trend")
    ax.axhline(0, color="#374151", lw=0.75, ls=(0, (3, 2)))
    ax.set_xlabel(feature)
    ax.set_ylabel("SHAP value")
    ax.set_title(feature, loc="left", fontweight="bold")
    ax.grid(color="#d8dee9", alpha=0.50, linewidth=0.5)
    ax.legend(frameon=False, loc="best")
    despine(ax)
    return sc


def write_physical_audit(summary: pd.DataFrame, shap_df: pd.DataFrame, feat_df: pd.DataFrame) -> None:
    top = summary.head(15).copy()
    lines = ["# SHAP 物理合理性审计", ""]
    lines.append("本审计基于 v2 冻结 HV regression 模型的逐样本 SHAP 派生结果。SHAP 仅用于描述符/模型行为解释，不作为机理证明。")
    lines.append("")
    lines.append("## A. Top features summary")
    for group, sub in top.groupby("feature_group", sort=False):
        lines.append(f"\n### {GROUP_ZH.get(group, group)}")
        for row in sub.itertuples():
            lines.append(f"- {row.rank}. `{row.feature_name}`: mean(|SHAP|) = {row.mean_abs_shap:.3f}, mean SHAP = {row.mean_shap:.3f}")
    lines.append("\n## B. Physical plausibility")
    for row in top.itertuples():
        feature = row.feature_name
        x = feat_df[feature].to_numpy(float)
        y = shap_df[feature].to_numpy(float)
        corr = np.corrcoef(np.nan_to_num(x), np.nan_to_num(y))[0, 1] if np.nanstd(x) > 0 and np.nanstd(y) > 0 else np.nan
        group = GROUP_ZH.get(row.feature_group, row.feature_group)
        if row.feature_group == "X_feconicralti_mechanism":
            meaning = "该特征来自 FeCoNiCrAlTi 体系的机制启发描述符，适合用于讨论成分稳定化倾向与硬度响应之间的模型关联。"
            strength = "moderate"
        elif row.feature_group == "X_phys_basic":
            meaning = "该特征反映基础物性统计或错配信息，可与固溶强化、弹性模量、尺寸错配或电子结构趋势联系，但仍需保持描述符层面解释。"
            strength = "moderate"
        elif row.feature_group == "X_comp":
            meaning = "该特征直接来自组成空间，可用于解释模型对特定元素或组成组合的敏感性。"
            strength = "moderate"
        elif row.feature_group == "X_processing_context":
            meaning = "该特征属于加工/测试语境信息，可能捕捉文献数据中的条件差异，主文中应谨慎处理。"
            strength = "weak"
        else:
            meaning = "该特征可作为辅助描述符解释，但不宜单独引出强机理判断。"
            strength = "weak"
        direction = "positive" if corr > 0.15 else "negative" if corr < -0.15 else "weak/non-monotonic"
        lines.append(f"\n### `{feature}`")
        lines.append(f"- Group: {group}")
        lines.append(f"- Trend sign from feature value vs SHAP: {direction} (correlation = {corr:.2f})")
        lines.append(f"- Plausibility: {meaning}")
        lines.append(f"- Interpretation strength: {strength}")
        if row.feature_group == "X_processing_context":
            lines.append("- Writing decision: better written in Supplementary unless the manuscript explicitly discusses dataset context effects.")
        else:
            lines.append("- Writing decision: can be used in main text as descriptor-level model-behavior evidence if phrased cautiously.")
    lines.append("\n## C. Potential warning signs")
    context_top = top[top["feature_group"] == "X_processing_context"]
    if len(context_top):
        lines.append("- Processing/context descriptors appear in the top-15 list. They are not necessarily leakage, but they may reflect literature-condition structure rather than intrinsic alloy chemistry.")
    lines.append("- Several top descriptors are correlated alloy-statistics quantities. Individual feature ranking should not be overinterpreted as independent physical causality.")
    lines.append("- Non-monotonic or weak trends should be described as model-response patterns, not as physical thresholds.")
    lines.append("\n## D. Writing boundary")
    lines.append("- Main text: descriptor groups and top physically interpretable descriptors may be discussed as model-behavior evidence.")
    lines.append("- Supplementary: full top-15 feature list, context-descriptor caveats, and dependence grids.")
    lines.append("- 不应把 SHAP 描述为机理的直接证明，也不应把它写成析出相已经完成验证。")
    lines.append("\n## E. Recommended descriptor interpretation wording")
    safe = [
        "SHAP 分析表明，HV 回归模型主要依赖相稳定化相关描述符、弹性/尺寸错配统计量以及部分组成特征。",
        "模型响应趋势显示，若干 FeCoNiCrAlTi 机制启发描述符与预测硬度变化存在可解释关联。",
        "这些结果支持描述符层面的模型行为解释，而不是对具体强化机制的直接证明。",
        "对于 processing/context 描述符，应将其理解为文献数据条件差异的控制信息，而非材料本征机制。",
        "依赖图中的趋势线用于显示模型响应方向，不应写作临界物理阈值。",
        "组成相关特征的贡献说明模型对 Al/Ti/Cr 等设计变量具有敏感性，但实际组织和相构成仍需实验表征确认。",
        "物性统计量的重要性与固溶强化、尺寸错配和电子结构描述符在 HEA 设计中的常见作用相一致。",
        "描述符解释结果为 CAND 设计提供可追溯依据，但候选性能仍需 316L 激光熔覆后的实验验证。",
    ]
    for s in safe:
        lines.append(f"- {s}")
    (OUT_DIR / "SHAP_PHYSICAL_PLAUSIBILITY_AUDIT.md").write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    set_style()
    shap_df, feat_df, summary = load()
    top_features = summary.head(15)["feature_name"].tolist()
    dep_features = [f for f in top_features if not f.startswith("proc_")][:4]

    fig = plt.figure(figsize=(7.4, 6.0), constrained_layout=True)
    mosaic = [["bee", "bar"], ["dep1", "dep2"], ["dep3", "dep4"]]
    axes = fig.subplot_mosaic(mosaic, width_ratios=[1.55, 1.0], height_ratios=[1.45, 1, 1])
    plot_beeswarm_like(axes["bee"], shap_df, feat_df, top_features)
    add_label(axes["bee"], "a")
    plot_lollipop(axes["bar"], summary, top_features)
    add_label(axes["bar"], "b")
    for label, feature, panel in zip(["c", "d", "e", "f"], dep_features, ["dep1", "dep2", "dep3", "dep4"]):
        plot_dependence(axes[panel], shap_df, feat_df, feature)
        add_label(axes[panel], label)
    save(fig, OUT_DIR / "fig6_true_shap_v4")
    plt.close(fig)

    grid_features = [f for f in top_features if not f.startswith("proc_")][:8]
    fig2, axs = plt.subplots(2, 4, figsize=(7.4, 3.7), constrained_layout=True)
    for ax, feature in zip(axs.ravel(), grid_features):
        plot_dependence(ax, shap_df, feat_df, feature)
        ax.legend().remove()
    save(fig2, OUT_DIR / "figS_shap_dependence_grid_v4")
    plt.close(fig2)

    write_physical_audit(summary, shap_df.drop(columns=["release_row_id"]), feat_df.drop(columns=["release_row_id"]))


if __name__ == "__main__":
    main()
