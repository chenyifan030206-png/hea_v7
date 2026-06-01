from __future__ import annotations

from hea_v7.audit_candidate_screening import run_r7_audit


def main() -> None:
    outputs = run_r7_audit()
    summary = outputs["summary"]
    print("R7 candidate screening audit complete")
    print(f"summary_pass={summary['pass_flag'].astype(bool).all()}")
    print(f"strict_pass={outputs['strict']['pass_flag'].astype(bool).all()}")
    print(f"ratio_pass={(outputs['ratio']['abnormal_ratio_control_status'] != 'not_controlled').all()}")
    print(f"constraints_pass={outputs['constraints']['pass_flag'].astype(bool).all()}")
    print(f"shortlist_pass={outputs['shortlist']['audit_status'].eq('pass').all()}")
    print(f"dilution_pass={outputs['dilution']['pass_flag'].astype(bool).all()}")
    print(f"claims_pass={outputs['claims']['audit_status'].eq('pass').all()}")
    print(f"review_package_missing_files={len(outputs['missing'])}")


if __name__ == "__main__":
    main()
