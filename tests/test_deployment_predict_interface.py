from pathlib import Path

import pandas as pd

from hea_v7.deployment_predict import predict_from_active_features


ROOT = Path(__file__).resolve().parents[1]


def test_deployment_manifest_exists():
    path = ROOT / "outputs" / "deployment" / "prediction_interface" / "deployment_manifest.json"
    assert path.exists()
    assert (ROOT / "reports" / "deployment_interface_card.md").exists()


def test_deployment_predict_interface_smoke():
    frame = pd.DataFrame({"input_row_id": ["synthetic_smoke_0"]})
    predictions = predict_from_active_features(frame)
    assert len(predictions) == 1
    assert "input_row_id" in predictions.columns
    assert "gate_flags" in predictions.columns
    assert any(col.endswith("__ood_level") for col in predictions.columns)
