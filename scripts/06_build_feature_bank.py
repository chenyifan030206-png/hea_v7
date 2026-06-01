from __future__ import annotations

from hea_v7.feature_bank import build_all_feature_banks


def main() -> None:
    result = build_all_feature_banks()
    tasks = result["tasks"]
    print(f"[OK] Feature banks built for {len(tasks)} tasks")
    for task, summary in tasks.items():
        print(f"[OK] {task}: rows={summary['row_count']}, X_all={summary['x_all_feature_count']}")
    print(f"[OK] Elements found: {', '.join(result['elements'])}")


if __name__ == "__main__":
    main()
