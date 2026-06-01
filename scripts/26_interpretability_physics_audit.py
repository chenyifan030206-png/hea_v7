from __future__ import annotations

from hea_v7.interpretability import run_interpretability_audit
from hea_v7.physics_audit import run_physics_audit


def main() -> None:
    interp = run_interpretability_audit()
    physics = run_physics_audit()
    print("S6.5 interpretability and physics-consistency audit complete")
    print(f"shap_rows={len(interp['shap_global'])}")
    print(f"group_rows={len(interp['shap_group'])}")
    print(f"permutation_rows={len(interp['permutation'])}")
    print(f"physics_rows={len(physics['physics'])}")


if __name__ == "__main__":
    main()
