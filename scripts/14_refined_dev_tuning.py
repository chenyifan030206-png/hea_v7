from __future__ import annotations

from hea_v7.refined_tuning import run_refined_tuning


def main() -> None:
    result = run_refined_tuning()
    print(f"[OK] Candidate combos: {len(result['candidates'])}")
    print(f"[OK] Refined metrics rows: {len(result['metrics'])}")
    print(f"[OK] Pipeline audit rows: {len(result['audit'])}")
    print(f"[OK] Best configs: {len(result['best'])}")
    print(f"[OK] Failures: {len(result['failures'])}")


if __name__ == "__main__":
    main()
