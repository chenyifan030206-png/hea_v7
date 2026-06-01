from __future__ import annotations

from hea_v7.smoke_modeling import run_smoke_modeling


def main() -> None:
    result = run_smoke_modeling()
    print(f"[OK] Smoke metrics rows: {len(result['metrics'])}")
    print(f"[OK] Pipeline audit rows: {len(result['audit'])}")
    print(f"[OK] Failure rows: {len(result['failures'])}")


if __name__ == "__main__":
    main()
