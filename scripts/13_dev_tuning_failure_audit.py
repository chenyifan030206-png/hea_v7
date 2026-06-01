from __future__ import annotations

from hea_v7.tuning_failure_audit import (
    CLEAN_BEST_PATH,
    FAILURE_AUDIT_MD,
    MODEL_STATUS_PATH,
    STABILITY_PATH,
    run_failure_audit,
)


def main() -> None:
    result = run_failure_audit()
    print(f"[OK] Failure diagnosis rows: {len(result['diagnosis'])}")
    print(f"[OK] Model family status rows: {len(result['status'])}")
    print(f"[OK] Clean best config rows: {len(result['clean_best'])}")
    print(f"[OK] Stability summary rows: {len(result['stability'])}")
    print(f"[OK] Wrote: {FAILURE_AUDIT_MD}")
    print(f"[OK] Wrote: {MODEL_STATUS_PATH}")
    print(f"[OK] Wrote: {CLEAN_BEST_PATH}")
    print(f"[OK] Wrote: {STABILITY_PATH}")


if __name__ == "__main__":
    main()
