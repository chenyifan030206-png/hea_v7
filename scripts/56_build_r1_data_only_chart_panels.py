from __future__ import annotations

from hea_v7.figures.r1_actual_data import build_r1_data_only_chart_panels


def main() -> None:
    outputs = build_r1_data_only_chart_panels()
    print("R1 data-only chart panels complete")
    print(f"chart_files={len(outputs['files'])}")
    print(f"contact_sheets={len(outputs['contact_sheets'])}")
    print(f"source_values={len(outputs['source_values'])}")
    print(f"manifest_rows={len(outputs['manifest'])}")
    print(f"fallbacks={len(outputs['fallbacks'])}")


if __name__ == "__main__":
    main()
