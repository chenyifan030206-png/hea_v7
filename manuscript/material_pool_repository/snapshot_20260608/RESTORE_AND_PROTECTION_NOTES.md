# Restore and Protection Notes

**Snapshot:** 2026-06-08

## Protected artifacts (NEVER modified)

- Frozen model pipelines: `models/feature_optimized_mainline_v2_refreeze_completion/*.joblib` (6 files)
- Feature selection outputs: `reports/feature_optimized_mainline_v2/05_selected_feature_subsets.csv`
- Candidate predictions: `reports/feature_optimized_mainline_v2_refreeze_completion/`
- T1–T5 scores: frozen in candidate scoring pipeline
- Pareto ranks: frozen in candidate prioritization
- Reference profiles: frozen in scalarization pipeline
- VC compositions: 7 validation compositions
- Experimental raw data: NOT PRESENT

## Restore commands

If cleanup moves files to `manuscript/trash/cleanup_20260608/`, restore with:
```bash
cp -r manuscript/trash/cleanup_20260608/* manuscript/
```

## Build protection

- Main build verified before any file move
- Post-move build must pass before cleanup is considered complete
- If build fails, immediately restore from trash

## Modification log for this snapshot

- No frozen artifacts modified
- No files deleted (cleanup is dry-run only)
- Registry files are new additions only
