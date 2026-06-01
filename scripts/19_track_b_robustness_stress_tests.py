from __future__ import annotations

from hea_v7.track_b_reports import write_track_b_reports
from hea_v7.track_b_stress_tests import run_track_b_stress_tests


def main() -> None:
    results = run_track_b_stress_tests()
    write_track_b_reports(results)
    print("Track B robustness stress tests complete")
    print(f"metric_rows={len(results['metrics'])}")
    print(f"summary_rows={len(results['task_summary'])}")
    print(f"failures={len(results['failures'])}")


if __name__ == "__main__":
    main()
