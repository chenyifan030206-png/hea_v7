from __future__ import annotations

from hea_v7.figures.bulk_manuscript_figures import build_bulk_manuscript_figures_v3


def main() -> None:
    outputs = build_bulk_manuscript_figures_v3()
    print("Bulk manuscript figure package v3 complete")
    print(f"figure_files={len(outputs['files'])}")
    print(f"tables={len(outputs['tables'])}")
    print(f"source_values={len(outputs['source_values'])}")
    print(f"manifest_rows={len(outputs['manifest'])}")


if __name__ == "__main__":
    main()
