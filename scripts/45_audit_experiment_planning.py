from __future__ import annotations

from hea_v7.audit_experiment_plan import run_r8_audit


def main() -> None:
    outputs = run_r8_audit()
    summary = outputs["summary"]
    print("R8 experiment planning audit complete")
    print(f"summary_pass={summary['pass_flag'].astype(bool).all()}")
    print(f"shortlist_pass={outputs['shortlist']['audit_status'].eq('pass').all()}")
    print(f"powder_pass={outputs['powder']['audit_status'].eq('pass').all()}")
    print(f"single_track_pass={outputs['single_track']['pass_flag'].astype(bool).all()}")
    print(f"dilution_pass={outputs['dilution']['pass_flag'].astype(bool).all()}")
    print(f"characterization_pass={outputs['characterization']['audit_status'].eq('pass').all()}")
    print(f"template_warnings={outputs['templates']['audit_status'].eq('warning').sum()}")
    print(f"risk_register_pass={outputs['risks']['audit_status'].eq('pass').all()}")
    print(f"review_package_missing_files={len(outputs['missing'])}")


if __name__ == "__main__":
    main()
