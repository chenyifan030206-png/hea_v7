from __future__ import annotations

from pathlib import Path

import pandas as pd

from hea_v7.contracts import REPORTS, ROOT
from hea_v7.final_evidence_inventory import FINAL_REVIEW, JOURNAL_STRATEGY, TOP20_DIR, create_final_package, markdown_table, write_md


JOURNALS = [
    "Acta Materialia",
    "Scripta Materialia",
    "Additive Manufacturing",
    "Materials & Design",
    "Journal of Materials Science & Technology",
    "Surface and Coatings Technology",
    "Journal of Manufacturing Processes",
    "Journal of Alloys and Compounds",
    "npj Computational Materials",
    "Computational Materials Science",
    "Materials Today Communications",
]

LITERATURE_COLUMNS = [
    "journal_target",
    "reference_id",
    "title",
    "authors",
    "year",
    "journal",
    "DOI",
    "topic_group",
    "material_system",
    "method",
    "dataset_or_experiment",
    "validation_protocol",
    "key_metrics",
    "claim_strength",
    "relevance_to_project",
    "supports_section",
    "comparison_point",
    "how_to_use_in_manuscript",
    "risk_or_limitation",
    "source_url_or_search_query",
    "verification_status",
]


def build_journal_strategy_package() -> dict[str, pd.DataFrame | list[str]]:
    JOURNAL_STRATEGY.mkdir(parents=True, exist_ok=True)
    TOP20_DIR.mkdir(parents=True, exist_ok=True)
    claim = build_claim_boundary_table()
    figure = build_figure_table_plan()
    targets = build_journal_target_list()
    lit = build_literature_templates()
    positioning = build_positioning_matrix()
    readiness = write_final_readiness_decision(lit)
    missing = create_final_package()
    return {"claim": claim, "figure": figure, "targets": targets, "literature": lit, "positioning": positioning, "missing": missing}


def build_claim_boundary_table() -> pd.DataFrame:
    rows = [
        claim("literature interpolation benchmark", "locked literature-interpolation benchmark", "universal predictor", "Track A locked repeated CV", "supported", "medium", "Results"),
        claim("alloy-family extrapolation", "robustness stress test limitation", "proven alloy-family extrapolation", "new-family validation and Track B caveats", "forbidden", "high", "Discussion"),
        claim("coating validation", "planned laser-cladding validation", "validated coating performance", "actual coating experiments", "requires future experiment", "high", "Experiment"),
        claim("L12 precipitation", "L12 readiness/proxy signal", "L12 precipitation proven", "TEM/SAED/HRTEM/STEM-EDS/APT", "requires future experiment", "high", "Mechanism"),
        claim("L12 strengthening", "hypothesis requiring nanoscale evidence", "L12 strengthening validated", "advanced microscopy plus property evidence", "requires future experiment", "high", "Mechanism"),
        claim("phase fraction prediction", "phase-risk screening", "phase fraction prediction", "quantitative phase analysis", "forbidden", "high", "Deployment"),
        claim("candidate optimality", "warning-labeled computational triage", "model-certified optimal alloy", "experimental comparison", "forbidden", "high", "Candidate"),
        claim("uncertainty reliability", "uncertainty risk estimate", "guaranteed error bound", "external validation", "allowed with caveat", "medium", "Deployment"),
        claim("OOD reliability", "applicability-domain risk control", "OOD gate proves reliability", "external validation", "allowed with caveat", "medium", "Deployment"),
        claim("DFT prior", "supplementary competing-phase prior", "DFT validates coating phase", "experiments/CALPHAD/future DFT", "allowed with caveat", "medium", "Supplement"),
        claim("single-track validation", "single-track plan", "single-track results validated", "physical runs", "requires future experiment", "high", "Experiment"),
        claim("multi-track validation", "multi-track follow-up after single-track", "multi-track validated", "multi-track experiments", "requires future experiment", "high", "Experiment"),
        claim("corrosion/wear/impact performance", "future optional tests", "validated wear/corrosion/impact", "corrosion/wear/impact experiments", "requires future experiment", "high", "Future work"),
        claim("SEA/energy absorption", "future optional energy absorption tests", "SEA validated", "impact/drop-weight data", "requires future experiment", "high", "Future work"),
        claim("nanoindentation vs bulk HV", "nanoindentation local support", "nanoindentation replaces bulk HV", "microhardness mapping and caveat", "allowed with caveat", "medium", "Methods"),
    ]
    frame = pd.DataFrame(rows)
    frame.to_csv(FINAL_REVIEW / "master_claim_boundary_table.csv", index=False)
    write_md(FINAL_REVIEW / "master_claim_boundary_table.md", "# Master claim boundary table\n\n" + markdown_table(frame))
    return frame


def build_figure_table_plan() -> pd.DataFrame:
    rows = []
    plans = [
        ("F1", "Workflow figure", "reports/benchmark_freeze_card.md; reports/final_experimental_shortlist_v3.md", "main", "evidence-weighted data governance to experiment pipeline"),
        ("F2", "Data governance figure", "reports/audit/r1_freeze_decision.md", "main/supplement", "source roles, labels, exclusions"),
        ("F3", "Feature architecture figure", "reports/audit/r2_feature_engineering_audit.csv", "main", "composition/physics/proxy/context feature architecture"),
        ("F4", "Track A/B performance figure", "reports/track_a_track_b_integrated_table.csv", "main", "interpolation strength and robustness drops"),
        ("F5", "OOD/uncertainty/risk policy figure", "reports/deployment_risk_policy.yaml", "main", "risk-aware deployment screening"),
        ("F6", "SHAP group importance figure", "reports/shap_group_importance.csv", "main/supplement", "interpretability consistency not causal proof"),
        ("F7", "Candidate screening funnel figure", "reports/candidate_gate_failure_summary.md", "main", "strict gate zero then warning triage"),
        ("F8", "Virtual alloy constraint / abnormal ratio figure", "reports/audit/r7_abnormal_ratio_control_audit.csv", "main", "abnormal high Ti/Cr control"),
        ("F9", "DFT prior competing-phase figure", "reports/dft_prior/dft_prior_competing_phase_table.csv", "supplement", "B2/Laves/silicide prior risks"),
        ("F10", "Final candidate composition figure", "reports/final_experimental_shortlist_v3.csv", "main", "C0/C1/C3/C2/R1 roles"),
        ("T1", "Powder recipe / experiment matrix table", "reports/powder_batch_recipe_50g.csv; reports/single_track_experiment_matrix.csv", "supplement", "traceable lab handoff"),
        ("F11", "Future experimental result figures", "reports/characterization_test_matrix.md", "future", "bead morphology, EDS dilution, XRD, HV, TEM if L12 claim"),
    ]
    for fid, title, files, location, msg in plans:
        rows.append({"figure_or_table_id": fid, "title": title, "source_files": files, "data_available": availability(files), "main_or_supplementary": location, "key_message": msg, "caveat": "no experimental validation yet" if location == "future" else "claim boundaries apply", "status": "ready" if availability(files) == "yes" else "needs_file"})
    frame = pd.DataFrame(rows)
    frame.to_csv(FINAL_REVIEW / "paper_figure_table_plan.csv", index=False)
    write_md(FINAL_REVIEW / "paper_figure_table_plan.md", "# Paper figure and table plan\n\n" + markdown_table(frame))
    return frame


def build_journal_target_list() -> pd.DataFrame:
    rows = []
    for journal in JOURNALS:
        rows.append(
            {
                "target_journal": journal,
                "fit_category": fit_category(journal),
                "best_story_angle": story_angle(journal),
                "required_evidence_strength": required_evidence(journal),
                "current_project_fit": current_fit(journal),
                "missing_evidence": missing_evidence(journal),
                "likely_reviewer_concerns": "bulk-to-coating transfer; Track B drops; no experiments yet; L12 not proven",
                "recommended_submission_timing": submission_timing(journal),
                "recommended_title_style": title_style(journal),
                "risk_level": "high" if journal in {"Acta Materialia", "Additive Manufacturing"} else "medium",
            }
        )
    frame = pd.DataFrame(rows)
    frame.to_csv(JOURNAL_STRATEGY / "journal_target_list.csv", index=False)
    write_md(JOURNAL_STRATEGY / "journal_target_list.md", "# Journal target list\n\n" + markdown_table(frame))
    return frame


def build_literature_templates() -> pd.DataFrame:
    rows = []
    for journal in JOURNALS:
        slug = slugify(journal)
        frame = pd.DataFrame(columns=LITERATURE_COLUMNS)
        frame.to_csv(TOP20_DIR / f"{slug}_top20.csv", index=False)
        rows.append(
            {
                "journal_target": journal,
                "reference_id": "",
                "title": "",
                "authors": "",
                "year": "",
                "journal": journal,
                "DOI": "",
                "topic_group": "",
                "material_system": "",
                "method": "",
                "dataset_or_experiment": "",
                "validation_protocol": "",
                "key_metrics": "",
                "claim_strength": "",
                "relevance_to_project": "",
                "supports_section": "",
                "comparison_point": "",
                "how_to_use_in_manuscript": "",
                "risk_or_limitation": "",
                "source_url_or_search_query": f"{journal} HEA machine learning laser cladding 2020 2026",
                "verification_status": "manual_search_required",
            }
        )
    all_targets = pd.DataFrame(rows, columns=LITERATURE_COLUMNS)
    all_targets.to_csv(JOURNAL_STRATEGY / "literature_map_all_targets.csv", index=False)
    all_targets.to_csv(JOURNAL_STRATEGY / "literature_map_template.csv", index=False)
    write_manual_literature_plan()
    return all_targets


def write_manual_literature_plan() -> None:
    text = """# Manual literature search plan

Automated literature collection is not performed inside the controlled R8.3 repository scripts. The top-20 files under `reports/journal_strategy/top_20_per_journal/` are blank templates to avoid fabricated titles, DOIs, metrics, or claims.

Search scope: 2020-2026 papers in the target journals covering HEA/MPEA ML, phase prediction, OOD/uncertainty in materials ML, DFT/CALPHAD priors, laser cladding/DED HEA coatings, Al alloy surface modification, FeCoNiCrAlTi and Al/Ti/Ni/L12/B2/Laves/Sigma mechanisms, and processing-structure-property validation.
"""
    write_md(JOURNAL_STRATEGY / "manual_literature_search_plan.md", text)


def build_positioning_matrix() -> pd.DataFrame:
    rows = []
    for journal in JOURNALS:
        rows.append(
            {
                "target_journal": journal,
                "best_story_angle": story_angle(journal),
                "title_skeleton": title_style(journal),
                "abstract_emphasis": "risk-aware materials-informatics pipeline; frozen benchmarks; candidate-to-experiment planning",
                "main_novelty_claim": "evidence-governed HEA screening workflow with OOD/uncertainty, interpretability, DFT priors, and executable lab handoff",
                "evidence_required_in_main_text": "R1-R8.2.1 audit grades; Track A/B metrics; candidate shortlist; claim boundaries",
                "evidence_can_go_supplement": "full manifests, OOF/fold details, DFT query tables, lab templates",
                "fatal_missing_evidence": missing_evidence(journal),
                "likely_reviewer_1_criticism": "bulk literature data may not transfer to coating",
                "likely_reviewer_2_criticism": "no experimental coating validation yet",
                "recommended_response_strategy": "state interpolation-only, use Track B drops and gates, frame experiments as required next validation",
                "estimated_fit": fit_category(journal),
                "recommended_priority": priority(journal),
            }
        )
    frame = pd.DataFrame(rows)
    frame.to_csv(JOURNAL_STRATEGY / "manuscript_positioning_matrix.csv", index=False)
    write_md(JOURNAL_STRATEGY / "manuscript_positioning_matrix.md", "# Manuscript positioning matrix\n\n" + markdown_table(frame))
    return frame


def write_final_readiness_decision(lit: pd.DataFrame) -> str:
    text = """# Final report readiness decision

- Enough evidence exists to write the full R1-R9 internal/final project report: yes.
- Enough evidence exists to draft manuscript strategy: yes.
- Literature map status: templates/manual search required; no fabricated references were inserted.
- Enough evidence exists to submit a coating-performance paper before experiments: no.
- Enough evidence exists to submit a methods/screening/planning paper before experiments: with caveats, depending target journal and framing.
- Recommended next action: start R9 report/manuscript strategy drafting and complete manual literature map; do not claim coating validation until experiments return.
- R9 can start: yes, as writing and claim-boundary synthesis.
"""
    write_md(FINAL_REVIEW / "final_report_readiness_decision.md", text)
    return text


def claim(kind: str, allowed: str, forbidden: str, evidence: str, support: str, risk: str, section: str) -> dict[str, str]:
    return {
        "claim_type": kind,
        "allowed_wording": allowed,
        "forbidden_wording": forbidden,
        "evidence_required": evidence,
        "current_project_support": support,
        "risk_level": risk,
        "paper_section": section,
        "reviewer_response_note": "Use conservative wording and point to evidence/caveat files.",
    }


def availability(files: str) -> str:
    paths = [ROOT / item.strip() for item in files.split(";")]
    return "yes" if all(path.exists() for path in paths) else "partial_or_missing"


def fit_category(journal: str) -> str:
    if journal in {"Materials & Design", "Journal of Alloys and Compounds", "Computational Materials Science"}:
        return "high"
    if journal in {"Acta Materialia", "Additive Manufacturing", "npj Computational Materials"}:
        return "medium"
    return "backup" if journal == "Materials Today Communications" else "medium"


def story_angle(journal: str) -> str:
    if "Computational" in journal or journal == "npj Computational Materials":
        return "ML-method-first: evidence-weighted HEA screening with OOD/uncertainty and DFT priors"
    if journal in {"Additive Manufacturing", "Surface and Coatings Technology", "Journal of Manufacturing Processes"}:
        return "process-structure-property-first: laser-cladding validation plan for ML-designed HEA coatings"
    if journal in {"Acta Materialia", "Scripta Materialia"}:
        return "hybrid: risk-aware materials-informatics-to-experiment pipeline with strict claim boundaries"
    return "materials-design-first: FeCoNiCrAlTi candidate design for AlSi10Mg strengthening"


def required_evidence(journal: str) -> str:
    if journal in {"Acta Materialia", "Additive Manufacturing", "Surface and Coatings Technology"}:
        return "experimental coating results strongly preferred"
    return "frozen benchmark, DFT prior, and executable experiment plan may support methods/planning article with caveats"


def current_fit(journal: str) -> str:
    if journal in {"Materials & Design", "Computational Materials Science", "Journal of Alloys and Compounds"}:
        return "strong for computational screening plus lab-ready plan"
    return "requires careful framing or future experiments"


def missing_evidence(journal: str) -> str:
    if journal in {"Acta Materialia", "Additive Manufacturing", "Surface and Coatings Technology", "Journal of Manufacturing Processes"}:
        return "laser-cladding experimental results and mechanism characterization"
    return "manual literature map and experimental validation for mechanism/performance claims"


def submission_timing(journal: str) -> str:
    if "Computational" in journal:
        return "after manual literature map and manuscript framing"
    return "prefer after single-track experimental results unless positioned as computational workflow"


def title_style(journal: str) -> str:
    return "Risk-aware FeCoNiCrAlTi high-entropy alloy coating design for AlSi10Mg using frozen benchmarks, uncertainty gates, and DFT competing-phase priors"


def priority(journal: str) -> int:
    order = {journal: idx + 1 for idx, journal in enumerate(JOURNALS)}
    return order[journal]


def slugify(text: str) -> str:
    return text.lower().replace("&", "and").replace(" ", "_").replace("/", "_").replace(".", "").replace("-", "_")
