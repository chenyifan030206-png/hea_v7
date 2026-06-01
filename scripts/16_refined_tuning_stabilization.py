from __future__ import annotations

from hea_v7.refined_tuning_stabilization import run_stabilization


def main() -> None:
    result = run_stabilization()
    print(f"[OK] Stabilization candidate combos: {len(result['candidates'])}")
    print(f"[OK] Stabilized metrics rows: {len(result['metrics'])}")
    print(f"[OK] Pipeline audit rows: {len(result['audit'])}")
    print(f"[OK] Stabilized best configs: {len(result['best'])}")
    print(f"[OK] Failures: {len(result['failures'])}")


if __name__ == "__main__":
    main()
