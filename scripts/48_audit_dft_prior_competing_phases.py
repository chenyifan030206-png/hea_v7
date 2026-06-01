from __future__ import annotations

import pandas as pd

from hea_v7.dft_prior_analysis import build_competing_phase_outputs
from hea_v7.dft_prior_reports import write_dft_prior_reports
from hea_v7.dft_prior_sources import DFT_REPORTS


def main() -> None:
    manifest = pd.read_csv(DFT_REPORTS / "dft_prior_query_manifest.csv")
    outputs = build_competing_phase_outputs()
    write_dft_prior_reports(manifest, outputs)
    print("R8.2 DFT competing-phase prior audit complete")
    print(f"competing_rows={len(outputs['competing'])}")
    print(f"candidate_rows={len(outputs['candidate'])}")
    print(f"agreement_rows={len(outputs['agreement'])}")


if __name__ == "__main__":
    main()
