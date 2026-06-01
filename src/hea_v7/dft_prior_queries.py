from __future__ import annotations

import json
import os
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

import pandas as pd

from hea_v7.dft_prior_sources import DFT_CACHE, DFT_DATA, DFT_REPORTS, ensure_dft_prior_dirs, load_query_plan, load_source_config


OQMD_BASE = "https://oqmd.org/oqmdapi/formationenergy"


def build_query_manifest() -> pd.DataFrame:
    ensure_dft_prior_dirs()
    plan = load_query_plan()
    rows: list[dict[str, Any]] = []
    idx = 1
    for category, cfg in plan.get("query_categories", {}).items():
        for formula in cfg.get("formulas", []):
            for source in ["OQMD", "Materials Project", "AFLOW"]:
                rows.append(query_row(idx, source, category, formula, cfg.get("role", ""), "formula"))
                idx += 1
        for system in cfg.get("systems", []):
            for source in ["OQMD", "Materials Project", "AFLOW"]:
                rows.append(query_row(idx, source, category, system, cfg.get("role", ""), "system"))
                idx += 1
    frame = pd.DataFrame(rows)
    frame.to_csv(DFT_REPORTS / "dft_prior_query_manifest.csv", index=False)
    return frame


def query_row(idx: int, source: str, category: str, item: str, role: str, item_type: str) -> dict[str, Any]:
    url = build_source_url(source, item, item_type)
    return {
        "query_id": f"DFTQ_{idx:04d}",
        "source": source,
        "category": category,
        "formula_or_system": item,
        "intended_risk_role": role,
        "query_string_or_url": url,
        "status": "planned",
        "records_returned": 0,
        "failure_reason_if_any": "",
    }


def build_source_url(source: str, item: str, item_type: str) -> str:
    if source == "OQMD":
        params = {"limit": 50, "noduplicate": "True"}
        if item_type == "formula":
            params["composition"] = item
        else:
            params["element_set"] = item
        return OQMD_BASE + "?" + urllib.parse.urlencode(params)
    if source == "Materials Project":
        return f"mp-api summary search for {item}"
    return f"AFLOW AFLUX query for {item}"


def build_dft_database_prior() -> dict[str, Any]:
    ensure_dft_prior_dirs()
    manifest = build_query_manifest()
    oqmd_entries, manifest = run_oqmd_queries(manifest)
    mp_entries, manifest = run_materials_project_queries(manifest)
    aflow_entries, manifest = run_aflow_queries(manifest)
    manifest.to_csv(DFT_REPORTS / "dft_prior_query_manifest.csv", index=False)
    oqmd_entries.to_csv(DFT_DATA / "oqmd_normalized_entries.csv", index=False)
    mp_entries.to_csv(DFT_DATA / "mp_normalized_entries.csv", index=False)
    aflow_entries.to_csv(DFT_DATA / "aflow_normalized_entries.csv", index=False)
    return {"manifest": manifest, "oqmd": oqmd_entries, "mp": mp_entries, "aflow": aflow_entries}


def run_oqmd_queries(manifest: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    cfg = load_source_config()["sources"]["OQMD"]
    rows: list[dict[str, Any]] = []
    timeout = int(cfg.get("query_timeout_seconds", 30))
    oqmd_mask = manifest["source"].eq("OQMD")
    consecutive_failures = 0
    live_queries = 0
    max_live_queries = 4
    oqmd_queries = manifest[oqmd_mask].copy()
    priority = {"TiCr2": 0, "Mg2Si": 1, "FeCr": 2, "TiSi2": 3, "TiFe2": 4, "CrSi2": 5}
    oqmd_queries["_priority"] = oqmd_queries["formula_or_system"].map(lambda value: priority.get(str(value), 99))
    oqmd_queries = oqmd_queries.sort_values(["_priority", "query_id"])
    for idx, query in oqmd_queries.iterrows():
        query_id = str(query["query_id"])
        cached = DFT_CACHE / "oqmd" / f"{query_id}.json"
        cached_retry = DFT_CACHE / "oqmd" / f"{query_id}_retry.json"
        if cached.exists() or cached_retry.exists():
            cache_path = cached if cached.exists() else cached_retry
            data = json.loads(cache_path.read_text(encoding="utf-8"))
            entries = normalize_oqmd_entries(data, query, cache_path)
            rows.extend(entries)
            manifest.loc[idx, "status"] = "ok_cached"
            manifest.loc[idx, "records_returned"] = len(entries)
            continue
        if live_queries >= max_live_queries:
            manifest.loc[idx, "status"] = "unavailable_live_query_budget"
            manifest.loc[idx, "failure_reason_if_any"] = "lightweight closure audit live-query budget reached; use manifest for manual follow-up"
            continue
        if consecutive_failures >= 3:
            manifest.loc[idx, "status"] = "unavailable_network_probe_failed"
            manifest.loc[idx, "failure_reason_if_any"] = "three consecutive OQMD query failures; remaining OQMD queries recorded for manual follow-up"
            continue
        try:
            live_queries += 1
            data = fetch_json(str(query["query_string_or_url"]), timeout=timeout)
            cache_path = DFT_CACHE / "oqmd" / f"{query_id}.json"
            cache_path.write_text(json.dumps(data, indent=2), encoding="utf-8")
            entries = normalize_oqmd_entries(data, query, cache_path)
            rows.extend(entries)
            manifest.loc[idx, "status"] = "ok"
            manifest.loc[idx, "records_returned"] = len(entries)
            consecutive_failures = 0
        except Exception as exc:
            # Retry with the simplest composition query for formulas only.
            try:
                item = str(query["formula_or_system"])
                simple_url = OQMD_BASE + "?" + urllib.parse.urlencode({"composition": item, "limit": 50})
                live_queries += 1
                data = fetch_json(simple_url, timeout=timeout)
                cache_path = DFT_CACHE / "oqmd" / f"{query_id}_retry.json"
                cache_path.write_text(json.dumps(data, indent=2), encoding="utf-8")
                entries = normalize_oqmd_entries(data, query, cache_path)
                rows.extend(entries)
                manifest.loc[idx, "status"] = "ok_retry_simple"
                manifest.loc[idx, "records_returned"] = len(entries)
                consecutive_failures = 0
            except Exception as retry_exc:
                manifest.loc[idx, "status"] = "failed"
                manifest.loc[idx, "failure_reason_if_any"] = f"{type(exc).__name__}: {exc}; retry: {type(retry_exc).__name__}: {retry_exc}"
                consecutive_failures += 1
    entries = pd.DataFrame(rows, columns=normalized_columns())
    if entries.empty:
        (DFT_REPORTS / "oqmd_unavailable.md").write_text(
            "# OQMD unavailable\n\nNo OQMD records were collected. The query manifest remains available for manual follow-up.\n",
            encoding="utf-8",
        )
    return entries, manifest


def run_materials_project_queries(manifest: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    mp_mask = manifest["source"].eq("Materials Project")
    if not os.environ.get("MP_API_KEY"):
        manifest.loc[mp_mask, "status"] = "unavailable_no_key"
        manifest.loc[mp_mask, "failure_reason_if_any"] = "MP_API_KEY not set"
        write_mp_manual_manifest(manifest[mp_mask])
        return pd.DataFrame(columns=normalized_columns()), manifest
    try:
        import mp_api  # noqa: F401
    except Exception as exc:
        manifest.loc[mp_mask, "status"] = "unavailable_mp_api_not_installed"
        manifest.loc[mp_mask, "failure_reason_if_any"] = f"{type(exc).__name__}: {exc}"
        write_mp_manual_manifest(manifest[mp_mask])
        return pd.DataFrame(columns=normalized_columns()), manifest
    manifest.loc[mp_mask, "status"] = "manual_required"
    manifest.loc[mp_mask, "failure_reason_if_any"] = "mp_api present but automated query disabled for lightweight closure audit"
    write_mp_manual_manifest(manifest[mp_mask])
    return pd.DataFrame(columns=normalized_columns()), manifest


def write_mp_manual_manifest(frame: pd.DataFrame) -> None:
    frame.to_csv(DFT_REPORTS / "materials_project_manual_query_manifest.csv", index=False)
    (DFT_REPORTS / "materials_project_unavailable.md").write_text(
        "# Materials Project unavailable\n\nMaterials Project was not queried automatically because `MP_API_KEY` and/or `mp_api` availability was insufficient. Use `reports/dft_prior/materials_project_manual_query_manifest.csv` for manual follow-up.\n",
        encoding="utf-8",
    )


def run_aflow_queries(manifest: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    aflow_mask = manifest["source"].eq("AFLOW")
    url = "https://aflow.org/API/aflux/?species(Al),$paging(1,1)"
    try:
        fetch_text(url, timeout=10)
        manifest.loc[aflow_mask, "status"] = "manual_required"
        manifest.loc[aflow_mask, "failure_reason_if_any"] = "AFLOW reachable probe succeeded; automated AFLUX parsing deferred to manual follow-up"
        (DFT_REPORTS / "aflow_unavailable.md").write_text(
            "# AFLOW manual follow-up recommended\n\nAFLOW reachability probe succeeded, but automated AFLUX parsing was deferred for this lightweight audit. Query items remain in the manifest.\n",
            encoding="utf-8",
        )
    except Exception as exc:
        manifest.loc[aflow_mask, "status"] = "unavailable"
        manifest.loc[aflow_mask, "failure_reason_if_any"] = f"{type(exc).__name__}: {exc}"
        (DFT_REPORTS / "aflow_unavailable.md").write_text(
            f"# AFLOW unavailable\n\nAFLOW was unavailable within the timeout. Reason: {type(exc).__name__}: {exc}\n",
            encoding="utf-8",
        )
    return pd.DataFrame(columns=normalized_columns()), manifest


def fetch_json(url: str, timeout: int) -> Any:
    request = urllib.request.Request(url, headers={"User-Agent": "hea_v7_dft_prior_audit/1.0"})
    with urllib.request.urlopen(request, timeout=timeout) as response:
        text = response.read().decode("utf-8")
    time.sleep(0.05)
    return json.loads(text)


def fetch_text(url: str, timeout: int) -> str:
    request = urllib.request.Request(url, headers={"User-Agent": "hea_v7_dft_prior_audit/1.0"})
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return response.read().decode("utf-8", errors="replace")


def normalize_oqmd_entries(data: Any, query: pd.Series, cache_path: Path) -> list[dict[str, Any]]:
    raw_entries = data.get("data", data.get("results", [])) if isinstance(data, dict) else []
    rows = []
    for entry in raw_entries[:50]:
        rows.append(
            {
                "source": "OQMD",
                "query_id": query["query_id"],
                "category": query["category"],
                "formula_or_system": query["formula_or_system"],
                "entry_name": entry.get("name", entry.get("formula", "")),
                "entry_id": entry.get("entry_id", entry.get("id", "")),
                "icsd_id": entry.get("icsd_id", ""),
                "prototype": entry.get("prototype", ""),
                "spacegroup": entry.get("spacegroup", ""),
                "composition_generic": entry.get("composition_generic", ""),
                "ntypes": entry.get("ntypes", ""),
                "natoms": entry.get("natoms", ""),
                "formation_energy_per_atom_or_delta_e": entry.get("delta_e", entry.get("formationenergy", "")),
                "energy_above_hull_or_stability": entry.get("stability", ""),
                "band_gap": entry.get("band_gap", ""),
                "volume": entry.get("volume", ""),
                "raw_source_file": cache_path.as_posix(),
                "query_status": "ok",
                "notes": "DFT database prior only; not an experimental label",
            }
        )
    return rows


def normalized_columns() -> list[str]:
    return [
        "source",
        "query_id",
        "category",
        "formula_or_system",
        "entry_name",
        "entry_id",
        "icsd_id",
        "prototype",
        "spacegroup",
        "composition_generic",
        "ntypes",
        "natoms",
        "formation_energy_per_atom_or_delta_e",
        "energy_above_hull_or_stability",
        "band_gap",
        "volume",
        "raw_source_file",
        "query_status",
        "notes",
    ]
