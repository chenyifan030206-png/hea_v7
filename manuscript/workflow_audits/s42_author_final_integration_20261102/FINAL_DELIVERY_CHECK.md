# Post-publication delivery verification |2026-11-02

Implementation commit `73cad700f8ef4ef07105d68c0c0a8e15437f4299`; Draft PR `https://github.com/chenyifan030206-png/hea_v7/pull/28`, base `codex/s42-author-locked-handoff-20261102`. No PR merged. A subsequent audit-only commit adds this verification; manuscript/PDF content is unchanged.

Actual PDF20 pages,56981087 bytes. Downloaded the GitHub LFS object again and matched SHA256 `924c3b530c330131aa8ef82efbf04c7bd63a7069d3a70845ecdc913454d67575` against formal local PDF. Confirmed uploaded S4.2 matches local approved subsection; remote non4.2 prefix/suffix and bibliography remain identical to parent. Local non4.2 Results bytes and1489 protected artifacts unchanged. Original checkout HEAD/index unchanged.

IMPORTANT reproducibility limitation: local S4.1's pre-existing phrase `不同颜色代表不同的预测任务` differs from parent's `不同颜色区分对应的预测任务`. Remote non4.2 source is deliberately not overwritten. Four other substantive protected dependency differences are Fig1 PNG/caption, Fig2 PNG and Fig7 PNG; no such file was modified/uploaded. Therefore actual LOCAL PDF is verified, but a remote checkout is not claimed byte-equivalent or identically rebuildable. SOURCE_DIFF.patch is exact local task diff; PUBLICATION_SCOPE_NOTICE.md explains transport scope.

CI for implementation commit: Literature integration checks FAILED, completed. URL: https://github.com/chenyifan030206-png/hea_v7/actions/runs/41458260753 . Job125320409980 fails in historical `ch1_3_literature_expansion_execution_20261029/validate_integration.py`, line9, whole-file SHA assertion for Results.tex. Current authorized S4.2 edit naturally differs from that old hash. No modification of historical integrity tables/workflow was authorized or made. CI_JOB_125320409980.log is the actual runner log. This is distinct from successful real XeLaTeX/BibTeX compile; never report green CI.

First normal source push failed curl65 seek callback; normal retry with per-command http.postBuffer268435456 and HTTP/1.1 succeeded. No force, reset, merge, rebase, clean or global Git config edits.

Scientific pending items remain: macro .752 skips unknown label, all-nine .71349; eight prevalence disagreements; Fig5 protocol-layer mixing/FS0 featurecount inconsistency; UTS rounded-baseline delta;11 inherited descending groups outside4.2. Source/BibTeX identities not silently corrected and no new citations. Numeric/citation/protection details are in the accompanying CSVs and reports. No claim of final scientific clearance.
