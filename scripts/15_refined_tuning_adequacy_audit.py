from __future__ import annotations

from hea_v7.refined_tuning_adequacy import run_adequacy_audit


def main() -> None:
    result = run_adequacy_audit()
    adequacy = result["adequacy"]
    warning_logic = result["warning_logic"]
    under = int((adequacy["under_tuned_flag"] == "true").sum())
    suspicious = int((warning_logic["should_flag"] == "true").sum())
    mismatch = int((warning_logic["mismatch_flag"] == "true").sum())
    print(f"[OK] Adequacy rows: {len(adequacy)}")
    print(f"[OK] Under-tuned combos: {under}")
    print(f"[OK] Warning logic rows: {len(warning_logic)}")
    print(f"[OK] Suspicious high metric flags: {suspicious}")
    print(f"[OK] Warning mismatches: {mismatch}")


if __name__ == "__main__":
    main()
