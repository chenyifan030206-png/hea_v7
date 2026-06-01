from __future__ import annotations

from hea_v7.journal_strategy_inventory import build_journal_strategy_package


def main() -> None:
    outputs = build_journal_strategy_package()
    print("R8.3 journal strategy package complete")
    print(f"target_journals={len(outputs['targets'])}")
    print(f"literature_template_rows={len(outputs['literature'])}")
    print(f"package_missing_files={len(outputs['missing'])}")


if __name__ == "__main__":
    main()
