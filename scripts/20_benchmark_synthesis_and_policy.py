from __future__ import annotations

from hea_v7.benchmark_synthesis import run_benchmark_synthesis


def main() -> None:
    results = run_benchmark_synthesis()
    integrated = results["integrated"]
    print("Benchmark synthesis and deployment policy freeze complete")
    print(f"integrated_tasks={len(integrated)}")
    print(f"severe_drops={(integrated['robustness_level'] == 'severe_drop').sum()}")
    print(f"moderate_drops={(integrated['robustness_level'] == 'moderate_drop').sum()}")


if __name__ == "__main__":
    main()
