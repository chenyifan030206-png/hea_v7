from __future__ import annotations

from hea_v7.audit_benchmark_protocol import run_r3_audit


def main() -> None:
    outputs = run_r3_audit()
    summary = outputs["summary"]
    print("R3 benchmark protocol audit complete")
    print(f"summary_pass={summary['pass_flag'].astype(bool).all()}")
    print(f"split_pass={outputs['split']['pass_flag'].astype(bool).all()}")
    print(f"dev_pass={outputs['dev']['audit_status'].eq('pass').all()}")
    print(f"final_pass={outputs['final']['audit_status'].eq('pass').all()}")
    print(f"track_b_pass={outputs['track_b']['audit_status'].eq('pass').all()}")
    print(f"pipeline_pass={outputs['pipeline']['audit_status'].eq('pass').all()}")


if __name__ == "__main__":
    main()
