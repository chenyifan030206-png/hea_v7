from __future__ import annotations

from hea_v7.deployment_calibration import build_uncertainty_ood_calibration


def main() -> None:
    results = build_uncertainty_ood_calibration()
    print("Deployment uncertainty/OOD calibration complete")
    print(f"uncertainty_rows={len(results['uncertainty'])}")
    print(f"probability_rows={len(results['probability'])}")
    print(f"ood_rows={len(results['ood_summary'])}")
    print(f"failures={len(results['failures'])}")


if __name__ == "__main__":
    main()
