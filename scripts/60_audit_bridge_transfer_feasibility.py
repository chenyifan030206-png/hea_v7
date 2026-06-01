from __future__ import annotations

from hea_v7.bridge_transfer_audit import run_bridge_transfer_audit


def main() -> None:
    outputs = run_bridge_transfer_audit()
    print("Bridge transfer feasibility audit complete")
    print(f"inventory_rows={len(outputs['inventory'])}")
    print(f"label_coverage_rows={len(outputs['label_coverage'])}")
    print(f"label_semantics_rows={len(outputs['label_semantics'])}")
    print(f"process_audit_rows={len(outputs['process_audit'])}")
    print(f"composition_audit_rows={len(outputs['composition_audit'])}")
    print(f"use_case_rows={len(outputs['use_cases'])}")
    print(f"zero_shot_performed={outputs['zero_shot']['performed']}")


if __name__ == "__main__":
    main()
