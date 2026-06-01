"""Six-task to five-evidence mapping schematics.

The link widths are visual only and intentionally equal; no weights or model
performance values are implied by the flow thickness.
"""

import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, PathPatch
from matplotlib.path import Path

from .data_constants import EVIDENCE_LINES, TASK_EVIDENCE_LINKS
from .style import COLORS, FAMILY_COLORS, save_figure

EVIDENCE_FAMILY = {
    "Strengthening benefit": "strengthening",
    "Strength threshold": "threshold",
    "Ductility safety": "ductility",
    "Phase compatibility": "phase",
    "Applicability-domain evidence": "domain",
}


def _node(ax, xy, text, color, w=0.25, h=0.105, fontsize=6.5):
    x, y = xy
    box = FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.01,rounding_size=0.018",
                         facecolor="white", edgecolor=color, linewidth=0.8)
    ax.add_patch(box)
    ax.text(x, y, text, ha="center", va="center", fontsize=fontsize, fontweight="bold", color=COLORS["navy"])


def _curve(ax, start, end, color, alpha=0.42, lw=2.0):
    sx, sy = start
    ex, ey = end
    verts = [(sx, sy), ((sx + ex) / 2, sy), ((sx + ex) / 2, ey), (ex, ey)]
    path = Path(verts, [Path.MOVETO, Path.CURVE4, Path.CURVE4, Path.CURVE4])
    ax.add_patch(PathPatch(path, facecolor="none", edgecolor=color, linewidth=lw, alpha=alpha, capstyle="round"))


def plot_alluvial(generated_files):
    fig, ax = plt.subplots(figsize=(5.25, 2.9))
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    tasks = ["HV regression", "HV-high", "YS-high", "UTS-high", "EL-good", "phase-risk", "Feature subset optimization"]
    task_y = {name: 0.85 - i * 0.105 for i, name in enumerate(tasks)}
    ev_y = {
        "Strengthening benefit": 0.80,
        "Strength threshold": 0.61,
        "Ductility safety": 0.43,
        "Phase compatibility": 0.26,
        "Applicability-domain evidence": 0.11,
    }
    output_y = {"screening predictions": 0.62, "selected subset": 0.15}
    _node(ax, (0.48, output_y["screening predictions"]), "task outputs", COLORS["border"], w=0.22)
    _node(ax, (0.48, output_y["selected subset"]), "subset evidence", COLORS["domain"], w=0.22)
    for task in tasks:
        family = "domain" if task.startswith("Feature") else EVIDENCE_FAMILY[dict(TASK_EVIDENCE_LINKS)[task]]
        _node(ax, (0.16, task_y[task]), task, FAMILY_COLORS[family], w=0.27, fontsize=6.1)
        mid_y = output_y["selected subset"] if task.startswith("Feature") else output_y["screening predictions"]
        _curve(ax, (0.30, task_y[task]), (0.37, mid_y), FAMILY_COLORS[family], lw=1.45)
    for ev in EVIDENCE_LINES:
        family = EVIDENCE_FAMILY[ev]
        _node(ax, (0.82, ev_y[ev]), ev, FAMILY_COLORS[family], w=0.29, fontsize=5.9)
    for task, ev in TASK_EVIDENCE_LINKS:
        family = EVIDENCE_FAMILY[ev]
        mid_y = output_y["selected subset"] if task.startswith("Feature") else output_y["screening predictions"]
        _curve(ax, (0.59, mid_y), (0.67, ev_y[ev]), FAMILY_COLORS[family], lw=1.8)
    _node(ax, (0.82, 0.94), "multi-objective evidence integration", COLORS["navy"], w=0.37, fontsize=6.0)
    ax.text(0.16, 0.96, "six task streams + auxiliary subset node", ha="center", fontsize=6.4, color=COLORS["muted"])
    return save_figure(fig, "F_task_evidence_alluvial_styleA", generated_files)


def plot_bracket_flow(generated_files):
    fig, ax = plt.subplots(figsize=(5.25, 2.7))
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    groups = [
        ("HV regression\nHV-high", "Strengthening benefit", "strengthening", 0.80),
        ("YS-high\nUTS-high", "Strength threshold", "threshold", 0.61),
        ("EL-good", "Ductility safety", "ductility", 0.43),
        ("phase-risk", "Phase compatibility", "phase", 0.26),
        ("Feature subset\noptimization", "Applicability-domain evidence", "domain", 0.10),
    ]
    for left, right, family, y in groups:
        c = FAMILY_COLORS[family]
        _node(ax, (0.18, y), left, c, w=0.25, h=0.13, fontsize=6.2)
        ax.plot([0.34, 0.39, 0.39, 0.34], [y + 0.075, y + 0.075, y - 0.075, y - 0.075],
                color=c, linewidth=1.0)
        arrow = FancyArrowPatch((0.41, y), (0.64, y), arrowstyle="-|>", mutation_scale=9,
                                linewidth=1.0, color=c, alpha=0.82)
        ax.add_patch(arrow)
        right_width = 0.37 if right.startswith("Applicability") else 0.34
        right_font = 5.3 if right.startswith("Applicability") else 6.1
        _node(ax, (0.78 if right.startswith("Applicability") else 0.80, y), right, c, w=right_width, h=0.12, fontsize=right_font)
    ax.text(0.50, 0.96, "Task-to-evidence mapping", ha="center", va="center", fontsize=8.5,
            fontweight="bold", color=COLORS["navy"])
    ax.text(0.50, 0.90, "equal visual link widths; no weights implied", ha="center", va="center",
            fontsize=6.1, color=COLORS["muted"])
    return save_figure(fig, "F_task_evidence_bracket_styleB", generated_files)


def generate(generated_files):
    return [plot_alluvial(generated_files), plot_bracket_flow(generated_files)]
