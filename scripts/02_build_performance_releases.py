from __future__ import annotations

from hea_v7.release_builders import build_performance_releases


def main() -> None:
    result = build_performance_releases()
    print(f"[OK] Performance releases built: {result['row_counts']}")
    print(f"[OK] Thresholds: {result['thresholds']}")


if __name__ == "__main__":
    main()
