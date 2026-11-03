# Actual GitHub CI status

The inherited `Literature integration checks / provenance-and-citations` job failed, not passed. Workflow is an older chapter1-3 integration check automatically triggered by any manuscript/latex path, including newly added exp originals. This task changes no inherited TeX/BibTeX/figure/model file or old validation policy. All old remote blobs match pinnedPR31 exactly. Do not modify scientific source or weaken historical hash assertions to make an unrelated job green.

Actual first-error excerpts follow. Full actual job log is retained. GitHub auth was sent only to api.github.com with redirects disabled; redirected log download used a separate unauthenticated session. No signed redirect URL or credentials retained.

```text
2026-11-03T10:19:39.6685482Z ##[group]Run python manuscript/workflow_audits/ch1_3_literature_expansion_execution_20261029/validate_integration.py
2026-11-03T10:19:39.6686569Z [36;1mpython manuscript/workflow_audits/ch1_3_literature_expansion_execution_20261029/validate_integration.py[0m
2026-11-03T10:19:40.1287417Z Traceback (most recent call last):
2026-11-03T10:19:40.1295440Z   File "/home/runner/work/hea_v7/hea_v7/manuscript/workflow_audits/ch1_3_literature_expansion_execution_20261029/validate_integration.py", line 39, in <module>
2026-11-03T10:19:40.1297613Z   File "/home/runner/work/hea_v7/hea_v7/manuscript/workflow_audits/ch1_3_literature_expansion_execution_20261029/validate_integration.py", line 9, in check
2026-11-03T10:19:40.1303501Z AssertionError: manuscript/latex/sections/04_results_discussion.tex
```

CI_INHERITED_PROTECTED_HASH_COMPARISON.csv verifies the old expected normalized hash already differs at pinnedPR31, and the current remote blob is exactly the pinnedPR31 blob. This is not a new source-file alteration. No workflow or expectation JSON edited.
