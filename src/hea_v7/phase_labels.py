from __future__ import annotations

import re
from typing import Any


PHASE_LABELS = [
    "FCC_present",
    "BCC_present",
    "SS_present",
    "SS_only",
    "IM_present",
    "AM_present",
    "B2_present",
    "L12_present",
    "Laves_present",
    "Sigma_present",
    "Laves_or_sigma_present",
    "unknown_phase",
]


def normalize_phase_text(*values: Any) -> str:
    parts = [str(value) for value in values if value is not None and str(value).lower() != "nan"]
    return " | ".join(parts).upper()


def map_phase_labels(text: str, has_im_substructure_field: bool = False) -> dict[str, int | None]:
    labels: dict[str, int | None] = {name: 0 for name in PHASE_LABELS}
    cleaned = normalize_phase_text(text)
    if not cleaned.strip():
        labels["unknown_phase"] = 1
        return labels

    has_fcc = bool(re.search(r"\bFCC\b", cleaned))
    has_bcc = bool(re.search(r"\bBCC\b", cleaned))
    has_ss = bool(re.search(r"\bSS\b|SOLID\s*SOLUTION|SINGLE", cleaned)) or has_fcc or has_bcc
    has_im = bool(re.search(r"\bIM\b|INTERMETALLIC|INTERMETALLIC", cleaned))
    has_am = bool(re.search(r"\bAM\b|AMORPH", cleaned))
    has_b2 = bool(re.search(r"\bB2\b", cleaned))
    has_l12 = bool(re.search(r"\bL1[ _-]?2\b|L12", cleaned))
    has_laves = bool(re.search(r"\bLAVES\b", cleaned))
    has_sigma = bool(re.search(r"\bSIGMA\b|\bSIG\b|Σ", cleaned))

    labels["FCC_present"] = int(has_fcc)
    labels["BCC_present"] = int(has_bcc)
    labels["SS_present"] = int(has_ss)
    labels["IM_present"] = int(has_im or has_b2 or has_l12 or has_laves or has_sigma)
    labels["AM_present"] = int(has_am)
    labels["B2_present"] = int(has_b2) if has_im_substructure_field or has_b2 else None
    labels["L12_present"] = int(has_l12) if has_im_substructure_field or has_l12 else None
    labels["Laves_present"] = int(has_laves) if has_im_substructure_field or has_laves else None
    labels["Sigma_present"] = int(has_sigma) if has_im_substructure_field or has_sigma else None
    labels["Laves_or_sigma_present"] = int(has_laves or has_sigma) if (
        has_im_substructure_field or has_laves or has_sigma
    ) else None
    labels["SS_only"] = int(has_ss and not labels["IM_present"] and not has_am)
    labels["unknown_phase"] = int(not any(value == 1 for value in labels.values() if value is not None))
    return labels
