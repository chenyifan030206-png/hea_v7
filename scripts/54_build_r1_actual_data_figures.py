from __future__ import annotations

from hea_v7.figures.r1_actual_data import build_r1_actual_data_figures


def main() -> None:
    outputs = build_r1_actual_data_figures()
    print("R1 actual-data figures complete")
    print(f"figure_files={len(outputs['files'])}")
    print(f"source_values={len(outputs['source_values'])}")
    print(f"manifest_rows={len(outputs['manifest'])}")
    print(f"missing_sources={len(outputs['missing'])}")
    print(f"fallbacks={len(outputs['fallbacks'])}")


if __name__ == "__main__":
    main()
