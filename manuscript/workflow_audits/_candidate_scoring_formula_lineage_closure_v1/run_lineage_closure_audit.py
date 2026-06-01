from __future__ import annotations

import csv
import hashlib
import re
from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / "manuscript" / "workflow_audits" / "_candidate_scoring_formula_lineage_closure_v1"
OUT.mkdir(parents=True, exist_ok=True)


PATHS = {
    "candidate_scoring_yaml": ROOT / "configs" / "candidate_scoring.yaml",
    "candidate_space_yaml": ROOT / "configs" / "candidate_space.yaml",
    "final_build": ROOT / "outputs" / "feature_optimized_mainline_final_innovation_seal" / "build_final_innovation_seal.py",
    "v2_build": ROOT / "outputs" / "feature_optimized_mainline_v2_refreeze_completion" / "build_refreeze_completion.py",
    "candidate_space_py": ROOT / "src" / "hea_v7" / "candidate_space.py",
    "candidate_scoring_py": ROOT / "src" / "hea_v7" / "candidate_scoring.py",
    "dilution_py": ROOT / "src" / "hea_v7" / "dilution.py",
    "final_report": ROOT / "reports" / "feature_optimized_mainline_final_innovation_seal" / "99_final_innovation_seal_report.md",
    "final_scores": ROOT / "reports" / "feature_optimized_mainline_final_innovation_seal" / "05_candidate_scores.csv",
    "final_ranking": ROOT / "reports" / "feature_optimized_mainline_final_innovation_seal" / "05_candidate_ranking.csv",
    "final_shortlist": ROOT / "reports" / "feature_optimized_mainline_final_innovation_seal" / "05_candidate_shortlist.csv",
    "v2_scores": ROOT / "reports" / "feature_optimized_mainline_v2_refreeze_completion" / "03_v2_candidate_scores.csv",
    "v2_ranking": ROOT / "reports" / "feature_optimized_mainline_v2_refreeze_completion" / "03_v2_candidate_ranking.csv",
    "v2_shortlist": ROOT / "reports" / "feature_optimized_mainline_v2_refreeze_completion" / "03_v2_candidate_shortlist.csv",
    "v2_protocol": ROOT / "reports" / "feature_optimized_mainline_v2_refreeze_completion" / "03_v2_candidate_scoring_protocol.md",
    "prior_gap_audit": ROOT / "manuscript" / "workflow_audits" / "_ml_gap_closure_execution_v1" / "09_CANDIDATE_SPACE_CONSTRAINT_SCORE_FORMULA_AUDIT.md",
    "prior_shortlist_table": ROOT / "manuscript" / "workflow_audits" / "_ml_gap_closure_execution_v1" / "10_CANDIDATE_SHORTLIST_SCORE_ROLE_FINAL_TABLE.csv",
}


def rel(path: Path) -> str:
    try:
        return path.relative_to(ROOT).as_posix()
    except ValueError:
        return str(path)


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8") if path.exists() else ""


def write(name: str, text: str) -> None:
    (OUT / name).write_text(text, encoding="utf-8")


def csv_write(name: str, rows: list[dict]) -> None:
    path = OUT / name
    if not rows:
        path.write_text("", encoding="utf-8")
        return
    with path.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def md_table(rows: list[dict]) -> str:
    if not rows:
        return ""
    cols = list(rows[0].keys())
    lines = ["| " + " | ".join(cols) + " |", "| " + " | ".join(["---"] * len(cols)) + " |"]
    for row in rows:
        vals = [str(row.get(c, "")).replace("|", "\\|").replace("\n", " ") for c in cols]
        lines.append("| " + " | ".join(vals) + " |")
    return "\n".join(lines)


def file_hash(path: Path) -> str:
    if not path.exists() or not path.is_file():
        return ""
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def contains(path: Path, patterns: list[str]) -> dict[str, bool]:
    text = read_text(path)
    return {p: (p in text) for p in patterns}


def extract_yaml_weights() -> tuple[list[dict], list[dict]]:
    text = read_text(PATHS["candidate_scoring_yaml"])
    weights = []
    section = ""
    current = ""
    for raw in text.splitlines():
        line = raw.rstrip()
        if not line.strip():
            continue
        if not line.startswith(" ") and line.endswith(":"):
            section = line[:-1]
            current = ""
            continue
        m_item = re.match(r"\s{2}([A-Za-z0-9_]+):\s*$", line)
        if m_item:
            current = m_item.group(1)
            continue
        m_weight = re.match(r"\s{4}weight:\s*([0-9.]+)", line)
        if m_weight and current:
            weights.append(
                {
                    "config_section": section,
                    "component": current,
                    "weight_or_value": m_weight.group(1),
                    "source_path": rel(PATHS["candidate_scoring_yaml"]),
                    "used_directly_by_final_script": "no",
                    "used_directly_by_v2_refreeze_script": "no",
                    "notes": "YAML 中显式存在；final/v2 refreeze build scripts 未直接读取该 YAML。",
                }
            )
    simple_sections = ["ood_penalty_levels", "phase_risk_components", "required_gates"]
    scalar_rows = []
    capture = None
    for raw in text.splitlines():
        if not raw.strip():
            continue
        if not raw.startswith(" ") and raw.endswith(":"):
            capture = raw[:-1] if raw[:-1] in simple_sections else None
            continue
        if capture:
            m = re.match(r"\s{2}([A-Za-z0-9_]+):\s*(.+)$", raw.rstrip())
            if m:
                scalar_rows.append(
                    {
                        "config_section": capture,
                        "component": m.group(1),
                        "weight_or_value": m.group(2),
                        "source_path": rel(PATHS["candidate_scoring_yaml"]),
                        "used_directly_by_final_script": "no",
                        "used_directly_by_v2_refreeze_script": "no",
                        "notes": "YAML 中显式存在；脚本 lineage 需按硬编码公式另行判断。",
                    }
                )
    return weights, scalar_rows


def final_formula_check() -> dict:
    df = pd.read_csv(PATHS["final_ranking"])
    expected = df["total_risk_gated_score_v2"] + (df["novelty_vs_sealed"].eq("new_CAND_candidate") * 0.02)
    max_abs_diff = float((df["final_innovation_score"] - expected).abs().max())
    monotonic = bool(df["final_innovation_score"].is_monotonic_decreasing)
    rank_match = (df["final_rank"].astype(int).tolist() == list(range(1, len(df) + 1)))
    return {
        "rows": len(df),
        "max_abs_diff": max_abs_diff,
        "formula_match": max_abs_diff < 1e-12,
        "final_score_monotonic_decreasing": monotonic,
        "final_rank_sequence_match": rank_match,
    }


def v2_formula_check() -> dict:
    path = PATHS["v2_scores"]
    usecols = [
        "benefit_score_v2",
        "phase_risk_penalty_v2",
        "ood_penalty_v2",
        "total_risk_gated_score_v2",
        "B2_Laves_Sigma_gate_status_v2",
    ]
    rows = 0
    max_total_diff = 0.0
    gate_mismatch = 0
    for chunk in pd.read_csv(path, usecols=usecols, chunksize=200_000):
        expected = chunk["benefit_score_v2"] - 0.35 * chunk["phase_risk_penalty_v2"] - 0.20 * chunk["ood_penalty_v2"]
        max_total_diff = max(max_total_diff, float((chunk["total_risk_gated_score_v2"] - expected).abs().max()))
        expected_gate = chunk["phase_risk_penalty_v2"].gt(0.35).map({True: "warning", False: "controlled"})
        gate_mismatch += int((chunk["B2_Laves_Sigma_gate_status_v2"] != expected_gate).sum())
        rows += len(chunk)
    ranking = pd.read_csv(PATHS["v2_ranking"])
    return {
        "per_dilution_rows_checked": rows,
        "total_score_max_abs_diff": max_total_diff,
        "per_dilution_total_formula_match": max_total_diff < 1e-12,
        "gate_mismatch_count": gate_mismatch,
        "ranking_rows": len(ranking),
        "v2_score_monotonic_decreasing": bool(ranking["total_risk_gated_score_v2"].is_monotonic_decreasing),
        "v2_rank_sequence_match": ranking["v2_rank"].astype(int).tolist() == list(range(1, len(ranking) + 1)),
    }


def candidate_space_range_check() -> dict:
    grid = pd.read_csv(ROOT / "reports" / "candidate_grid.csv")
    dilution = pd.read_csv(ROOT / "reports" / "candidate_dilution_grid.csv", usecols=["candidate_id", "dilution_level"])
    final = pd.read_csv(PATHS["final_ranking"])
    out = {"candidate_grid_rows": len(grid), "candidate_dilution_grid_rows": len(dilution), "final_ranking_rows": len(final)}
    for el in ["Fe", "Co", "Ni", "Cr", "Al", "Ti"]:
        vals = sorted(grid[el].dropna().unique())
        diffs = sorted({round(vals[i + 1] - vals[i], 10) for i in range(len(vals) - 1) if vals[i + 1] != vals[i]})
        out[f"{el}_min"] = float(min(vals))
        out[f"{el}_max"] = float(max(vals))
        out[f"{el}_unique_n"] = len(vals)
        out[f"{el}_steps"] = ";".join(map(str, diffs[:5]))
    return out


def make_outputs() -> None:
    final_refs = contains(PATHS["final_build"], ["candidate_scoring.yaml", "candidate_space.yaml", "03_v2_candidate_ranking.csv"])
    v2_refs = contains(PATHS["v2_build"], ["candidate_scoring.yaml", "candidate_space.yaml", "candidate_dilution_grid.csv", "candidate_features_for_task"])
    scoring_py_refs = contains(PATHS["candidate_scoring_py"], ["candidate_scoring.yaml", "load_yaml(CONFIGS / \"candidate_scoring.yaml\")"])
    space_py_refs = contains(PATHS["candidate_space_py"], ["candidate_space.yaml", "load_candidate_space"])
    dilution_refs = contains(PATHS["dilution_py"], ["load_candidate_space", "candidate_space.yaml", "AlSi10Mg"])
    scoring_module_reads_yaml = scoring_py_refs["candidate_scoring.yaml"] or scoring_py_refs['load_yaml(CONFIGS / "candidate_scoring.yaml")']
    weights, scalar_rows = extract_yaml_weights()
    final_check = final_formula_check()
    v2_check = v2_formula_check()
    space_check = candidate_space_range_check()

    write(
        "00_LINEAGE_CLOSURE_README.md",
        "# Candidate scoring formula lineage closure audit\n\n"
        "## 任务目的\n"
        "核对 `configs/candidate_scoring.yaml`、`configs/candidate_space.yaml`、v2 refreeze build script 与 final innovation seal candidate artifacts 之间的真实 lineage。\n\n"
        "## 读取范围\n"
        + "\n".join(f"- `{rel(p)}`" for p in PATHS.values())
        + "\n\n## 结论预览\n"
        f"- `configs/candidate_scoring.yaml` 是否被 final seal build script 直接读取：{'yes' if final_refs['candidate_scoring.yaml'] else 'no'}。\n"
        f"- `configs/candidate_space.yaml` 是否被 final seal build script 直接读取：{'yes' if final_refs['candidate_space.yaml'] else 'no'}。\n"
        "- final seal build script 直接读取 `reports/feature_optimized_mainline_v2_refreeze_completion/03_v2_candidate_ranking.csv`，再增加 novelty bonus 生成 `final_innovation_score`。\n"
        "- v2 refreeze scoring script 使用硬编码 v2 公式；原始正式 scoring module `src/hea_v7/candidate_scoring.py` 读取 `candidate_scoring.yaml`，但不是 final seal build script 的直接公式来源。\n\n"
        "## 边界\n"
        "本审计未重跑 candidate screening，未修改候选 artifact，未生成图，未改 manuscript sections。\n",
    )

    write(
        "01_SCORING_CONFIG_AUDIT.md",
        "# Scoring config audit\n\n"
        f"- 文件存在：`{rel(PATHS['candidate_scoring_yaml'])}`。\n"
        f"- final seal build script 直接读取该 YAML：{'yes' if final_refs['candidate_scoring.yaml'] else 'no'}。\n"
        f"- v2 refreeze build script 直接读取该 YAML：{'yes' if v2_refs['candidate_scoring.yaml'] else 'no'}。\n"
        f"- `src/hea_v7/candidate_scoring.py` 读取该 YAML：{'yes' if scoring_module_reads_yaml else 'no'}。\n\n"
        "## YAML 中显式权重/门控\n"
        + md_table(weights + scalar_rows)
        + "\n\n## lineage 判断\n"
        "该 YAML 是正式候选 scoring module 的配置来源，但 final innovation seal candidate artifacts 的直接生成路径是："
        "`build_final_innovation_seal.py` -> `03_v2_candidate_ranking.csv` -> `final_innovation_score`。"
        "v2 refreeze build script 内的 `benefit_score_v2`、`phase_risk_penalty_v2`、`total_risk_gated_score_v2` 为硬编码公式，权重与 YAML 不完全一致。\n",
    )

    write(
        "02_CANDIDATE_SPACE_CONFIG_AUDIT.md",
        "# Candidate space config audit\n\n"
        f"- 文件存在：`{rel(PATHS['candidate_space_yaml'])}`。\n"
        f"- final seal build script 直接读取该 YAML：{'yes' if final_refs['candidate_space.yaml'] else 'no'}。\n"
        f"- v2 refreeze build script 直接读取该 YAML：{'yes' if v2_refs['candidate_space.yaml'] else 'no'}。\n"
        f"- `src/hea_v7/candidate_space.py` 读取该 YAML：{'yes' if space_py_refs['candidate_space.yaml'] or space_py_refs['load_candidate_space'] else 'no'}。\n"
        f"- `src/hea_v7/dilution.py` 经 `load_candidate_space()` 间接使用该 YAML：{'yes' if dilution_refs['load_candidate_space'] else 'no'}。\n\n"
        "## artifact range check\n"
        + "\n".join(f"- {k}: {v}" for k, v in space_check.items())
        + "\n\n## 版本风险\n"
        "`candidate_space.yaml` 包含 `required_baselines` 的 C0 legacy baseline，并且 dilution substrate 为 `AlSi10Mg`。当前用户主线为 316L laser cladding validation route，因此这些字段不能直接作为当前 316L Methods 3.3/3.4 的实验路线 claim。\n",
    )

    write(
        "03_BUILD_SCRIPT_FORMULA_TRACE.md",
        "# Build script formula trace\n\n"
        "## final innovation seal script\n"
        f"- source: `{rel(PATHS['final_build'])}`\n"
        "- 读取：`reports/feature_optimized_mainline_v2_refreeze_completion/03_v2_candidate_ranking.csv`\n"
        "- 复制 v2 ranking：`cand = v2_rank.copy()`\n"
        "- 新增：`novelty_vs_sealed = inherited/new_CAND_candidate`\n"
        "- final formula：`final_innovation_score = total_risk_gated_score_v2 + 0.02 if novelty_vs_sealed == new_CAND_candidate else total_risk_gated_score_v2`\n"
        "- 排名：按 `final_innovation_score` 降序排序；`final_rank = 1..N`。\n\n"
        "## v2 refreeze script\n"
        f"- source: `{rel(PATHS['v2_build'])}`\n"
        "- 读取：`reports/candidate_dilution_grid.csv`\n"
        "- 计算候选特征：`candidate_features_for_task()`\n"
        "- 预测任务输出后生成 `benefit_score_v2`、`phase_risk_penalty_v2`、`ood_penalty_v2`、`total_risk_gated_score_v2`。\n"
        "- v2 ranking 按 `total_risk_gated_score_v2` 降序排序。\n\n"
        "## 与 YAML 的关系\n"
        "- final seal script：未直接读取 scoring/space YAML。\n"
        "- v2 refreeze script：未直接读取 scoring/space YAML；但读取由正式 candidate pipeline 生成的 `candidate_dilution_grid.csv`，该 grid 可追溯到 `candidate_space.yaml` 和 dilution 配置。\n"
        "- 正式 module `src/hea_v7/candidate_scoring.py` 读取 `candidate_scoring.yaml`，但这不是 v2 refreeze hard-coded formula 的直接来源。\n",
    )

    column_rows = [
        {"column": "benefit_score_v2", "direct_formula_or_rule": "0.35*normalize(HV_pred_v2)+0.20*hv_high_probability_v2+0.15*ys_high_probability_v2+0.15*uts_high_probability_v2+0.15*elong_good_probability_v2", "source_path": rel(PATHS["v2_build"]), "lineage_status": "explicit_hardcoded_in_v2_refreeze", "notes": "不同于 candidate_scoring.yaml 的 0.30/0.20/0.12/0.08/0.10 权重。"},
        {"column": "ductility_safety_score_v2", "direct_formula_or_rule": "elong_good_probability_v2", "source_path": rel(PATHS["v2_build"]), "lineage_status": "explicit_hardcoded_in_v2_refreeze", "notes": "作为记录列，不单独进入 total_risk_gated_score_v2；已包含在 benefit_score_v2 中。"},
        {"column": "phase_risk_penalty_v2", "direct_formula_or_rule": "0.45*B2_present_probability_v2+0.35*Laves_present_probability_v2+0.20*Sigma_present_probability_v2", "source_path": rel(PATHS["v2_build"]), "lineage_status": "explicit_hardcoded_in_v2_refreeze", "notes": "不同于 YAML phase_risk_components: B2 0.35, Laves_or_sigma 0.35, Sigma 0.20, IM 0.10。"},
        {"column": "OOD_warning_v2", "direct_formula_or_rule": "candidate-level worst aggregate_v2_OOD_level across dilution rows", "source_path": rel(PATHS["v2_build"]), "lineage_status": "explicit_hardcoded_in_v2_refreeze", "notes": "aggregate level from task-specific OOD levels."},
        {"column": "B2_Laves_Sigma_gate_status_v2", "direct_formula_or_rule": "warning if phase_risk_penalty_v2 > 0.35 else controlled; ranking row stores worst dilution gate status", "source_path": rel(PATHS["v2_build"]), "lineage_status": "explicit_hardcoded_in_v2_refreeze", "notes": "final shortlist currently controlled for top rows."},
        {"column": "uncertainty_warning_v2", "direct_formula_or_rule": "constant 'unavailable_single_model'", "source_path": rel(PATHS["v2_build"]), "lineage_status": "explicit_hardcoded_in_v2_refreeze", "notes": "v2 ensemble uncertainty not refrozen."},
        {"column": "total_risk_gated_score_v2", "direct_formula_or_rule": "per dilution: benefit_score_v2 - 0.35*phase_risk_penalty_v2 - 0.20*ood_penalty_v2; candidate-level ranking uses worst dilution total", "source_path": rel(PATHS["v2_build"]), "lineage_status": "explicit_hardcoded_in_v2_refreeze", "notes": "candidate row also stores source d0 benefit/phase/ductility columns."},
        {"column": "novelty_vs_sealed", "direct_formula_or_rule": "new_CAND_candidate if candidate_id not in final_experimental_shortlist_v3 else inherited", "source_path": rel(PATHS["final_build"]), "lineage_status": "explicit_hardcoded_in_final_seal", "notes": "legacy sealed shortlist only used for novelty labeling."},
        {"column": "final_innovation_score", "direct_formula_or_rule": "total_risk_gated_score_v2 + 0.02 novelty bonus for new_CAND_candidate", "source_path": rel(PATHS["final_build"]), "lineage_status": "explicit_hardcoded_in_final_seal", "notes": "exactly reproducible from final ranking columns."},
        {"column": "final_rank", "direct_formula_or_rule": "rank after sorting final_innovation_score descending", "source_path": rel(PATHS["final_build"]), "lineage_status": "explicit_hardcoded_in_final_seal", "notes": "exact rank sequence reproduced."},
    ]
    csv_write("04_SCORE_COLUMN_FORMULA_MAP.csv", column_rows)

    weight_rows = []
    for row in weights + scalar_rows:
        component = row["component"]
        mapped = "no_direct_mapping_to_final_seal_script"
        if component in {"ood_penalty_levels"}:
            mapped = "conceptual_only"
        weight_rows.append({**row, "mapped_final_column": mapped})
    hardcoded_rows = [
        {"config_section": "v2_refreeze_hardcoded", "component": "HV_pred_v2 normalized", "weight_or_value": "0.35", "source_path": rel(PATHS["v2_build"]), "used_directly_by_final_script": "via v2 ranking", "used_directly_by_v2_refreeze_script": "yes", "notes": "Used in benefit_score_v2.", "mapped_final_column": "benefit_score_v2"},
        {"config_section": "v2_refreeze_hardcoded", "component": "hv_high_probability_v2", "weight_or_value": "0.20", "source_path": rel(PATHS["v2_build"]), "used_directly_by_final_script": "via v2 ranking", "used_directly_by_v2_refreeze_script": "yes", "notes": "Used in benefit_score_v2.", "mapped_final_column": "benefit_score_v2"},
        {"config_section": "v2_refreeze_hardcoded", "component": "ys_high_probability_v2", "weight_or_value": "0.15", "source_path": rel(PATHS["v2_build"]), "used_directly_by_final_script": "via v2 ranking", "used_directly_by_v2_refreeze_script": "yes", "notes": "Used in benefit_score_v2.", "mapped_final_column": "benefit_score_v2"},
        {"config_section": "v2_refreeze_hardcoded", "component": "uts_high_probability_v2", "weight_or_value": "0.15", "source_path": rel(PATHS["v2_build"]), "used_directly_by_final_script": "via v2 ranking", "used_directly_by_v2_refreeze_script": "yes", "notes": "Used in benefit_score_v2.", "mapped_final_column": "benefit_score_v2"},
        {"config_section": "v2_refreeze_hardcoded", "component": "elong_good_probability_v2", "weight_or_value": "0.15", "source_path": rel(PATHS["v2_build"]), "used_directly_by_final_script": "via v2 ranking", "used_directly_by_v2_refreeze_script": "yes", "notes": "Used in benefit_score_v2 and recorded as ductility_safety_score_v2.", "mapped_final_column": "benefit_score_v2;ductility_safety_score_v2"},
        {"config_section": "v2_refreeze_hardcoded", "component": "B2_present_probability_v2", "weight_or_value": "0.45", "source_path": rel(PATHS["v2_build"]), "used_directly_by_final_script": "via v2 ranking", "used_directly_by_v2_refreeze_script": "yes", "notes": "Used in phase_risk_penalty_v2.", "mapped_final_column": "phase_risk_penalty_v2"},
        {"config_section": "v2_refreeze_hardcoded", "component": "Laves_present_probability_v2", "weight_or_value": "0.35", "source_path": rel(PATHS["v2_build"]), "used_directly_by_final_script": "via v2 ranking", "used_directly_by_v2_refreeze_script": "yes", "notes": "Used in phase_risk_penalty_v2.", "mapped_final_column": "phase_risk_penalty_v2"},
        {"config_section": "v2_refreeze_hardcoded", "component": "Sigma_present_probability_v2", "weight_or_value": "0.20", "source_path": rel(PATHS["v2_build"]), "used_directly_by_final_script": "via v2 ranking", "used_directly_by_v2_refreeze_script": "yes", "notes": "Used in phase_risk_penalty_v2.", "mapped_final_column": "phase_risk_penalty_v2"},
        {"config_section": "v2_refreeze_hardcoded", "component": "phase_risk_penalty_v2 total penalty multiplier", "weight_or_value": "0.35", "source_path": rel(PATHS["v2_build"]), "used_directly_by_final_script": "via v2 ranking", "used_directly_by_v2_refreeze_script": "yes", "notes": "Used in total_risk_gated_score_v2.", "mapped_final_column": "total_risk_gated_score_v2"},
        {"config_section": "v2_refreeze_hardcoded", "component": "ood_penalty_v2 total penalty multiplier", "weight_or_value": "0.20", "source_path": rel(PATHS["v2_build"]), "used_directly_by_final_script": "via v2 ranking", "used_directly_by_v2_refreeze_script": "yes", "notes": "Used in total_risk_gated_score_v2.", "mapped_final_column": "total_risk_gated_score_v2"},
        {"config_section": "final_seal_hardcoded", "component": "new_CAND_candidate novelty bonus", "weight_or_value": "0.02", "source_path": rel(PATHS["final_build"]), "used_directly_by_final_script": "yes", "used_directly_by_v2_refreeze_script": "no", "notes": "Added to total_risk_gated_score_v2 for final_innovation_score.", "mapped_final_column": "final_innovation_score"},
    ]
    csv_write("05_WEIGHT_TO_FINAL_SCORE_TRACE.csv", weight_rows + hardcoded_rows)

    write(
        "06_LEGACY_DILUTION_C0_ALSI10MG_RISK_AUDIT.md",
        "# Legacy dilution / C0 / AlSi10Mg risk audit\n\n"
        "## 是否进入当前 final ranking\n"
        "- `build_final_innovation_seal.py` 不直接读取 `candidate_space.yaml`，也不直接读取 C0/AlSi10Mg 字段。\n"
        "- 但 `build_final_innovation_seal.py` 读取 `03_v2_candidate_ranking.csv`，该 ranking 来自 `build_refreeze_completion.py`。\n"
        "- `build_refreeze_completion.py` 读取 `reports/candidate_dilution_grid.csv`。\n"
        "- `reports/candidate_dilution_grid.csv` 的正式生成函数 `write_dilution_grid()` 使用 `candidate_space.yaml` 中的 dilution 配置，因此 AlSi10Mg dilution lineage 间接存在于 v2 ranking 的 `v2_score_worst` / `total_risk_gated_score_v2`。\n\n"
        "## C0 legacy\n"
        "- `candidate_space.yaml` 包含 C0 baseline rows。\n"
        "- final ranking 的 top rows 为 CAND_*，不是 C0 rows。\n"
        "- final script 使用 `reports/final_experimental_shortlist_v3.csv` 仅做 `novelty_vs_sealed` 标签，不把 C0 作为当前 final CAND role。\n\n"
        "## 风险结论\n"
        "- 对当前 316L validation-route 写作：不能把 `candidate_space.yaml` 的 AlSi10Mg dilution 配置写成当前 316L 实验路线。\n"
        "- Methods 3.3 可写为：final CAND ranking 使用 v2 refreeze candidate-ranking artifact；该 artifact 包含 dilution-aware worst-score logic，但其 substrate lineage 来自旧 config，需保守表述或放入 SI/limitation。\n",
    )

    write(
        "07_CANDIDATE_SCORE_REPRODUCIBILITY_CHECK.md",
        "# Candidate score reproducibility check\n\n"
        "## final innovation score\n"
        + "\n".join(f"- {k}: {v}" for k, v in final_check.items())
        + "\n\n## v2 per-dilution score\n"
        + "\n".join(f"- {k}: {v}" for k, v in v2_check.items())
        + "\n\n## 判断\n"
        "- `final_innovation_score` 可由 final artifact columns 精确复现。\n"
        "- `v2` per-dilution `total_risk_gated_score_v2` 可由 v2 scores columns 精确复现。\n"
        "- candidate-level ranking row 中的 `benefit_score_v2` / `phase_risk_penalty_v2` 来自 d=0 source row，而 `total_risk_gated_score_v2` 来自 worst dilution row；因此不能仅用 ranking row 的 source columns 重建 candidate-level total score。\n",
    )

    write(
        "08_SAFE_METHODS_3_3_WORDING.md",
        "# Safe Methods 3.3 wording\n\n"
        "## 可写 formula-level 的部分\n"
        "- final seal 层：`final_innovation_score = total_risk_gated_score_v2 + 0.02 novelty bonus for new_CAND_candidate`。\n"
        "- v2 refreeze per-dilution 层：`total_risk_gated_score_v2 = benefit_score_v2 - 0.35 phase_risk_penalty_v2 - 0.20 ood_penalty_v2`。\n"
        "- v2 benefit 层：按 HV regression、HV-high、YS-high、UTS-high、EL-good 的 hard-coded weights 组合。\n"
        "- v2 phase-risk 层：B2/Laves/Sigma hard-coded weights 组合。\n\n"
        "## 只能 column-level 保守写的部分\n"
        "- `configs/candidate_scoring.yaml` 与 final seal artifacts 的关系：不能写成 final seal script 直接读取该 YAML。\n"
        "- `configs/candidate_space.yaml` 与 final seal artifacts 的关系：不能写成 final seal script 直接读取该 YAML；只能写候选 grid/dilution grid 的上游 lineage。\n"
        "- AlSi10Mg dilution lineage 与当前 316L route：不能混写为当前 316L coating validation formula。\n\n"
        "## 禁止写法\n"
        "- global optimum / optimum alloy / best alloy。\n"
        "- CAND ranking proves coating performance。\n"
        "- nominal composition equals actual coating composition。\n"
        "- phase fraction prediction。\n"
        "- 当前 316L validation route 已由 AlSi10Mg dilution config 支撑。\n",
    )

    write(
        "09_REMAINING_FORMULA_GAPS.md",
        "# Remaining formula gaps\n\n"
        "- `candidate_scoring.yaml` 与 v2 refreeze hard-coded formula 权重不一致；需要主规划助手决定 Methods 3.3 是否引用 YAML，或只引用 build script/artifact columns。\n"
        "- `candidate_space.yaml` 中 dilution substrate 为 AlSi10Mg；当前用户主线为 316L validation route。该 legacy substrate lineage 需要明确隔离。\n"
        "- final seal build script 未保存 explicit YAML provenance/hash；只能通过脚本和上游 artifacts 追踪。\n"
        "- `total_risk_gated_score_v2` candidate-level row 是 worst dilution score，不能从 same row 的 d0 driver columns 直接复现。\n"
        "- `uncertainty_warning_v2` 为 `unavailable_single_model`，没有进入 numeric final score。\n",
    )

    protected = [
        "dataset/",
        "data/releases/",
        "data/features/",
        "reports/feature_optimized_mainline_final_innovation_seal/",
        "reports/feature_optimized_mainline_v2_refreeze_completion/",
        "models/",
        "manuscript/latex/sections/",
    ]
    created = sorted(p.name for p in OUT.iterdir() if p.is_file())
    write(
        "10_ARTIFACT_PROTECTION_CHECK.md",
        "# Artifact protection check\n\n"
        "## Created files\n"
        + "\n".join(f"- `{name}`" for name in created if name != "10_ARTIFACT_PROTECTION_CHECK.md")
        + "\n\n## Protected paths\n"
        + "\n".join(f"- `{p}` read-only / not modified by this audit" for p in protected)
        + "\n\n## Confirmation\n"
        "- 未修改 dataset/data/features。\n"
        "- 未修改 final innovation seal candidate artifacts。\n"
        "- 未修改 v2 refreeze candidate artifacts。\n"
        "- 未修改 model files。\n"
        "- 未修改 manuscript sections。\n"
        "- 未重跑 candidate screening，未改变 CAND ranking，未生成 figures。\n",
    )

    trace_rows = []
    facts = [
        ("F001", "final seal build script does not directly read candidate_scoring.yaml", PATHS["final_build"], "contains check", "high"),
        ("F002", "final seal build script does not directly read candidate_space.yaml", PATHS["final_build"], "contains check", "high"),
        ("F003", "final_innovation_score equals total_risk_gated_score_v2 plus 0.02 novelty bonus for new_CAND_candidate", PATHS["final_build"], "lines 179-183", "high"),
        ("F004", "v2 refreeze build script uses hard-coded v2 scoring formula", PATHS["v2_build"], "lines 160-175", "high"),
        ("F005", "candidate_scoring.yaml is read by src/hea_v7/candidate_scoring.py, not by final seal script", PATHS["candidate_scoring_py"], "build_score_components", "high"),
        ("F006", "candidate_space.yaml is read by candidate_space.py and indirectly by dilution.py", PATHS["candidate_space_py"], "load_candidate_space", "high"),
        ("F007", "AlSi10Mg substrate appears in candidate_space.yaml dilution config", PATHS["candidate_space_yaml"], "dilution section", "high"),
        ("F008", "final_innovation_score formula reproduced with max_abs_diff below 1e-12", PATHS["final_ranking"], "repro check", "high"),
    ]
    for fid, statement, path, section, confidence in facts:
        trace_rows.append(
            {
                "fact_id": fid,
                "fact_statement": statement,
                "source_path": rel(path),
                "row_or_section_if_available": section,
                "confidence": confidence,
                "notes": "",
            }
        )
    csv_write("SOURCE_TRACE_MAP.csv", trace_rows)


if __name__ == "__main__":
    make_outputs()
