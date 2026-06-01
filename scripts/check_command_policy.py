from __future__ import annotations

import os
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "reports" / "command_policy.md"
EXPECTED_ENV = "hea_v7"


def fail(message: str) -> None:
    raise SystemExit(f"[COMMAND POLICY FAILED] {message}")


def verify_environment() -> None:
    executable = sys.executable
    conda_env = os.environ.get("CONDA_DEFAULT_ENV", "")

    if EXPECTED_ENV not in executable:
        fail(f"Python executable does not contain {EXPECTED_ENV!r}: {executable}")
    if conda_env != EXPECTED_ENV:
        fail(f"Expected CONDA_DEFAULT_ENV={EXPECTED_ENV!r}, got {conda_env!r}")


def policy_text() -> str:
    return "\n".join(
        [
            "# Command policy",
            "",
            "All future project commands should use the isolated `hea_v7` conda environment.",
            "",
            "Use only these command forms for project Python, tests, and pip:",
            "",
            "```bash",
            "conda run -n hea_v7 python ...",
            "conda run -n hea_v7 pytest",
            "conda run -n hea_v7 python -m pip ...",
            "```",
            "",
            f"Current Python executable: `{sys.executable}`",
            f"Current CONDA_DEFAULT_ENV: `{os.environ.get('CONDA_DEFAULT_ENV', '')}`",
            "",
        ]
    )


def main() -> None:
    verify_environment()
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    text = policy_text()
    REPORT.write_text(text, encoding="utf-8")
    print("[WARN] All future project commands should use:")
    print("  conda run -n hea_v7 python ...")
    print("  conda run -n hea_v7 pytest")
    print("  conda run -n hea_v7 python -m pip ...")
    print(f"[OK] Saved command policy: {REPORT}")


if __name__ == "__main__":
    main()
