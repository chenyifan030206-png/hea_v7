# ENVIRONMENT_USED

## conda availability
- conda available: yes

## env list summary
```text
see command output: conda env list
```

## chosen environment
- chosen environment: `hea_v7`
- reason: environment named `hea_v7` exists and key packages import successfully.

## Python and key package versions
- Python: 3.11.15
- pandas: 3.0.2
- numpy: 1.26.4
- scikit-learn: 1.8.0
- scipy: 1.17.1
- pyarrow: imported

## environment changes
- new environment created: no
- packages installed: no

## commands used
- `conda env list`
- `conda info --envs`
- `conda run -n hea_v7 python -c "import sys, pandas, numpy, sklearn, scipy, pyarrow; ..."`
- `conda run -n hea_v7 python manuscript/workflow_audits/_ml_gap_closure_execution_v1/scripts/run_gap_closure_analysis.py`
