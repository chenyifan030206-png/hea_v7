from __future__ import annotations

from hea_v7.lab_execution import complete_lab_execution_package


def main() -> None:
    outputs = complete_lab_execution_package()
    audit = outputs["audit"]
    print("R8.1 lab execution package complete")
    print(f"audit_pass={audit['pass_flag'].astype(bool).all()}")
    print(f"audit_rows={len(audit)}")
    print(f"review_package_missing_files={len(outputs['missing'])}")


if __name__ == "__main__":
    main()
