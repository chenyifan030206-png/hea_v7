from __future__ import annotations

import hashlib
import zipfile
from pathlib import Path
from typing import Any

import pandas as pd

from hea_v7.contracts import CONFIGS, DATA, REPORTS, ROOT


FINAL_REVIEW = REPORTS / "final_review"
DATA_POOL = FINAL_REVIEW / "data_pool"
JOURNAL_STRATEGY = REPORTS / "journal_strategy"
TOP20_DIR = JOURNAL_STRATEGY / "top_20_per_journal"

SCAN_GROUPS = [
    CONFIGS,
    REPORTS,
    REPORTS / "audit",
    REPORTS / "dft_prior",
    REPORTS / "lab_execution",
    DATA / "releases",
    DATA / "features",
    DATA / "splits",
    DATA / "dft_prior",
    DATA / "experimental_return_templates",
    ROOT / "outputs" / "final_benchmark",
    ROOT / "outputs" / "track_b_stress_tests",
    ROOT / "outputs" / "deployment",
]

FREEZE_FILES = {
    "R1": REPORTS / "audit" / "r1_freeze_decision.md",
    "R2": REPORTS / "audit" / "r2_freeze_decision.md",
    "R3": REPORTS / "audit" / "r3_freeze_decision.md",
    "R4": REPORTS / "audit" / "r4_freeze_decision.md",
    "R5": REPORTS / "audit" / "r5_freeze_decision.md",
    "R6": REPORTS / "audit" / "r6_freeze_decision.md",
    "R7": REPORTS / "audit" / "r7_freeze_decision.md",
    "R8": REPORTS / "audit" / "r8_freeze_decision.md",
    "R8.1": REPORTS / "audit" / "r8_1_freeze_decision.md",
    "R8.2": REPORTS / "audit" / "r8_2_freeze_decision.md",
    "R8.2.1": REPORTS / "audit" / "r8_2_1_freeze_decision.md",
}


def ensure_final_review_dirs() -> None:
    for path in [FINAL_REVIEW, DATA_POOL, JOURNAL_STRATEGY, TOP20_DIR]:
        path.mkdir(parents=True, exist_ok=True)


def build_master_source_manifest() -> pd.DataFrame:
    ensure_final_review_dirs()
    rows: list[dict[str, Any]] = []
    seen: set[Path] = set()
    for group in SCAN_GROUPS:
        if group.exists():
            files = [p for p in group.rglob("*") if p.is_file()]
            if group.is_file():
                files = [group]
            for path in files:
                resolved = path.resolve()
                if resolved in seen:
                    continue
                seen.add(resolved)
                rows.append(file_manifest_row(path, group))
        else:
            rows.append(missing_manifest_row(group))
    frame = pd.DataFrame(rows)
    frame.to_csv(DATA_POOL / "master_source_manifest.csv", index=False)
    write_md(
        DATA_POOL / "master_source_manifest.md",
        "# Master source manifest\n\n"
        f"- files indexed: {int(frame['exists_flag'].eq('yes').sum())}\n"
        f"- missing source groups: {int(frame['exists_flag'].eq('no').sum())}\n"
        "- Large files are marked `hash_skipped_large_file` when hashing is not practical.\n",
    )
    return frame


def build_r_stage_inventory() -> pd.DataFrame:
    rows = [
        stage_row("R1 data governance and labels", "data role, source, label, threshold audit", "methods: data governance", "R1"),
        stage_row("R2 feature engineering", "feature physical validity and active feature safety", "methods: descriptors/features", "R2"),
        stage_row("R3 split/tuning/final benchmark protocol", "development/final separation and leakage safeguards", "methods: validation protocol", "R3"),
        stage_row("R4 Track A/B performance interpretation", "metric readiness and robustness interpretation", "results: benchmark", "R4"),
        stage_row("R5 deployment/OOD/uncertainty/risk policy", "deployment artifact and risk-policy audit", "methods/results: deployment screening", "R5"),
        stage_row("R6 interpretability/physics/mechanism proxy", "SHAP consistency and claim restraint", "results/discussion: interpretation", "R6"),
        stage_row("R7 candidate screening and virtual alloy shortlist", "strict gate, triage, abnormal-ratio control", "results: candidate screening", "R7"),
        stage_row("R8 experiment planning and powder recipes", "shortlist execution and single-track plan", "methods: experiment plan", "R8"),
        stage_row("R8.1 lab execution package", "lab handoff and return templates", "supplement/lab protocol", "R8.1"),
        stage_row("R8.2 DFT database prior", "prior-only competing phase audit", "supplement: DFT prior", "R8.2"),
        stage_row("R8.2.1 DFT prior housekeeping", "OQMD status correction", "supplement housekeeping", "R8.2.1"),
        {
            "stage": "R9 final manuscript/claim strategy, planned",
            "objective": "compose full report/manuscript strategy from frozen evidence pool",
            "main_inputs": "R1-R8.2.1 inventories",
            "main_outputs": "planned manuscript/report package",
            "key_metrics_or_counts": "pending",
            "audit_grade": "planned",
            "freeze_decision": "planned",
            "blocking_issues": "none known",
            "required_fixes": "none before drafting strategy",
            "caveats": "requires manual literature map completion and experiments before validation claims",
            "paper_section_relevance": "all sections",
            "evidence_files": "",
            "missing_files": "",
            "notes": "R9 can start as report drafting, not experimental validation",
        },
    ]
    frame = pd.DataFrame(rows)
    frame.to_csv(FINAL_REVIEW / "r_stage_inventory.csv", index=False)
    write_md(FINAL_REVIEW / "r_stage_inventory.md", "# R-stage inventory\n\n" + markdown_table(frame))
    return frame


def write_missing_evidence_file(missing: list[str]) -> None:
    content = "# Missing evidence files\n\n"
    if missing:
        content += "\n".join(f"- `{item}`" for item in sorted(set(missing))) + "\n"
    else:
        content += "No critical evidence files missing from the generated final-review pools.\n"
    (FINAL_REVIEW / "missing_evidence_files.md").write_text(content, encoding="utf-8")


def create_final_package() -> list[str]:
    files = []
    for folder in [FINAL_REVIEW, DATA_POOL, JOURNAL_STRATEGY, TOP20_DIR]:
        if folder.exists():
            files.extend([p for p in folder.rglob("*") if p.is_file() and p.name != "final_report_data_pool_package.zip"])
    files.extend([p for p in FREEZE_FILES.values() if p.exists()])
    missing = [p.as_posix() for p in FREEZE_FILES.values() if not p.exists()]
    package = FINAL_REVIEW / "final_report_data_pool_package.zip"
    with zipfile.ZipFile(package, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for path in sorted(set(files)):
            zf.write(path, path.relative_to(ROOT).as_posix())
        if missing:
            zf.writestr("reports/final_review/MISSING_FILES.txt", "\n".join(missing) + "\n")
    return missing


def file_manifest_row(path: Path, group: Path) -> dict[str, Any]:
    stat = path.stat()
    rel = path.relative_to(ROOT).as_posix() if path.is_relative_to(ROOT) else path.as_posix()
    return {
        "file_path": rel,
        "file_group": group.relative_to(ROOT).as_posix() if group.is_relative_to(ROOT) else group.as_posix(),
        "exists_flag": "yes",
        "file_size_bytes": stat.st_size,
        "modified_time_if_available": pd.Timestamp(stat.st_mtime, unit="s").isoformat(),
        "sha256_checksum_if_practical": checksum(path),
        "stage_relevance": infer_stage(rel),
        "used_in_final_report": used_in_final_report(rel),
        "missing_or_stale_warning": stale_warning(rel),
        "notes": "indexed source artifact",
    }


def missing_manifest_row(path: Path) -> dict[str, Any]:
    rel = path.relative_to(ROOT).as_posix() if path.is_relative_to(ROOT) else path.as_posix()
    return {
        "file_path": rel,
        "file_group": rel,
        "exists_flag": "no",
        "file_size_bytes": "",
        "modified_time_if_available": "",
        "sha256_checksum_if_practical": "",
        "stage_relevance": infer_stage(rel),
        "used_in_final_report": "no",
        "missing_or_stale_warning": "missing_source_group",
        "notes": "source group missing",
    }


def checksum(path: Path, max_bytes: int = 50_000_000) -> str:
    if path.stat().st_size > max_bytes:
        return "hash_skipped_large_file"
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def stage_row(stage: str, objective: str, section: str, key: str) -> dict[str, Any]:
    path = FREEZE_FILES[key]
    text = read_text(path)
    return {
        "stage": stage,
        "objective": objective,
        "main_inputs": "see stage-specific audit and source reports",
        "main_outputs": path.relative_to(ROOT).as_posix() if path.exists() else "",
        "key_metrics_or_counts": extract_key_counts(stage),
        "audit_grade": extract_field(text, "overall_grade"),
        "freeze_decision": extract_field(text, "freeze_decision"),
        "blocking_issues": extract_field(text, "blocking_issues"),
        "required_fixes": extract_field(text, "required_fixes"),
        "caveats": stage_caveat(key),
        "paper_section_relevance": section,
        "evidence_files": path.relative_to(ROOT).as_posix() if path.exists() else "",
        "missing_files": "" if path.exists() else path.as_posix(),
        "notes": "freeze decision captured" if path.exists() else "freeze decision missing",
    }


def extract_key_counts(stage: str) -> str:
    if stage.startswith("R4"):
        return "Track A HV R2 0.8180; HV-high PR_AUC 0.9495; phase macro_PR_AUC 0.8585"
    if stage.startswith("R7"):
        return "S7 broad candidates 75,885; strict gate-pass 0; S7.3 shortlist v2/v3 fixed"
    if stage.startswith("R8.2 DFT"):
        manifest = REPORTS / "dft_prior" / "dft_prior_query_manifest.csv"
        if manifest.exists():
            df = pd.read_csv(manifest)
            return f"query rows {len(df)}; OQMD returned {int(pd.to_numeric(df[df['source'].eq('OQMD')]['records_returned'], errors='coerce').fillna(0).sum())}"
    return ""


def extract_field(text: str, field: str) -> str:
    for line in text.splitlines():
        stripped = line.strip().lstrip("-").strip()
        if stripped.lower().startswith(field.lower() + ":"):
            return stripped.split(":", 1)[1].strip()
    return "missing"


def stage_caveat(key: str) -> str:
    return {
        "R1": "bulk literature data, not coating validation",
        "R2": "Delta H mix/Omega deferred; processing context caveats",
        "R3": "Track A interpolation only",
        "R4": "Track B drops preclude extrapolation claims",
        "R5": "deployment screening only; uncertainty/OOD not reliability proof",
        "R6": "SHAP/model interpretation only; not causal proof",
        "R7": "strict gate-pass zero; triage warning labels required",
        "R8": "experiment planning only; no validation yet",
        "R8.1": "handoff templates only",
        "R8.2": "DFT prior only; not labels or experiments",
        "R8.2.1": "housekeeping only",
    }.get(key, "")


def infer_stage(path: str) -> str:
    lower = path.lower()
    if "dft_prior" in lower or "r8_2" in lower:
        return "R8.2"
    if "lab_execution" in lower or "experimental_return_templates" in lower or "r8_1" in lower:
        return "R8.1"
    if "powder" in lower or "single_track" in lower or "experiment" in lower:
        return "R8"
    if "candidate" in lower or "virtual_alloy" in lower:
        return "R7"
    if "interpret" in lower or "shap" in lower or "physics" in lower:
        return "R6"
    if "deployment" in lower or "ood" in lower or "uncertainty" in lower:
        return "R5"
    if "track_b" in lower or "benchmark" in lower or "final_benchmark" in lower:
        return "R3/R4"
    if "feature" in lower:
        return "R2"
    if "release" in lower or "label" in lower or "data_contract" in lower:
        return "R1"
    return "general"


def used_in_final_report(path: str) -> str:
    lower = path.lower()
    return "yes" if lower.endswith((".csv", ".md", ".yaml", ".json")) and any(token in lower for token in ["reports/", "configs/", "data/releases", "data/features", "data/dft_prior"]) else "no"


def stale_warning(path: str) -> str:
    if path.endswith("oqmd_unavailable.md"):
        text = read_text(ROOT / path)
        return "superseded_status_file" if "Superseded" in text else "potential_stale_conflict"
    return ""


def write_md(path: Path, text: str) -> None:
    path.write_text(text, encoding="utf-8")


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8") if path.exists() else ""


def markdown_table(frame: pd.DataFrame) -> str:
    if frame.empty:
        return "_No rows._"
    cols = list(frame.columns)
    lines = ["| " + " | ".join(cols) + " |", "| " + " | ".join("---" for _ in cols) + " |"]
    for row in frame.to_dict(orient="records"):
        lines.append("| " + " | ".join(str(row.get(col, "")).replace("|", "/") for col in cols) + " |")
    return "\n".join(lines)
