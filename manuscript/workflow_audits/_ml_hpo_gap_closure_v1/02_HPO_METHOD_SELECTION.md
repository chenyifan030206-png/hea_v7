# HPO method selection

- Method used: Optuna TPESampler.
- Pruner: not used; sklearn ensemble CV does not expose meaningful per-iteration intermediate reporting in this controlled audit.
- Ray Tune: not used because it was not approved and is unnecessary for modest derived audit.
- FLAML: not used as main method because this is a controlled HPO audit around existing final model families, not AutoML model search.
- Status: derived audit only, not mainline refit, not candidate screening, not frozen final branch replacement.
- Budget: 12 trials per runnable task to keep runtime reasonable; this is below the default 50-trial recommendation and is recorded as runtime-controlled derived audit.
