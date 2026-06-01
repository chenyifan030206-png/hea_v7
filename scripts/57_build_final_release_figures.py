from __future__ import annotations

from hea_v7.figures.final_release_figures import build_final_release_figures


def main() -> None:
    outputs = build_final_release_figures()
    print("Final release figures complete")
    print(f"files={len(outputs['files'])}")
    print(f"source_values={len(outputs['source_values'])}")
    print(f"manifest_rows={len(outputs['manifest'])}")


if __name__ == "__main__":
    main()
