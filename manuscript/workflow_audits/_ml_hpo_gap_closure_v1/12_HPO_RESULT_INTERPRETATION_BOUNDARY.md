# HPO result interpretation boundary

## HPO can support
- hyperparameter audit
- model robustness under a derived CV protocol
- possible performance improvement or stability under derived protocol
- SI reproducibility support

## HPO cannot support
- replacing frozen final innovation branch
- changing CAND ranking
- proving coating performance
- proving mechanism
- claiming global optimum

## If HPO improves
- safe wording: derived HPO suggests that the selected model family remains tunable / robust under an independent derived CV audit.

## If HPO does not improve
- safe wording: derived HPO does not show a clear protocol-comparable advantage over the frozen configuration and therefore supports retaining the frozen mainline.

## Protocol warning
- Baseline sealed_metric and HPO CV metric are marked `derived_not_same_protocol`; comparison must be cautious.
