from __future__ import annotations

from hea_v7.figures.r1_actual_data import build_r1_modular_figure_panels


def main() -> None:
    outputs = build_r1_modular_figure_panels()
    print("R1 modular figure panels complete")
    print(f"panel_files={len(outputs['files'])}")
    print(f"preview_files={len(outputs['preview_files'])}")
    print(f"source_values={len(outputs['source_values'])}")
    print(f"manifest_rows={len(outputs['manifest'])}")
    print(f"fallbacks={len(outputs['fallbacks'])}")


if __name__ == "__main__":
    main()
