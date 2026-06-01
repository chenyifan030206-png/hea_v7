from __future__ import annotations

from hea_v7.figures.r2_feature_engineering_figures import build_r2_feature_engineering_figures


def main() -> None:
    outputs = build_r2_feature_engineering_figures()
    print("R2 feature-engineering figures complete")
    print(f"files={len(outputs['files'])}")
    print(f"contact_sheet={outputs['contact_sheet']}")
    print(f"source_values={len(outputs['source_values'])}")
    print(f"manifest_rows={len(outputs['manifest'])}")


if __name__ == "__main__":
    main()
