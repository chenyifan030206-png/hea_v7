from __future__ import annotations

from hea_v7.candidate_gate_diagnostics import run_gate_failure_diagnosis


def main() -> None:
    results = run_gate_failure_diagnosis()
    breakdown = results["breakdown"]
    near_miss = results["near_miss"]
    print("Candidate gate failure diagnosis complete")
    print(f"breakdown_rows={len(breakdown)}")
    print(f"near_miss_candidates={len(near_miss)}")


if __name__ == "__main__":
    main()

