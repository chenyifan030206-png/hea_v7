# Candidate space config audit

- 文件存在：`configs/candidate_space.yaml`。
- final seal build script 直接读取该 YAML：no。
- v2 refreeze build script 直接读取该 YAML：no。
- `src/hea_v7/candidate_space.py` 读取该 YAML：yes。
- `src/hea_v7/dilution.py` 经 `load_candidate_space()` 间接使用该 YAML：yes。

## artifact range check
- candidate_grid_rows: 75885
- candidate_dilution_grid_rows: 531195
- final_ranking_rows: 75885
- Fe_min: 18.0
- Fe_max: 30.0
- Fe_unique_n: 13
- Fe_steps: 1.0
- Co_min: 15.0
- Co_max: 28.0
- Co_unique_n: 14
- Co_steps: 1.0
- Ni_min: 20.0
- Ni_max: 38.0
- Ni_unique_n: 19
- Ni_steps: 1.0
- Cr_min: 10.0
- Cr_max: 25.0
- Cr_unique_n: 16
- Cr_steps: 1.0
- Al_min: 0.0
- Al_max: 10.0
- Al_unique_n: 9
- Al_steps: 1.0;3.0
- Ti_min: 0.0
- Ti_max: 8.0
- Ti_unique_n: 9
- Ti_steps: 1.0

## 版本风险
`candidate_space.yaml` 包含 `required_baselines` 的 C0 legacy baseline，并且 dilution substrate 为 `AlSi10Mg`。当前用户主线为 316L laser cladding validation route，因此这些字段不能直接作为当前 316L Methods 3.3/3.4 的实验路线 claim。
