from __future__ import annotations

from hea_v7.audit_performance_results import run_r4_audit


def main() -> None:
    outputs = run_r4_audit()
    summary = outputs["summary"]
    drop = outputs["drop"]
    print("R4 Track A/B performance audit complete")
    print(f"summary_pass={summary['pass_flag'].astype(bool).all()}")
    print(f"track_a_pass={outputs['track_a']['audit_status'].eq('pass').all()}")
    print(f"track_b_pass={outputs['track_b']['audit_status'].eq('pass').all()}")
    print(f"severe_drop_tasks={(drop['severe_drop_flag'] == 'yes').sum()}")
    print(f"moderate_drop_tasks={(drop['moderate_drop_flag'] == 'yes').sum()}")
    print(f"stable_tasks={(drop['stable_flag'] == 'yes').sum()}")


if __name__ == "__main__":
    main()
