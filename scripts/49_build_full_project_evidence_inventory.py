from __future__ import annotations

from hea_v7.evidence_data_pool import build_all_data_pools
from hea_v7.final_evidence_inventory import build_master_source_manifest, build_r_stage_inventory


def main() -> None:
    manifest = build_master_source_manifest()
    stages = build_r_stage_inventory()
    pools = build_all_data_pools()
    print("R8.3 full project evidence inventory complete")
    print(f"files_indexed={manifest['exists_flag'].eq('yes').sum()}")
    print(f"missing_source_groups={manifest['exists_flag'].eq('no').sum()}")
    print(f"stages_covered={len(stages)}")
    print(f"data_pools={len(pools)}")


if __name__ == "__main__":
    main()
