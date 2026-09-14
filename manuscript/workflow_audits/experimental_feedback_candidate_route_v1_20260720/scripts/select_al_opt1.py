"""AL-OPT1 readiness and lock protocol skeleton.

No final candidate is selected until five complete calibration candidates are
available. The prospective point is excluded from calibration by design.
"""
from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd


REQUIRED = ["candidate_id", "YS_mean", "UTS_mean", "EL_mean", "manufacturing_feasibility_label"]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("candidate_table", type=Path)
    parser.add_argument("--readiness-report", type=Path, required=True)
    args = parser.parse_args()
    table = pd.read_csv(args.candidate_table)
    missing_columns = [column for column in REQUIRED if column not in table]
    complete = table.dropna(subset=[column for column in REQUIRED if column in table]) if not missing_columns else table.iloc[0:0]
    ready = not missing_columns and complete["candidate_id"].nunique() >= 5
    report = {
        "status": "READY_FOR_AL_OPT1_ACQUISITION" if ready else "BLOCKED_PENDING_FIVE_COMPLETE_CANDIDATES",
        "complete_candidate_count": int(complete["candidate_id"].nunique()) if not missing_columns else 0,
        "missing_columns": missing_columns,
        "routes": ["calibrated_pareto_knee", "conservative_lcb_utility", "robust_rank_aggregation"],
        "withheld_rule": "AL-OPT1 must not be included in calibration fitting",
        "lock_timestamp_utc": None if not ready else datetime.now(timezone.utc).isoformat(),
    }
    args.readiness_report.write_text(json.dumps(report, indent=2), encoding="utf-8")
    if not ready:
        raise SystemExit("READINESS_BLOCKED: final AL-OPT1 outputs were not created")


if __name__ == "__main__":
    main()
