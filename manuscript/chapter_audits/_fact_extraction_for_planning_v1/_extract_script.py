import csv, json, re
from pathlib import Path
from datetime import datetime

root = Path.cwd()
out = root / "manuscript/chapter_audits/_fact_extraction_for_planning_v1"
out.mkdir(parents=True, exist_ok=True)

def rel(p):
    try:
        return str(Path(p).resolve().relative_to(root)).replace("\\", "/")
    except Exception:
        return str(p).replace("\\", "/")

def exists(path):
    return (root / path).exists()

def read_text(path):
    p = root / path
    if not p.exists():
        return None
    for enc in ("utf-8", "utf-8-sig", "gbk"):
        try:
            return p.read_text(encoding=enc)
        except Exception:
            pass
    return p.read_text(errors="replace")

def read_csv(path):
    p = root / path
    if not p.exists():
        return [], []
    with p.open("r", encoding="utf-8-sig", newline="") as f:
        r = csv.DictReader(f)
        return list(r), r.fieldnames or []

def write(name, text):
    (out / name).write_text(text, encoding="utf-8", newline="")

def write_csv(name, fields, rows):
    with (out / name).open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)

def status_path(path):
    return "found" if exists(path) else "missing"

def size_mtime(p):
    try:
        st = p.stat()
        return st.st_size, datetime.fromtimestamp(st.st_mtime).isoformat(timespec="seconds")
    except Exception:
        return "", ""

explicit_paths = [
    "manuscript/latex/planning/00_full_manuscript_logic_plan.tex",
    "manuscript/latex/bib/references.bib",
    "manuscript/skills/top_journal_plotting_protocol.md",
    "manuscript/skills/top_journal_plotting_lessons_for_hea_v7.md",
    "manuscript/style_references/high_relevance_baseline_literature_synthesis_v1.md",
    "manuscript/style_references/nature_2025_fenicoalta_inspiration_notes.md",
    "reports/feature_optimized_mainline_final_innovation_seal/99_final_innovation_seal_report.md",
    "reports/feature_optimized_mainline_final_innovation_seal/02_final_model_composition.csv",
    "reports/feature_optimized_mainline_final_innovation_seal/03_performance_synthesis.csv",
    "reports/feature_optimized_mainline_final_innovation_seal/05_candidate_shortlist.csv",
    "reports/feature_optimized_mainline_final_innovation_seal/05_candidate_scores.csv",
    "reports/feature_optimized_mainline_final_innovation_seal/05_candidate_ranking.csv",
    "reports/shap_group_importance.csv",
    "reports/shap_global_importance.csv",
    "reports/derived_shap_for_manuscript_v1/hv_regression_shap_summary.csv",
    "reports/derived_shap_for_manuscript_v1/hv_regression_shap_metadata.json",
    "reports/derived_shap_for_manuscript_v1/PHYSICS_SANITY_AUDIT.md",
    "experiment/05_EXPERIMENT_PLAN_CURRENT.md",
    "05_EXPERIMENT_PLAN_CURRENT.md",
    "source_snapshots/experiment/05_EXPERIMENT_PLAN_CURRENT.md",
]

audit_dirs = [
    "manuscript/chapter_audits/ch01_introduction",
    "manuscript/chapter_audits/ch02_framework",
    "manuscript/chapter_audits/ch03_1_data_foundation_task_role",
    "manuscript/chapter_audits/ch03_2_feature_optimized_ml",
    "manuscript/chapter_audits/ch03_3_candidate_space_prioritization",
    "manuscript/chapter_audits/ch03_4_laser_cladding_characterization",
    "manuscript/chapter_audits/_audit_completion_pass_v1",
    "manuscript/chapter_audits/_audit_completion_pass_v2",
]

source_paths = {p for p in explicit_paths if exists(p)}
for d in audit_dirs:
    dp = root / d
    if dp.exists():
        for p in dp.glob("*"):
            if p.is_file():
                source_paths.add(rel(p))

patterns = [
    "*02_final_model_composition.csv", "*03_performance_synthesis.csv",
    "*05_candidate_shortlist.csv", "*05_candidate_scores.csv",
    "*05_candidate_ranking.csv", "*candidate*.csv", "*performance*.csv",
    "*oof*.csv", "*prediction*.csv", "*shap*.csv", "*feature*.csv",
    "*selected*feature*.csv", "*hyperparameter*.csv", "*model*composition*.csv",
    "*release*summary*.csv", "*quality*audit*.md", "*EXPERIMENT*", "*experiment*",
    "*cladding*", "*powder*", "*single*track*", "*multi*track*", "*dilution*",
    "*CAND_00006*",
]
skip_ext = {".joblib", ".pkl", ".onnx", ".png", ".pdf", ".jpg", ".jpeg", ".tif", ".tiff", ".bin", ".parquet"}
found_extra = []
for pat in patterns:
    for p in root.rglob(pat):
        if ".git" in p.parts:
            continue
        rp = rel(p)
        if "_fact_extraction_for_planning_v1" in rp:
            continue
        found_extra.append(p)
        if p.is_file() and p.suffix.lower() not in skip_ext:
            source_paths.add(rp)

model_path = "reports/feature_optimized_mainline_final_innovation_seal/02_final_model_composition.csv"
perf_path = "reports/feature_optimized_mainline_final_innovation_seal/03_performance_synthesis.csv"
short_path = "reports/feature_optimized_mainline_final_innovation_seal/05_candidate_shortlist.csv"
scores_path = "reports/feature_optimized_mainline_final_innovation_seal/05_candidate_scores.csv"
rank_path = "reports/feature_optimized_mainline_final_innovation_seal/05_candidate_ranking.csv"
model_rows, _ = read_csv(model_path)
perf_rows, _ = read_csv(perf_path)
short_rows, short_cols = read_csv(short_path)
score_rows, score_cols = read_csv(scores_path)
rank_rows, rank_cols = read_csv(rank_path)

shap_sum_path = "reports/derived_shap_for_manuscript_v1/hv_regression_shap_summary.csv"
shap_rows, _ = read_csv(shap_sum_path)
shap_meta_path = "reports/derived_shap_for_manuscript_v1/hv_regression_shap_metadata.json"
shap_meta = json.loads(read_text(shap_meta_path)) if exists(shap_meta_path) else {}
phys_path = "reports/derived_shap_for_manuscript_v1/PHYSICS_SANITY_AUDIT.md"
phys_text = read_text(phys_path) or ""
bib_path = "manuscript/latex/bib/references.bib"
bib_text = read_text(bib_path) or ""
bib_keys = re.findall(r"@\w+\s*\{\s*([^,]+)", bib_text)

def categorize(rp):
    l = rp.lower()
    if "feature_optimized_mainline_final_innovation_seal" in l:
        return ("candidate_artifact" if "candidate" in l else "ML_artifact"), "current_mainline"
    if "derived_shap" in l or "shap" in l:
        return "SHAP_artifact", "current_mainline"
    if "chapter_audits" in l:
        return "manuscript_audit", "current_mainline"
    if "references.bib" in l:
        return "citation_bib", "current_mainline"
    if "style_references" in l:
        return "style_reference", "current_mainline"
    if "prototype_redesign" in l or re.search(r"fig\d", l):
        return "figure_prototype", "current_mainline"
    if any(x in l for x in ["experiment", "cladding", "powder", "single", "multi", "dilution"]):
        return "experiment_plan", "unknown"
    if any(x in l for x in ["bridge", "nanoindent", "dft", "oqmd", "aflow", "disma", "calphad", "trial", "final_v3"]):
        return "forbidden_branch", "legacy"
    return "unknown", "unknown"

file_index = []
for rp in sorted(source_paths):
    p = root / rp
    sz, mt = size_mtime(p)
    cat, cur = categorize(rp)
    key = ""
    if p.suffix.lower() == ".csv":
        _, cols = read_csv(rp)
        key = "columns: " + ";".join(cols[:12])
    elif p.suffix.lower() in [".md", ".tex", ".bib", ".json"]:
        txt = read_text(rp) or ""
        key = "; ".join([ln.strip("# ").strip() for ln in txt.splitlines() if ln.strip()][:3])[:300]
    file_index.append({"path": rp, "file_type": p.suffix.lower().lstrip(".") or "file", "size": sz, "modified_time": mt, "category": cat, "current_or_legacy": cur, "read_status": "read_indexed", "key_contents": key, "notes": ""})

write("00_EXTRACTION_README.md", f"""# 事实抽取说明

## 任务目的
- 仅汇总项目事实、数值、文件路径、artifact 状态、模型任务信息、SHAP 信息、候选信息、实验计划缺口、图表资产状态和 BibTeX 状态。
- 供主规划助手后续设计论文章节使用。

## 搜索范围
- audit folders: {'; '.join(audit_dirs)}
- explicit files: {'; '.join(explicit_paths)}
- read-only filename patterns: {'; '.join(patterns)}

## 抽取限制
- 只抽取源文件中出现的事实。
- 不进行科学解释、章节规划或 narrative 优化。
- legacy / forbidden branch 只标识，不纳入 current mainline facts。
- 实验计划指定路径未找到，因此实验路线细节多为 missing。

## 操作确认
- 未写 manuscript prose。
- 未写 logic chains。
- 未编辑 `manuscript/latex/sections/`。
- 未修改 ML artifacts、candidate artifacts、datasets。
- 未 retrain models、未 rerun screening、未生成 figures、未移动文件。
""")

mainline = ["# Project Mainline Facts\n"]
facts = [
    ("当前框架名称在审计文件中标记为 Framework_v2_final。", "manuscript/chapter_audits/_audit_completion_pass_v1/00_AUDIT_COMPLETION_OVERVIEW.md; manuscript/latex/planning/00_full_manuscript_logic_plan.tex"),
    ("当前 ML 主线 artifact 目录为 reports/feature_optimized_mainline_final_innovation_seal/。", "reports/feature_optimized_mainline_final_innovation_seal/99_final_innovation_seal_report.md"),
    ("材料体系为 FeCoNiCrAlTi。", "C:/Users/user/.codex/skills/hea_topjournal_pipeline_skill_v2/SKILL.md; chapter audit files"),
    ("验证路线为 316L laser cladding validation route；316L 是 validation route / substrate role，不是 main innovation。", "manuscript/chapter_audits/ch03_4_laser_cladding_characterization/CH03_4_CLAIM_BOUNDARY.md"),
    ("CAND 当前角色为 validation-priority CAND compositions，不是 optimum alloys。", "reports/feature_optimized_mainline_final_innovation_seal/05_candidate_shortlist.csv; manuscript/chapter_audits/ch03_3_candidate_space_prioritization/CH03_3_CLAIM_BOUNDARY.md"),
    ("final seal report 记录 protected artifacts were not modified。", "reports/feature_optimized_mainline_final_innovation_seal/99_final_innovation_seal_report.md"),
    ("forbidden / non-mainline items include old C0/C1/C2/C3/R1, old final_v3, bridge, NanoIndent, DFT/OQMD/AFLOW, DISMA, CALPHAD prior-only, trial-only data。", "manuscript/chapter_audits/_audit_completion_pass_v1/05_GLOBAL_CLAIM_BOUNDARY_REGISTER.md; manuscript/chapter_audits/ch03_3_candidate_space_prioritization/CH03_3_CLAIM_BOUNDARY.md"),
]
for fact, src in facts:
    mainline.append(f"- 事实：{fact}\n  - 来源：`{src}`")
write("01_PROJECT_MAINLINE_FACTS.md", "\n".join(mainline))

sections = ["CH01 Introduction", "CH02 Framework", "Methods 3.1", "Methods 3.2", "Methods 3.3", "Methods 3.4", "Results 4.1", "Results 4.2", "Results 4.3", "Results 4.4", "Results 4.5", "Results 4.6", "Results 4.7", "Conclusions"]
req_rows = []
req_map = {
    "CH01 Introduction": [("citation", "verified references and citation map", bib_path, "found" if bib_keys else "partial"), ("figure", "Fig.1 final artwork/caption", "manuscript/chapter_audits/_audit_completion_pass_v1/03_CROSS_CHAPTER_FIGURE_TABLE_DEPENDENCY_MAP.csv", "missing final artwork")],
    "CH02 Framework": [("figure/table", "Fig.1 and Table1", "manuscript/chapter_audits/_audit_completion_pass_v1/03_CROSS_CHAPTER_FIGURE_TABLE_DEPENDENCY_MAP.csv", "partial"), ("data", "task/model availability", model_path, status_path(model_path))],
    "Methods 3.1": [("data", "task release / labels / QA", "manuscript/chapter_audits/ch03_1_data_foundation_task_role/CH03_1_DATA_REQUIREMENTS.csv", "partial"), ("table", "task-role table", "manuscript/chapter_audits/ch03_1_data_foundation_task_role/CH03_1_TASK_ROLE_TABLE_DRAFT.md", "found")],
    "Methods 3.2": [("data", "final model composition and performance artifacts", model_path, status_path(model_path)), ("SHAP", "SHAP provenance", shap_meta_path, status_path(shap_meta_path))],
    "Methods 3.3": [("candidate", "candidate scores/ranking/shortlist", short_path, status_path(short_path)), ("SI", "full ranking details", scores_path, status_path(scores_path))],
    "Methods 3.4": [("experiment", "current experiment plan", "experiment/05_EXPERIMENT_PLAN_CURRENT.md", "missing"), ("characterization", "EDS/EPMA/XRD/HV/TEM protocols", "experiment/05_EXPERIMENT_PLAN_CURRENT.md", "missing")],
    "Results 4.1": [("data", "release statistics and QA", "manuscript/chapter_audits/ch03_1_data_foundation_task_role/CH03_1_OPEN_GAPS.md", "partial")],
    "Results 4.2": [("performance", "performance synthesis and OOF artifacts", perf_path, status_path(perf_path))],
    "Results 4.3": [("SHAP", "SHAP summary and physics sanity", phys_path, status_path(phys_path))],
    "Results 4.4": [("candidate", "Fig7/Table2 candidate facts", short_path, status_path(short_path))],
    "Results 4.5": [("experiment", "actual composition / XRD / dilution", "experiment/05_EXPERIMENT_PLAN_CURRENT.md", "missing")],
    "Results 4.6": [("experiment", "HV / strength-ductility results", "experiment/05_EXPERIMENT_PLAN_CURRENT.md", "missing")],
    "Results 4.7": [("experiment", "TEM L1_2 verification results", "experiment/05_EXPERIMENT_PLAN_CURRENT.md", "missing")],
    "Conclusions": [("summary", "claim-safe final evidence set", "all previous sections", "partial")],
}
for sec in sections:
    for cat, name, path, st in req_map.get(sec, []):
        req_rows.append({"section": sec.split()[0], "section_name": sec, "fact_category": cat, "required_fact_or_data": name, "current_source_path": path, "status": st, "used_for_later_planning": "yes", "missing_detail": name if "missing" in st else "", "notes": "facts only"})
write_csv("02_CHAPTER_FACT_REQUIREMENT_MATRIX.csv", ["section", "section_name", "fact_category", "required_fact_or_data", "current_source_path", "status", "used_for_later_planning", "missing_detail", "notes"], req_rows)
write_csv("03_SOURCE_FILE_INDEX.csv", ["path", "file_type", "size", "modified_time", "category", "current_or_legacy", "read_status", "key_contents", "notes"], file_index)

ml_rows = []
perf_by_task = {r.get("task"): r for r in perf_rows}
for r in model_rows:
    task = r.get("task", "")
    target_type = "regression" if "regression" in task else "classification" if "cls" in task or "risk" in task else ""
    for metric in ["sealed_metric", "v2_metric"]:
        ml_rows.append({"task": task, "target_type": target_type, "model_name": r.get("model", ""), "feature_set_or_descriptor_input": r.get("feature_subset", ""), "artifact_path": model_path, "metric_name": metric, "metric_value": r.get(metric, ""), "split_or_validation_type": metric + " from final model composition", "n_samples_if_available": "", "status": r.get("final_decision", ""), "current_mainline": "yes", "notes": "selected_source=" + r.get("selected_source", "") + "; warning_label=" + r.get("warning_label", "")})
for r in perf_rows:
    ml_rows.append({"task": r.get("task", ""), "target_type": "", "model_name": r.get("model", ""), "feature_set_or_descriptor_input": r.get("feature_subset", ""), "artifact_path": perf_path, "metric_name": "difference", "metric_value": r.get("difference", ""), "split_or_validation_type": "performance_synthesis", "n_samples_if_available": "", "status": "hard_blocker=" + r.get("hard_blocker", ""), "current_mainline": "yes", "notes": "direction=" + r.get("direction", "") + "; manuscript_value=" + r.get("manuscript_value", "")})
for p in sorted(root.rglob("*oof*.csv")):
    rp = rel(p)
    if "_fact_extraction" not in rp:
        ml_rows.append({"task": "unknown_from_filename", "target_type": "", "model_name": "", "feature_set_or_descriptor_input": "", "artifact_path": rp, "metric_name": "OOF artifact path", "metric_value": "", "split_or_validation_type": "OOF/prediction artifact", "n_samples_if_available": "", "status": "found", "current_mainline": "unknown", "notes": "path found by read-only search"})
write_csv("04_ML_TASK_MODEL_PERFORMANCE_FACTS.csv", ["task", "target_type", "model_name", "feature_set_or_descriptor_input", "artifact_path", "metric_name", "metric_value", "split_or_validation_type", "n_samples_if_available", "status", "current_mainline", "notes"], ml_rows)

judgment_map = {}
for line in phys_text.splitlines():
    if line.startswith("|") and not line.startswith("|---") and "feature" not in line[:30]:
        parts = [x.strip() for x in line.strip("|").split("|")]
        if len(parts) >= 9:
            judgment_map[parts[0]] = {"physical_judgment": parts[6], "use": parts[7], "forbidden": parts[8]}
shap_fact_rows = []
for r in shap_rows:
    feat = r.get("feature_name", "")
    jm = judgment_map.get(feat, {})
    caution = "yes" if "caution" in (jm.get("physical_judgment", "") + jm.get("use", "")).lower() or feat in ["proc_POWDER", "Laves_risk_heuristic"] else "no"
    shap_fact_rows.append({"feature": feat, "rank": r.get("rank", ""), "task": shap_meta.get("task_name", "performance_hv_regression"), "mean_abs_shap": r.get("mean_abs_shap", ""), "descriptor_family": r.get("feature_group", ""), "source_path": shap_sum_path, "physical_judgment_if_available": jm.get("physical_judgment", ""), "main_text_or_SI_if_available": jm.get("use", ""), "caution_flag": caution, "notes": "mean_shap=" + r.get("mean_shap", "")})
if phys_text:
    shap_fact_rows.append({"feature": "LEAKAGE_CHECK_SUMMARY", "rank": "", "task": "performance_hv_regression", "mean_abs_shap": "", "descriptor_family": "audit", "source_path": phys_path, "physical_judgment_if_available": "未发现明显 row/sample/source/split/target/ranking leakage feature", "main_text_or_SI_if_available": "audit only", "caution_flag": "no", "notes": "来自 PHYSICS_SANITY_AUDIT leakage check"})
write_csv("05_FEATURE_DESCRIPTOR_SHAP_FACTS.csv", ["feature", "rank", "task", "mean_abs_shap", "descriptor_family", "source_path", "physical_judgment_if_available", "main_text_or_SI_if_available", "caution_flag", "notes"], shap_fact_rows)

role_map = {
    "CAND_00006": ("主候选", "Primary validation-priority composition", "Results 4.4 / Table 2 / Fig. 7"),
    "CAND_06220": ("近邻稳健候选", "Near-neighbor robustness candidate", "Results 4.4 / Table 2 / Fig. 7"),
    "CAND_00595": ("扰动候选", "Perturbation candidate", "Results 4.4 / Table 2 / Fig. 7"),
    "CAND_12941": ("扰动/边界候选", "Perturbation or boundary-probe candidate", "Results 4.4 / Table 2 / Fig. 7"),
    "CAND_00002": ("边界候选", "Boundary candidate", "Results 4.4 / Table 2 / Fig. 7"),
    "CAND-center": ("中心参考成分", "Center reference composition", "Results 4.4 context / Table 2 if approved"),
}
def fmt_num(x):
    try:
        return str(int(round(float(x))))
    except Exception:
        return str(x)
cand_rows = []
for r in short_rows + [{"candidate_id": "CAND-center", "Fe": "19", "Co": "16", "Ni": "29", "Cr": "23", "Al": "6", "Ti": "8"}]:
    cid = r.get("candidate_id", "")
    if cid not in role_map:
        continue
    fe, co, ni, cr, al, ti = [r.get(k, "") for k in ["Fe", "Co", "Ni", "Cr", "Al", "Ti"]]
    comp = f"Fe{fmt_num(fe)}Co{fmt_num(co)}Ni{fmt_num(ni)}Cr{fmt_num(cr)}Al{fmt_num(al)}Ti{fmt_num(ti)}"
    role, method, place = role_map[cid]
    cand_rows.append({"candidate": cid, "Fe": fe, "Co": co, "Ni": ni, "Cr": cr, "Al": al, "Ti": ti, "nominal_at_percent_string": comp, "role": role, "method_level_role": method, "results_placement": place, "status": "shortlist" if cid != "CAND-center" else "center_reference_not_confirmed_in_shortlist", "source_path": short_path if cid != "CAND-center" else "manuscript/chapter_audits/ch03_3_candidate_space_prioritization/CH03_3_CAND_ROLE_TABLE_DRAFT.md", "notes": "nominal composition only; not actual coating composition"})
write_csv("06_CANDIDATE_FACTS.csv", ["candidate", "Fe", "Co", "Ni", "Cr", "Al", "Ti", "nominal_at_percent_string", "role", "method_level_role", "results_placement", "status", "source_path", "notes"], cand_rows)

score_fact = []
for r in short_rows:
    others = {k: r.get(k, "") for k in score_cols if k not in ["candidate_id", "final_rank", "v2_rank", "total_risk_gated_score_v2", "benefit_score_v2", "phase_risk_penalty_v2"] and k in r}
    score_fact.append({"candidate": r.get("candidate_id", ""), "rank_if_available": r.get("final_rank") or r.get("v2_rank", ""), "score_name": "final_innovation_score;total_risk_gated_score_v2", "score_value": r.get("final_innovation_score", "") + ";" + r.get("total_risk_gated_score_v2", ""), "benefit_score": r.get("benefit_score_v2", ""), "phase_compatibility_penalty": r.get("phase_risk_penalty_v2", ""), "other_score_columns": json.dumps(others, ensure_ascii=False), "source_path": short_path, "status": "shortlist", "notes": "full scores file rows=" + str(len(score_rows)) + "; columns=" + ",".join(score_cols)})
score_fact.append({"candidate": "FULL_CANDIDATE_POOL", "rank_if_available": "", "score_name": "file_summary", "score_value": str(len(score_rows)) + " rows", "benefit_score": "", "phase_compatibility_penalty": "", "other_score_columns": ",".join(score_cols), "source_path": scores_path, "status": "found", "notes": "未展开全表"})
write_csv("07_CANDIDATE_SCORE_RANKING_FACTS.csv", ["candidate", "rank_if_available", "score_name", "score_value", "benefit_score", "phase_compatibility_penalty", "other_score_columns", "source_path", "status", "notes"], score_fact)

exp_files = sorted(set(rel(p) for p in found_extra if any(x in rel(p).lower() for x in ["experiment", "cladding", "powder", "single", "multi", "dilution", "cand_00006"])))
missing_exp_items = [
    "FeCoNi completed 9 orthogonal single-track groups about 50 g",
    "powder particle size 53-150 μm", "existing Al/Ti each 100 g",
    "FeCoNiCr prealloy + Fe/Ni/Cr compensation + Al/Ti control powder route",
    "FeCoNiCr/Ni/Cr/Fe procurement amount recommendations",
    "CAND_00006 per 100 g powder recipe", "14 single-track matrix",
    "4 double-layer multi-track samples", "aging treatment plan", "EDS/EPMA",
    "XRD", "HV / strength-ductility", "TEM/SAED/HRTEM/STEM-EDS",
    "dilution rate boundary", "316L substrate facts",
]
exp_md = ["# Experiment Plan Facts\n", "## 查找结果\n"]
for p in ["experiment/05_EXPERIMENT_PLAN_CURRENT.md", "05_EXPERIMENT_PLAN_CURRENT.md", "source_snapshots/experiment/05_EXPERIMENT_PLAN_CURRENT.md"]:
    exp_md.append(f"- `{p}`：{status_path(p)}")
exp_md.append("\n## 只读搜索发现的相关文件路径\n")
exp_md.extend([f"- `{p}`" for p in exp_files[:200]] or ["- 未发现 experiment/cladding/powder/single/multi/dilution/CAND_00006 相关文件。"])
exp_md.append("\n## 指定实验事实抽取状态\n")
for item in missing_exp_items:
    exp_md.append(f"- {item}：not found。")
write("08_EXPERIMENT_PLAN_FACTS.md", "\n".join(exp_md))
write_csv("09_EXPERIMENT_MATRIX_AND_CHARACTERIZATION_FACTS.csv", ["experiment_or_characterization", "item_detail", "parameter_or_value", "sample_or_candidate", "planned_or_completed", "source_path", "claim_it_can_support", "claim_it_cannot_support", "notes"], [{"experiment_or_characterization": item, "item_detail": "not found in searched experiment plan paths", "parameter_or_value": "", "sample_or_candidate": "", "planned_or_completed": "unknown", "source_path": "experiment/05_EXPERIMENT_PLAN_CURRENT.md; 05_EXPERIMENT_PLAN_CURRENT.md; source_snapshots/experiment/05_EXPERIMENT_PLAN_CURRENT.md", "claim_it_can_support": "not available", "claim_it_cannot_support": "completed validation", "notes": "需要用户/实验侧提供"} for item in missing_exp_items])

fig_rows = []
def add_fig(name, sec, path, status, shows, src, main_si, issues, notes=""):
    fig_rows.append({"figure_or_table": name, "intended_section": sec, "current_file_or_artifact": path, "status": status, "what_it_shows": shows, "data_source": src, "main_text_or_SI": main_si, "issues": issues, "notes": notes})
figmap = "manuscript/chapter_audits/_audit_completion_pass_v1/03_CROSS_CHAPTER_FIGURE_TABLE_DEPENDENCY_MAP.csv"
add_fig("Fig. 1", "CH01;CH02", figmap, "concept_ready_artwork_missing", "framework", "planning/audit", "main_text", "final artwork/caption missing")
add_fig("Table 1", "CH02;Methods 3.1", "manuscript/chapter_audits/ch02_framework/CH02_TABLE1_SIGNAL_ROLE_DRAFT.md", "draft_ready_not_approved", "signal-role mapping", "audit draft", "main_text_or_SI", "decision missing")
add_fig("Fig. 3", "Methods 3.2", "manuscript/chapter_audits/ch03_2_feature_optimized_ml/CH03_2_FIGURE_TABLE_DATA_PLAN.md", "concept_ready_not_approved", "descriptor hierarchy and feature optimization workflow", "feature/model artifacts", "main_text_or_SI", "placement decision missing")
for fig, sec in [("fig5_parity_v4", "Results 4.2"), ("fig6_true_shap_v4", "Results 4.3"), ("fig7_cand_discovery_v4", "Results 4.4")]:
    assets = [f"manuscript/figures/_prototype_redesign_v4/{fig}.{ext}" for ext in ["svg", "pdf", "png"] if exists(f"manuscript/figures/_prototype_redesign_v4/{fig}.{ext}")]
    add_fig("Fig. " + fig[3], sec, ";".join(assets), "available" if assets else "missing", fig, "prototype_redesign_v4", "main_text_later", "not current Methods figure")
add_fig("Table 2", "Results 4.4", "not confirmed", "missing_plan", "CAND composition/role summary", short_path, "main_text_later", "booktabs plan missing")
add_fig("Fig. 8", "Results 4.5", "not found", "missing", "actual composition / phase constitution expected", "experiment plan missing", "main_text_later", "experiment facts missing")
add_fig("Fig. 9", "Results 4.6", "not found", "missing", "mechanical response expected", "experiment plan missing", "main_text_later", "experiment facts missing")
add_fig("Fig. 10", "Results 4.7", "not found", "missing", "TEM L1_2 verification expected", "experiment plan missing", "main_text_later", "experiment facts missing")
add_fig("SI release statistics table", "Methods 3.1 / Results 4.1", "not created", "missing_plan", "release stats and QA", "release summaries / audits", "SI", "SI plan missing")
add_fig("SI selected feature/hyperparameter table", "Methods 3.2", "not created", "missing_plan", "selected features and model settings", "model composition / feature artifacts", "SI", "SI plan missing")
add_fig("SI full candidate ranking table", "Methods 3.3 / Results 4.4", scores_path, "artifact_found_plan_missing", "candidate scores/ranking", "candidate scores/ranking", "SI", "SI table plan missing")
write_csv("10_FIGURE_TABLE_ASSET_STATUS.csv", ["figure_or_table", "intended_section", "current_file_or_artifact", "status", "what_it_shows", "data_source", "main_text_or_SI", "issues", "notes"], fig_rows)

lit = ["# Literature BibTeX Citation Facts\n", f"- references.bib path: `{bib_path}`", f"- BibTeX entry count: {len(bib_keys)}", "\n## Verified keys\n"]
lit.extend([f"- `{k}`" for k in bib_keys])
lit.append("\n## Citation groups\n- HEA/MPEA: `Yeh2004_HEA`, `Cantor2004_Equiatomic`, `Miracle2017_CriticalReview`, `George2019_NatRev`, `Tsai2014_Review`, `Zhang2014_Progress`。\n- HEA ML / materials ML: `Wen2019_HEAML`, `Zhou2019_PhaseML`, `Giles2022_RHEA`, `Dunn2020_Matbench`, `Ward2016_GeneralPurposeDescriptors`, `Ward2018_Matminer`, `ZhangLing2018_SmallData`, `Lookman2019_ActiveLearning`, `Ling2017_MLMaterialsDesign`。\n- SHAP: `Lundberg2017_SHAP`。\n- Laser cladding/coating ML: `Gong2023_LaserCladdingOverview`, `Liu2025_MLCladdingStrengthDuctility`, `Feng2025_CoatingML`。\n- L1_2 motivation: `He2016_PrecipitationHEA`。")
lit.append("\n## Missing / TODO\n- direct FeCoNiCrAlTi / L1_2 references: missing/TODO。\n- paragraph-level citation maps: missing in prior audits。\n- pending/unresolved rule: 未在 references.bib 中出现的 key 不可使用。")
write("11_LITERATURE_BIBTEX_CITATION_FACTS.md", "\n".join(lit))

write("12_FORBIDDEN_AND_BOUNDARY_FACTS.md", """# Forbidden And Boundary Facts

## Forbidden Content
- optimum alloy
- global optimum
- best alloy
- phase fraction prediction
- SHAP proves mechanism
- L1_2 proof before TEM evidence
- coating validation completed before experiments
- nominal equals actual coating composition
- corrosion/wear as current mainline
- bridge as mainline evidence
- NanoIndent as current mainline
- DFT/OQMD/AFLOW as mainline evidence
- DISMA as mainline evidence
- CALPHAD prior-only as mainline evidence
- trial-only data as mainline evidence
- old C0/C1/C2/C3/R1 candidates
- old final_v3

## Safer Replacements
- optimum / best / global optimum -> validation-priority CAND composition
- phase fraction prediction -> phase-compatibility support
- SHAP proves mechanism -> descriptor-level model-behavior interpretation
- L1_2 proof -> TEM-based L1_2 verification target
- coating validation completed -> planned 316L laser cladding validation route
- nominal equals actual -> actual coating composition to be verified by EDS/EPMA
- failed gate / poor generalization -> applicability-domain indicator / claim-boundary evidence
""")

sec_pack = ["# Section By Section Raw Fact Pack\n"]
for sec in sections:
    sec_pack.append(f"## {sec}\n")
    relevant = [r["path"] for r in file_index if sec.split()[0].lower().replace(".", "_") in r["path"].lower()][:20]
    sec_pack.append("### relevant files\n" + "\n".join([f"- `{p}`" for p in relevant] or ["- none specifically indexed"]))
    avail, nums, miss = [], [], []
    for row in req_rows:
        if row["section_name"] == sec:
            avail.append(f"- {row['fact_category']}: {row['required_fact_or_data']} -> {row['status']} (`{row['current_source_path']}`)")
            if "missing" in row["status"]:
                miss.append(f"- {row['required_fact_or_data']}")
    if sec in ["Methods 3.2", "Results 4.2"]:
        nums.extend([f"- {r.get('task')}: sealed_metric={r.get('sealed_metric')}, v2_metric={r.get('v2_metric')}" for r in model_rows])
    if sec in ["Methods 3.3", "Results 4.4"]:
        nums.extend([f"- {r.get('candidate_id')}: final_rank={r.get('final_rank')}, final_innovation_score={r.get('final_innovation_score')}, experimental_role={r.get('experimental_role')}" for r in short_rows])
    if sec in ["Methods 3.4", "Results 4.5", "Results 4.6", "Results 4.7"]:
        miss.extend([f"- {x}" for x in missing_exp_items])
    sec_pack.append("### available facts\n" + "\n".join(avail or ["- see source index"]))
    sec_pack.append("### available numerical values\n" + "\n".join(nums or ["- none extracted"]))
    sec_pack.append("### available figures/tables\n" + "\n".join([f"- {fr['figure_or_table']}: {fr['status']}" for fr in fig_rows if sec in fr["intended_section"]] or ["- none extracted"]))
    sec_pack.append("### citations available\n- see `11_LITERATURE_BIBTEX_CITATION_FACTS.md`")
    sec_pack.append("### missing facts\n" + "\n".join(miss or ["- none marked in extraction matrix"]))
    sec_pack.append("### forbidden facts not to use\n- see `12_FORBIDDEN_AND_BOUNDARY_FACTS.md`\n")
write("13_SECTION_BY_SECTION_RAW_FACT_PACK.md", "\n".join(sec_pack))

block = ["# Missing Facts And Blockers\n"]
for item in missing_exp_items:
    block.append(f"- missing file/fact: {item}\n  - why needed: Methods 3.4 / Results 4.5-4.7 need concrete experiment facts\n  - affected section: Methods 3.4; Results 4.5-4.7\n  - severity: high\n  - provider: experiment\n  - blocks skeleton writing: no\n  - blocks full draft: yes")
for item, why, sec, sev, owner, skel, full in [
    ("Fig.1 final artwork/caption", "CH01/CH02 figure support", "CH01;CH02", "high", "user", "no", "yes"),
    ("Table1 final main/SI decision", "framework signal-role mapping", "CH02;Methods 3.1", "medium", "user", "no", "yes"),
    ("Fig.3 final main/SI decision", "Methods 3.2 workflow support", "Methods 3.2", "medium", "user", "no", "yes"),
    ("direct FeCoNiCrAlTi / L1_2 references", "system-specific L1_2 motivation", "CH01;Methods 3.4;Results 4.7", "medium", "main planner", "no", "conditional"),
]:
    block.append(f"- missing file/fact: {item}\n  - why needed: {why}\n  - affected section: {sec}\n  - severity: {sev}\n  - provider: {owner}\n  - blocks skeleton writing: {skel}\n  - blocks full draft: {full}")
write("14_MISSING_FACTS_AND_BLOCKERS.md", "\n".join(block))

trace = []
def tr(fid, stmt, src, stype, row, cur="current_mainline", conf="high", used="", notes=""):
    trace.append({"fact_id": fid, "fact_statement": stmt, "source_path": src, "source_type": stype, "row_or_section_if_available": row, "current_or_legacy": cur, "confidence": conf, "used_by_section": used, "notes": notes})
tr("F001", "Framework_v2_final appears as current framework in audit/planning files", "manuscript/latex/planning/00_full_manuscript_logic_plan.tex", "planning", "document heading", "current_mainline", "medium", "CH01;CH02")
tr("F002", "Final innovation seal artifact directory is current ML mainline", "reports/feature_optimized_mainline_final_innovation_seal/99_final_innovation_seal_report.md", "report", "Artifact paths", "current_mainline", "high", "Methods 3.2;3.3;Results 4.2-4.4")
for r in model_rows:
    tr("ML_" + r.get("task", ""), f"task {r.get('task')} model {r.get('model')} feature_subset {r.get('feature_subset')}", model_path, "csv", "task=" + r.get("task", ""), "current_mainline", "high", "Methods 3.2")
for r in short_rows:
    tr("CAND_" + r.get("candidate_id", ""), f"{r.get('candidate_id')} final_rank={r.get('final_rank')} experimental_role={r.get('experimental_role')}", short_path, "csv", "candidate_id=" + r.get("candidate_id", ""), "current_mainline", "high", "Methods 3.3;Results 4.4")
if shap_meta:
    tr("SHAP_META", "HV regression SHAP metadata no_retraining=" + str(shap_meta.get("no_retraining")) + " candidate_ranking_used=" + str(shap_meta.get("candidate_ranking_used")), shap_meta_path, "json", "top-level", "current_mainline", "high", "Methods 3.2;Results 4.3")
for i, item in enumerate(missing_exp_items, 1):
    tr("EXP_MISSING_" + str(i), item + " not found in specified experiment plan paths", "experiment/05_EXPERIMENT_PLAN_CURRENT.md", "missing_file", "n/a", "current_mainline", "high", "Methods 3.4;Results 4.5-4.7")
write_csv("15_SOURCE_TRACE_MAP.csv", ["fact_id", "fact_statement", "source_path", "source_type", "row_or_section_if_available", "current_or_legacy", "confidence", "used_by_section", "notes"], trace)

summary = {
    "source_files_scanned": len(source_paths),
    "experiment_plan_found": any(exists(p) for p in ["experiment/05_EXPERIMENT_PLAN_CURRENT.md", "05_EXPERIMENT_PLAN_CURRENT.md", "source_snapshots/experiment/05_EXPERIMENT_PLAN_CURRENT.md"]),
    "candidate_artifacts_found": all(exists(p) for p in [short_path, scores_path, rank_path]),
    "shap_artifacts_found": any(exists(p) for p in [shap_sum_path, shap_meta_path, phys_path]),
    "performance_metrics_found": bool(model_rows or perf_rows),
    "output_files": sorted([p.name for p in out.iterdir() if p.is_file() and p.name != "_extract_script.py"]),
}
(out / "_SUMMARY.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(summary, ensure_ascii=False, indent=2))
