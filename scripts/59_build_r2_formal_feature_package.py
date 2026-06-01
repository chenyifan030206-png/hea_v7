from __future__ import annotations

from hea_v7.figures.r2_feature_engineering_figures import build_r2_formal_feature_package


def main() -> None:
    outputs = build_r2_formal_feature_package()
    print("R2 formal feature package complete")
    print(f"figure_files={len(outputs['files'])}")
    print(f"tables={len(outputs['tables'])}")
    print(f"source_values={len(outputs['source_values'])}")
    print(f"manifest_rows={len(outputs['manifest'])}")


if __name__ == "__main__":
    main()
