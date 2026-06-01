from __future__ import annotations

from hea_v7.candidate_scoring import score_candidates


def main() -> None:
    results = score_candidates()
    print("Candidate dilution prediction and scoring complete")
    print(f"prediction_rows={len(results['predictions'])}")
    print(f"score_rows={len(results['components'])}")
    print(f"failures={len(results['failures'])}")


if __name__ == "__main__":
    main()
