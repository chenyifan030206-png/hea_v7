from __future__ import annotations

from hea_v7.figures.benchmark_formal_figures import build_benchmark_formal_figures


def main() -> None:
    outputs = build_benchmark_formal_figures()
    print("Benchmark formal figures complete")
    print(f"figure_files={len(outputs['files'])}")
    print(f"tables={len(outputs['tables'])}")
    print(f"source_values={len(outputs['source_values'])}")
    print(f"manifest_rows={len(outputs['manifest'])}")


if __name__ == "__main__":
    main()
