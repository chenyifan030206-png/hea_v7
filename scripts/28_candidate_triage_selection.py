from __future__ import annotations

from hea_v7.candidate_triage import run_candidate_triage


def main() -> None:
    results = run_candidate_triage()
    triage = results["triage"]
    selected = results["selected"]
    print("Candidate triage selection complete")
    print(f"strict_pass={int(triage['strict_gate_pass'].sum())}")
    print(f"triage_green={int(triage['triage_level'].eq('triage_green').sum())}")
    print(f"triage_yellow={int(triage['triage_level'].eq('triage_yellow').sum())}")
    print(f"triage_red={int(triage['triage_level'].eq('triage_red').sum())}")
    print(f"selected={len(selected)}")


if __name__ == "__main__":
    main()

