from __future__ import annotations

from hea_v7.deployment_models import train_deployment_models


def main() -> None:
    results = train_deployment_models()
    print("Deployment model training complete")
    print(f"models={len(results['registry'])}")
    print(f"failures={len(results['failures'])}")


if __name__ == "__main__":
    main()
