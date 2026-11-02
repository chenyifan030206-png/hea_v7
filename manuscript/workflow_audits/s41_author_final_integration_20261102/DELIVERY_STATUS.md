# Actual GitHub delivery and unresolved gates

Draft PR: https://github.com/chenyifan030206-png/hea_v7/pull/25

Implementation commit: bf70087f98b4a2f96abad0b67beb86099870c308, child of PR24 b3725bdc0ce480794df2e5142f9b196365d9dae8. Final audit-only follow-up commit is reported by the PR branch; scientific source and PDF remain the implementation bytes.

Actual local PDF was uploaded through Git LFS and independently downloaded again from GitHub storage:56988921 bytes,23 pages, SHA2564331d919894936450068415eb0d8e288702686870f9b54b95de90e771d93901d. Remote S4.1 source and BibTeX match formal local files byte-for-byte. All earlier PR18/22/23/24 and new25 were verified open, Draft and unmerged. Local master HEAD and staging index remain unchanged.

CI has NOT passed. The actual initial run https://github.com/chenyifan030206-png/hea_v7/actions/runs/41439902742 failed at `Check citations, dependencies and protected source hashes`, job125258848479. Its exact failure:

```
File "manuscript/workflow_audits/ch1_3_literature_expansion_execution_20261029/validate_integration.py", line9, in check
    assert hashlib.sha256(data).hexdigest()==r['sha256'],r['path']
AssertionError: manuscript/latex/sections/04_results_discussion.tex
```

This inherited whole-file baseline predates the author-approved Results edits. The actual new task verifies the protected Results4.2–4.7 suffix byte-for-byte and1491 file hashes against the latest local intake, rather than falsely claiming the entire Results file is unchanged. Historical audit hashes/workflows were not altered to turn CI green. See REMOTE_DELIVERY_VERIFICATION.json for the real run state and final PR for any subsequent run.

Source reproduction limitation:13 exact-byte dependency differences from the older PR24 tree reduce to8 line-ending-only differences and5 substantive pre-existing protected dependencies: Fig1 PNG, Fig1 caption wrapper, Fig2 PNG, Fig4 PNG and Fig7 PNG. They were already in the formal local manuscript at intake, used in this actual local build and left unchanged locally; they were not synchronized over protected remote image paths. The uploaded PDF is real, but a fresh checkout of the older remote dependencies is not guaranteed to reproduce its graphics. LOCAL_REMOTE_DEPENDENCY_ALIGNMENT.csv records all paths/hashes and classifications.

Scientific author decisions remain open: closing comparative interpretability claim, phase-source system scope, exact-vector versus canonical composition identity, Figure4a generator provenance, two full-text access gaps and official JAC2025 JIF. Author-approved original text retained.

Layout remains open: first Figure4 referencephysical10; Figure4physical18, Figure5physical19, Figure6physical20. Full content visible but delayed float queue and sparse pages require a separately approved wrapper adjustment; not layout-cleared. Table3/4 remainphysical9. Warnings and screenshots are preserved.
