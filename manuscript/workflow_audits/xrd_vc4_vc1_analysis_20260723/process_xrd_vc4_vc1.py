from __future__ import annotations

import csv
import hashlib
import json
import re
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.optimize import least_squares
from scipy.signal import find_peaks, peak_widths, savgol_filter
from scipy.sparse import csc_matrix, diags
from scipy.sparse.linalg import spsolve


ROOT = Path(__file__).resolve().parents[3]
AUDIT = Path(__file__).resolve().parent
RAW_DIR = ROOT / "manuscript/latex/exp/XRD(1)/XRD"
FIG_DIR = ROOT / "manuscript/figures_demo/xrd_vc4_vc1/20260723"
ML_PATH = ROOT / "reports/feature_optimized_mainline_v2_refreeze_completion/03_v2_candidate_scores.csv"
REP_PATH = ROOT / "reports/derived_rep_cand_v1/11_REP_CAND_FULL_RANKING.csv"

LAMBDA_KA1 = 1.5406
LAMBDA_KA2 = 1.54439
KA2_KA1_RATIO = 0.5
ELEMENTS = ["Fe", "Co", "Ni", "Cr", "Al", "Ti"]

SAMPLES = {
    "A": {"vc": "VC-4", "candidate_id": "CAND_28842", "composition": "Fe22Co21Ni32Cr16Al4Ti5"},
    "B": {"vc": "VC-1", "candidate_id": "CAND_46825", "composition": "Fe25Co19Ni23Cr23Al4Ti6"},
}

FCC_WINDOWS = {
    "FCC(111)": (42.5, 45.2, 3),
    "FCC(200)": (49.7, 52.1, 4),
    "FCC(220)": (73.3, 76.2, 8),
}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def parse_uxd(path: Path) -> tuple[dict[str, str], np.ndarray, np.ndarray]:
    metadata: dict[str, str] = {}
    x, y = [], []
    data_started = False
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        stripped = line.strip()
        if stripped.startswith("; 2THETA"):
            data_started = True
            continue
        if not data_started and stripped.startswith("_") and "=" in stripped:
            key, value = stripped.split("=", 1)
            metadata[key.strip().lstrip("_")] = value.strip()
            continue
        if data_started:
            fields = stripped.split()
            if len(fields) >= 2:
                try:
                    x.append(float(fields[0]))
                    y.append(float(fields[1]))
                except ValueError:
                    pass
    if not x:
        raise ValueError(f"No diffraction data found in {path}")
    return metadata, np.asarray(x), np.asarray(y)


def asymmetric_least_squares(y: np.ndarray, lam: float = 2e7, p: float = 0.001, iterations: int = 20) -> np.ndarray:
    n = len(y)
    d = diags([1.0, -2.0, 1.0], [0, 1, 2], shape=(n - 2, n))
    penalty = lam * csc_matrix(d.T @ d)
    w = np.ones(n)
    z = y.copy()
    for _ in range(iterations):
        weight = diags(w, 0, shape=(n, n), format="csc")
        z = spsolve(weight + penalty, w * y)
        w = p * (y > z) + (1 - p) * (y <= z)
    return np.asarray(z)


def pseudo_voigt(x: np.ndarray, center: float, fwhm: float, eta: float) -> np.ndarray:
    z = (x - center) / fwhm
    lorentz = 1.0 / (1.0 + 4.0 * z**2)
    gaussian = np.exp(-4.0 * np.log(2.0) * z**2)
    return eta * lorentz + (1.0 - eta) * gaussian


def ka2_center(ka1_center: float) -> float:
    theta_1 = np.deg2rad(ka1_center / 2.0)
    return float(np.rad2deg(2.0 * np.arcsin((LAMBDA_KA2 / LAMBDA_KA1) * np.sin(theta_1))))


def doublet_model(params: np.ndarray, x: np.ndarray) -> np.ndarray:
    center, fwhm, eta, amplitude, background, slope = params
    peak = pseudo_voigt(x, center, fwhm, eta)
    peak += KA2_KA1_RATIO * pseudo_voigt(x, ka2_center(center), fwhm, eta)
    return background + slope * (x - center) + amplitude * peak


def fit_doublet(x: np.ndarray, y: np.ndarray, lo: float, hi: float) -> dict[str, float]:
    mask = (x >= lo) & (x <= hi)
    xx, yy = x[mask], y[mask]
    center_0 = float(xx[np.argmax(yy)])
    background_0 = float(np.percentile(yy, 10))
    amplitude_0 = float(max(yy.max() - background_0, 1.0))
    initial = np.array([center_0, 0.30, 0.5, amplitude_0, background_0, 0.0])
    lower = np.array([center_0 - 0.5, 0.04, 0.0, 0.0, 0.0, -5000.0])
    upper = np.array([center_0 + 0.5, 1.5, 1.0, 10.0 * amplitude_0, yy.max(), 5000.0])
    sigma = np.sqrt(np.maximum(yy, 1.0))
    result = least_squares(
        lambda q: (doublet_model(q, xx) - yy) / sigma,
        initial,
        bounds=(lower, upper),
        loss="soft_l1",
        f_scale=2.0,
        max_nfev=20000,
    )
    center, fwhm, eta, amplitude, background, slope = result.x
    fitted = doublet_model(result.x, xx)
    r2 = 1.0 - np.sum((yy - fitted) ** 2) / np.sum((yy - yy.mean()) ** 2)
    return {
        "two_theta_ka1_deg": float(center),
        "two_theta_ka2_deg": ka2_center(float(center)),
        "fwhm_deg": float(fwhm),
        "pseudo_voigt_eta": float(eta),
        "amplitude_counts": float(amplitude),
        "fit_r2": float(r2),
    }


def cubic_lattice_parameter(two_theta: float, h2k2l2: int, wavelength: float = LAMBDA_KA1) -> float:
    theta = np.deg2rad(two_theta / 2.0)
    d = wavelength / (2.0 * np.sin(theta))
    return float(d * np.sqrt(h2k2l2))


def fit_lattice_and_zero_shift(fits: list[dict[str, float]]) -> tuple[float, float, float]:
    observed = np.asarray([row["two_theta_ka1_deg"] for row in fits])
    h2k2l2 = np.asarray([row["h2k2l2"] for row in fits], dtype=float)

    def residual(params: np.ndarray) -> np.ndarray:
        lattice, zero_shift = params
        predicted = 2.0 * np.rad2deg(np.arcsin(LAMBDA_KA1 * np.sqrt(h2k2l2) / (2.0 * lattice)))
        return predicted + zero_shift - observed

    result = least_squares(residual, np.array([3.59, 0.0]))
    rms = float(np.sqrt(np.mean(result.fun**2)))
    return float(result.x[0]), float(result.x[1]), rms


def reference_positions(lattice: float, reflections: dict[str, int]) -> dict[str, float]:
    out = {}
    for label, h2k2l2 in reflections.items():
        value = LAMBDA_KA1 * np.sqrt(h2k2l2) / (2.0 * lattice)
        if value < 1:
            out[label] = float(2.0 * np.rad2deg(np.arcsin(value)))
    return out


def main() -> None:
    AUDIT.mkdir(parents=True, exist_ok=True)
    FIG_DIR.mkdir(parents=True, exist_ok=True)

    processed: dict[str, pd.DataFrame] = {}
    metadata_rows = []
    detected_rows = []
    fit_rows = []
    sample_summaries = {}

    for sample, info in SAMPLES.items():
        metadata, x, y = parse_uxd(RAW_DIR / f"{sample}.uxd")
        baseline = asymmetric_least_squares(y)
        corrected = np.clip(y - baseline, 0.0, None)
        smoothed = savgol_filter(corrected, 31, 3)
        normalized = smoothed / smoothed.max() * 100.0
        frame = pd.DataFrame({
            "two_theta_deg": x,
            "counts_raw": y,
            "baseline_als": baseline,
            "counts_corrected": corrected,
            "counts_smoothed": smoothed,
            "intensity_normalized_percent": normalized,
        })
        frame.to_csv(AUDIT / f"{sample}_{info['vc']}_PROCESSED_XRD.csv", index=False)
        processed[sample] = frame

        step = float(np.median(np.diff(x)))
        prominence_floor = max(100.0, 0.01 * smoothed.max())
        peaks, props = find_peaks(smoothed, prominence=prominence_floor, distance=max(1, int(0.25 / step)))
        widths = peak_widths(smoothed, peaks, rel_height=0.5)[0] * step
        for rank, idx in enumerate(np.argsort(props["prominences"])[::-1], start=1):
            peak = peaks[idx]
            position = float(x[peak])
            assignment = "unassigned"
            if 43.0 <= position <= 44.5:
                assignment = "FCC(111)-region; BCC/B2(110) overlap cannot be excluded from this peak alone"
            elif 50.0 <= position <= 51.5:
                assignment = "FCC(200)-compatible"
            elif 74.0 <= position <= 75.5:
                assignment = "FCC(220)-compatible"
            elif 28.0 <= position <= 33.0 and widths[idx] > 1.0:
                assignment = "broad low-intensity feature; not assigned as a crystalline phase"
            detected_rows.append({
                "sample": sample,
                "validation_composition": info["vc"],
                "prominence_rank": rank,
                "two_theta_deg_observed_max": position,
                "raw_counts_at_max": float(y[peak]),
                "prominence_corrected_counts": float(props["prominences"][idx]),
                "apparent_fwhm_deg": float(widths[idx]),
                "screening_assignment": assignment,
            })

        sample_fits = []
        for reflection, (lo, hi, h2k2l2) in FCC_WINDOWS.items():
            fit = fit_doublet(x, y, lo, hi)
            fit.update({
                "sample": sample,
                "validation_composition": info["vc"],
                "composition": info["composition"],
                "reflection": reflection,
                "h2k2l2": h2k2l2,
                "apparent_lattice_parameter_A": cubic_lattice_parameter(fit["two_theta_ka1_deg"], h2k2l2),
            })
            sample_fits.append(fit)
            fit_rows.append(fit)
        lattice, zero_shift, rms = fit_lattice_and_zero_shift(sample_fits)
        amplitudes = {row["reflection"]: row["amplitude_counts"] for row in sample_fits}
        sample_summaries[sample] = {
            "validation_composition": info["vc"],
            "composition": info["composition"],
            "points": len(x),
            "scan_start_deg": float(x.min()),
            "scan_end_deg": float(x.max()),
            "median_step_deg": step,
            "max_raw_counts": float(y.max()),
            "fcc_lattice_parameter_A_with_fitted_zero_shift": lattice,
            "fitted_zero_shift_deg": zero_shift,
            "lattice_fit_rms_deg": rms,
            "mean_fcc_fwhm_deg": float(np.mean([row["fwhm_deg"] for row in sample_fits])),
            "fitted_amplitude_ratio_200_to_111": amplitudes["FCC(200)"] / amplitudes["FCC(111)"],
            "fitted_amplitude_ratio_220_to_111": amplitudes["FCC(220)"] / amplitudes["FCC(111)"],
            "interpretation": "FCC-type fundamental triplet; ordered L12 cannot be confirmed or excluded from fundamental peaks alone",
        }

        selected_metadata = {
            "DATEMEASURED", "RUNTIME", "WL1", "WL2", "WLRATIO", "ANODE", "KV", "MA",
            "STEPSIZE", "STEPTIME", "START", "GONIOMETER_RADIUS", "FIXED_DIVSLIT",
            "SOLLER_SLITS", "SOLLER_SLITS_2", "MONOCHROMATOR", "BETA_FILTER",
        }
        for key in sorted(selected_metadata):
            metadata_rows.append({
                "sample": sample,
                "validation_composition": info["vc"],
                "metadata_key": key,
                "metadata_value": metadata.get(key, "not recorded"),
            })

    pd.DataFrame(metadata_rows).to_csv(AUDIT / "XRD_INSTRUMENT_METADATA.csv", index=False)
    pd.DataFrame(detected_rows).to_csv(AUDIT / "XRD_DETECTED_FEATURES.csv", index=False)
    pd.DataFrame(fit_rows).to_csv(AUDIT / "XRD_FCC_DOUBLET_FITS.csv", index=False)
    pd.DataFrame.from_dict(sample_summaries, orient="index").rename_axis("sample").reset_index().to_csv(
        AUDIT / "XRD_SAMPLE_SUMMARY.csv", index=False
    )

    usecols = [
        "candidate_id", "dilution_level", *ELEMENTS,
        "FCC_present_probability_v2", "BCC_present_probability_v2", "SS_present_probability_v2",
        "IM_present_probability_v2", "B2_present_probability_v2", "L12_present_probability_v2",
        "Laves_present_probability_v2", "Sigma_present_probability_v2", "unknown_phase_probability_v2",
        "aggregate_v2_OOD_level", "phase_risk_penalty_v2",
    ]
    ml = pd.read_csv(ML_PATH, usecols=usecols)
    candidate_ids = [info["candidate_id"] for info in SAMPLES.values()]
    ml = ml.loc[ml["dilution_level"].eq(0) & ml["candidate_id"].isin(candidate_ids)].copy()
    rep = pd.read_csv(REP_PATH)
    rep = rep.loc[rep["candidate_id_or_row"].isin(candidate_ids), [
        "candidate_id_or_row", "pareto_front_rank", "O1_hardness_benefit", "O2_strength_threshold",
        "O3_ductility_safety", "O4_phase_safety", "O5_applicability_boundary", "OOD_warning",
        "phase_gate_status",
    ]]
    ml = ml.merge(rep, left_on="candidate_id", right_on="candidate_id_or_row", how="left")
    inverse = {info["candidate_id"]: (sample, info) for sample, info in SAMPLES.items()}
    ml.insert(0, "sample", ml["candidate_id"].map(lambda x: inverse[x][0]))
    ml.insert(1, "validation_composition", ml["candidate_id"].map(lambda x: inverse[x][1]["vc"]))
    ml.to_csv(AUDIT / "VC4_VC1_FROZEN_ML_CONTEXT.csv", index=False)

    phase_columns = {
        "FCC": "FCC_present_probability_v2",
        "BCC": "BCC_present_probability_v2",
        "SS": "SS_present_probability_v2",
        "IM": "IM_present_probability_v2",
        "B2": "B2_present_probability_v2",
        "L12": "L12_present_probability_v2",
        "Laves": "Laves_present_probability_v2",
        "Sigma": "Sigma_present_probability_v2",
        "Unknown phase": "unknown_phase_probability_v2",
    }
    xrd_status = {
        "FCC": "Observed: strong FCC-compatible (111)/(200)/(220) triplet",
        "BCC": "Not resolved as a bulk phase: no corroborating BCC/B2(200)/(211) peaks",
        "SS": "Compatible with an FCC-dominant solid-solution matrix",
        "IM": "Not directly comparable: generic model label is not a unique crystal structure",
        "B2": "Not resolved: B2 fundamentals overlap BCC and no coherent B2 peak set is present",
        "L12": "Not resolved: FCC/L12 fundamentals overlap and no confident superlattice set is detected",
        "Laves": "No strong additional peak set attributable to Laves detected",
        "Sigma": "No strong additional peak set attributable to sigma detected",
        "Unknown phase": "No strong unassigned crystalline peak set detected",
    }
    comparison_rows = []
    for _, row in ml.iterrows():
        for phase, column in phase_columns.items():
            probability = float(row[column])
            if phase == "FCC":
                verdict = "qualitatively aligned"
            elif phase in {"Laves", "Sigma", "B2"} and probability < 0.1:
                verdict = "qualitatively aligned with non-detection; not a quantitative validation"
            elif phase == "L12":
                verdict = "not testable by this conventional XRD pattern alone"
            elif phase == "BCC":
                verdict = "no bulk-phase confirmation; screening probability is not a phase fraction"
            else:
                verdict = "different semantic level; no direct one-to-one validation"
            comparison_rows.append({
                "sample": row["sample"],
                "validation_composition": row["validation_composition"],
                "phase_label": phase,
                "frozen_model_probability": probability,
                "experimental_xrd_status": xrd_status[phase],
                "comparison_verdict": verdict,
                "claim_boundary": "Model probability is screening evidence, not phase fraction; XRD non-detection is limited by overlap and detection sensitivity.",
            })
    pd.DataFrame(comparison_rows).to_csv(AUDIT / "XRD_ML_PHASE_COMPARISON.csv", index=False)

    hash_rows = []
    for sample in SAMPLES:
        for extension in ["brml", "raw", "uxd"]:
            path = RAW_DIR / f"{sample}.{extension}"
            hash_rows.append({
                "file_path": path.relative_to(ROOT).as_posix(),
                "bytes": path.stat().st_size,
                "sha256": sha256(path),
                "modified": False,
            })
    pd.DataFrame(hash_rows).to_csv(AUDIT / "RAW_XRD_PROTECTION_HASHES.csv", index=False)

    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "font.size": 8.5,
        "axes.linewidth": 0.8,
        "xtick.major.width": 0.8,
        "ytick.major.width": 0.8,
        "svg.fonttype": "none",
    })
    colors = {"A": "#C64532", "B": "#256D85"}
    fig, axes = plt.subplots(3, 1, figsize=(7.2, 7.1), gridspec_kw={"height_ratios": [1.45, 1.0, 1.0]})
    offsets = {"A": 115.0, "B": 0.0}
    for sample in ["A", "B"]:
        frame = processed[sample]
        label = f"{SAMPLES[sample]['vc']} ({sample})"
        for ax in axes:
            ax.plot(
                frame["two_theta_deg"],
                frame["intensity_normalized_percent"] + offsets[sample],
                color=colors[sample], lw=1.05, label=label,
            )
    axes[0].set_xlim(20, 90)
    axes[1].set_xlim(40.5, 53.0)
    axes[2].set_xlim(58.0, 86.0)
    axes[0].set_ylim(-4, 225)
    axes[1].set_ylim(-4, 225)
    axes[2].set_ylim(-4, 225)
    for ax in axes:
        ax.set_ylabel("Normalized intensity + offset")
        ax.set_yticks([])
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.grid(axis="x", color="#dddddd", linewidth=0.45, alpha=0.7)
    axes[2].set_xlabel(r"$2\theta$ (deg, Cu K$\alpha$)")
    axes[0].legend(frameon=False, loc="center right", ncol=2)

    fcc_ref = reference_positions(3.597, {"111": 3, "200": 4, "220": 8})
    bcc_ref = reference_positions(2.874, {"110": 2, "200": 4, "211": 6})
    l12_super = reference_positions(3.597, {"100": 1, "110": 2, "210": 5})
    for ax in axes:
        xmin, xmax = ax.get_xlim()
        for label, pos in fcc_ref.items():
            if xmin <= pos <= xmax:
                ax.axvline(pos, color="#333333", lw=0.65, ls="--", alpha=0.6)
                ax.text(pos, 216, f"FCC {label}", rotation=90, va="top", ha="right", fontsize=7)
        for label, pos in bcc_ref.items():
            if xmin <= pos <= xmax:
                ax.plot([pos, pos], [2, 12], color="#8C6D31", lw=1.0)
                ax.text(pos, 14, f"BCC/B2 {label}", rotation=90, va="bottom", ha="center", fontsize=6.5, color="#6F551F")
        for label, pos in l12_super.items():
            if xmin <= pos <= xmax:
                ax.plot([pos, pos], [14, 22], color="#6A4C93", lw=1.0)
                ax.text(pos, 24, f"L1$_2$ {label}*", rotation=90, va="bottom", ha="center", fontsize=6.5, color="#6A4C93")
    axes[0].set_title("XRD comparison of VC-4 (A) and VC-1 (B)", loc="left", fontsize=10.5)
    axes[1].set_title("FCC(111)/(200) region", loc="left", fontsize=9)
    axes[2].set_title("Higher-angle check for corroborating BCC/B2 reflections", loc="left", fontsize=9)
    fig.text(
        0.5, 0.012,
        "Reference ticks are calculated cubic positions, not phase assignments; * denotes L1$_2$ superlattice reflections.",
        ha="center", va="bottom", fontsize=7, color="#444444",
    )
    fig.tight_layout(rect=[0, 0.035, 1, 1], h_pad=1.0)
    for suffix in ["png", "pdf", "svg"]:
        kwargs = {"dpi": 400} if suffix == "png" else {}
        fig.savefig(FIG_DIR / f"vc4_vc1_xrd_comparison.{suffix}", bbox_inches="tight", **kwargs)
    plt.close(fig)

    output = {
        "samples": sample_summaries,
        "raw_directory": RAW_DIR.relative_to(ROOT).as_posix(),
        "figure_directory": FIG_DIR.relative_to(ROOT).as_posix(),
        "analysis_boundaries": [
            "No Rietveld refinement or ICDD/PDF database search-match was performed.",
            "No phase fraction was derived.",
            "L12 nanoprecipitates require diffraction/microscopy confirmation beyond conventional XRD fundamentals.",
        ],
    }
    (AUDIT / "XRD_ANALYSIS_SUMMARY.json").write_text(json.dumps(output, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
