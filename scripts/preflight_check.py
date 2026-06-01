from __future__ import annotations

import os
import platform
import sys
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "configs" / "project_guardrails.yaml"
DATASET = ROOT / "dataset"


def fail(msg: str) -> None:
    raise SystemExit(f"[PRE-FLIGHT FAILED] {msg}")


def ok(msg: str) -> None:
    print(f"[OK] {msg}")


def warn(msg: str) -> None:
    print(f"[WARN] {msg}")


def info(msg: str) -> None:
    print(f"[INFO] {msg}")


def check_conda_env(expected: str) -> None:
    conda_env = os.environ.get("CONDA_DEFAULT_ENV", "")
    conda_prefix = os.environ.get("CONDA_PREFIX", "")
    executable = sys.executable

    if conda_env != expected:
        fail(
            f"Expected conda env '{expected}', but current CONDA_DEFAULT_ENV is "
            f"'{conda_env}'. Use: conda activate {expected}, or run via "
            f"conda run -n {expected} python scripts/preflight_check.py"
        )

    if expected not in conda_prefix:
        fail(f"CONDA_PREFIX does not look like the '{expected}' environment: {conda_prefix}")

    if expected not in executable:
        fail(f"Python executable does not look like the '{expected}' environment: {executable}")

    ok(f"Using conda environment: {conda_env}")
    ok(f"CONDA_PREFIX: {conda_prefix}")
    ok(f"Python executable: {executable}")


def check_python_version() -> None:
    version = sys.version_info
    if not (version.major == 3 and version.minor == 11):
        fail(f"Expected Python 3.11.x, got {platform.python_version()}")
    ok(f"Python version: {platform.python_version()}")


def check_project_layout() -> None:
    required = [
        ROOT / "environment.yml",
        ROOT / "pyproject.toml",
        ROOT / "configs",
        CONFIG,
        ROOT / "src" / "hea_v7" / "__init__.py",
        DATASET,
    ]
    for path in required:
        if not path.exists():
            fail(f"Missing required path: {path}")
    ok("Required project layout exists")


def check_dataset_files(guardrails: dict) -> None:
    if not DATASET.exists():
        fail("dataset/ folder does not exist")

    available = {p.name for p in DATASET.iterdir() if p.is_file()}

    performance_files = guardrails["data_roles"]["performance_training"]["allowed_files"]
    phase_files = guardrails["data_roles"]["phase_training_experimental"]["allowed_files"]

    missing_perf = [f for f in performance_files if f not in available]
    if missing_perf:
        warn(f"Missing performance training files: {missing_perf}")
        warn("This is acceptable only for environment setup. Later modeling stages must fail on this.")

    missing_phase = [f for f in phase_files if f not in available]
    if missing_phase:
        warn(f"Missing some phase files: {missing_phase}")

    excluded = guardrails["data_roles"]["excluded_from_training"]["files"]
    present_excluded = [f for f in excluded if f in available]
    if present_excluded:
        info(f"Excluded files are present and must not be used for training: {present_excluded}")

    ok(f"Dataset file count: {len(available)}")


def check_imports() -> None:
    import numpy  # noqa: F401
    import pandas  # noqa: F401
    import sklearn  # noqa: F401
    import yaml  # noqa: F401

    ok("Core imports work: numpy, pandas, sklearn, yaml")

    optional_modules = ["lightgbm", "xgboost", "catboost", "shap", "optuna"]
    for module in optional_modules:
        try:
            __import__(module)
            ok(f"Optional import works: {module}")
        except Exception as exc:
            warn(f"Optional import failed: {module}: {exc}")


def main() -> None:
    if not CONFIG.exists():
        fail(f"Missing guardrail config: {CONFIG}")

    guardrails = yaml.safe_load(CONFIG.read_text(encoding="utf-8"))
    expected_env = guardrails["project"]["conda_env"]

    check_conda_env(expected_env)
    check_python_version()
    check_project_layout()
    check_dataset_files(guardrails)
    check_imports()

    print("\nPRE-FLIGHT PASSED: hea_v7 is ready for controlled Codex execution.")


if __name__ == "__main__":
    main()
