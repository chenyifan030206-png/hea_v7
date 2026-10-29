# Controlled source changes

## Version precedence

The remote handoff is `3276de4fd5a7ad64cad0e451e6e121c803904ce0`. PR8 (`3e94842e967cd1ff7db16c40cdf64fadb50e9e0e`) and PR9 (`b11deb63e2c14f86e080e32b927300a7f5a302c5`) were read, not merged. Their chapters are older than the formal Windows P04–P08 sources. Remote/formal baseline differences are separately stored; the task-only patch is `FORMAL_SOURCE_DIFF.patch`. Publication uses a separately identified pre-existing-formal-source alignment commit followed by this audit's integration commit, so old remote paragraphs cannot overwrite the approved local text.

He2016's correct DOI, Wen/Gong author identities, Li2023's UTS rather than2.2GPa YS distinction, and the current A–D/non-precipitation experimental narrative are preserved. The unused false Xu2022 entry is quarantined rather than reviving its Inconel DOI. Wu2022's independently registered identity remains in the corpus; its old remote-only sentence is not reinstated. The formal bibliography already has only one Zhang2008 DOI entry, used in protected Section4; no false duplicate-removal patch is made. PR9's correct Giles identity is used. Its later Zhao review substitution is not forced onto the newer approved formal3.1; Alvi's directly relevant original heterotopic-data study is retained with the same reference number.

## Task edits

|Location|Change|Evidence and reason|
|---|---|---|
|Introduction paragraph2|Chemical-heterogeneity reviews replaced by Li2019 and Chen2024 original research|Atomistic LCO pathways distinguished from experimentally observed chemical/microstructural heterogeneity; no A–D mechanism transferred|
|Introduction paragraph3|Joseph named example uses Joseph2022 alone|Specific Al/Ti window/yield study; full-text gate explicitly remains pending|
|Introduction paragraph4|Primary Chao2017/Liu2023 sources; later Kaspar example replaced by distinct Chao example|Actual alloy/process/state and FCC/BCC labels checked; no invented B2 identification; removal of unsupported small-HAZ generalization|
|Introduction paragraph5|“7次实验” becomes “7轮实验迭代”|Wen pp110/115–116: seven loops and42 synthesized alloys overall; project data unchanged|
|Section2 paragraph1|Schultz added for applicability-domain boundary; later Wen→Giles; Solomou→Gao|Separate direct sources for AD, single-target high-temperature YS optimization and multiobjective HEA screening; no importation of their bounds or weights|
|Section3.2 paragraph1|One laser-clad phase-descriptor example added|Liu2025 pp2–3 explicitly includes dilution and carbon equivalent as features|
|Section3.2 feature-selection rationale|Zhang2020 broad methodological citation added|Publisher abstract supports rational descriptor/model selection, not this project's exact counts|
|BibTeX|Five cited additions; Rao author repair; four unused wrong-DOI quarantines|`BIBTEX_CHANGELOG.csv`, original entries preserved, no global reorder, `.bbl` never manually edited|

## Citation decisions

Necessary repeats are allowed: Alvi supports the data context in Sections2/3.1; Joseph and Kaspar provide broader phase-selection context and the named specific studies; Chao supports process feasibility and a distinct named processing example. These are not duplicate bibliography entries. The same DOI retains its original BibTeX key and one compiled number. Each parallel citation group is numerically ascending. The previous zero-repeat V2 copy is not integrated.

The full active LaTeX dependency graph contains60 citation keys; Chapters1–3 contain33 unique keys in29 groups (37 key occurrences). Actual numbers are in `FINAL_REFERENCE_NUMBERS.csv`, not inherited from Excel or PR9.

## Exclusions and protection

Four unused mismatches: Ling2017 DOI resolves to “Materials under pressure”; Xu2022 to ultrasonic-assisted Inconel625 WAAM; Zhao2019 to hydrogen-microalloyed metallic glass; HEAPhaseRF_DNN2024 to EuMn2Bi2 topological states. None is used by active sections/figures/tables/SI. Their original records remain quarantined for provenance, not repurposed.

All changes preserve Section3.1/3.3/3.4/3.5 and Sections4/5 byte content, model files, raw data, scores, ranks, A–D compositions and figure bytes. Remote figure binaries equal the formal figure binaries; wrapper differences are separately checked for line endings. No full publisher PDFs or extracted commercial text are uploaded.

## Remaining evidence gates

See `REJECTED_AND_UNRESOLVED.csv`: Joseph2022 and Li2023 numerical/state-specific statements need published full-text checks; Cantor's identity is confirmed but full text remains unavailable; the compound dilution/remelting/stress/defect claim retains broad reviews pending narrower primary evidence; incomplete Gao2025 and inactive uncertain entries remain unresolved. OpenAlex/Semantic Scholar429 limits mean the forward graph is bounded, not exhaustive. The 596 graph-neighbor DOI strings are discovery leads, not596 newly verified papers.
