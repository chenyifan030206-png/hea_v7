from __future__ import annotations

from hea_v7.audit_feature_engineering import run_r2_audit


def main() -> None:
    results = run_r2_audit()
    summary = results["summary"]
    active = results["active"]
    thermo = results["thermo"]
    print("R2 feature engineering audit complete")
    print(f"summary_pass={bool(summary['status'].eq('pass').all())}")
    print(f"active_feature_safety_pass={bool(active['audit_status'].eq('pass').all())}")
    print(f"thermo_deferred_pass={bool(thermo['status'].eq('pass').all())}")


if __name__ == "__main__":
    main()

