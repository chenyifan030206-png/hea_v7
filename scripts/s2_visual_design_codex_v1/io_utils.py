"""Read-only project-data helpers for S2 visual-design prototypes."""

import importlib.util
import json
import os
import platform
from pathlib import Path

import pandas as pd

from .data_constants import AUDIT_DIR, PARETO_CSV

OPTIONAL_PACKAGES = [
    "adjustText",
    "scienceplots",
    "cmcrameri",
    "colorcet",
    "PyComplexHeatmap",
    "mpltern",
    "upsetplot",
    "plotly",
]

CORE_PACKAGES = ["matplotlib", "numpy", "pandas", "scipy"]


def ensure_dirs():
    for path in [
        AUDIT_DIR,
        AUDIT_DIR.parent,
    ]:
        path.mkdir(parents=True, exist_ok=True)


def package_status():
    status = {}
    for name in CORE_PACKAGES + OPTIONAL_PACKAGES:
        status[name] = "available" if importlib.util.find_spec(name) else "missing"
    return status


def environment_snapshot():
    return {
        "python": platform.python_version(),
        "executable": os.sys.executable,
        "conda_prefix": os.environ.get("CONDA_PREFIX", ""),
        "conda_default_env": os.environ.get("CONDA_DEFAULT_ENV", ""),
        "platform": platform.platform(),
    }


def load_pareto_data():
    """Read the existing Pareto assignment table without recalculating scores."""
    if not PARETO_CSV.exists():
        raise FileNotFoundError(f"Missing required Pareto file: {PARETO_CSV}")
    return pd.read_csv(PARETO_CSV)


def write_json(name, payload):
    path = AUDIT_DIR / name
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    return path


def rel(path):
    try:
        return str(Path(path).resolve().relative_to(Path.cwd().resolve())).replace("\\", "/")
    except ValueError:
        return str(path).replace("\\", "/")

