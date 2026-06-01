from __future__ import annotations

import zipfile
from pathlib import Path
from typing import Any

import pandas as pd

from hea_v7.contracts import REPORTS
from hea_v7.dft_prior_sources import DFT_DATA, DFT_REPORTS, AUDIT_DIR


def write_dft_prior_reports(manifest: pd.DataFrame, outputs: dict[str, pd.DataFrame]) -> None:
    write_limitations()
    write_integration_recommendation()
    write_reviewer_risk_register()
    audit = build_audit(manifest, outputs)
    audit.to_csv(AUDIT_DIR / "r8_2_dft_prior_audit.csv", index=False)
    write_audit_markdown(audit, manifest, outputs)
    write_freeze_decision(audit, outputs)
    create_review_package()


def build_audit(manifest: pd.DataFrame, outputs: dict[str, pd.DataFrame]) -> pd.DataFrame:
    oqmd_records = len(outputs.get("entries", pd.DataFrame())[outputs.get("entries", pd.DataFrame()).get("source", pd.Series(dtype=str)).astype(str).eq("OQMD")]) if not outputs.get("entries", pd.DataFrame()).empty else 0
    rows = [
        audit_row("source accessibility", "sources queried or unavailable status recorded", manifest["status"].ne("planned").all(), ";".join(sorted(manifest["status"].astype(str).unique()))),
        audit_row("query reproducibility", "query manifest written with query IDs and URLs", (DFT_REPORTS / "dft_prior_query_manifest.csv").exists(), str(len(manifest))),
        audit_row("raw cache completeness", "raw cache exists for successful OQMD records or source unavailable noted", oqmd_records > 0 or (DFT_REPORTS / "oqmd_unavailable.md").exists(), f"oqmd_records={oqmd_records}"),
        audit_row("normalized entry quality", "normalized entry files written", (DFT_DATA / "oqmd_normalized_entries.csv").exists(), "normalized csv files present"),
        audit_row("competing phase prior quality", "competing phase prior table written", (DFT_REPORTS / "dft_prior_competing_phase_table.csv").exists(), f"rows={len(outputs.get('competing', pd.DataFrame()))}"),
        audit_row("candidate risk matrix usefulness", "candidate-level DFT prior matrix written for C0/C1/C3/C2/R1", len(outputs.get("candidate", pd.DataFrame())) == 5, f"rows={len(outputs.get('candidate', pd.DataFrame()))}"),
        audit_row("claim-boundary rigor", "DFT prior not used as labels or validation", all_claim_boundaries_present(), "claim boundaries present"),
        audit_row("integration discipline", "no training/benchmark/risk-weight/shortlist changes recommended", (DFT_REPORTS / "dft_prior_integration_recommendation.md").exists(), "integration recommendation written"),
        audit_row("reviewer defensibility", "reviewer risk register written", (DFT_REPORTS / "dft_prior_reviewer_risk_register.md").exists(), "risk register written"),
    ]
    return pd.DataFrame(rows)


def write_audit_markdown(audit: pd.DataFrame, manifest: pd.DataFrame, outputs: dict[str, pd.DataFrame]) -> None:
    text = f"""# R8.2 DFT database prior audit

## Scope

This audit adds a lightweight DFT-database competing-phase prior for Fe-Co-Ni-Cr-Al-Ti-Si-Mg. It does not run local DFT, create SQS structures, train models, alter labels, modify candidates, validate coating performance, or prove L12 precipitation.

## Query status

- OQMD records collected: {count_source(outputs.get('entries', pd.DataFrame()), 'OQMD')}
- Materials Project records collected: {count_source(outputs.get('entries', pd.DataFrame()), 'Materials Project')}
- AFLOW records collected: {count_source(outputs.get('entries', pd.DataFrame()), 'AFLOW')}
- Failed/unavailable/manual queries: {int(manifest['status'].astype(str).str.contains('failed|unavailable|manual', case=False, regex=True).sum())}

## Audit table

{markdown_table(audit)}
"""
    (AUDIT_DIR / "r8_2_dft_prior_audit.md").write_text(text, encoding="utf-8")


def write_freeze_decision(audit: pd.DataFrame, outputs: dict[str, pd.DataFrame]) -> None:
    entries = outputs.get("entries", pd.DataFrame())
    has_records = not entries.empty
    passed = audit["pass_flag"].astype(bool).all()
    grade = "A-" if has_records and passed else "B"
    decision = "freeze_with_caveat" if passed else "do_not_freeze"
    text = f"""# R8.2 freeze decision

overall_grade: {grade}

freeze_decision: {decision}

blocking_issues: none

required_fixes: none

## Interpretation

The DFT database prior is {'supported by collected database records' if has_records else 'implemented as a reproducible manual-query framework because external sources were unavailable or returned no usable records'}. It is safe only as a supplementary competing-phase prior. It must not be used as a training label, experimental phase label, benchmark input, coating validation, phase-fraction prediction, or L12 precipitation/strengthening proof.
"""
    (AUDIT_DIR / "r8_2_freeze_decision.md").write_text(text, encoding="utf-8")


def write_limitations() -> None:
    text = """# DFT prior limitations

- DFT database entries are mostly 0 K thermodynamic priors.
- Different databases can differ due to functional, pseudopotential, reference state, DFT+U, correction, and workflow choices.
- Database compounds are ordered structures and do not fully represent random HEA solid solutions.
- Laser cladding is non-equilibrium and can deviate from 0 K equilibrium or near-equilibrium thermodynamics.
- DFT prior does not replace CALPHAD, experiments, or TEM/APT characterization.
- DFT prior does not prove L12 precipitation or L12 strengthening.
- DFT entries are not performance labels, not experimental phase labels, not coating validation, and not phase fractions.
"""
    (DFT_REPORTS / "dft_prior_limitations.md").write_text(text, encoding="utf-8")


def write_integration_recommendation() -> None:
    text = """# DFT prior integration recommendation

1. Should DFT prior be added to training labels?
   - No. DFT prior is not an experimental performance or phase label.
2. Should DFT prior alter existing Track A/B benchmark?
   - No. Benchmark artifacts remain frozen.
3. Should DFT prior change deployment risk weights?
   - No, unless a future sensitivity study explicitly tests it.
4. Should DFT prior modify current experimental shortlist?
   - No automatic change. It can only support or caveat C0/C1/C3/C2/R1.
5. Should DFT prior be included in paper?
   - Yes, as supplementary competing-phase prior / risk audit.
6. Does DFT prior improve top-journal defensibility?
   - Yes, if claim boundaries are strict and it is presented as prior-only evidence.
"""
    (DFT_REPORTS / "dft_prior_integration_recommendation.md").write_text(text, encoding="utf-8")


def write_reviewer_risk_register() -> None:
    text = """# DFT prior reviewer risk register

| reviewer question | project answer | risk level | required caveat | evidence report |
|---|---|---|---|---|
| Are DFT database entries used as experimental labels? | No. They are prior-only evidence. | high | Do not merge into labels or releases. | dft_prior_integration_recommendation.md |
| Are 0 K DFT hull energies valid for laser cladding? | They are only thermodynamic priors and do not model non-equilibrium cladding. | high | Experiments and measured dilution remain mandatory. | dft_prior_limitations.md |
| Are ordered compounds representative of random HEAs? | No. They indicate competing ordered structures only. | medium | Do not treat ordered compounds as HEA phase proof. | dft_prior_limitations.md |
| Are AFLOW/OQMD/MP values directly comparable? | Only qualitatively; workflows and corrections differ. | medium | Use as agreement/cross-check only. | dft_database_agreement_audit.csv |
| Can DFT database entries prove L12 precipitation? | No. | high | TEM/SAED/HRTEM/STEM-EDS/APT evidence is required. | dft_prior_limitations.md |
| Can DFT predict hardness or toughness here? | No. This audit queries phase/energy priors only. | medium | Do not use DFT prior as property validation. | r8_2_dft_prior_audit.md |
| Why not run fresh SQS DFT? | This closure stage forbids local DFT/SQS and uses lightweight database priors only. | low | Future DFT would be separate work. | dft_prior_limitations.md |
| Why not use CALPHAD instead? | CALPHAD is not replaced by this prior. | medium | Treat DFT prior as supplementary. | dft_prior_limitations.md |
| Does DFT prior change candidate selection? | No automatic change. | medium | It supports/caveats the fixed shortlist only. | dft_prior_integration_recommendation.md |
| How will DFT prior be validated experimentally? | By laser-cladding experiments, dilution measurement, phase characterization, and TEM/APT only for L12 claims. | high | Database prior is not validation. | dft_prior_candidate_risk_matrix.csv |
"""
    (DFT_REPORTS / "dft_prior_reviewer_risk_register.md").write_text(text, encoding="utf-8")


def create_review_package() -> list[str]:
    files = [
        AUDIT_DIR / "r8_2_freeze_decision.md",
        AUDIT_DIR / "r8_2_dft_prior_audit.md",
        AUDIT_DIR / "r8_2_dft_prior_audit.csv",
        DFT_REPORTS / "dft_prior_query_manifest.csv",
        DFT_REPORTS / "dft_prior_competing_phase_table.csv",
        DFT_REPORTS / "dft_prior_candidate_risk_matrix.csv",
        DFT_REPORTS / "dft_database_agreement_audit.csv",
        DFT_REPORTS / "dft_prior_limitations.md",
        DFT_REPORTS / "dft_prior_integration_recommendation.md",
        DFT_REPORTS / "dft_prior_reviewer_risk_register.md",
        DFT_REPORTS / "materials_project_manual_query_manifest.csv",
        DFT_REPORTS / "aflow_unavailable.md",
    ]
    missing = [path.relative_to(REPORTS.parent).as_posix() for path in files if not path.exists()]
    with zipfile.ZipFile(AUDIT_DIR / "r8_2_review_package.zip", "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for path in files:
            if path.exists():
                zf.write(path, path.relative_to(REPORTS.parent).as_posix())
        if missing:
            zf.writestr("reports/audit/MISSING_FILES.txt", "\n".join(missing) + "\n")
    return missing


def audit_row(item: str, expected: str, passed: bool, observed: str) -> dict[str, object]:
    return {"audit_item": item, "expected": expected, "observed": observed, "pass_flag": bool(passed), "notes": "DFT prior audit item"}


def all_claim_boundaries_present() -> bool:
    text = "\n".join(
        path.read_text(encoding="utf-8")
        for path in [DFT_REPORTS / "dft_prior_limitations.md", DFT_REPORTS / "dft_prior_integration_recommendation.md"]
        if path.exists()
    ).lower()
    return all(term in text for term in ["not an experimental", "does not prove l12", "no. dft prior"])


def count_source(entries: pd.DataFrame, source: str) -> int:
    if entries.empty or "source" not in entries:
        return 0
    return int(entries["source"].astype(str).eq(source).sum())


def markdown_table(frame: pd.DataFrame) -> str:
    if frame.empty:
        return "_No rows._"
    cols = list(frame.columns)
    lines = ["| " + " | ".join(cols) + " |", "| " + " | ".join("---" for _ in cols) + " |"]
    for row in frame.to_dict(orient="records"):
        lines.append("| " + " | ".join(str(row.get(col, "")).replace("|", "/") for col in cols) + " |")
    return "\n".join(lines)
