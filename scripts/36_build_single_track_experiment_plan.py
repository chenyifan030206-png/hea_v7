from __future__ import annotations

from hea_v7.experiment_plan import write_all_experiment_reports


def main() -> None:
    results = write_all_experiment_reports()
    matrix = results["matrix"]
    stage1 = int(matrix["stage"].eq("stage_1_C0_process_window").sum())
    stage2 = int(matrix["stage"].eq("stage_2_candidate_confirmation").sum())
    print("Single-track experiment plan complete")
    print(f"experiment_count={len(matrix)}")
    print(f"C0_process_window_experiments={stage1}")
    print(f"candidate_confirmation_experiments={stage2}")


if __name__ == "__main__":
    main()

