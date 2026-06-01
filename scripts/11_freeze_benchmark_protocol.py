from __future__ import annotations

from hea_v7.benchmark_protocol import validate_benchmark_protocol, write_benchmark_protocol_card
from hea_v7.feature_ablation import validate_feature_ablation, write_feature_ablation_card
from hea_v7.metric_registry import validate_metric_registry, write_metric_registry_card
from hea_v7.model_registry import validate_model_zoo, write_model_zoo_card
from hea_v7.contracts import CONFIGS, REPORTS, load_yaml
from hea_v7.io import write_markdown


def write_tuning_policy_card() -> None:
    tuning = load_yaml(CONFIGS / "tuning_spaces.yaml")
    lines = [
        "No model was trained in S4.0.",
        "Smoke test metrics are not formal performance.",
        "RCV-LB-2026 Track A is interpolation benchmark.",
        "Track B is robustness stress test only.",
        "All preprocessing/feature selection/tuning must be inside CV.",
        "No SHAP/LASSO/GA/RFECV/SFS/permutation importance has been run yet.",
        "`dataset/` was not modified.",
        "",
        f"- Registration only: {tuning['policy']['registration_only']}",
        f"- No tuning run in S4.0: {tuning['policy']['no_tuning_run_in_s4_0']}",
        f"- Development-only tuning stage: {tuning['policy']['development_only_stage']}",
        f"- Locked final stage: {tuning['policy']['locked_final_stage']}",
        f"- All tuning inside CV: {tuning['policy']['all_tuning_inside_cv']}",
        "",
        "Registered tuning spaces:",
        *[f"- {name}" for name in sorted(tuning["spaces"])],
    ]
    write_markdown(REPORTS / "tuning_policy_card.md", "Tuning policy card", lines)


def main() -> None:
    protocol = validate_benchmark_protocol()
    models = validate_model_zoo()
    metrics = validate_metric_registry()
    ablation = validate_feature_ablation()

    write_benchmark_protocol_card(protocol)
    write_model_zoo_card(models)
    write_metric_registry_card(metrics)
    write_feature_ablation_card(ablation)
    write_tuning_policy_card()

    print(f"[OK] Benchmark protocol frozen: {protocol['protocol']['name']}")
    print(f"[OK] Regression models registered: {len(models['regression'])}")
    print(f"[OK] Binary classification models registered: {len(models['binary_classification'])}")
    print(f"[OK] Phase multilabel models registered: {len(models['phase_multilabel'])}")
    print(f"[OK] Feature ablation panels registered: {len(ablation['panels'])}")


if __name__ == "__main__":
    main()
