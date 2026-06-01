from __future__ import annotations

from hea_v7.release_builders import build_phase_releases


def main() -> None:
    result = build_phase_releases()
    print(f"[OK] Phase releases built: {result['source_counts']}")
    print(f"[OK] External sources included: {result['external_included']}")


if __name__ == "__main__":
    main()
