# A-D experimental provenance reconciliation

Date2026-11-03. Parent PR31 pinned at`bf368c4349c05ac426566841220d8dc249baa5f6`. This task reconciles experimental file completeness and specimen provenance only; no manuscript editing, build, models, screening, SHAP calculation or new experiment.

## What was actually resolved

- Local349 versus pinned remote258;147 local-only /56remote-only /202shared paths, exactly reproducing the reported path counts.
-184 sharedpaths byte-identical;18 newline-only differences, includingGBK legacyCSV andANSI-RTF masquerading as.doc. Raw and normalized hashes retained; no original rewritten. No same-path scientific-content conflict.
-Local-only content categories:58 byte-identical remote aliases,5 newline-equivalent aliases,84 distinct content items. Remote-only:50 identical aliases,5 newline-equivalent aliases,1distinctG1nonA-D field. No remote path removed.
- Additively publish98 original evidence paths (193,454,511 bytes), including51 priority paths. Preserve parent blobs. No uploaded original>=50MiB; no newLFS required. Two archives'35members all have byte-identical extracted counterparts.46derived files deferred;1Office lock excluded. See per-file decision manifest.
- RecoverA20 andB10 validHV0.2points plus5preexistingBedge-excluded points. A20mean378.935,SD8.324236965; B10mean472.6,SD3.186778241. Do not relabel A20 as fixed10. C/D original10points/SD still unlocated, not estimated.
- Full A-D source/family/position/coupon table and original-pixel candidates; exact physical specimen chain remains incomplete. NominalVC/family mapping is preserved, not evidence of identical coupons across dates.
- Reuse PR31 graded papers for one-to-one model/experiment/mechanism indexing; L1/L2 kept outside verified-fulltext mechanism index. No external mechanism treated as observedA-D causality.

## Read and source data

All six specifically requestedPR31files read in full and Gitblob-verified (pr31_intake/). Read current projectAGENTS/handoff/planning/writing rules, citation-evidence and scientific-visualization rules; latest handoff overrides obsolete coherent-precipitation assumptions. Local and remote manifests, nativeDOCX/PDF/XLSX/PPT/archive content, existingHVregisters, originalSEM/EDS/XRD/tensile files, PR31Fig7/literature registries used. SOURCE_TRACE_MAP.csv records exact paths/hashes.

## Main outputs

`BIDIRECTIONAL_RECONCILIATION.csv`, raw/normalized manifests, archive reconciliation, per-file sync decisions;`AD_COMPLETE_TRACEABILITY.csv`, source links, alias-collision ledger, native report identities; recovered valid/excludedHVpoint tables;`CANDIDATE_PANEL_GROUPS.md` and`review_candidates/INDEX.html` with unchanged fields;`ONE_TO_ONE_MODEL_EXPERIMENT_MECHANISM_INDEX.csv`;`PENDING_DECISION_LEDGER.csv`; BC perturbation review; protection hashes.

## Stop condition and assumptions

Do not claim full A-D physical coupon registration, verified C/D SD or a uniquely established damage mechanism. No source file is invented, overwritten or rejected because its value is inconvenient. All experiments treated as completed; unresolved issues are provenance/interpretation of existing material, not instructions to repeat experiments. User/independent author review required before4.3-4.5writeback. DraftPR only; no merge.

## Work logging

All new results and handoff/status records stay here; original manuscript/handoff/registry remain hash-protected. `TASK_HANDOFF.md` is the scoped audit-local work log. No formalTeX/BibTeX/PDF writes or compilation.

## Supplemental native-container review

The sole byte-distinct remote-onlyG1TIFF has identical decoded full raster and palette to the local canonical copy; retain both containers and do not count it as an independent scientific field. Read-only BytesIO decoding also recovered both previously unviewable A/B original stitches. Lossless review PNGs retain complete native grayscale arrays; no original repair/resave. SeeG1_REMOTE_ONLY_VERSION_REVIEW.md andSTITCHED_NATIVE_DECODE_RECOVERY.md. The17th uniqueEDSreport, SeptemberD1 point spectrum, is registered in ALL_NATIVE_DOCX_TEXT_RECHECK/EDS_ALL_NATIVE_REPORT_REGISTRATION with bothWt%/At%; it is not a C/Dhardness record. Prior16report assumption is not treated as complete.

## Actual inherited CI warning

The existing literature-integrationCI failed at its historical expected hash for04_results_discussion.tex. CI_INHERITED_PROTECTED_HASH_COMPARISON.csv proves pinnedPR31 already differs from that old expectation, while current remote blob equals pinnedPR31 exactly. No manuscript/workflow/hash policy modified to suppress the failure. Actual joblog, status and first-error triage supplied. Local task-specific provenance/pixel/hash checks pass; inheritedCI must not be reported as green.
