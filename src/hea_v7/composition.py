from __future__ import annotations

import hashlib
import re
from collections.abc import Mapping
from dataclasses import dataclass


ELEMENT_RE = re.compile(r"([A-Z][a-z]?)(?:\s*([0-9]*\.?[0-9]+))?")


@dataclass(frozen=True)
class ParsedComposition:
    fractions: dict[str, float]
    parse_ok: bool
    composition_sum: float


def normalize_amounts(amounts: Mapping[str, float]) -> ParsedComposition:
    cleaned = {el: float(val) for el, val in amounts.items() if el and float(val) > 0}
    total = sum(cleaned.values())
    if total <= 0:
        return ParsedComposition({}, False, 0.0)
    fractions = {el: val / total for el, val in sorted(cleaned.items())}
    return ParsedComposition(fractions, True, sum(fractions.values()))


def parse_formula(formula: object) -> ParsedComposition:
    if formula is None:
        return ParsedComposition({}, False, 0.0)
    text = str(formula).strip()
    if not text or text.lower() == "nan":
        return ParsedComposition({}, False, 0.0)
    text = text.replace("-", "").replace("_", "")
    amounts: dict[str, float] = {}
    for element, amount_text in ELEMENT_RE.findall(text):
        amount = float(amount_text) if amount_text else 1.0
        amounts[element] = amounts.get(element, 0.0) + amount
    return normalize_amounts(amounts)


def parse_element_fraction_columns(row: Mapping[str, object], element_columns: list[str]) -> ParsedComposition:
    amounts: dict[str, float] = {}
    for col in element_columns:
        try:
            val = float(row.get(col, 0) or 0)
        except (TypeError, ValueError):
            val = 0.0
        if val > 0:
            amounts[col] = val
    return normalize_amounts(amounts)


def parse_numbered_element_columns(row: Mapping[str, object], max_elements: int = 12) -> ParsedComposition:
    amounts: dict[str, float] = {}
    for idx in range(1, max_elements + 1):
        element = row.get(f"Element {idx}")
        value = row.get(f"At% {idx}")
        if element is None or str(element).lower() == "nan":
            continue
        try:
            amount = float(value or 0)
        except (TypeError, ValueError):
            amount = 0.0
        if amount > 0:
            amounts[str(element).strip()] = amount
    return normalize_amounts(amounts)


def canonical_formula(fractions: Mapping[str, float], precision: int = 6) -> str:
    if not fractions:
        return ""
    return " ".join(f"{el}{fractions[el]:.{precision}f}" for el in sorted(fractions))


def element_set_signature(fractions: Mapping[str, float]) -> str:
    return "-".join(sorted(fractions))


def composition_fingerprint(fractions: Mapping[str, float], resolution: float) -> str:
    if not fractions:
        return ""
    rounded = {el: round(float(val) / resolution) * resolution for el, val in fractions.items()}
    total = sum(rounded.values())
    if total > 0:
        rounded = {el: val / total for el, val in rounded.items()}
    text = "|".join(f"{el}:{rounded[el]:.6f}" for el in sorted(rounded))
    return hashlib.sha1(text.encode("utf-8")).hexdigest()[:16]


def add_composition_metadata_from_formula(df, formula_col: str):
    parsed = [parse_formula(value) for value in df[formula_col]]
    return add_composition_metadata(df, parsed)


def add_composition_metadata(df, parsed: list[ParsedComposition]):
    out = df.copy()
    out["canonical_formula"] = [canonical_formula(p.fractions) for p in parsed]
    out["element_set_signature"] = [element_set_signature(p.fractions) for p in parsed]
    out["composition_fingerprint_1e-3"] = [
        composition_fingerprint(p.fractions, 1e-3) for p in parsed
    ]
    out["composition_fingerprint_1e-2"] = [
        composition_fingerprint(p.fractions, 1e-2) for p in parsed
    ]
    out["parse_ok"] = [p.parse_ok for p in parsed]
    out["composition_sum"] = [p.composition_sum for p in parsed]
    out["n_elements"] = [len(p.fractions) for p in parsed]
    for element in sorted({el for p in parsed for el in p.fractions}):
        out[f"at_frac_{element}"] = [p.fractions.get(element, 0.0) for p in parsed]
    return out
