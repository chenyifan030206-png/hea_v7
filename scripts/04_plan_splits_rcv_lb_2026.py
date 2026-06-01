from __future__ import annotations

from hea_v7.split_plan import plan_all_splits


def main() -> None:
    result = plan_all_splits()
    print(f"[OK] Split plans written: {result['tasks']}")


if __name__ == "__main__":
    main()
