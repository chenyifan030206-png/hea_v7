from __future__ import annotations

import csv
from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / "manuscript" / "workflow_audits" / "_rep_cand_v1_1_mainline_readiness"
OUT.mkdir(parents=True, exist_ok=True)

REP_V1 = ROOT / "manuscript" / "workflow_audits" / "_rep_cand_v1_collaborative_screening"
FINAL = ROOT / "reports" / "feature_optimized_mainline_final_innovation_seal"


def rel(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def write(name: str, text: str) -> None:
    (OUT / name).write_text(text, encoding="utf-8")


def csv_write(name: str, rows: list[dict]) -> None:
    with (OUT / name).open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def nominal(row: dict) -> str:
    return "Fe{Fe}Co{Co}Ni{Ni}Cr{Cr}Al{Al}Ti{Ti}".format(
        **{k: int(round(float(row[k]))) for k in ["Fe", "Co", "Ni", "Cr", "Al", "Ti"]}
    )


def ratios(row: dict) -> dict:
    fe, co, ni, cr, al, ti = [float(row[k]) for k in ["Fe", "Co", "Ni", "Cr", "Al", "Ti"]]
    alti = al + ti
    return {
        "Al_plus_Ti": alti,
        "Al_over_Ti": al / ti if ti else float("inf"),
        "Ni_over_AlTi": ni / alti if alti else float("inf"),
        "FeCoNiCr_sum": fe + co + ni + cr,
    }


def l12_tag(r: dict) -> str:
    alti = r["Al_plus_Ti"]
    ni_ratio = r["Ni_over_AlTi"]
    al_ti = r["Al_over_Ti"]
    if 10 <= alti <= 14 and 2.0 <= ni_ratio <= 3.2 and 0.6 <= al_ti <= 1.5:
        return "L12-readiness-window-strong"
    if 8 <= alti <= 14 and 2.0 <= ni_ratio <= 4.0 and 0.5 <= al_ti <= 2.0:
        return "L12-readiness-window-moderate"
    return "L12-readiness-weak-or-off-window"


def caution_tag(row: dict, r: dict) -> str:
    flags = []
    if r["Al_plus_Ti"] < 10:
        flags.append("Al_plus_Ti_low_for_target_window")
    if r["Al_plus_Ti"] > 14:
        flags.append("Al_plus_Ti_high")
    if r["Ni_over_AlTi"] > 3.2:
        flags.append("Ni_over_AlTi_above_soft_target")
    if r["Al_over_Ti"] > 1.5:
        flags.append("Al_over_Ti_above_soft_target")
    if float(row["Cr"]) >= 23:
        flags.append("Cr_boundary_high")
    if float(row["Ti"]) >= 8:
        flags.append("Ti_boundary_high")
    if str(row.get("OOD_warning", "")).lower() in {"out_of_domain", "extreme_ood"}:
        flags.append(f"applicability_warning_{row.get('OOD_warning')}")
    if str(row.get("uncertainty_warning", "")).lower() == "unavailable_single_model":
        flags.append("uncertainty_unavailable_single_model")
    return ";".join(flags) if flags else "chemistry_window_clean_with_applicability_caution"


def main() -> None:
    rep = pd.read_csv(REP_V1 / "12_REP_CAND_SHORTLIST.csv")
    final_short = pd.read_csv(FINAL / "05_candidate_shortlist.csv")
    final_map = final_short.set_index("candidate_id").to_dict(orient="index")

    display_specs = [
        ("1", "REP_01", "REP_01 algorithmic primary", "main-text primary"),
        ("2", "REP_02", "REP_02 near-neighbor", "main-text near-neighbor"),
        ("3", "REP_03", "REP_03 ductility-safe", "main-text ductility-safety comparator"),
        ("4", "REP_04", "REP_04 phase-safe", "main-text phase-safety comparator"),
        ("5", "REP_05", "REP_05 chemistry-balanced/L12-friendly", "main-text chemistry-balanced L12-readiness target"),
        ("6", "CAND_00002", "CAND_00002 cross-route confirmation", "main-text cross-route confirmation"),
        ("SI", "REP_06", "REP_06 center reference", "SI center reference"),
    ]

    rows = []
    for order, key, manuscript_role, placement in display_specs:
        if key.startswith("REP_"):
            row = rep[rep["REP_id"].eq(key)].iloc[0].to_dict()
            source_id = row["source_candidate_id_or_row"]
            rep_id = key
            rep_rank = row["REP_rank"]
            final_rank = row.get("existing_final_rank_if_any", "")
        else:
            base = final_map[key]
            row = {
                "REP_id": "",
                "source_candidate_id_or_row": key,
                "Fe": base["Fe"],
                "Co": base["Co"],
                "Ni": base["Ni"],
                "Cr": base["Cr"],
                "Al": base["Al"],
                "Ti": base["Ti"],
                "REP_rank": "",
                "existing_final_rank_if_any": base["final_rank"],
                "best_profile": "",
                "pareto_front_rank": "",
                "consensus_score": "",
                "O1_hardness_benefit": "",
                "O2_strength_threshold": "",
                "O3_ductility_safety": "",
                "O4_phase_safety": "",
                "O5_applicability_boundary": "",
                "chemistry_soft_penalty": "",
                "OOD_warning": base["OOD_warning_v2"],
                "uncertainty_warning": base["uncertainty_warning_v2"],
                "phase_gate_status": base["B2_Laves_Sigma_gate_status_v2"],
            }
            source_id = key
            rep_id = ""
            rep_rank = ""
            final_rank = base["final_rank"]
        rr = ratios(row)
        rows.append(
            {
                "display_order": order,
                "REP_id": rep_id,
                "source_candidate_id": source_id,
                "nominal_at_percent_string": nominal(row),
                "Fe": float(row["Fe"]),
                "Co": float(row["Co"]),
                "Ni": float(row["Ni"]),
                "Cr": float(row["Cr"]),
                "Al": float(row["Al"]),
                "Ti": float(row["Ti"]),
                "Al_plus_Ti": rr["Al_plus_Ti"],
                "Al_over_Ti": rr["Al_over_Ti"],
                "Ni_over_AlTi": rr["Ni_over_AlTi"],
                "FeCoNiCr_sum": rr["FeCoNiCr_sum"],
                "L12_readiness_tag": l12_tag(rr),
                "chemistry_caution_tag": caution_tag(row, rr),
                "manuscript_role": manuscript_role,
                "main_text_or_SI": placement,
                "REP_rank": rep_rank,
                "old_final_rank_if_any": final_rank,
                "best_profile": row.get("best_profile", ""),
                "pareto_front_rank": row.get("pareto_front_rank", ""),
                "consensus_score": row.get("consensus_score", ""),
                "O1_hardness_benefit": row.get("O1_hardness_benefit", ""),
                "O2_strength_threshold": row.get("O2_strength_threshold", ""),
                "O3_ductility_safety": row.get("O3_ductility_safety", ""),
                "O4_phase_safety": row.get("O4_phase_safety", ""),
                "O5_applicability_boundary": row.get("O5_applicability_boundary", ""),
                "chemistry_soft_penalty": row.get("chemistry_soft_penalty", ""),
                "OOD_warning": row.get("OOD_warning", ""),
                "uncertainty_warning": row.get("uncertainty_warning", ""),
                "phase_gate_status": row.get("phase_gate_status", ""),
                "claim_boundary": "L1_2 readiness tag only; no L1_2 proof; validation-priority composition, not optimum alloy",
            }
        )

    csv_write("02_CHEMISTRY_L12_READINESS_TAGS.csv", rows)
    csv_write("03_FINAL_MANUSCRIPT_CANDIDATE_TABLE.csv", rows)

    write(
        "00_REP_CAND_V1_1_README.md",
        "# REP-CAND v1.1 mainline-readiness package\n\n"
        "本包基于 REP-CAND v1 输出创建，不重跑模型、不重跑 candidate screening、不修改任何主线 artifact。\n\n"
        "## 输入\n"
        f"- `{rel(REP_V1 / '12_REP_CAND_SHORTLIST.csv')}`\n"
        f"- `{rel(FINAL / '05_candidate_shortlist.csv')}`\n"
        f"- `{rel(ROOT / 'reports' / 'derived_shap_for_manuscript_v1' / 'PHYSICS_SANITY_AUDIT.md')}`\n"
        f"- `{rel(ROOT / 'configs' / 'candidate_space.yaml')}`\n"
        f"- `{rel(ROOT / 'configs' / 'candidate_scoring.yaml')}`\n\n"
        "## 输出功能\n"
        "- 给 REP shortlist 和 CAND_00002 添加 chemistry / L1_2-readiness 审阅标签。\n"
        "- 固化 manuscript candidate display order。\n"
        "- 将旧 final innovation seal 定位为 benefit-forward comparator，而不是当前 manuscript candidate-prioritization mainline。\n",
    )
    write(
        "01_MAINLINE_REPLACEMENT_DECISION.md",
        "# Mainline replacement decision\n\n"
        "## Decision\n"
        "REP-CAND v1.1 is ready to serve as the manuscript candidate-prioritization mainline, replacing the old benefit-forward final innovation seal only at manuscript method/positioning level.\n\n"
        "## Scope\n"
        "- 替换对象：论文叙述中的 candidate-prioritization route。\n"
        "- 不替换对象：已有 frozen ML outputs、candidate score artifacts、model files、candidate ranking files。\n\n"
        "## Reason\n"
        "REP-CAND 使用 hardness benefit、strength-threshold、ductility safety、phase safety、applicability warning 五条证据线，并通过 Pareto/profile/consensus/role assignment 给出更透明的 validation-priority CAND 组织方式。\n\n"
        "## Boundary\n"
        "该决策不构成 experimental validation，不构成 optimum alloy 声明，不构成 L1_2 proof。\n",
    )
    write(
        "04_OLD_ROUTE_VS_REP_ROUTE_POSITIONING.md",
        "# Old route vs REP route positioning\n\n"
        "## Old final innovation seal\n"
        "- 定位：benefit-forward comparator。\n"
        "- 功能：显示旧路线更偏向 `final_innovation_score`、benefit 和 novelty bonus。\n"
        "- 可用：作为对照说明为什么 current CAND_00002 被 REP 路线保留为 cross-route confirmation。\n"
        "- 不可用：不再作为 manuscript candidate-prioritization mainline。\n\n"
        "## REP-CAND v1.1\n"
        "- 定位：current manuscript mainline for candidate-prioritization method。\n"
        "- 功能：以 role-defined evidence-Pareto collaborative prioritization 组织候选。\n"
        "- 优点：保留强度/硬度收益，同时显式纳入 ductility safety、phase safety、OOD/applicability warning 和 chemistry/L1_2-readiness 标签。\n",
    )
    write(
        "05_METHODS_3_3_FINAL_LOGIC.md",
        "# Methods 3.3 final logic for REP-CAND\n\n"
        "## 本节解决什么问题\n"
        "说明虚拟 FeCoNiCrAlTi candidate pool 如何在已有 frozen ML 输出基础上转化为 validation-priority compositions。\n\n"
        "## 证据输入\n"
        "- frozen candidate ranking / score columns\n"
        "- v2 d0 task signals\n"
        "- REP-CAND Pareto front assignment\n"
        "- reference profile scalarization\n"
        "- weight sensitivity consensus\n"
        "- chemistry/L1_2-readiness review tags\n\n"
        "## 方法逻辑\n"
        "1. 将 hardness、strength、ductility、phase、applicability 五类信号归一化为 evidence-role group scores。\n"
        "2. 使用 Pareto fronts 保留非单一目标支配的候选。\n"
        "3. 使用 reference profiles 表达 balanced、high-strength、ductility-safe、phase-safe 和 boundary exploration 角色。\n"
        "4. 使用 weight sensitivity consensus 检查候选是否对权重扰动稳定。\n"
        "5. 使用 chemistry ratios 添加 L1_2-readiness tag 和 caution tag。\n"
        "6. 形成 role-defined shortlist，而不是声称 optimum alloy。\n\n"
        "## 禁止越界\n"
        "不能写 experimental validation completed、不能写 L1_2 proof、不能写 phase fraction prediction、不能写 CAND ranking proves coating performance。\n",
    )
    write(
        "06_RESULTS_4_4_FINAL_LOGIC.md",
        "# Results 4.4 final logic for REP-CAND\n\n"
        "## 结果功能\n"
        "展示 REP-CAND 如何从 frozen candidate pool 中给出角色分化的 validation-priority composition set。\n\n"
        "## 推荐叙述顺序\n"
        "1. 先给出 five evidence lines 和 Pareto/profile/consensus 的综合排序结果。\n"
        "2. 再说明 REP shortlist 的角色：algorithmic primary、near-neighbor、ductility-safe、phase-safe、chemistry-balanced/L1_2-friendly、cross-route confirmation、center reference。\n"
        "3. 对比 old benefit-forward route，说明旧路线作为 comparator，而不是当前主线。\n"
        "4. 明确所有候选仍需 316L laser cladding route 的 actual composition、phase constitution、mechanical response 和 TEM-based L1_2 verification。\n\n"
        "## 图表边界\n"
        "Fig. 7 / Table 2 可使用 REP-CAND display order；旧 final CAND 可作为 comparator 或 SI。\n",
    )
    write(
        "07_CLAIM_BOUNDARY_FOR_REP_MAINLINE.md",
        "# Claim boundary for REP-CAND mainline\n\n"
        "## Allowed wording\n"
        "- REP-CAND v1.1 collaborative prioritization\n"
        "- validation-priority compositions\n"
        "- role-defined candidate set\n"
        "- chemistry/L1_2-readiness tag\n"
        "- phase-compatibility / phase-safety signal\n"
        "- applicability-domain warning\n"
        "- cross-route confirmation\n\n"
        "## Forbidden wording\n"
        "- optimum alloy / best alloy / global optimum\n"
        "- L1_2 proof\n"
        "- phase fraction prediction\n"
        "- experimentally validated candidate before coating experiments\n"
        "- nominal composition equals actual coating composition\n"
        "- OOD candidate is certified by model\n"
        "- SHAP proves mechanism\n\n"
        "## Replacement boundary\n"
        "REP-CAND v1.1 replaces the old route as manuscript prioritization mainline only; it does not rewrite frozen artifacts or claim new model training.\n",
    )
    write(
        "08_REMAINING_RISKS_AFTER_REPLACEMENT.md",
        "# Remaining risks after replacement\n\n"
        "- REP-CAND is derived from existing frozen outputs; it is not a newly refrozen ML branch.\n"
        "- true posterior uncertainty remains unavailable; `uncertainty_warning_v2` is categorical.\n"
        "- OOD warnings remain for several candidates and must be shown, not hidden.\n"
        "- L1_2-readiness tags are chemistry-readiness labels only; TEM/SAED/HRTEM/STEM-EDS evidence is still required.\n"
        "- actual coating composition is unknown until EDS/EPMA.\n"
        "- 316L validation is planned route, not completed validation.\n",
    )
    write(
        "09_ARTIFACT_PROTECTION_CHECK.md",
        "# Artifact protection check\n\n"
        "## Created files\n"
        "- `00_REP_CAND_V1_1_README.md`\n"
        "- `01_MAINLINE_REPLACEMENT_DECISION.md`\n"
        "- `02_CHEMISTRY_L12_READINESS_TAGS.csv`\n"
        "- `03_FINAL_MANUSCRIPT_CANDIDATE_TABLE.csv`\n"
        "- `04_OLD_ROUTE_VS_REP_ROUTE_POSITIONING.md`\n"
        "- `05_METHODS_3_3_FINAL_LOGIC.md`\n"
        "- `06_RESULTS_4_4_FINAL_LOGIC.md`\n"
        "- `07_CLAIM_BOUNDARY_FOR_REP_MAINLINE.md`\n"
        "- `08_REMAINING_RISKS_AFTER_REPLACEMENT.md`\n"
        "- `09_ARTIFACT_PROTECTION_CHECK.md`\n"
        "- `SOURCE_TRACE_MAP.csv`\n\n"
        "## Confirmation\n"
        "- 未修改 `dataset/`。\n"
        "- 未修改 `data/releases/` 或 `data/features/`。\n"
        "- 未修改 `reports/feature_optimized_mainline_final_innovation_seal/`。\n"
        "- 未修改 current candidate artifacts、model files、SHAP artifacts、figures 或 manuscript sections。\n"
        "- 未重训模型，未重跑 candidate screening，未改变 REP ranks。\n",
    )
    trace_rows = [
        {
            "fact_id": "REP11_001",
            "fact_statement": "REP-CAND v1 shortlist used as source for v1.1 display table.",
            "source_path": rel(REP_V1 / "12_REP_CAND_SHORTLIST.csv"),
            "row_or_section_if_available": "all rows",
            "current_or_legacy": "derived_current",
            "confidence": "high",
            "used_for": "candidate display order and chemistry tags",
            "notes": "",
        },
        {
            "fact_id": "REP11_002",
            "fact_statement": "CAND_00002 retained as cross-route confirmation from old final innovation seal shortlist.",
            "source_path": rel(FINAL / "05_candidate_shortlist.csv"),
            "row_or_section_if_available": "candidate_id=CAND_00002",
            "current_or_legacy": "old_route_comparator",
            "confidence": "high",
            "used_for": "cross-route confirmation role",
            "notes": "",
        },
        {
            "fact_id": "REP11_003",
            "fact_statement": "L1_2 readiness tags are chemistry readiness labels only, not proof.",
            "source_path": rel(ROOT / "configs" / "candidate_space.yaml"),
            "row_or_section_if_available": "mechanism_process_constraints/rationale",
            "current_or_legacy": "supporting_config",
            "confidence": "medium",
            "used_for": "claim boundary",
            "notes": "",
        },
    ]
    csv_write("SOURCE_TRACE_MAP.csv", trace_rows)


if __name__ == "__main__":
    main()
