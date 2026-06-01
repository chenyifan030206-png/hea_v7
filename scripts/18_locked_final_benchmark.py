from __future__ import annotations

from hea_v7.final_benchmark import run_locked_final_benchmark
from hea_v7.final_benchmark_reports import write_final_benchmark_reports


def main() -> None:
    results = run_locked_final_benchmark()
    write_final_benchmark_reports(results)
    task_summary = results["task_summary"]
    failures = results["failures"]
    print("S4.2 locked final benchmark complete")
    print(f"tasks_completed={task_summary['task'].nunique() if not task_summary.empty else 0}")
    print(f"fold_metric_rows={len(results['fold_metrics'])}")
    print(f"failures={len(failures)}")


if __name__ == "__main__":
    main()
