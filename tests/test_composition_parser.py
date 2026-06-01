from hea_v7.composition import element_set_signature, parse_formula


def test_parse_formula_normalizes_atomic_fractions():
    parsed = parse_formula("Al0.5 Co1 Fe1 Ni1")
    assert parsed.parse_ok
    assert abs(parsed.composition_sum - 1.0) < 1e-12
    assert element_set_signature(parsed.fractions) == "Al-Co-Fe-Ni"
    assert round(parsed.fractions["Al"], 6) == round(0.5 / 3.5, 6)


def test_parse_formula_handles_implicit_one():
    parsed = parse_formula("CoCrFeNi")
    assert parsed.parse_ok
    assert parsed.fractions == {"Co": 0.25, "Cr": 0.25, "Fe": 0.25, "Ni": 0.25}
