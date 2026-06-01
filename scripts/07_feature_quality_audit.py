from __future__ import annotations

from hea_v7.feature_qa import run_feature_quality_audit


def main() -> None:
    result = run_feature_quality_audit()
    forbidden = len(result["forbidden"])
    inf_values = int(result["qa"]["infinite_value_count"].sum())
    print(f"[OK] Feature QA complete: {len(result['qa'])} feature tables audited")
    print(f"[OK] Forbidden columns found: {forbidden}")
    print(f"[OK] Infinite values found: {inf_values}")
    print(f"[OK] High-correlation pairs reported: {len(result['correlations'])}")


if __name__ == "__main__":
    main()
