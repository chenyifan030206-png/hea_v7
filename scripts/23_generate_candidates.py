from __future__ import annotations

from hea_v7.candidate_space import write_candidate_grid


def main() -> None:
    grid = write_candidate_grid()
    print("Candidate generation complete")
    print(f"powder_candidates={len(grid)}")
    print(f"baselines={int(grid['baseline_flag'].sum())}")


if __name__ == "__main__":
    main()
