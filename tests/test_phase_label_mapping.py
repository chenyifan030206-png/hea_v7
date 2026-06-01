from hea_v7.phase_labels import map_phase_labels


def test_phase_mapping_uses_unknown_for_missing_substructure_absence():
    labels = map_phase_labels("FCC+BCC", has_im_substructure_field=False)
    assert labels["FCC_present"] == 1
    assert labels["BCC_present"] == 1
    assert labels["B2_present"] is None
    assert labels["L12_present"] is None


def test_phase_mapping_detects_im_substructures():
    labels = map_phase_labels("FCC + B2 + Laves", has_im_substructure_field=True)
    assert labels["FCC_present"] == 1
    assert labels["B2_present"] == 1
    assert labels["Laves_present"] == 1
    assert labels["Laves_or_sigma_present"] == 1
