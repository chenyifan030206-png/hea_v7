from __future__ import annotations

from hea_v7.dev_tuning import run_dev_tuning_coarse


def main() -> None:
    result = run_dev_tuning_coarse()
    print(f"[OK] Development metrics rows: {len(result['metrics'])}")
    print(f"[OK] Pipeline audit rows: {len(result['audit'])}")
    print(f"[OK] Best configs: {len(result['best'])}")
    print(f"[OK] Failures: {len(result['failures'])}")


if __name__ == "__main__":
    main()
