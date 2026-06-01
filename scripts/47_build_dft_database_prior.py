from __future__ import annotations

from hea_v7.dft_prior_queries import build_dft_database_prior


def main() -> None:
    outputs = build_dft_database_prior()
    manifest = outputs["manifest"]
    print("R8.2 DFT database prior query stage complete")
    print(f"manifest_rows={len(manifest)}")
    print(f"oqmd_records={len(outputs['oqmd'])}")
    print(f"mp_records={len(outputs['mp'])}")
    print(f"aflow_records={len(outputs['aflow'])}")
    print(f"failed_or_unavailable_queries={manifest['status'].astype(str).str.contains('failed|unavailable', case=False, regex=True).sum()}")


if __name__ == "__main__":
    main()
