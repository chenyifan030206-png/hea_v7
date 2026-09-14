from __future__ import annotations

import csv
import json
import re
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from PIL import Image
from scipy.signal import savgol_filter


REPO = Path(__file__).resolve().parents[3]
MANUSCRIPT = REPO / "manuscript"
RAW = MANUSCRIPT / "latex" / "exp" / "raw data"
AUDIT = Path(__file__).resolve().parent
FIGURES = MANUSCRIPT / "figures_demo" / "raw_data_vc4_vc1_mechanism" / "20260729"

A_COLOR = "#D55E00"
B_COLOR = "#0072B2"
GRAY = "#4D4D4D"
LIGHT_GRAY = "#D9D9D9"
ELEMENT_COLORS = {
    "Al": "#E69F00",
    "Ti": "#009E73",
    "Cr": "#56B4E9",
    "Fe": "#CC79A7",
    "Co": "#7A7A7A",
    "Ni": "#0072B2",
    "C": "#111111",
}


def set_style() -> None:
    mpl.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "font.size": 8.0,
            "axes.labelsize": 8.0,
            "axes.titlesize": 9.0,
            "xtick.labelsize": 7.0,
            "ytick.labelsize": 7.0,
            "legend.fontsize": 7.0,
            "axes.linewidth": 0.7,
            "xtick.major.width": 0.7,
            "ytick.major.width": 0.7,
            "xtick.major.size": 3.0,
            "ytick.major.size": 3.0,
            "figure.dpi": 180,
            "savefig.dpi": 600,
            "savefig.bbox": "tight",
            "svg.fonttype": "none",
            "pdf.fonttype": 42,
            "ps.fonttype": 42,
        }
    )


def clean_axes(axis: plt.Axes) -> None:
    axis.spines["top"].set_visible(False)
    axis.spines["right"].set_visible(False)
    axis.tick_params(direction="out")


def save_figure(figure: plt.Figure, stem: str) -> None:
    FIGURES.mkdir(parents=True, exist_ok=True)
    for suffix in ("pdf", "png", "svg"):
        figure.savefig(FIGURES / f"{stem}.{suffix}", facecolor="white")
    plt.close(figure)


def decode_shape_text(block: str) -> str:
    output = ""
    payload = block[block.find(r"\shptxt") :]
    for part in re.split(r"(\\par\b)", payload):
        if part.startswith(r"\par"):
            output += " / "
            continue
        for match in re.finditer(r"\\u(-?\d+)", part):
            value = int(match.group(1))
            if value < 0:
                value += 65536
            if value:
                output += chr(value)
    return " ".join(output.split())


def parse_rtf_shapes(path: Path) -> pd.DataFrame:
    text = path.read_text(encoding="latin1")
    items: list[dict[str, object]] = []
    position = 0
    while True:
        marker = text.find(r"\shptxt", position)
        if marker < 0:
            break
        start = text.rfind(r"{\shp ", 0, marker)
        if start < 0:
            break
        depth = 0
        end = None
        for index in range(start, len(text)):
            if text[index] == "{":
                depth += 1
            elif text[index] == "}":
                depth -= 1
                if depth == 0:
                    end = index + 1
                    break
        if end is None:
            break
        block = text[start:end]

        def number(key: str) -> int | None:
            match = re.search(r"\\" + key + r"(-?\d+)", block)
            return int(match.group(1)) if match else None

        decoded = decode_shape_text(block)
        if decoded:
            items.append(
                {
                    "top": number("shptop"),
                    "left": number("shpleft"),
                    "right": number("shpright"),
                    "bottom": number("shpbottom"),
                    "text": decoded,
                }
            )
        position = end
    return pd.DataFrame(items).sort_values(["top", "left"]).reset_index(drop=True)


def shape_value(shapes: pd.DataFrame, top: int, left: int) -> str:
    row = shapes.iloc[((shapes["top"] - top).abs() + (shapes["left"] - left).abs()).argmin()]
    return str(row["text"])


def parse_tensile_report() -> pd.DataFrame:
    shapes = parse_rtf_shapes(RAW / "tensile" / "AB.doc")
    shapes.to_csv(AUDIT / "TENSILE_REPORT_SHAPE_TEXT.csv", index=False, encoding="utf-8-sig")

    report = pd.DataFrame(
        [
            {
                "sample": "A",
                "validation_composition": "VC-4",
                "width_mm": float(shape_value(shapes, 3965, 2789)),
                "thickness_mm": float(shape_value(shapes, 3965, 4517)),
                "parallel_length_mm": float(shape_value(shapes, 3965, 6245)),
                "Rp0p2_MPa": float(shape_value(shapes, 5764, 4517)),
                "UTS_MPa": float(shape_value(shapes, 5764, 6245)),
                "maximum_force_kN": float(shape_value(shapes, 5764, 7968)),
                "total_elongation_At_pct": float(shape_value(shapes, 7192, 2789)),
                "reported_modulus_MPa": float(shape_value(shapes, 7192, 4512)),
            },
            {
                "sample": "B",
                "validation_composition": "VC-1",
                "width_mm": float(shape_value(shapes, 4225, 2789)),
                "thickness_mm": float(shape_value(shapes, 4225, 4517)),
                "parallel_length_mm": float(shape_value(shapes, 4225, 6245)),
                "Rp0p2_MPa": np.nan,
                "UTS_MPa": float(shape_value(shapes, 6024, 6245)),
                "maximum_force_kN": float(shape_value(shapes, 6024, 7968)),
                "total_elongation_At_pct": float(shape_value(shapes, 7452, 2789)),
                "reported_modulus_MPa": float(shape_value(shapes, 7452, 4512)),
            },
        ]
    )
    report["cross_section_mm2"] = report["width_mm"] * report["thickness_mm"]
    report["test_speed_mm_per_min"] = 1.0
    report["test_date"] = "2026-07-24"
    report["report_note"] = [
        "Rp0.2, UTS and At are instrument-report values; post-fracture video-extensometer points are excluded from curve display.",
        "Rp0.2 is not reported by the instrument; crosshead strain is not substituted for video-extensometer strain.",
    ]
    report.to_csv(AUDIT / "TENSILE_REPORT_SUMMARY.csv", index=False, encoding="utf-8-sig")
    return report


def load_tensile_curves(report: pd.DataFrame) -> pd.DataFrame:
    raw = pd.read_csv(RAW / "tensile" / "AB.csv", header=None, encoding="gb18030")
    names = [
        "time_min",
        "load_kN",
        "video_extension_mm",
        "crosshead_displacement_mm",
        "stress_MPa",
        "video_strain_pct",
        "crosshead_strain_pct",
        "displacement_mm",
        "displacement_strain_pct",
    ]
    blocks = []
    for sample, vc, start in (("A", "VC-4", 0), ("B", "VC-1", 9)):
        block = raw.iloc[3:, start : start + 9].apply(pd.to_numeric, errors="coerce")
        block.columns = names
        block = block.dropna(how="all")
        block.insert(0, "validation_composition", vc)
        block.insert(0, "sample", sample)
        blocks.append(block)
    curves = pd.concat(blocks, ignore_index=True)
    curves.to_csv(AUDIT / "TENSILE_CURVES_RAW_PARSED.csv", index=False, encoding="utf-8-sig")

    cleaned = []
    for sample, group in curves.groupby("sample", sort=False):
        uts = float(report.loc[report["sample"] == sample, "UTS_MPa"].iloc[0])
        group = group[group["stress_MPa"].notna()].copy().reset_index(drop=True)
        peak = int(group["stress_MPa"].idxmax())
        post_peak = group.loc[peak + 1 :]
        fracture_rows = post_peak.index[post_peak["stress_MPa"] <= 0.02 * uts]
        if len(fracture_rows):
            group = group.loc[: int(fracture_rows[0])]
        # Keep the chronological load-displacement trace through the first post-peak unload to near zero.
        group["plot_valid"] = True
        cleaned.append(group)
    clean = pd.concat(cleaned, ignore_index=True)
    clean.to_csv(AUDIT / "TENSILE_CURVES_PLOT.csv", index=False, encoding="utf-8-sig")
    return clean


def plot_tensile(curves: pd.DataFrame, report: pd.DataFrame) -> None:
    figure = plt.figure(figsize=(7.2, 3.7), constrained_layout=True)
    grid = figure.add_gridspec(2, 2, width_ratios=[2.15, 1.0], height_ratios=[1, 1])
    axis = figure.add_subplot(grid[:, 0])
    uts_axis = figure.add_subplot(grid[0, 1])
    at_axis = figure.add_subplot(grid[1, 1])
    for sample, vc, color in (("A", "VC-4", A_COLOR), ("B", "VC-1", B_COLOR)):
        group = curves[curves["sample"] == sample]
        axis.plot(
            group["crosshead_displacement_mm"],
            group["stress_MPa"],
            color=color,
            linewidth=1.35,
            label=f"{sample} / {vc}",
        )
    axis.set_xlim(0, 3.35)
    axis.set_ylim(0, 1000)
    axis.set_xlabel("Crosshead displacement (mm)")
    axis.set_ylabel("Engineering stress (MPa)")
    axis.set_title("a  Recorded tensile traces", loc="left")
    axis.legend(frameon=False, loc="upper right")
    clean_axes(axis)

    colors = [A_COLOR, B_COLOR]
    labels = ["A / VC-4", "B / VC-1"]
    uts = report.set_index("sample").loc[["A", "B"], "UTS_MPa"].to_numpy()
    elongation = report.set_index("sample").loc[["A", "B"], "total_elongation_At_pct"].to_numpy()
    y = np.arange(2)
    uts_axis.barh(y, uts, color=colors, height=0.58)
    uts_axis.set_yticks(y, labels)
    uts_axis.set_xlim(0, 1000)
    uts_axis.set_xlabel("UTS (MPa)")
    uts_axis.set_title("b  Instrument report", loc="left")
    uts_axis.invert_yaxis()
    for index, value in enumerate(uts):
        uts_axis.text(value + 18, index, f"{value:.1f}", va="center", fontsize=7)
    clean_axes(uts_axis)

    at_axis.barh(y, elongation, color=colors, height=0.58)
    at_axis.set_yticks(y, labels)
    at_axis.set_xlim(0, 82)
    at_axis.set_xlabel("Total elongation, $A_t$ (%)")
    at_axis.invert_yaxis()
    for index, value in enumerate(elongation):
        at_axis.text(value + 1.5, index, f"{value:.1f}", va="center", fontsize=7)
    clean_axes(at_axis)
    at_axis.text(
        0.0,
        -0.42,
        "A: $R_{p0.2}$ = 762.5 MPa\nB: $R_{p0.2}$ not reported",
        transform=at_axis.transAxes,
        fontsize=6.7,
        color=GRAY,
        va="top",
    )
    figure.text(
        0.34,
        -0.02,
        "Crosshead displacement is shown for trace comparison only; total elongation values are taken from the instrument report.",
        ha="center",
        fontsize=6.8,
        color=GRAY,
    )
    save_figure(figure, "fig2_vc4_vc1_tensile_response")


def read_eds_line(path: Path, sample: str, vc: str, scan_id: str, scan_role: str) -> pd.DataFrame:
    data = pd.read_csv(path, encoding="utf-8-sig")
    data = data.loc[:, ~data.columns.str.startswith("Unnamed")].copy()
    rename = {data.columns[0]: "distance_um"}
    for column in data.columns[1:]:
        match = re.match(r"([A-Z][a-z]?)\s", column)
        if match:
            rename[column] = match.group(1)
    data = data.rename(columns=rename)
    data.insert(0, "scan_role", scan_role)
    data.insert(0, "scan_id", scan_id)
    data.insert(0, "validation_composition", vc)
    data.insert(0, "sample", sample)
    return data


def smooth_series(values: pd.Series) -> np.ndarray:
    n = len(values)
    window = min(41, n if n % 2 else n - 1)
    window = max(7, window)
    if window % 2 == 0:
        window -= 1
    return savgol_filter(values.to_numpy(dtype=float), window_length=window, polyorder=2, mode="interp")


def interface_change_point(data: pd.DataFrame) -> tuple[float, int, list[str]]:
    elements = [element for element in ("Al", "Ti", "Cr", "Fe", "Co", "Ni") if element in data.columns]
    matrix = []
    used = []
    n = len(data)
    head = slice(0, max(10, int(0.15 * n)))
    tail = slice(int(0.70 * n), n)
    for element in elements:
        smoothed = smooth_series(data[element])
        scale = np.nanstd(smoothed)
        endpoint_delta = float(np.nanmedian(smoothed[tail]) - np.nanmedian(smoothed[head]))
        if scale > 0 and abs(endpoint_delta) > 0.45 * scale:
            matrix.append((smoothed - np.nanmean(smoothed)) / scale)
            used.append(element)
    values = np.vstack(matrix).T
    candidates = range(max(12, int(0.10 * n)), min(n - 12, int(0.90 * n)))
    scores = []
    for index in candidates:
        left = values[:index]
        right = values[index:]
        score = np.sum((left - left.mean(axis=0)) ** 2) + np.sum((right - right.mean(axis=0)) ** 2)
        scores.append((score, index))
    _, best = min(scores)
    return float(data.iloc[best]["distance_um"]), int(best), used


def process_eds() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    specs = [
        ("线数据 1.csv", "A", "VC-4", "A_local", "coating_local"),
        ("线数据 2.csv", "A", "VC-4", "A_interface", "substrate_to_coating"),
        ("线数据 3.csv", "B", "VC-1", "B_interface", "substrate_to_coating"),
        ("线数据 4.csv", "B", "VC-1", "B_local", "coating_local"),
    ]
    frames = [
        read_eds_line(RAW / "EDS" / filename, sample, vc, scan_id, role)
        for filename, sample, vc, scan_id, role in specs
    ]
    combined = pd.concat(frames, ignore_index=True)
    combined.to_csv(AUDIT / "EDS_LINE_SCAN_CLEAN.csv", index=False, encoding="utf-8-sig")

    boundary_rows = []
    modulation_rows = []
    for scan_id, data in combined.groupby("scan_id", sort=False):
        data = data.reset_index(drop=True)
        elements = [element for element in ("Al", "Ti", "Cr", "Fe", "Co", "Ni", "C") if element in data.columns]
        if data["scan_role"].iloc[0] == "substrate_to_coating":
            location, index, used = interface_change_point(data)
            boundary_rows.append(
                {
                    "sample": data["sample"].iloc[0],
                    "validation_composition": data["validation_composition"].iloc[0],
                    "scan_id": scan_id,
                    "scan_length_um": data["distance_um"].max(),
                    "apparent_transition_location_um": location,
                    "transition_index": index,
                    "channels_used": ";".join(used),
                    "interpretation": "single change-point descriptor for scan registration; not a physical dilution width",
                }
            )
        else:
            for element in elements:
                smoothed = smooth_series(data[element])
                median = float(np.median(smoothed))
                robust_amplitude = float(np.percentile(smoothed, 95) - np.percentile(smoothed, 5))
                modulation_rows.append(
                    {
                        "sample": data["sample"].iloc[0],
                        "validation_composition": data["validation_composition"].iloc[0],
                        "scan_id": scan_id,
                        "element": element,
                        "median_counts": median,
                        "p95_minus_p05_counts": robust_amplitude,
                        "relative_modulation": robust_amplitude / median if median else np.nan,
                        "interpretation": "within-scan spatial modulation of counts; not atomic concentration",
                    }
                )
    boundaries = pd.DataFrame(boundary_rows)
    modulation = pd.DataFrame(modulation_rows)
    boundaries.to_csv(AUDIT / "EDS_INTERFACE_CHANGEPOINTS.csv", index=False, encoding="utf-8-sig")
    modulation.to_csv(AUDIT / "EDS_LOCAL_MODULATION_SUMMARY.csv", index=False, encoding="utf-8-sig")
    return combined, boundaries, modulation


def normalized_profile(data: pd.DataFrame, element: str) -> np.ndarray:
    smoothed = smooth_series(data[element])
    low, high = np.percentile(smoothed, [5, 95])
    if high <= low:
        return np.zeros_like(smoothed)
    return np.clip((smoothed - low) / (high - low), 0, 1)


def endpoint_normalized_profile(data: pd.DataFrame, element: str) -> np.ndarray:
    smoothed = smooth_series(data[element])
    n = len(smoothed)
    start = float(np.median(smoothed[: max(10, int(0.15 * n))]))
    end = float(np.median(smoothed[int(0.70 * n) :]))
    if abs(end - start) < 1e-12:
        return np.zeros_like(smoothed)
    return np.clip((smoothed - start) / (end - start), -0.25, 1.25)


def robust_z_profile(data: pd.DataFrame, element: str) -> np.ndarray:
    smoothed = smooth_series(data[element])
    median = float(np.median(smoothed))
    mad = float(np.median(np.abs(smoothed - median)))
    scale = 1.4826 * mad if mad > 0 else float(np.std(smoothed))
    if scale <= 0:
        return np.zeros_like(smoothed)
    return np.clip((smoothed - median) / scale, -2.5, 2.5)


def plot_eds(combined: pd.DataFrame, boundaries: pd.DataFrame) -> None:
    figure, axes = plt.subplots(2, 2, figsize=(7.2, 5.75))
    for scan_id, axis, letter, title in (
        ("A_interface", axes[0, 0], "a", "A / VC-4: substrate-to-coating"),
        ("B_interface", axes[0, 1], "b", "B / VC-1: substrate-to-coating"),
    ):
        data = combined[combined["scan_id"] == scan_id].reset_index(drop=True)
        for element in ("Al", "Ti", "Fe", "Co", "Ni"):
            axis.plot(
                data["distance_um"],
                endpoint_normalized_profile(data, element),
                color=ELEMENT_COLORS[element],
                linewidth=0.95,
                label=element,
            )
        boundary = boundaries.loc[boundaries["scan_id"] == scan_id, "apparent_transition_location_um"].iloc[0]
        axis.axvline(boundary, color="black", linestyle="--", linewidth=0.8)
        axis.set_title(title, loc="left", pad=5)
        axis.text(-0.12, 1.08, letter, transform=axis.transAxes, fontweight="bold", fontsize=10)
        axis.set_xlabel("Distance along line scan (µm)", labelpad=2)
        axis.set_ylabel("Endpoint-normalized coating response")
        axis.set_ylim(-0.28, 1.28)
        clean_axes(axis)

    heatmap = None
    elements = ("Al", "Ti", "Cr", "Fe", "Co", "Ni")
    for scan_id, axis, letter, title in (
        ("A_local", axes[1, 0], "c", "A / VC-4: coating-local modulation"),
        ("B_local", axes[1, 1], "d", "B / VC-1: coating-local modulation"),
    ):
        data = combined[combined["scan_id"] == scan_id].reset_index(drop=True)
        matrix = np.vstack([robust_z_profile(data, element) for element in elements])
        heatmap = axis.imshow(
            matrix,
            aspect="auto",
            interpolation="bilinear",
            cmap="RdBu_r",
            vmin=-2.5,
            vmax=2.5,
            extent=[data["distance_um"].min(), data["distance_um"].max(), len(elements) - 0.5, -0.5],
        )
        axis.set_yticks(np.arange(len(elements)), elements)
        axis.set_ylabel("Element channel")
        axis.set_title(title, loc="left", pad=5)
        axis.text(-0.12, 1.08, letter, transform=axis.transAxes, fontweight="bold", fontsize=10)
        axis.tick_params(direction="out")
        clean_axes(axis)

    handles, labels = axes[0, 0].get_legend_handles_labels()
    figure.legend(handles, labels, loc="upper center", ncol=5, frameon=False, bbox_to_anchor=(0.5, 0.995))
    figure.text(0.54, 0.205, "Distance along line scan (µm)", ha="center", fontsize=8)
    colorbar_axis = figure.add_axes([0.25, 0.105, 0.50, 0.018])
    colorbar = figure.colorbar(heatmap, cax=colorbar_axis, orientation="horizontal")
    colorbar.set_label("Within-channel robust deviation from median")
    figure.text(
        0.5,
        0.018,
        "Dashed lines mark data-driven scan-registration change points. All transforms are within-channel; values are not atomic fractions.",
        ha="center",
        fontsize=6.8,
        color=GRAY,
    )
    figure.subplots_adjust(left=0.10, right=0.98, bottom=0.275, top=0.90, hspace=0.42, wspace=0.28)
    save_figure(figure, "fig3_vc4_vc1_eds_line_scans")


def plot_sem() -> None:
    images = [
        (RAW / "A1-01.tif", "a", "A / VC-4", A_COLOR),
        (RAW / "B1-11.tif", "b", "B / VC-1", B_COLOR),
    ]
    figure, axes = plt.subplots(1, 2, figsize=(7.2, 3.15), constrained_layout=True)
    for axis, (path, letter, title, color) in zip(axes, images):
        with Image.open(path) as image:
            axis.imshow(image.convert("RGB"))
        axis.set_axis_off()
        axis.set_title(title, loc="left", color=color, fontweight="bold", pad=4)
        axis.text(0.015, 0.98, letter, transform=axis.transAxes, va="top", ha="left", fontsize=10, fontweight="bold")
    figure.text(
        0.5,
        -0.02,
        "Same nominal magnification (1.00 kX); original instrument scale bars and acquisition metadata are retained.",
        ha="center",
        fontsize=7,
        color=GRAY,
    )
    save_figure(figure, "fig4_vc4_vc1_sem_microstructure")


def load_ml_context() -> pd.DataFrame:
    score_path = REPO / "reports" / "feature_optimized_mainline_v2_refreeze_completion" / "03_v2_candidate_scores.csv"
    rank_path = REPO / "reports" / "derived_rep_cand_v1" / "11_REP_CAND_FULL_RANKING.csv"
    scores = pd.read_csv(score_path, low_memory=False)
    ranks = pd.read_csv(rank_path, low_memory=False)
    mapping = [
        ("A", "VC-4", "CAND_28842", "ductility-safe and phase-compatible", "phase-conservative"),
        ("B", "VC-1", "CAND_46825", "near-domain phase-safe", "Pareto-prioritized"),
    ]
    rows = []
    for sample, vc, candidate, active_role, planning_role in mapping:
        score = scores[(scores["candidate_id"] == candidate) & (scores["dilution_level"] == 0.0)].iloc[0]
        rank = ranks[ranks["candidate_id_or_row"] == candidate].iloc[0]
        rows.append(
            {
                "sample": sample,
                "validation_composition": vc,
                "candidate_id": candidate,
                "nominal_composition": "".join(f"{e}{int(score[e])}" for e in ("Fe", "Co", "Ni", "Cr", "Al", "Ti")),
                "active_manuscript_role": active_role,
                "planning_role": planning_role,
                "best_profile": rank["best_profile"],
                "pareto_front_rank": rank["pareto_front_rank"],
                "T1_hardness_benefit": rank["O1_hardness_benefit"],
                "T2_strength_threshold": rank["O2_strength_threshold"],
                "T3_ductility_safety": rank["O3_ductility_safety"],
                "T4_phase_safety": rank["O4_phase_safety"],
                "T5_applicability_boundary": rank["O5_applicability_boundary"],
                "applicability_status": rank["OOD_warning"],
                "FCC_probability": score["FCC_present_probability_v2"],
                "BCC_probability": score["BCC_present_probability_v2"],
                "B2_probability": score["B2_present_probability_v2"],
                "Laves_probability": score["Laves_present_probability_v2"],
                "Sigma_probability": score["Sigma_present_probability_v2"],
                "phase_gate_status": rank["phase_gate_status"],
            }
        )
    context = pd.DataFrame(rows)
    context.to_csv(AUDIT / "VC4_VC1_ML_ROLE_CONTEXT.csv", index=False, encoding="utf-8-sig")
    return context


def plot_ml_context(context: pd.DataFrame) -> None:
    figure, axes = plt.subplots(1, 2, figsize=(7.2, 3.2), constrained_layout=True)
    elements = ["Fe", "Co", "Ni", "Cr", "Al", "Ti"]
    compositions = {
        "A / VC-4": [22, 21, 32, 16, 4, 5],
        "B / VC-1": [25, 19, 23, 23, 4, 6],
    }
    x = np.arange(len(elements))
    width = 0.36
    axes[0].bar(x - width / 2, compositions["A / VC-4"], width, color=A_COLOR, label="A / VC-4")
    axes[0].bar(x + width / 2, compositions["B / VC-1"], width, color=B_COLOR, label="B / VC-1")
    axes[0].set_xticks(x, elements)
    axes[0].set_ylabel("Nominal composition (at.%)")
    axes[0].set_title("a  Nominal chemistry", loc="left")
    axes[0].legend(frameon=False)
    clean_axes(axes[0])

    labels = ["T1", "T2", "T3", "T4", "T5"]
    a = context[context["sample"] == "A"].iloc[0]
    b = context[context["sample"] == "B"].iloc[0]
    fields = [
        "T1_hardness_benefit",
        "T2_strength_threshold",
        "T3_ductility_safety",
        "T4_phase_safety",
        "T5_applicability_boundary",
    ]
    y = np.arange(len(labels))
    axes[1].barh(y + width / 2, [a[field] for field in fields], width, color=A_COLOR, label="A / VC-4")
    axes[1].barh(y - width / 2, [b[field] for field in fields], width, color=B_COLOR, label="B / VC-1")
    axes[1].set_yticks(y, labels)
    axes[1].set_xlim(0, 1.02)
    axes[1].set_xlabel("Frozen evidence score")
    axes[1].set_title("b  Machine-learning screening roles", loc="left")
    axes[1].invert_yaxis()
    clean_axes(axes[1])
    save_figure(figure, "fig1_vc4_vc1_nominal_chemistry_ml_evidence")


def write_data_summary(
    report: pd.DataFrame,
    boundaries: pd.DataFrame,
    context: pd.DataFrame,
) -> None:
    a = report[report["sample"] == "A"].iloc[0]
    b = report[report["sample"] == "B"].iloc[0]
    summary = {
        "sample_mapping": {"A": "VC-4", "B": "VC-1"},
        "tensile": {
            "A_VC4": {"Rp0p2_MPa": a["Rp0p2_MPa"], "UTS_MPa": a["UTS_MPa"], "At_pct": a["total_elongation_At_pct"]},
            "B_VC1": {"Rp0p2_MPa": None, "UTS_MPa": b["UTS_MPa"], "At_pct": b["total_elongation_At_pct"]},
            "limitations": [
                "single specimen per composition in the supplied report",
                "B has no instrument-reported Rp0.2",
                "reported elastic moduli are treated as setup-sensitive and are not used mechanistically",
                "post-fracture video-extensometer points are excluded",
            ],
        },
        "eds": {
            "line_scan_mapping": {
                "line_data_1": "A coating-local",
                "line_data_2": "A substrate-to-coating",
                "line_data_3": "B substrate-to-coating",
                "line_data_4": "B coating-local",
            },
            "apparent_change_points": boundaries.to_dict(orient="records"),
            "limitation": "EDS line-scan counts are not converted to atomic fractions; actual bulk coating compositions remain unresolved.",
        },
        "xrd": {
            "relationship": "identical by SHA256 to the package processed on 2026-07-23",
            "result": "both FCC-dominant; B has broader fitted FCC peaks; no resolved high-volume BCC/B2, Laves or sigma set",
        },
        "ml_roles": context.to_dict(orient="records"),
        "mechanism_boundary": "L1_2 is excluded from the present mechanism comparison by user instruction.",
    }
    (AUDIT / "DATA_SYNTHESIS_SUMMARY.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2, default=lambda value: None if pd.isna(value) else value),
        encoding="utf-8",
    )


def main() -> None:
    set_style()
    FIGURES.mkdir(parents=True, exist_ok=True)
    report = parse_tensile_report()
    curves = load_tensile_curves(report)
    eds, boundaries, _ = process_eds()
    context = load_ml_context()
    plot_ml_context(context)
    plot_tensile(curves, report)
    plot_eds(eds, boundaries)
    plot_sem()
    write_data_summary(report, boundaries, context)
    print(f"Wrote derived tables to {AUDIT}")
    print(f"Wrote figures to {FIGURES}")


if __name__ == "__main__":
    main()
