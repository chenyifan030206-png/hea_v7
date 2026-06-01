from __future__ import annotations

from hea_v7.audit_deployment_risk import run_r5_audit


def main() -> None:
    outputs = run_r5_audit()
    summary = outputs["summary"]
    print("R5 deployment/uncertainty/OOD/risk audit complete")
    print(f"summary_pass={summary['pass_flag'].astype(bool).all()}")
    print(f"model_pass={outputs['model']['audit_status'].isin(['pass', 'warning']).all()}")
    print(f"uncertainty_pass={outputs['uncertainty']['audit_status'].eq('pass').all()}")
    print(f"calibration_pass={outputs['calibration']['audit_status'].eq('pass').all()}")
    print(f"ood_pass={outputs['ood']['audit_status'].eq('pass').all()}")
    print(f"interface_pass={outputs['interface']['pass_flag'].astype(bool).all()}")
    print(f"risk_pass={outputs['risk']['pass_flag'].astype(bool).all()}")
    print(f"candidate_policy_pass={outputs['candidate']['audit_status'].eq('pass').all()}")
    print(f"review_package_missing_files={len(outputs['missing'])}")


if __name__ == "__main__":
    main()
