from audit44 import *
from sources44 import DOIS,slug
import shutil
def run():
    pool=ROOT/PREFIX
    write(OUT/'README.md',f'''# S4.4 literature expansion and scientific audit — 2026-11-09

Research-only continuation of PR42 at {PIN}. Local formal authoring root was inspected, not replaced by the older branch sources. Publication uses the exact requested branch in an isolated Git object/index store because the original master worktree is dirty. No switch, reset, merge, rebase, build, model fit, score calculation, or candidate-screening run.

## Scope and results
Seven original entries independently rechecked; seven additive pool rows, total14. Seven full-text-level claim checks, five abstract-level checks and two partial-text checks (see individual gates); all14 DOI identities reconciled with publisher-deposited Crossref metadata. Six of the seven additional pool DOIs are absent from the local118-entry bibliography. Gao2024 is a previously cited source, not a new reference. No citations promoted.

## Files read
RULES_READ.csv; all original six pool files; current local Introduction, Sections2–5, full BibTeX; pinned branch sections/BibTeX; candidate source/config, frozen full ranking, seven-VC role table, coordinate CSV, Fig8 generator/build note, latest actual Fig8/Fig9 PNGs, wrappers and existing formal PDF physical page16; SOURCE_TRACE_MAP.csv and scientific sources in CODEX_REFERENCE_DOI_AUDIT.csv.

## Changes
Append7 rows/cards to the existing pool; preserve original7 rows and original claims as intake history, superseded only by dated audit verdicts. Add required Codex reports, reproducible read-only scripts, metadata/evidence/source records, lossless remote-only bibliography marker-removal proposal, hashes and paragraph cards. Append separate task records to local and branch handoff/index without replacing their histories.

## Boundaries
Current A–D anchors prevail over stale historical mechanism assumptions. No numerical literature result establishes project T1–T5 or experimental mechanisms. No source CSV, figure, formal TeX/BibTeX/PDF, experiment or model changed. No full text or credential cache uploaded. This round does not claim a new compilation; existing PDF is stale relative to newly supplied A–D images.

Stop at independent scientific review. No draft prose promotion and no PR merge.
''')
    write(OUT/'CODEX_CLAIM_SUPPORT_REPORT.md','''# Claim support audit

Read ALL_PAPER_CARDS.md and CODEX_REFERENCE_DOI_AUDIT.csv for every original and added entry. Identity checks do not establish scientific support. Full-text status refers to inspected main-paper methods/results/captions, not merely a DOI or secondary report. Supplementary-only details are not promoted.

## Corrections to initial pool
- Wen2025: six loops/24 compositions and clustering are supported by main text Sec2/3.3, Fig3. Ductility is room-temperature **compression fracture strain**, not tensile EL. Sec3.2 gives cylindrical specimens and compression conditions. Preserve this distinction even in a broad example.
- Khatamsaz2023: computational Mo–Nb–Ti–V–W, 3 objectives/5 constraints, 21 Pareto candidates; not 21 experimentally fabricated alloys. Fig4/Table2 support composition-dependent tradeoffs, not project VC values.
- Aitchison1982: Crossref/Wiley main-article pages139–160; 139–177 is the historically cited with-discussion pagination (also used in Greenacre's reference2). A publisher-consistent metadata proposal is reasonable, but the wider range is not evidence of a false paper. Full text not verified this round.
- Greenacre2021 is a methods review, retained as an explicitly identified exception, not counted as new primary alloy research. Abstract highlights the zero-component problem; local generator includes a zero-Al/Ti quaternary baseline.
- Schultz2025: full paper supports KDE-based domain analysis and cautions; same DOI already cited in local Section2. Its formula is not the project's discrete T5 lookup.
- Liao2026: publisher abstract reports two compositions and paired tensile-strength/EL results. These are abstract-confirmed, not full-text-confirmed test conditions or mechanisms. No invented specimen count/heat treatment/strain-rate details.
- Cao2025: ACS abstract specifies elastic modulus and UTS from MD/DNN, not strength–ductility experiments. Backup only.

## Recommended evidence core, not an insertion instruction
P1/P3: Khatamsaz2023 for constraint-vs-objective distinction, Moitzi2024 for separated composition-space Pareto sets. P5: Wen2025 for representative front clustering and actual experimental feedback, or Liao2024 for diversity/similarity-guided extrapolation sampling. P4: Li2023 for independent distribution-shift evidence; optionally Schultz only for a distinct domain-definition point with reuse justification. P2: one concise compositional-method reference; no need to stack two methods papers.

## Remaining evidence boundary
No retrieved paper directly proves what 1 at.% Fe→Co does in the as-clad FeCoNiCrAlTi B/C pair under this project's conditions. That is an internal controlled nominal-composition comparison. Frozen surrogate differences are not causal mechanisms, numerical derivatives, confidence intervals or measured stress/elongation changes. No source justifies declaring all four selected alloys in the narrow window or all seven upstream VCs as experimental samples.
''')
    write(OUT/'CODEX_CITATION_DEDUP.md','''# Dual-scope citation and DOI audit

ALL_SECTION_CITATIONS.csv records every detected section cite with line, exact sentence, key and DOI for the formal local source and pinned branch independently. ALL_BIB_IDENTITIES.csv records118 local versus96 remote entries. PAPER_DEDUP.csv lists the14 pool DOI/key checks and preceding-section locations. No source was copied into live BibTeX.

Key finding: original intake NO_BY_KEY labels are not current formal-source evidence. Schultz2025 occurs in local Section2 (risk/domain), and Gao2024_LW_RHEA already supports its multiobjective framing. Avoid duplicating the same argument in4.4. Khatamsaz occurs twice inside current4.4 itself; consolidate its future function rather than adding the same citation twice. Other initial six sources have no preceding local1–4.3 DOI occurrence (Schultz is the exception). New pool Gao is not a new live citation.

For material-specific results, keep source conditions. Do not replace a required source purely to achieve zero repeated numbers. New-paper priority: Li2023 domain-shift case, Wen2025 selection, Moitzi2024 front geometry, Liao2024 sampling. Myung and Dolar are optional method transfers, not mandatory citation padding; Khatamsaz2022 is a backward citation overlapping2023.

## Bibliography integrity
Remote branch has unresolved Git conflict markers; local formal bibliography does not. REMOTE_BIB_LOSSLESS_MARKER_REMOVAL_PROPOSAL.patch removes only marker lines from the pinned remote bytes. Parsed entry sequence/fields remain exactly equal; proposal NOT applied. BIB_DUPLICATE_REPORT.csv identifies remote DOI10.1002/adem.200700240 under Zhang2008_SolidSolutionHEA and Zhang2008_SolidSolutionRules. No repeated keys or local duplicate DOI were detected. Alias consolidation is a separate approved live-citation migration, not a lossless marker cleanup. Aitchison pagination proposal similarly remains separate.

No BibTeX or LaTeX execution this round. We did not regenerate numbering or claim citation order in the new compiled PDF. Local existing PDF physicalpage16 visibly contains [64,61]; record for future approved integration, not repair here.
''')
    write(OUT/'CODEX_PARAGRAPH_CARDS.md','''# Paragraph cards — review only, not prose replacement

## Existing local4.4: all eight prose paragraphs
|Actual paragraph / line|Function and exact defensible claim|Project support|Literature function|Transition / risk|
|---|---|---|---|---|
|P1 line68|Separate conflicting response priorities, feasibility and validation purpose|Frozen T1–T5 definitions; Methods3.4|Khatamsaz2023 constraints vs objectives, or one Wen2025 representative-selection statement|Lead to map; Merchant/Rao do not jointly establish every listed role criterion|
|P2 line72|Compositions are fixed-sum; map is a display, not a complete geometry|Fig8 v8 code CLR+1e-9, standardization/PCA/asinh/jitter; cached coordinate CSV|Aitchison or Greenacre method only|Lead to response coloring; do not infer phase or feature-domain support from two-dimensional distance|
|P3 line74|S1–4 summarizes responses; spatial distribution is a project observation|Fig8a, cached S_1_4|No new outside citation needed|Lead to nondominance; seven-VC experimental phrasing is stale vs A–D; scalar display score is not Pareto sorting|
|P4 line76|Distinct non-dominated tradeoffs coexist; source rank3 pools all residual fronts|978/1217/1401/72289 frozen counts, Fig8b|Moitzi2024 Fig2/3 or Khatamsaz2023 Fig4|Lead to domain review; neither proves project's fronts. Rank3 is not an exact fourth front|
|P5 line78|High response does not establish training-domain support|Fig8c and source registry;12927/50388/12570, rank0-near124|Li2023 independent domain shift; Schultz only if new domain-definition point|Lead to selection; T5 is ordinal support score, not error probability|
|P6 line80|Profiles express preferences, not five disjoint feasible sets|Best-profile counts27687/25023/14462/1060/7653; full scoring379425|Wen2025 only if explaining experimental representative selection|Lead to A–D comparison; best-profile assignment counts differ from per-profile scoring pool size75885|
|P7 line111|A–D retain distinct evidence combinations; B/C are nominal nearest perturbation pair|FROZEN_SEVEN_VC_AD_CROSSWALK.csv; current A–D Fig9 PNG|Usually none; this is project evidence|Lead to experimental response; do not claim causality, same actual coating chemistry, or rank superiority from rounded scores|
|P8 line113|Summarize selection and state experimental anchors, not outcome proof|Fig8/9 plus AD mapping|No decorative summary citation|Lead to composition transfer; seven upstream VCs remain provenance, not seven actual experiments|

## Six-paragraph future logic (independent review must approve first)
1. Function: why keep separate criteria. Claim: feasibility and property tradeoffs are different. Evidence: frozen definitions + one constraint-design paper. Next: spatial response map. Risk: inventing use of external BO.
2. Function: explain map. Claim: log-ratio-informed composition display shows relative neighborhoods. Evidence: exact code/cache + method source. Next: compare scalar display to nondominance. Risk: distance preservation, zero-values, or projection proving physical similarity.
3. Function: Pareto role diversity. Claim: nondominance retains different response tradeoffs. Evidence: counts + Fig8b, optional Moitzi. Next: domain. Risk: rank3 mistaken for fully resolved fourth front.
4. Function: domain support. Claim: predicted priority and applicability are distinct. Evidence: frozen domains/T5 + Li2023. Next: experimental coverage. Risk: T5 as calibrated confidence or redefining domain from composition map.
5. Function: representative selection. Claim: response contrast and compositional redundancy both matter. Evidence: five preference profiles, Wen or Liao2024. Next: selected pairwise contrasts. Risk: pretending algorithmic clustering was used here.
6. Function: A–D response contrasts. Claim: B/C differ by nominal Fe−1/Co+1 and frozen T1/T2/T3 differ; D is outside narrow window. Evidence: CSV only, no outside citation required. Next: measured coating response. Risk: attributing measured mechanics to frozen evidence scores or restoring excluded precipitation narrative.
''')
    write(OUT/'CODEX_FIG8_FIG9_SOURCE_QA.md','''# Fig8/Fig9 and frozen lineage QA — no regeneration

## Three distinct artifact states
1. Latest LOCAL PNG inspected directly (derivative previews in this audit): Fig8 has A–D, panels(a)S1–4,(b)rank0/1/2,(c)T5. Fig9 has A–D rows. Rounded20cells agree with frozen source, e.g. A .541/.457/.751/.979/.350; B .844/.945/.349/.979/.750; C .712/.956/.396/.979/.750; D .434/.292/.971/.933/.350.
2. Local wrappers: Fig8 points to that PNG but its legend text still says filled/open markers, whereas actual image uses black/red outlines. Fig9 explicitly requests figures/fig9/fig9.pdf, absent locally, and its caption describes sevenVCs rather than A–D. No wrapper edited.
3. Existing local21-page formalPDF physicalpage16 (printed14), actually rendered: Fig8/9 still display sevenVCs. Thus it is NOT a fresh rendering of the current PNG assets. Remote branch still has older seven-VC PNGs and an existing seven-VC fig9.pdf. Local and branch PNG Gitblob hashes differ (recorded in ARTIFACT_STATE_COMPARISON.csv). No implicit source synchronization performed.

## Frozen source closure
Source: reports/derived_rep_cand_v1/11_REP_CAND_FULL_RANKING.csv, plus seven-VC lineage CSV and upstream scripts/config. Read-only aggregation gives75885 unique rows,75884 positive six-element compositions plus one quaternary reference; all sum100. Three required preset baselines are inserted BEFORE enumeration and composition dedup; the two six-element presets also satisfy grid constraints, so they do not add two extra unique rows. Generation script23 delegates to src/hea_v7/candidate_space.py; configs/candidate_space.yaml supplies broad ranges. No generator executed.

Narrow review window (Fe18–28,Co15–25,Ni23–36,Cr14–24,Al4–10,Ti2–8; Al+Ti6–14; Al/Ti.5–4; Ni/(Al+Ti)2–5; base sum86–94) contains30271 existing rows. Coordinates have floating serialization error at most3.55e-15; integer-grid rounding was used only in audit memory for membership, never persisted to source. A/B/C pass; D34/6=5.6667 fails the ratio upper bound5.0. Older29111 corresponds to a different Ni-lower-bound window and is NOT an interchangeable total. Methods local3.4 already distinguishes these values; branch Methods is older. Any user reference to3.3 for this count is a subsection-location mismatch: active3.3 concerns surrogate selection,3.4 holds candidates.

Source ranks0/1/2/3:978/1217/1401/72289. Rank3 is a residual category after extracting first3 fronts, not a proved fourth nondominated front. A–D allrank0; A=VC4,B=VC1,C=VC5,D=VC6. Seven upstreamVCs:5rank0,2rank1. Domain counts near12927/OOD50388/extreme12570;rank0-near124. Five best-profile counts are argmax assignments, NOT separately evaluated profile pool sizes: each profile scores all75885,379425 records total. Frozen profiles/seed200draws20260514 were read, not rerun.

## Coordinates and geometry limits
build_fig8_compmap_cloud_v8.py uses fraction normalization, log(c+1e-9), centering, StandardScaler, PCA2, asinh((PC−median)/(IQR*1.8)), seeded Gaussian jitter, display limits and small marker offsets. Cached v7 coordinates contain75885rows. The build note states PC1.3020+PC2.2180=.5200; this is a historical source value, not recomputed here. Epsilon handles quaternary zeros numerically but is not a physical zero-replacement validation. Standardized PCA plus nonlinear display does not preserve all Aitchison distances; do not call 2D separation an applicability-domain distance or a mechanism. Source filename fig8b denotes T5 and fig8c Pareto, but assembled manuscript visual mapping is(a)response,(b)Pareto,(c)T5. Source code is historical7VC plotting code; latestA–D reassembly/edit script is not traced, so do not assert pixel-exact derivation.

## Scientific boundaries
T1 hardness;T2 paired strength threshold;T3 ductility safety;T4 reverse risk percentile;T5 discrete domain support. OnlyT1–4 enter Pareto. T5 ND=.75/OOD=.35 are not confidence probabilities. Constant highT4 among A/B/C does not establish identical experimental phase fractions. B→C nominal1at.%Fe→Co is an internal contrast; no retrieved direct same-system processing-controlled paper proves the physical response. Historical candidate config dilution metadata says AlSi10Mg; current experimental substrate316L. Nominal zero-dilution scores are provenance, not a validation of old substrate metadata.
''')
    write(OUT/'UNRESOLVED_ISSUES.md','''# Unresolved / approval gates

1. Independent ChatGPT review is required; no manuscript draft or citation promotion authorized yet.
2. Liao2026 full experimental methods/results unavailable; keep abstract scope. Khatamsaz2022 NSF-PAR PDF TLS failure; no full-text claim. Dolar journal issue2026 versus online2025 needs citation-year convention; complete material/methods review pending. Cao full paper unavailable and simulation-only; Greenacre/Aitchison full text not verified here.
3. No direct same-system1at.%Fe→Co controlled experiment found; project B/C comparison supplies internal evidence, not causal attribution. No new experiments proposed.
4. Local A–D PNGs, historical7VC source code/wrappers, remote figure assets and existingPDF differ. Latest A–D assembly provenance is not closed. Future approved integration must reconcile wrapper/image format/caption and compile; this task must not fix them.
5. Remote BibTeX conflict markers and Zhang2008 duplicateDOI remain live on that branch; lossless marker proposal supplied, not applied. Local formalBib is already clean and must not be overwritten by the older96-entry branch version.
6. Existing local4.4/Table5 still describes seven upstreamVCs as validation set; future author-approved prose must reflect A–D while retaining upstream provenance. Source rank3 is residual; profile assignment counts are not independent pools. Current planning files retain obsolete headings/mechanism assumptions.
7. No official journal-metric values were verified or invented. Relevance, primary-study type and evidence level govern recommendations; Greenacre review and cross-process Myung are explicit exceptions/backups.
8. Retrieved citation-network records can contain wrong DOIs. Schultz Crossref reference for Sutton title points to10.1038/s41467-019-13993-7, which resolves to an unrelated U1 snRNP cancer paper. It was rejected; not copied into the pool or used as scientific evidence. Even published reference lists require identity verification.
9. No compilation/CI-green claim in this research-only round. Existing CI runs, if any, are reported from GitHub actual status at delivery.
''')
    write(OUT/'SEARCH_LOG.csv','query_id,engine,query_or_source,purpose,outcome\n'
      'Q01,web/publisher,exact seven initial DOIs,identity and existing claims,7 Crossref identities and publisher evidence levels\n'
      'Q02,web,materials alloys multi objective Bayesian optimization Pareto experimental selection representative clustering 2024 2025,representative selection,Wen full; Liao2024 and Dolar candidates\n'
      'Q03,web,materials machine learning extrapolation domain shift alloy design experimental validation 2023 2024 npj,domain,Li2023 and Liao2024\n'
      'Q04,web,high entropy alloy local composition perturbation machine learning sensitivity neighbor experimental design,local contrast,no direct FeCoNiCrAlTi1atpercentFeCo experiment established\n'
      'Q05,web,high entropy multi-objective Pareto npj 2022 2023 2024,front diversity,Gao2024 duplicate and Moitzi2024 independent computational evidence\n'
      'Q06,Crossref,Wen2025 and Liao2024 reference arrays,backward trace,Acta2022 118133\n'
      'Q07,OpenAlex/SS,Schultz DOI resolved to OpenAlexW4409175124 then cites filter; SS DOI citations,forward trace,recorded edges; reviews/preprints or remote topics not promoted\n'
      'Q08,web,local composition perturbation Fe Co alloy machine learning experiment,targeted closure,Alloy718 computational perturbation not direct evidence; excluded\n'
      'Q09,web/publisher,RSC Myung2025 main paper,experimental Pareto comparator,method-transfer backup not metal alloy evidence\n'
      'Q10,stop,one further targeted local-perturbation and forward-citation round,avoid padding,no directly matching additional physical evidence; stop expansion\n')
    # Sources and hashes make all reported project numbers traceable.
    trace=list(csv.DictReader((OUT/'SOURCE_TRACE_MAP.csv').open(encoding='utf-8-sig')))
    paths=['scripts/23_generate_candidates.py','src/hea_v7/candidate_space.py','configs/candidate_space.yaml','reports/derived_rep_cand_v1/11_REP_CAND_FULL_RANKING.csv','manuscript/workflow_audits/s4_4_validation_composition_lineage_audit_20260610/S4_4_7VC_ROLE_TABLE.csv','manuscript/latex/figures/fig8/source/build_fig8_compmap_cloud_v8.py','manuscript/latex/figures/fig8/source/fig8_compmap_coordinates_v7.csv','manuscript/latex/figures/fig8/source/FIG8_BUILD_NOTE_v8.md','manuscript/latex/figures/fig8/fig8.png','manuscript/latex/figures/fig9/fig9.png','manuscript/latex/figures/fig8/fig8.tex','manuscript/latex/figures/fig9/fig9.tex','manuscript/latex/main_elsevier.pdf','manuscript/latex/sections/03_materials_methods.tex','manuscript/latex/sections/04_results_discussion.tex','manuscript/workflow_audits/_rep_cand_v1_collaborative_screening/scripts/run_rep_cand_v1.py']
    paths.append('reports/derived_rep_cand_v1/09_REFERENCE_PROFILE_SCALARIZATION.csv')
    for p in paths:trace.append(dict(item='project provenance',source_type='read-only local artifact',path_or_url=p,sha256=sha(ROOT/p),locator='whole source; detailed fields in CODEX_FIG8_FIG9_SOURCE_QA.md',evidence_level='project_source_checked'))
    csvwrite(OUT/'SOURCE_TRACE_MAP.csv',trace)
    tree=json.loads((CACHE/'tree.json').read_text())['tree'];rows=[]
    for p in paths:
        x=next((x for x in tree if x['path']==p and x['type']=='blob'),None)
        rows.append(dict(path=p,local_sha256=sha(ROOT/p),local_git_blob=blobid((ROOT/p).read_bytes()),remote_git_blob=x['sha'] if x else '',same_as_remote=bool(x and blobid((ROOT/p).read_bytes())==x['sha'])))
    csvwrite(OUT/'ARTIFACT_STATE_COMPARISON.csv',rows)
    # Citation graph, only verified seed identities; no unrelated guessed OpenAlex IDs.
    edges=[]
    for d in DOIS:
        m=json.loads((CACHE/'public'/(slug(d)+'.json')).read_text())['message']
        for r in m.get('reference',[]):
            if r.get('DOI'):edges.append(dict(seed_doi=d,target_doi=r['DOI'],direction='seed_cites_target',provider='Crossref publisher references',identity_gate='unverified network lead; never auto-adopt',title=r.get('article-title',r.get('unstructured',''))))
    for r in json.loads((CACHE/'public/openalex_forward_verified.json').read_text()).get('results',[]):edges.append(dict(seed_doi=DOIS[4],target_doi=r.get('doi',''),direction='target_cites_seed',provider='OpenAlex resolved DOI W4409175124',identity_gate='discovery_only',title=r.get('title','')))
    for r in json.loads((CACHE/'public/semantic_schultz.json').read_text()).get('citations',[]):edges.append(dict(seed_doi=DOIS[4],target_doi=r.get('externalIds',{}).get('DOI',''),direction='target_cites_seed',provider='Semantic Scholar DOI graph',identity_gate='discovery_only',title=r.get('title','')))
    csvwrite(OUT/'REFERENCE_GRAPH.csv',edges)
    write(OUT/'CODEX_REVIEW_SUMMARY.md','''# Codex review summary

Completed research-only continuation:7initial+7additional=14 DOI-unique pool records, all metadata identities independently reconciled;7 full-text-level claim checks,5 abstract-level checks,2 partial-text checks. Additional7 comprise6 not in current formal bibliography and1 already citedGao. No live reference added. See all row-level material/method/result/locator/limits/verdicts.

Most useful independent additions: Li2023 for distribution shift; Liao2024 for similarity/diversity-based selection; Moitzi2024 for separated Pareto composition regions. Wen original pool provides direct alloy experimental-selection evidence but compression context must be stated. Gao duplicate, Myung cross-process, Dolar partial access and Khat2022 overlap are retained with non-primary insertion recommendations, not used to pad citations.

Project facts verified read-only:75884+1=75885;30271 narrow intersection;A/B/C inside,D outside;A–D allrank0;sevenVC provenance retained. Fig8/9 localPNG labels are A–D; wrappers/source code/remote/PDF still historical. Local source supersedes old branch for scientific review, but no scientific files were synchronized by this task. Domain versus geometric display versus physical evidence carefully separated.

All specified deliverables supplied in pool; lossless remote-only bibliography proposal NOT applied. No build this round, no protected artifact changes, no PR merge. Pending fulltexts, direct local-perturbation precedent and figure/PDF reconciliation remain explicit. Stop for independent ChatGPT scientific review; no prose optimization.
''')
    required=['CODEX_REFERENCE_DOI_AUDIT.csv','CODEX_CLAIM_SUPPORT_REPORT.md','CODEX_CITATION_DEDUP.md','CODEX_PARAGRAPH_CARDS.md','CODEX_FIG8_FIG9_SOURCE_QA.md','SOURCE_TRACE_MAP.csv','CODEX_REVIEW_SUMMARY.md','EXTENDED_REFERENCES_REVIEW_ONLY.bib','UNRESOLVED_ISSUES.md','ALL_PAPER_CARDS.md','PAPER_DEDUP.csv','BIB_DUPLICATE_REPORT.csv','REMOTE_BIB_LOSSLESS_MARKER_REMOVAL_PROPOSAL.patch']
    for n in required:shutil.copyfile(OUT/n,pool/n)
    # Keep initial README unchanged except additive dated status.
    write(pool/'README.md',remote(PREFIX+'README.md').read_text(encoding='utf-8-sig')+'\n\n## Codex review update — 2026-11-09\n\nStatus: CODEX_AUDIT_UPLOADED_PENDING_INDEPENDENT_REVIEW. Seven initial records preserved; seven appended (14 total). See CODEX_REVIEW_SUMMARY.md, row-level audit and unresolved issues. No live manuscript/BibTeX/PDF or frozen source changed. Source/branch divergence is explicitly recorded; no claim of a current successful build.\n')
if __name__=='__main__':run()
