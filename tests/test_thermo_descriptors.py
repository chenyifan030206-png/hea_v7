import math

import pandas as pd

from hea_v7.thermo import R_GAS, thermo_descriptors


def test_ideal_entropy_binary_equiatomic():
    comp = pd.DataFrame([{"Fe": 0.5, "Ni": 0.5}])
    out = thermo_descriptors(comp, {frozenset({"Fe", "Ni"}): -2.0})
    assert math.isclose(out.loc[0, "ideal_configurational_entropy_R_units"], math.log(2), rel_tol=1e-12)
    assert math.isclose(
        out.loc[0, "ideal_configurational_entropy_J_molK"], R_GAS * math.log(2), rel_tol=1e-12
    )


def test_strict_and_partial_delta_h_respect_missing_pairs():
    comp = pd.DataFrame([{"Fe": 0.4, "Ni": 0.3, "Al": 0.3}])
    out = thermo_descriptors(comp, {frozenset({"Fe", "Ni"}): -2.0})
    assert pd.isna(out.loc[0, "delta_h_mix_kj_mol_strict"])
    assert out.loc[0, "delta_h_mix_partial_kj_mol"] == 4 * -2.0 * 0.4 * 0.3
    assert out.loc[0, "delta_h_mix_missing_pair_count"] == 2
    assert out.loc[0, "delta_h_mix_available_pair_count"] == 1
    assert out.loc[0, "delta_h_mix_total_pair_count"] == 3
    assert out.loc[0, "delta_h_mix_missing_flag"] == 1


def test_no_available_pairs_remain_nan_not_zero():
    comp = pd.DataFrame([{"Fe": 0.5, "Al": 0.5}])
    out = thermo_descriptors(comp, {})
    assert pd.isna(out.loc[0, "delta_h_mix_kj_mol_strict"])
    assert pd.isna(out.loc[0, "delta_h_mix_partial_kj_mol"])
    assert out.loc[0, "delta_h_mix_pair_coverage"] == 0.0
