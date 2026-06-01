from __future__ import annotations

import importlib
import os
import platform
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "reports" / "environment_report.md"
EXPECTED_ENV = "hea_v7"


PACKAGES = [
    ("numpy", "numpy"),
    ("pandas", "pandas"),
    ("scipy", "scipy"),
    ("sklearn", "sklearn"),
    ("lightgbm", "lightgbm"),
    ("xgboost", "xgboost"),
    ("catboost", "catboost"),
    ("shap", "shap"),
    ("optuna", "optuna"),
    ("matplotlib", "matplotlib"),
    ("plotly", "plotly"),
    ("yaml", "yaml"),
    ("pyarrow", "pyarrow"),
    ("openpyxl", "openpyxl"),
]


def fail(message: str) -> None:
    raise SystemExit(f"[ENV REPORT FAILED] {message}")


def verify_environment() -> None:
    conda_env = os.environ.get("CONDA_DEFAULT_ENV", "")
    conda_prefix = os.environ.get("CONDA_PREFIX", "")
    executable = sys.executable

    if conda_env != EXPECTED_ENV:
        fail(f"Expected CONDA_DEFAULT_ENV={EXPECTED_ENV!r}, got {conda_env!r}")
    if EXPECTED_ENV not in conda_prefix:
        fail(f"CONDA_PREFIX does not look like {EXPECTED_ENV!r}: {conda_prefix}")
    if EXPECTED_ENV not in executable:
        fail(f"Python executable does not look like {EXPECTED_ENV!r}: {executable}")
    if not (sys.version_info.major == 3 and sys.version_info.minor == 11):
        fail(f"Expected Python 3.11.x, got {platform.python_version()}")


def package_version(import_name: str) -> str:
    module = importlib.import_module(import_name)
    return str(getattr(module, "__version__", "version unavailable"))


def build_report() -> str:
    rows = []
    for label, import_name in PACKAGES:
        rows.append((label, package_version(import_name)))

    lines = [
        "# Environment report",
        "",
        f"- Python executable: `{sys.executable}`",
        f"- Python version: `{platform.python_version()}`",
        f"- Platform: `{platform.platform()}`",
        f"- CONDA_DEFAULT_ENV: `{os.environ.get('CONDA_DEFAULT_ENV', '')}`",
        f"- CONDA_PREFIX: `{os.environ.get('CONDA_PREFIX', '')}`",
        "",
        "## Package versions",
        "",
        "| Package | Version |",
        "| --- | --- |",
    ]
    lines.extend(f"| {name} | `{version}` |" for name, version in rows)
    lines.append("")
    return "\n".join(lines)


def main() -> None:
    verify_environment()
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    report = build_report()
    REPORT.write_text(report, encoding="utf-8")
    print(report)
    print(f"[OK] Saved environment report: {REPORT}")


if __name__ == "__main__":
    main()
