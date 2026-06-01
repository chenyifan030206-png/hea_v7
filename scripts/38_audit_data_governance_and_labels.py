from __future__ import annotations

from hea_v7.audit_data_governance import run_r1_audit


def main() -> None:
    results = run_r1_audit()
    source_violations = int(results["source_roles"]["violation_flag"].astype(bool).sum())
    forbidden = int(results["forbidden"]["found_flag"].astype(bool).sum())
    perf_pass = bool(results["performance"]["audit_status"].eq("pass").all())
    phase_pass = bool(results["phase"]["audit_status"].eq("pass").all())
    print("R1 data governance and label audit complete")
    print(f"source_role_violations={source_violations}")
    print(f"forbidden_findings={forbidden}")
    print(f"performance_audit_pass={perf_pass}")
    print(f"phase_audit_pass={phase_pass}")


if __name__ == "__main__":
    main()

