# Future ML audit checklist

## Mandatory order

- [ ] 先做 branch lineage：final seal 来自哪个 branch？
- [ ] 确认 version/seal relationship：final、v2、derived audit、legacy 分开。
- [ ] 读取 final seal model composition。
- [ ] 读取 branch benchmark artifacts。
- [ ] 读取 branch tuning artifacts。
- [ ] 读取 tuning spaces。
- [ ] 读取 branch scripts。
- [ ] 区分 metric evidence 与 hyperparameter preservation。
- [ ] 区分 original branch tuning 与 later derived HPO。
- [ ] 检查 final seal 是否实际使用该 branch 的 model-feature combinations。
- [ ] 检查 protected path timestamps 或至少记录未修改。

## Benchmark artifacts

- [ ] `03_full_benchmark_results.csv`
- [ ] `05_selected_feature_subsets.csv`
- [ ] `05_selected_models.csv` if present
- [ ] performance synthesis / final model composition

## Tuning artifacts

- [ ] `04_tuning_results.csv`
- [ ] `04_tuning_spaces.yaml`
- [ ] `04_tuning_summary.md`
- [ ] script block producing tuning results
- [ ] row-level params columns if present
- [ ] candidate index to params mapping if present

## Search-space and method

- [ ] grid / random / Bayesian / custom / controlled proxy
- [ ] model families tuned
- [ ] tuning budget
- [ ] CV folds and seeds
- [ ] tuning metric
- [ ] whether feature selection and tuning were separated
- [ ] whether candidate ranking / Track B / OOD / deployment outputs were excluded

## Final seal usage

- [ ] each final task found in branch benchmark
- [ ] each final task found in branch tuning
- [ ] final params preserved yes/no
- [ ] final params source
- [ ] safe claim boundary

## Derived audit separation

- [ ] derived HPO is not original tuning
- [ ] derived HPO cannot refreeze mainline
- [ ] derived HPO cannot alter CAND ranking
- [ ] derived HPO can support SI robustness only if labelled as derived

