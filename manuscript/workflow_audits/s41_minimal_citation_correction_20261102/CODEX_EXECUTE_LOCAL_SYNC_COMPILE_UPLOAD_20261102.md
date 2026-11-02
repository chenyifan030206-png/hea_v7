# Codex execution: synchronize reviewed Section 4.1, compile formal PDF, upload
Date: 2026-11-02
Repository: chenyifan030206-png/hea_v7
Author's local formal root: C:\Users\user\Desktop\科研小论文\hea_v7\manuscript
Reviewed GitHub baseline: Draft PR #18, branch fix/s41-minimal-citations-20261102.
Allowed active sources: manuscript/latex/sections/04_results_discussion.tex (subsection 4.1 ONLY); manuscript/latex/bib/references.bib (TWO additions ONLY).
Goal: actually organize/verify references, apply small changes to the latest local formal file, build and visibly inspect the PDF, push an independent Draft PR. No other manuscript writing.

## Read before edits
- AGENTS.md and newest manuscript/PROJECT_HANDOFF_LOG.md; relevant literature-writing and Results/Discussion Skills. Most recent author-approved A–D experimental mainline overrules inconsistent historical entries, including unsupported coherent nanoprecipitation.
- PR #18 actual patch, and manuscript/workflow_audits/s41_minimal_citation_correction_20261102/AUDIT_AND_MINIMAL_CHANGELOG.md plus CODEX_LOCAL_BUILD_QA.md.
- PR #17 source audit and citation details under manuscript/workflow_audits/s41_citation_evidence_review_20261029/.
- Prior successful real Windows build: manuscript/workflow_audits/ch1_3_citation_local_final_20261029/{README.md,BUILD_AND_LAYOUT_QA.md}.
- Latest REAL local formal main_elsevier.tex, local bibliography and Section4.1, and 4.2–4.7 boundaries. Do not use snapshot/ or an older review branch as formal source.

## Phase A — safety and exact reconciliation
1. In the local formal root inspect pwd, git status --short, branch, HEAD, uncommitted changes, remote and Git LFS status. Make separate dated, restorable backups of local 04_results_discussion.tex, references.bib, main_elsevier.tex, Figure4 wrapper, latest PDF and active dependencies. Record SHA-256. Do not add backups or local credentials to Git.
2. Fetch remote PR18 and compare its two source files with current LOCAL formal files. Do NOT overwrite the latest local formal text wholesale. If the approved changes have already been applied, record ALREADY_APPLIED and do nothing twice.
3. Create a clean, isolated integration branch/worktree while preserving dirty local work. No reset --hard, clean -fd, forced checkout, unsafe pull/merge/rebase, or blanket stage-all. Child Draft PR should be stacked on PR18, unless a newer verified formal source requires a controlled rebase with an explicit no-rollback diff.

## Phase B — verify and organize six source references before insertion
Check six real DOI records, exact authors/title/journal/year/volume/article number, first-three-chapter exclusion, claim support and named official 2025 JIF proof:
1. SmallDataMaterialsML2023 : 10.1038/s41524-023-01000-z — small-data MATERIALS review, one deliberate review exception.
2. Borg2020_MPEAPropertiesPhases : 10.1038/s41597-020-00768-9 — Scientific Data original MPEA multi-source property/phase dataset, prior L3.
3. CompositionHardnessHEA2023 : 10.1016/j.jallcom.2023.171735 — original HEA hardness regression/classification (official 2025 JIF evidence still PENDING unless official document obtained).
4. Zhang2025_ElementalNumericHEA : 10.1038/s41524-025-01560-2 — original npj elemental descriptor / phase & hardness research, prior L3.
5. He2025_BCCFCC_RHEA : 10.1038/s41524-025-01597-3 — npj BCC/FCC dual-phase and phase classification, prior L3.
6. Zhao2024DescriptorPhaseMap : 10.1039/D3TA06402F — J Mater Chem A interpretable phase descriptor research, prior L2 abstract.

Use publisher original pages and saved PR14/17 audits. None of these papers proves our measured dataset sizes, our Fig4 chord counts, our individual YS/UTS/EL predictive performance, or that A–D contains nanoscale B2/L12. Distinguish those claims explicitly.
Use official journal-year-specific Clarivate JIF; mark unavailable JIF_2025_OFFICIAL_PENDING, NEVER invent a passing metric. For 2023 Li paper, if strict all-cited journals >=6 gate remains unverified, present that gap without unrelated source substitution.
Check normalized DOIs across current BibTeX and actual latest Ch1–3 (expected 34 distinct used). No overlap with Ch1–3 and no repeated DOI in references.bib.
CRITICAL: He2025_BCCFCC_RHEA and Zhao2024DescriptorPhaseMap already exist in the live BibTeX under THESE keys. Do not copy proposed duplicate keys from earlier audit aliases. Only Borg2020_MPEAPropertiesPhases and Zhang2025_ElementalNumericHEA are new entries; append them only if currently absent. Never delete original Alvi/Liu/Guo/Wu/Oñate entries merely because 4.1 no longer cites them; they may be used elsewhere.

## Phase C — write exactly the reviewed 4.1 into the newest local formal source
Apply three citation group swaps strictly within subsection 4.1; these are the source-verified PR18 edits:
- Paragraph 1 OLD \cite{SmallDataMaterialsML2023,Alvi2025_UncertaintyAwareHEA}
  NEW \cite{SmallDataMaterialsML2023,Borg2020_MPEAPropertiesPhases}
- Paragraph 3 OLD \cite{CompositionHardnessHEA2023,Liu2025_MLCladdingStrengthDuctility}
  NEW \cite{CompositionHardnessHEA2023,Zhang2025_ElementalNumericHEA}
- Paragraph 4 OLD \cite{Guo2025MLPhaseFramework,Wu2025GANPhasePrediction,B2AnalyticalParameterHEA2025}
  NEW \cite{He2025_BCCFCC_RHEA,Zhao2024DescriptorPhaseMap}

Apply two minimal, evidence-required wording adjustments ONLY if not already present:
- At EL 27.5% threshold, "具有较充分的样本密度" => "仍有样本分布" (13 of 617 within ±1 percentage point in earlier source audit: adequate density was NOT established).
- Replace "充分发挥多目标任务学习的优势" with "为后续多目标筛选提供依据" because six surrogates trained separately do not establish a jointly trained multi-task learner.

Otherwise preserve all five approved paragraphs verbatim: scientific order, all numeric claims, phase labels, Figure4 \input and \label, and the transition sentence. Do not add literature-driven new interpretations, mechanisms, or dense over-citation. Do not alter any 4.2–4.7, 3.4/3.5, A–D samples, experimental metrics, model outputs, plots or figures. Figure4a plotting-membership error is a separate unresolved issue; do not silently redraw the figure.
If a local line already equals the desired final form, report ALREADY_APPLIED; do not replace twice. When local author-approved science differs from old PR18, preserve newer science and flag a line-specific inconsistency before any wider rewrite.

## Phase D — static gate before compiling
- Produce tiny baseline diff and verify 3 cite-group substitutions, 2 short wording changes, and 2 BibTeX entries (or fewer where already applied); NO reflow of unrelated paragraphs.
- Verify full 4.2–4.7, Section1–3 and all other protected files identical to latest local formal baseline. Figure4 wrapper exactly once; no duplicate Fig references.
- Verify six cite keys exist in current BibTeX; six distinct normalized DOIs; no Ch1–3 DOI overlap; global duplicate DOI/key count zero.
- Preserve current BibTeX ordering and original line ending style. Bibliography style and numeric citation commands unchanged. Never write bracket numbers manually.

## Phase E — actual serial XeLaTeX/BibTeX full build and visual QA
In C:\Users\user\Desktop\科研小论文\hea_v7\manuscript\latex execute project-proven recipe:

    latexmk -g -xelatex -interaction=nonstopmode -file-line-error -halt-on-error main_elsevier.tex

If latexmk unavailable, use serial xelatex / bibtex / xelatex / xelatex for main_elsevier (record each actual command and exit status). Force genuinely fresh BibTeX and XeLaTeX output after all edits; no copied old PDF, separate jobname, manual .bbl fabrication or concurrent TeX builds.
Capture exact generated main_elsevier.pdf path, file size, mtime and SHA-256; keep actual full .log, .aux, .blg, .bbl. Compute all six *printed PDF citation numbers* from final aux/bbl and visually verify 4.1 groups ascending and first-use order. Check errors, undefined citations, duplicate labels, BibTeX warnings, missing glyphs and overfull boxes, and compare remaining warnings with actual local prebuild baseline (PR12 report had 20 underfull hbox, 2 overfull vbox, but don't assume current unchanged).
Render every page; visually check Chinese display, Section4.1 paragraph continuity, Fig4 a/b/c full-width plot/legend/caption (historically physical p11), adjacent Fig5/6, Tables3/4 and bibliography. Page count need not mechanically remain 20 if proper typesetting changes. Avoid \vspace negative layout hacks or image shrinking to force page number.
PDF/LFS: check actual project Git LFS tracking and existing PDF publish workflow. Upload the genuinely built 70MB-class PDF through approved Git LFS/pointer and verify remote pointer and resolved bytes are accessible. Never commit oversized raw binary outside LFS.

## Phase F — audit and push, no merge
Create run folder manuscript/workflow_audits/s41_local_final_build_20261102/ containing:
- README.md with local baseline SHA, author-approved scope and actual source changes;
- DOI_CLAIM_JIF_AUDIT.csv for six references; include exact claim supported, official year-based JIF status and links;
- CITATION_OLD_NEW_PRINTED_NUMBERS.csv (original local PDF actual numbers versus new actual PDF numbers, never prediction);
- AUTHOR_BASELINE_DIFF.patch, PROTECTED_HASHES.csv and Git status;
- BUILD_EXIT.json, full console/.log/.blg, warnings before/after;
- PDF_VISUAL_QA.md with actual page numbers of S4.1, Figure4, Fig5/6, Tables3/4 and bibliography; share page images/contact sheets where appropriate;
- UNRESOLVED_GATES.md noting Fig4a membership bug, Li2023 journal JIF if not documented, external citation scope vs internal values.

Commit ONLY intended source+PDF+audit files to new child Draft PR (base fix/s41-minimal-citations-20261102), push automatically. If source already appears in parent branch, only PDF+audits may differ. Run/inspect real GitHub CI; report SUCCESS only if completed successfully. Do not merge PR#12–18 or any other branches. Provide final PR link, commit SHA, published PDF path, actual page count, total printed references, all six actual 4.1 reference numbers, warnings, protections, and remaining evidence blockers. Do the work now, do not only return a plan.
