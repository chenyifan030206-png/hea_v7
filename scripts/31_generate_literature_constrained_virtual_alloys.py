from __future__ import annotations

from hea_v7.virtual_alloy_constraints import write_virtual_pool


def main() -> None:
    pool = write_virtual_pool()
    print("Literature-constrained virtual alloy generation complete")
    print(f"pool_A={int(pool['virtual_pool'].eq('A').sum())}")
    print(f"pool_B={int(pool['virtual_pool'].eq('B').sum())}")
    print(f"pool_C={int(pool['virtual_pool'].eq('C').sum())}")
    print(f"total={len(pool)}")


if __name__ == "__main__":
    main()

