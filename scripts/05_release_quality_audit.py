from __future__ import annotations

from hea_v7.release_qa import run_release_quality_audit


def main() -> None:
    result = run_release_quality_audit()
    row_counts = {
        row.task: int(row.row_count)
        for row in result["performance"].itertuples(index=False)
    }
    print(f"[OK] Release QA complete. Performance rows: {row_counts}")
    print(f"[OK] Phase rows: {result['phase']['total_rows']}")
    print(f"[OK] Exact row leakage: {result['splits']['exact_row_leakage']}")


if __name__ == "__main__":
    main()
