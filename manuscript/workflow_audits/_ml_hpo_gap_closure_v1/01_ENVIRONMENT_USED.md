# HPO environment used

- Conda availability: yes
- chosen env: `hea_v7`
- Python version: 3.11.15
- pandas: 3.0.2
- numpy: 1.26.4
- scikit-learn: 1.8.0
- scipy: 1.17.1
- pyarrow: imported
- Optuna exists: yes, version 4.8.0
- fallback used: no
- packages installed: no

## commands used
- `conda run -n hea_v7 python -c "import optuna; print(optuna.__version__)"`
- `conda run -n hea_v7 python -c "import sys, pandas, numpy, sklearn, scipy, pyarrow; ..."`
- `conda run -n hea_v7 python manuscript/workflow_audits/_ml_hpo_gap_closure_v1/scripts/run_hpo_gap_closure.py`
