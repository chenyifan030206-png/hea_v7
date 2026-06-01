from __future__ import annotations

from hea_v7.virtual_alloy_reports import select_virtual_shortlist


def main() -> None:
    results = select_virtual_shortlist()
    ranking = results["ranking"]
    shortlist = results["shortlist"]
    print("Virtual alloy shortlist selection complete")
    print(f"ranked={len(ranking)}")
    print(f"strict_pass={int(ranking['gate_pass_strict'].sum())}")
    print(f"shortlist={len(shortlist)}")


if __name__ == "__main__":
    main()

