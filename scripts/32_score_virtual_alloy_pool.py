from __future__ import annotations

from hea_v7.virtual_alloy_screen import score_virtual_alloys


def main() -> None:
    results = score_virtual_alloys()
    print("Virtual alloy dilution prediction and scoring complete")
    print(f"diluted_rows={len(results['dilution'])}")
    print(f"prediction_rows={len(results['predictions'])}")
    print(f"score_rows={len(results['components'])}")


if __name__ == "__main__":
    main()

