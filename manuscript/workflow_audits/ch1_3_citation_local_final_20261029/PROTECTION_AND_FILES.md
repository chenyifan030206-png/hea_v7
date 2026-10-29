# Files and protection

Actual scientific-source edit this round: `manuscript/latex/bib/references.bib`, one Cantor volume-range encoding field. No entries added/deleted; no title/author/DOI or scientific prose changed. Administrative edit: `manuscript/PROJECT_HANDOFF_LOG.md`. Fresh formal `main_elsevier.pdf` and normal compilation auxiliaries updated. All other new files are this task's audit material and isolated tooling.

All source sections01-05, main entry, figure/table wrappers and styles remain byte-identical to the recoverable backup. In particular S3.4/S3.5/S4.1 are unchanged.734 protected files checked, zero unauthorized changes. No model training, model/SHAP load-and-fit, candidate screening, rescoring, ranking/profile/VC change, figure redrawing or raw experiment modification occurred. A-D compositions and actual experiment parameters unchanged.

Backups:27 source/PDF files under `.local_backup/`, each hash verified against `RECOVERABLE_BACKUP_MANIFEST.csv`. Original dirty worktree/index is never used for a blanket commit; existing large D entries are not staged or reversed. The integration uses an isolated local Git object store and a new branch, with normal non-force push. Only explicitly scoped BibTeX/log/PDF/audit files are committed. No snapshot override, merge, rebase, reset, clean, credential publication or automatic PR merge.
