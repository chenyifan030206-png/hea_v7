from hea_v7.element_props import PROPERTIES, element_property_table


def test_element_property_table_contains_core_elements():
    table = element_property_table()
    for element in ["Fe", "Co", "Ni", "Cr", "Al", "Ti"]:
        assert element in table.index
    for prop in PROPERTIES:
        assert prop in table.columns


def test_vec_values_are_available_for_core_elements():
    table = element_property_table()
    assert table.loc["Ni", "valence_electrons"] == 10
    assert table.loc["Al", "valence_electrons"] == 3
