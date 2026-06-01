from __future__ import annotations

from hea_v7.candidate_ranking import select_candidates
from hea_v7.candidate_reports import write_candidate_reports


def main() -> None:
    results = select_candidates()
    write_candidate_reports()
    print("Final candidate selection complete")
    print(f"ranked_candidates={len(results['ranking'])}")
    print(f"gate_pass={int(results['ranking']['gate_pass'].sum())}")
    print(f"selected={len(results['selected'])}")


if __name__ == "__main__":
    main()
