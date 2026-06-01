from __future__ import annotations

from hea_v7.audit_interpretability_physics import run_r6_audit


def main() -> None:
    outputs = run_r6_audit()
    summary = outputs["summary"]
    print("R6 interpretability/physics audit complete")
    print(f"summary_pass={summary['pass_flag'].astype(bool).all()}")
    print(f"shap_global_pass={outputs['shap_global']['audit_status'].eq('pass').all()}")
    print(f"shap_group_pass={outputs['shap_group']['audit_status'].eq('pass').all()}")
    print(f"physics_pass={outputs['physics']['audit_status'].eq('pass').all()}")
    print(f"phase_pass={outputs['phase']['audit_status'].eq('pass').all()}")
    print(f"mechanism_pass={outputs['mechanism']['audit_status'].eq('pass').all()}")
    print(f"candidate_pass={outputs['candidate']['audit_status'].eq('pass').all()}")
    print(f"review_package_missing_files={len(outputs['missing'])}")


if __name__ == "__main__":
    main()
