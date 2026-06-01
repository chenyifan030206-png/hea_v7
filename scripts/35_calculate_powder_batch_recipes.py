from __future__ import annotations

from hea_v7.powder_recipe import write_shortlist_and_recipes


def main() -> None:
    results = write_shortlist_and_recipes()
    wt = results["weight_percent"]
    print("Powder batch recipe calculation complete")
    print(f"candidates={len(wt)}")
    print(f"wt_conversion_valid={bool(wt['conversion_valid'].all())}")
    print("batch_sizes=50g,100g")


if __name__ == "__main__":
    main()

