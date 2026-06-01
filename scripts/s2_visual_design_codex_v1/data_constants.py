"""Verified constants for the S2 visual-design prototype pass.

Values are either user-confirmed in the task brief or read-only project data
paths used for visualization. Plotting functions should import from here
instead of hiding data values in figure code.
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

FIG_DIR = ROOT / "manuscript" / "figures" / "s2_visual_design_codex_v1"
AUDIT_DIR = ROOT / "manuscript" / "workflow_audits" / "_s2_visual_design_codex_v1"

SVG_DIR = FIG_DIR / "svg"
PDF_DIR = FIG_DIR / "pdf"
PNG_DIR = FIG_DIR / "png"

PARETO_CSV = ROOT / "reports" / "derived_rep_cand_v1" / "08_PARETO_FRONT_ASSIGNMENT.csv"

INSPECTED_READ_FILES = [
    ROOT / "manuscript" / "workflow_audits" / "_s2_real_data_insets_v3" / "make_s2_insets_v3.py",
    ROOT / "manuscript" / "workflow_audits" / "_s2_real_data_insets_v3" / "S2_ASSET_MANIFEST_V3.csv",
    PARETO_CSV,
    ROOT / "reports" / "derived_rep_cand_v1" / "09_REFERENCE_PROFILE_SCALARIZATION.csv",
    ROOT / "manuscript" / "PROJECT_HANDOFF_LOG.md",
]

TASK_RECORDS = [
    {"task": "HV-reg / HV-high", "short": "Hardness", "records": 530, "family": "strengthening"},
    {"task": "YS-high", "short": "Yield", "records": 1067, "family": "threshold"},
    {"task": "UTS-high", "short": "Tensile", "records": 538, "family": "threshold"},
    {"task": "EL-good", "short": "Elongation", "records": 617, "family": "ductility"},
    {"task": "phase-risk", "short": "Phase", "records": 4957, "family": "phase"},
]

FEATURE_SUBSETS = [
    {"task": "HV-reg", "count": 50, "family": "strengthening"},
    {"task": "HV", "count": 120, "family": "strengthening"},
    {"task": "YS", "count": 135, "family": "threshold"},
    {"task": "UTS", "count": 137, "family": "threshold"},
    {"task": "EL", "count": 62, "family": "ductility"},
    {"task": "Phase", "count": 148, "family": "phase"},
]

ACTIVE_DESCRIPTOR_POOL = 180
CANDIDATE_POOL_SIZE = 75885

PROFILES = ["Balanced", "High-strength", "Ductility-safe", "Phase-conservative", "Exploratory"]
CONSENSUS_SCORES = {
    "VC-1": [0.79, 0.86, 0.72, 0.83, 0.81],
    "VC-2": [0.58, 0.69, 0.48, 0.49, 0.56],
    "VC-3": [0.60, 0.60, 0.59, 0.59, 0.56],
    "VC-4": [0.60, 0.56, 0.64, 0.67, 0.56],
    "VC-5": [0.78, 0.81, 0.71, 0.82, 0.79],
    "VC-6": [0.51, 0.45, 0.59, 0.58, 0.49],
    "VC-S1": [0.66, 0.77, 0.56, 0.61, 0.63],
}

ELEMENTS = ["Fe", "Co", "Ni", "Cr", "Al", "Ti"]
VC_COMPOSITIONS = {
    "VC-1": {"Fe": 25, "Co": 19, "Ni": 23, "Cr": 23, "Al": 4, "Ti": 6},
    "VC-2": {"Fe": 18, "Co": 15, "Ni": 29, "Cr": 24, "Al": 7, "Ti": 7},
    "VC-3": {"Fe": 22, "Co": 15, "Ni": 35, "Cr": 18, "Al": 5, "Ti": 5},
    "VC-4": {"Fe": 22, "Co": 21, "Ni": 32, "Cr": 16, "Al": 4, "Ti": 5},
    "VC-5": {"Fe": 24, "Co": 20, "Ni": 23, "Cr": 23, "Al": 4, "Ti": 6},
    "VC-6": {"Fe": 20, "Co": 16, "Ni": 34, "Cr": 24, "Al": 4, "Ti": 2},
    "VC-S1": {"Fe": 19, "Co": 16, "Ni": 28, "Cr": 23, "Al": 6, "Ti": 8},
}

TASK_EVIDENCE_LINKS = [
    ("HV regression", "Strengthening benefit"),
    ("HV-high", "Strengthening benefit"),
    ("YS-high", "Strength threshold"),
    ("UTS-high", "Strength threshold"),
    ("EL-good", "Ductility safety"),
    ("phase-risk", "Phase compatibility"),
    ("Feature subset optimization", "Applicability-domain evidence"),
]

EVIDENCE_LINES = [
    "Strengthening benefit",
    "Strength threshold",
    "Ductility safety",
    "Phase compatibility",
    "Applicability-domain evidence",
]

