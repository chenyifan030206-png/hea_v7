from pathlib import Path

from hea_v7.contracts import assign_role, load_data_contract


def test_contract_assigns_expected_roles():
    contract = load_data_contract()
    assert assign_role(Path("dataset/MPEA_dataset.csv"), contract) == "performance_training"
    assert (
        assign_role(Path("dataset/HEA Phase DataSet v1d.csv"), contract)
        == "phase_training_experimental"
    )
    assert assign_role(Path("dataset/dft/hea.2023-04-06.csv"), contract) == "prior_only"
    assert assign_role(Path("dataset/bridge/bridge_primary_records_final.csv"), contract) == (
        "excluded_from_training"
    )
    assert assign_role(Path("dataset/NanoIndent Results.csv"), contract) == "nanoindent_auxiliary"
