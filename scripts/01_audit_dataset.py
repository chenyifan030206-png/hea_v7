from __future__ import annotations

from hea_v7.data_audit import audit_dataset


def main() -> None:
    result = audit_dataset()
    print(f"[OK] Dataset audit complete: {result['files_scanned']} files scanned")
    print(f"[OK] Role summary: {result['role_counts']}")


if __name__ == "__main__":
    main()
