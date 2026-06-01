from __future__ import annotations

from hea_v7.feature_activation import build_active_feature_views


def main() -> None:
    result = build_active_feature_views()
    print("[OK] Active feature views built")
    for row in result["summary"].itertuples(index=False):
        print(
            f"[OK] {row.task}: original={row.original_feature_count}, "
            f"active={row.active_feature_count}, inactive={row.inactive_feature_count}"
        )
    print(f"[OK] Raw descriptor column matches: {len(result['raw_descriptor_audit'])}")


if __name__ == "__main__":
    main()
