from __future__ import annotations

from hea_v7.final_dev_stabilization import run_final_dev_stabilization


def main() -> None:
    result = run_final_dev_stabilization()
    print(f"[OK] Final-dev candidate combos: {len(result['candidates'])}")
    print(f"[OK] Final-dev metrics rows: {len(result['metrics'])}")
    print(f"[OK] Pipeline audit rows: {len(result['audit'])}")
    print(f"[OK] Best configs: {len(result['best'])}")
    print(f"[OK] Failures: {len(result['failures'])}")
    print(f"[OK] HV-high audit: {result['hv_high_audit']['conclusion']}")


if __name__ == "__main__":
    main()
