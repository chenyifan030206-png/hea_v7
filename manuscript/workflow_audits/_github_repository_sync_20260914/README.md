# GitHub Repository Sync Audit

Date: 2026-09-14

## Objective

Publish the current HEA_v7 workspace snapshot to `https://github.com/chenyifan030206-png/hea_v7.git` while preventing local environments, generated bulk outputs, build copies, and unsuitable large binaries from entering Git history.

## Files read

- `AGENTS.md`
- `manuscript/PROJECT_HANDOFF_LOG.md`
- `manuscript/latex/sections/01_introduction.tex`
- `manuscript/latex/planning/final_manuscript_framework_vc_mainline.md`
- `manuscript/latex/planning/final_section_title_map_vc_mainline.md`
- `manuscript/latex/planning/final_figure_table_plan_vc_mainline.md`
- `manuscript/latex/drafts/_writing_training/HEA_V7_TOP_JOURNAL_WRITING_RULEBOOK.md`
- `manuscript/workflow_audits/github_sync_recovery_20260615/GITHUB_SYNC_RECOVERY_REPORT.md`
- `manuscript/workflow_audits/github_sync_recovery_20260615/PUBLISH_LOCAL_MASTER_REPORT.md`
- `.gitignore`

## Files modified for repository management

- `.gitignore`
- `.gitattributes`
- `manuscript/PROJECT_HANDOFF_LOG.md`
- this audit README

No manuscript scientific prose, source data, model object, candidate artifact, ranking, SHAP artifact, figure content, or experimental source file was edited by this task.

## Upload policy

- Track the current manuscript and source-code snapshot.
- Track `manuscript/latex/main_elsevier.pdf` with Git LFS.
- Keep rendered publication assets under normal Git unless they exceed the platform limit.
- Exclude local virtual environments, root-level `data/`, `dataset/`, `outputs/`, `reports/`, `paper_package/`, model binaries, archives, PSD working files, LaTeX intermediates, local build copies, and external-skill staging material.
- Preserve excluded files on local disk; exclusion changes Git tracking only.

GitHub documentation used for repository limits:

- https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github
- https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-git-large-file-storage

## Source data used

No scientific source data, metrics, candidate scores, citations, or experimental quantities were read or transformed. Repository status, object sizes, and GitHub's official file-limit documentation were used only for publication control.

## Assumptions and claim boundaries

- The current working-tree snapshot is the content the user intends to publish.
- Existing user edits and deletions are preserved as found.
- This synchronization does not validate or change any scientific claim.
- Ignored bulk data and model outputs are intentionally not represented as published repository content.

## Checks and result

- Git LFS availability: PASS (`git-lfs/3.7.1`).
- Remote URL: PASS (`origin` points to the requested repository).
- Branch recovery: PASS (detached worktree placed on `sync/current-workspace-20260914`).
- Final staged-path, secret-pattern, large-object, LFS, and remote verification: pending completion.

## Protected-artifact confirmation

Protected scientific artifacts were not modified. Local excluded files were not deleted. No model training, candidate screening, ranking overwrite, source-data rewrite, or manuscript-claim edit was performed.
