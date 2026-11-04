"""Assemble review-only deliverables from the locked author file and reviewed records."""
from evidence43 import *
import bibtexparser

def citations(s):return re.findall(r'\\cite\{([^}]+)\}',s)
def clean_doi(s):return re.sub(r'^https?://(?:dx\.)?doi.org/','',s.strip(),flags=re.I).lower()

def build():
    author=OUT/'intake/AUTHOR_LOCKED_SECTION_4_3_WITH_BRACKET_GAPS.md';original=author.read_text(encoding='utf-8');blocks=original.split('\n\n')
    assert len(original)==5062 and original.count('[]')==3
    assert len([b for b in blocks if b.strip() and not b.startswith('#')])==10
    meta={r['key']:r for r in readcsv(OUT/'METADATA_AND_ACCESS.csv')};assert len(meta)==18
    meta['Liang2026_SizeStiffnessMisfit'].update(year='2026',volume='12',pages='44')
    meta['Feng2021_DuctileB2']['authors']=meta['Feng2021_DuctileB2']['authors'].replace('Peter. K.','Peter K.')
    bibpath=ROOT/'manuscript/latex/bib/references.bib';bib=bibtexparser.loads(bibpath.read_text(encoding='utf-8')).entries
    bykey={e['ID']:e for e in bib};bydoi=collections.defaultdict(list)
    for e in bib:
        if e.get('doi'):bydoi[clean_doi(e['doi'])].append(e['ID'])
    alias={k:(k if k in bykey else (bydoi[clean_doi(r['doi'])][0] if r.get('doi') and bydoi[clean_doi(r['doi'])] else k)) for k,r in meta.items()}
    # Expand actual main-file inputs, stopping precisely at the current Section4.3 heading.
    inputs=[]
    def expand(p,stack=()):
        if p in stack:raise AssertionError('Cyclic input '+str(p))
        s=p.read_text(encoding='utf-8');inputs.append(p)
        def sub(m):
            q=ROOT/'manuscript/latex'/m.group(1)
            if not q.suffix:q=q.with_suffix('.tex')
            return '\n% SOURCE '+str(q.relative_to(ROOT))+'\n'+expand(q,stack+(p,)) if q.exists() else m.group(0)
        return re.sub(r'\\input\{([^}]+)\}',sub,s)
    expanded=expand(ROOT/'manuscript/latex/main_elsevier.tex')
    marker='\\subsection{SHAP-based descriptor attribution of task-wise surrogate responses}'
    assert marker in expanded;pre=expanded.split(marker)[0];prekeys=[k.strip() for g in citations(pre) for k in g.split(',')]
    predoi={clean_doi(bykey[k].get('doi','')) for k in prekeys if k in bykey}- {''}
    premap=[]
    for k,r in meta.items():
        old=[e for e in bib if clean_doi(e.get('doi',''))==clean_doi(r.get('doi','')) and r.get('doi')]
        matches=[kk for kk in prekeys if kk==k or (kk in bykey and r.get('doi') and clean_doi(bykey[kk].get('doi',''))==clean_doi(r['doi']))]
        claims=[]
        for paragraph in pre.split('\n\n'):
            ks=[x.strip() for g in citations(paragraph) for x in g.split(',')]
            if set(ks)&set(matches):claims.append(paragraph[-2600:])
        premap.append(dict(author_key=k,proposed_reuse_key=alias[k],doi=r.get('doi',''),existing_doi_keys=';'.join(x['ID'] for x in old),existing_key=k in bykey,pre43_count=len(matches),pre43_keys=';'.join(matches),pre43_exact_context='\n\n'.join(claims),same_claim_review='YES_GENERAL_MECHANISM_OVERLAP: Intro uses the same size/elastic misfit strengthening mechanism. Retained because author locked the citation and 4.3 interprets task attribution; do not falsely label it a new independent physical claim. Author may later consolidate.' if matches else 'NO active pre4.3 occurrence of this DOI/key found',full_bib_duplicate_doi=len(old)>1))
    table('DOI_DUPLICATION_AND_PRE43_ARGUMENT_MAP.csv',premap)
    out('ACTIVE_PRE43_READ_SCOPE.md','# Actual local pre4.3 scope\n\nMain-file input expansion stops at the active 4.3 subsection, not at an old planning title. Includes actual wrappers.\n\n'+ '\n'.join('- `'+str(p.relative_to(ROOT))+'` SHA256 '+sha(p) for p in dict.fromkeys(inputs))+'\n\nNo source file was copied back from GitHub.\n')

    # Seven deliberately small evidence-scope repairs, plus three gap statuses/format adaptation.
    proposed=original.replace('\\~','~');edits=[]
    def change(old,new,reason):
        nonlocal proposed
        assert proposed.count(old)==1,(old,proposed.count(old));proposed=proposed.replace(old,new)
        edits.append(dict(id='E%02d'%(len(edits)+1),before=old,after=new,reason=reason,status='REVIEW_COPY_ONLY_AUTHOR_APPROVAL_REQUIRED'))
    change('~\\cite{Lundberg2017_SHAP,Lee2022_MPEAPhaseInterpretability}。','~\\cite{Lundberg2017_SHAP}。多主元合金相分类研究也通过 breakdown 和 Ceteris Paribus 分析局部模型响应~\\cite{Lee2022_MPEAPhaseInterpretability}。','Lee没有直接使用SHAP；拆分方法定义与相分类解释先例，不删作者引用。')
    change('尺寸失配与弹性刚度失配既可能产生协同强化，也可能因二者的组合方式不同而出现相互抵消','单相 BCC 模型的原子模拟显示，尺寸失配与弹性刚度失配既可能产生协同强化，也可能因二者的组合方式不同而出现相互抵消','Liang研究对象为单相BCC alchemical模型；避免无限推广为真实多相涂层。')
    change('其物理意义在于，硬度达到较高水平往往需要足够的局部滑移阻力，而原子尺寸差异与弹性不均匀性能够共同改变位错穿越固溶体时的能量障碍','其物理意义在于，硬度达到较高水平往往需要足够的局部滑移阻力，而单相 BCC 模型的原子模拟表明，原子尺寸差异与弹性不均匀性能够共同改变位错穿越固溶体时的能量障碍','同一Liang来源用于不同任务的物理类比，保留其BCC模型适用范围。')
    change('当局部障碍过于集中，或不同区域的变形能力差异较大时，塑性应变容易在局部积累，并促进损伤萌生和扩展。~\\cite{Feng2021_DuctileB2}。','循环加载研究表明，当不同区域的变形能力差异较大时，局部应力集中可促进大尺寸带状 B2 相附近的裂纹萌生和扩展~\\cite{Feng2021_DuctileB2}。','Feng Fig.4/6为疲劳裂纹，不是A–D单调拉伸；细B2反而可钝化裂纹，不能概括所有B2必脆。')
    change('剪切模量均值反映组成元素的整体弹性特征，不同晶体结构和化学键合环境对应的晶格刚度及局部变形阻力也存在差异','剪切模量均值反映组成元素的整体弹性特征；单相 BCC 模型研究显示，尺寸与弹性刚度失配的组合能够改变局部滑移阻力','Liang未比较不同晶体相的形成稳定性；保留弹性背景，撤去该引文承担的跨结构鉴相推论。')
    change('SS 标签则更关注原子尺寸错配及成分集中度，反映多元固溶体形成所涉及的几何匹配与化学相互作用条件','SS 标签则更关注原子尺寸错配及成分集中度；形成焓研究为多元固溶体与竞争化合物之间的化学稳定性提供了参考','SS特征排序为本项目源事实；Troparevsky仅直接支持形成焓/竞争相，不验证半径与成分集中度判相。')
    change('这与 Ni–Al 之间较强的化学结合及有序 B2 结构的形成倾向具有明确联系。~\\cite{Feng2021_DuctileB2}。','这与相关研究中观察到的富 Ni、Al 有序 B2 相相对应~\\cite{Feng2021_DuctileB2}。','Feng EDS/SAED证实富NiAl的有序B2，不直接测定Ni-Al键能或本项目B2相。')
    proposed=proposed.replace('[]','~\\cite{Yin2020_NiCoCrMisfit}',1).replace('[]','~\\cite{Zhang2026_DislocationMobility}',1).replace('[]','[CITATION_PENDING:G03]',1)
    # Only typographic relocation of punctuation that formerly separated a citation from its sentence.
    proposed=re.sub(r'。~(\\cite\{[^}]+\})。',r'~\1。',proposed)
    for k,v in alias.items():
        if k!=v:proposed=proposed.replace(k,v)
    assert len([b for b in proposed.split('\n\n') if b.strip() and not b.startswith('#')])==10
    assert '[CITATION_PENDING:G03]' in proposed and '[]' not in proposed
    # Numerical lock excludes citation keys and the explicit pending marker; every original numerical assertion must persist.
    strip=lambda s:re.sub(r'\\cite\{[^}]+\}|\[CITATION_PENDING:G03\]','',s)
    assert re.findall(r'\d+\.\d+',strip(original))==re.findall(r'\d+\.\d+',strip(proposed))
    assert re.findall(r'\\ref\{fig\}\([a-f]\)',original)==re.findall(r'\\ref\{fig\}\([a-f]\)',proposed)
    out('SECTION_4_3_FULL_AUTHOR_TEXT_WITH_VERIFIED_CITES.md',proposed)
    out('AUTHOR_ORIGINAL_TO_CITED_DIFF.patch',''.join(difflib.unified_diff(original.splitlines(True),proposed.splitlines(True),fromfile='AUTHOR_LOCKED_SECTION_4_3_WITH_BRACKET_GAPS.md',tofile='SECTION_4_3_FULL_AUTHOR_TEXT_WITH_VERIFIED_CITES.md')))
    table('MINIMAL_EDITS.csv',edits)
    out('MINIMAL_EDIT_REASONS.md','# Evidence-required changes only\n\nStatus: WRITING_IN_REVIEW. None applied to formal source. All ten prose paragraphs, their order, all SHAP numbers and all fifteen original citation identities are retained. The source has eleven nonempty blocks INCLUDING its heading, not eleven prose paragraphs.\n\n'+ '\n\n'.join('## '+e['id']+'\nBefore: '+e['before']+'\n\nAfter: '+e['after']+'\n\nReason: '+e['reason'] for e in edits)+'\n\n## Gap and typography\nG01 Yin2020 and G02 Zhang2026 inserted; G03 visibly pending. Normalize escaped tilde to LaTeX nonbreaking-space tilde, and join citation-before-full-stop punctuation. No actual figure label is invented: author `\\ref{fig}` remains and must be resolved at a separately authorized integration. No scientific figure or number edited.\n')

    allclaims=[];ordinal=0
    for pi,p in enumerate(blocks):
        for m in re.finditer(r'\\cite\{([^}]+)\}',p):
            prefix=p[:m.start()].replace('\\~','').rstrip('。~ \n');sentence=prefix.split('。')[-1]
            for k in m.group(1).split(','):
                k=k.strip();verdict,note=DECISIONS[ordinal];ordinal+=1;r=meta[k];v=PAPERS[k];du=next(x for x in premap if x['author_key']==k)
                allclaims.append(dict(occurrence_id='O%02d'%ordinal,paragraph='P'+str(pi),author_citation_key=k,review_citation_key=alias[k],original_exact_sentence=sentence,original_paragraph=p,doi=r.get('doi',''),publisher_url=r['publisher_url'],identity_status='VERIFIED_PUBLISHED_IDENTITY',material_process_state=v[1],method=v[2],evidence_location=v[3],evidence_grade=v[0],verdict=verdict,claim_specific_reason=note,can_support=v[4],cannot_support=v[5],pre43_occurrences=du['pre43_count'],same_doi_pre43='YES' if du['pre43_count'] else 'NO',same_claim_pre43=du['same_claim_review'],formal_source_modified='NO'))
    assert ordinal==29;table('CLAIM_BY_CLAIM_CITATION_VERDICT.csv',allclaims)
    gaps=readcsv(OUT/'intake/BRACKET_CLAIM_REGISTER.csv');closures=[]
    for g,k,st,why in [
        (gaps[0],'Yin2020_NiCoCrMisfit','CONFIRMED_L3','Measured FCC misfit volumes plus elasticity and random-alloy strength. General physical mechanism; local elemental modulus distribution and A-D SHAP are not directly measured.'),
        (gaps[1],'Zhang2026_DislocationMobility','CONFIRMED_L3','Figs.6-9 explicitly connect local pinning variability, radius/bulk/shear misfit and CRSS; composition-dependent and nonmonotone, not a universal increasing-modulus law.'),
        (gaps[2],'','PENDING','Yue has matching Ti-alloying abstract but full Methods/phase-morphology-hardness figures unavailable; Lu fulltext compares feedstock and aging, not the original alloying causal clause. Do not substitute it silently.')]:
        r=meta.get(k,{})
        closures.append(dict(claim_id=g['claim_id'],exact_author_claim=g['exact_claim'],status=st,selected_key=alias.get(k,k),doi=r.get('doi',''),fulltext_location=PAPERS[k][3] if k else 'NONE meeting exact original G03 scope',material_scope=PAPERS[k][1] if k else 'Candidate Lu: aged AlCoCrFeNi/Q235; Yue: Ti-alloying laser cladding abstract only',remaining_boundary=why,new_vs_pre43='YES' if k and r.get('doi','').lower() not in predoi else 'PENDING',search_expression={'G01':'random FCC solid solution misfit volume solute dislocation energy fluctuations NiCoCr','G02':'atomic size bulk shear modulus misfit pinning critical resolved shear stress FeNiCrCoCu','G03':'AlCoCrFeNiTi laser cladding Ti alloying B2 Laves morphology distribution hardness TEM XRD'}[g['claim_id']]))
    table('G01_G03_BRACKET_CLOSURE.csv',closures)
    out('G03_SCOPE_REPAIR_OPTION_UNAPPLIED.md','# G03: explicit author decision required\n\nThe full author review retains `[CITATION_PENDING:G03]`. Lu2026 is a verified full-text candidate, NOT a confirmed match for alloying-driven changes.\n\nIf the author approves a scope change, an alternative is:\n\n“此外，较强的局部障碍并不一定持续带来更高的硬度响应，第二相形貌、尺度及元素分配状态也会影响涂层的局部力学响应。AlCoCrFeNi 激光熔覆涂层在不同粉末原料及后续时效条件下表现出不同的组织尺度、硬度及压痕裂纹响应~\\cite{Lu2026_AgedCladMorphology}。”\n\nThis would no longer claim an alloying series. Published paper Figs.1-3, Tables1-2; HV0.5 and indentation cracking, not HV0.2/A-D tensile toughness. This alternative is NOT inserted in the full author review and NOT a formal replacement. Yue2025 remains the more directly matched Ti-alloying source pending fulltext.\n')

    used=list(dict.fromkeys(k.strip() for g in citations(proposed) for k in g.split(',')));assert len(used)==17
    reverse={v:k for k,v in alias.items()};library=['# Reference identity and evidence library','\nNot a blanket fulltext approval. Five original identities remain citation-science pending. JIF2025 is PENDING for all journals here: official year-specific metrics were not verified; no inferred IF passes. All research articles are published versions; SHAP is a published conference methods paper, not a journal research article.\n']
    bibdraft=[];identities=[];index=[];traces=[]
    for k,r in meta.items():
        v=PAPERS[k];used0=alias[k] in used;status='AUTHOR_CITED' if used0 else 'G03_CANDIDATE_NOT_ADOPTED'
        library.append('## `'+alias[k]+'` — '+status+'\n\n'+r['authors']+'. ('+r['year']+'). '+r['title']+'. *'+r['journal']+'* '+r.get('volume','')+('('+r['issue']+')' if r.get('issue') else '')+', '+r.get('pages','')+'. '+('DOI: ['+r['doi']+'](https://doi.org/'+r['doi']+')' if r.get('doi') else 'DOI: none assigned/verified; do not fabricate one.')+'\n\n[Publisher]('+r['publisher_url']+'). Evidence '+v[0]+'. Location: '+v[3]+'.\n\nScope: '+v[1]+'. '+v[4]+'\n\nLimits: '+v[5]+'\n\nJIF2025: PENDING. '+('Publisher final citation is12,44(2026), initial publication18Dec2025, VOR22Jan2026; Crossref initial year alone is not the volume year.' if k.startswith('Liang') else '')+'\n')
        identities.append(dict(key=k,reuse_key=alias[k],doi=r.get('doi',''),title=r['title'],authors=r['authors'],journal=r['journal'],year=r['year'],volume=r.get('volume',''),issue=r.get('issue',''),pages=r.get('pages',''),identity='VERIFIED',evidence_grade=v[0],status=status,publisher_url=r['publisher_url'],metadata_url=r['metadata_url'],JIF_2025='PENDING_NOT_INFERRED'))
        fp=Path(r['fulltext_path']);fc=Path(r['fulltext_container'])
        index.append(dict(key=k,doi=r.get('doi',''),grade=v[0],material_state=v[1],method=v[2],location=v[3],finding_paraphrase=v[4],excluded_inference=v[5],fulltext_url=r.get('fulltext_url',''),local_text_path=str(fp),text_sha256=sha(fp) if fp.exists() else '',container_sha256=sha(fc) if fc.exists() else '',copyright_handling='No fulltext/container redistributed; external cache only',fulltext_access_actual=r['fulltext_status']))
        traces.append(dict(item='REFERENCE:'+k,source=r.get('fulltext_url','') or r['publisher_url'],source_sha256=sha(fc) if fc.exists() else r['metadata_sha256'],used_for=status+'; '+v[3],evidence_grade=v[0],source_modified='NO'))
        if used0 and k not in bykey and not (r.get('doi') and bydoi[clean_doi(r['doi'])]):
            # Only independent metadata fields. Citation support remains a separate approval gate.
            authors=r['authors'].split('; ');fields=dict(author=' and '.join(authors),title='{'+r['title']+'}',journal=r['journal'],year=r['year'],volume=r.get('volume',''),number=r.get('issue',''),pages=r.get('pages','').replace('-','--'),doi=r.get('doi',''),url=r['publisher_url'])
            bibdraft.append('% IDENTITY verified; claim grade '+v[0]+'; UNAPPLIED; author approval required\n@article{'+alias[k]+',\n'+',\n'.join('  '+f+' = {'+s+'}' for f,s in fields.items() if s)+'\n}\n')
    out('VERIFIED_REFERENCE_LIBRARY.md','\n\n'.join(library));table('VERIFIED_REFERENCE_IDENTITIES.csv',identities)
    out('BIBTEX_PROPOSALS_UNAPPLIED.bib','% REVIEW ONLY: never applied to active references.bib. No duplicate existing DOI.\n\n'+'\n'.join(bibdraft))
    parsed=bibtexparser.loads('\n'.join(bibdraft)).entries;assert len(parsed)==len(bibdraft)
    assert len({clean_doi(x.get('doi','')) for x in parsed})==len(parsed)
    table('FULLTEXT_FIGURE_EVIDENCE_INDEX.csv',index)
    traces.extend(dict(item='AUTHOR_LOCKED' if p==author else 'PROJECT_SOURCE',source=str(p.relative_to(ROOT)),source_sha256=sha(p),used_for='Author original / active project boundary / frozen read-only provenance',evidence_grade='SOURCE',source_modified='NO') for p in [author,bibpath,ROOT/'manuscript/latex/sections/04_results_discussion.tex'])
    # Read and compare existing rankings only; no SHAP/model evaluation is performed.
    ranks=readcsv(ROOT/'manuscript/workflow_audits/s43_s45_unified_mechanism_codex_20261103/FIG7_TASKWISE_RANK_DIRECTION.csv')
    tops=[r for r in ranks if int(r['rank'])<=3];table('FROZEN_SHAP_TOP3_READONLY_CROSSWALK.csv',tops)
    for filename in ['FIG7_TASKWISE_RANK_DIRECTION.csv','PHASE_LABELWISE_EXISTING_TOP10.csv','FIG7_GLOBAL_LOCAL_SHAP_LINKS.csv']:
        p=ROOT/'manuscript/workflow_audits/s43_s45_unified_mechanism_codex_20261103'/filename
        if p.exists():traces.append(dict(item='FROZEN_PROVENANCE',source=str(p.relative_to(ROOT)),source_sha256=sha(p),used_for='Preserve source ranks/values and distinguish intrinsic-filtered display from full ranking; no new computation',evidence_grade='EXISTING_AUDIT',source_modified='NO'))
    table('SOURCE_TRACE_MAP.csv',traces)
    out('SHAP_BOUNDARIES_NOT_APPLIED.md','# Frozen attribution boundaries\n\nRead-only crosswalk from existing PR31/33 provenance. No SHAP recomputation, model loading, fitting or drawing.\n\n- Figure7 displays an intrinsic-descriptor-filtered subset, not necessarily the full feature ranking including processing/testing context. Author use of “top” should be read within the displayed subset; approve any explicit wording separately.\n- Mean absolute SHAP has no direction. Only signed dependence plots support direction within their plotted range; no causal direction is inferred for top bars.\n- Aggregated phase-risk signed contributions then absolute averaging are not identical to averaging label-wise absolute SHAP. Label-wise diagrams are separate sources, not all formally plotted in Figure7.\n- Existing numerical signed arrays were located for HV regression, not independently for all other tasks; saved-plot direction evidence remains visual for those tasks.\n- No local SHAP evaluated at A-D. Literature mechanisms cannot establish A-D B2/Laves, dislocation walls, HDI or nanocoherency.\n- Author `\\ref{fig}` remains unbound pending integration; no actual formal citation numbers/PDF were produced.\n')
    pending=[k for k in meta if PAPERS[k][0] not in ['L3','L4']]
    out('PENDING_VERIFICATION.md','# Unclosed gates\n\nThis is a completed research-review delivery with explicit remaining evidence gaps, NOT a claim that every citation is fulltext confirmed.\n\n## Original references needing primary fulltext\n'+ '\n'.join('- `'+k+'`: '+PAPERS[k][3]+'. '+PAPERS[k][5] for k in pending)+'\n\n## G03\nOriginal alloying-driven morphology/hardness clause remains `[CITATION_PENDING:G03]`. Yue is the closest same-family Ti-series candidate but fulltext could not be retrieved. Lu is fully read but a different feedstock/aging comparison; use only after the author approves the separately written scope option.\n\n## Other unresolved scientific/editorial items\n- Maresca does not establish a count comparison of available FCC/BCC slip systems; keep the author clause for review and require a precise qualified source or deletion approved by author.\n- Radius proxy is not misfit volume; melting-point spread is not a measured solidification interval or demonstrated elongation cause.\n- PRX formation-enthalpy theory does not validate the exact SS size/concentration SHAP ranking or a hardness peak; claims remain model observations plus limited background.\n- Fulltext access failed for several closed journals; absence of fulltext is NOT evidence a paper is false. No access controls were bypassed. An primary abstract also not acquired: a secondary deposited abstract is not promoted to primary L2.\n- No official year-specific2025 JIF established; every JIF gate remains PENDING. Journal reputation is not claim proof.\n- Active Toda author field contains an encoding concern; metadata proposal only, active BibTeX unchanged.\n- Actual integration must resolve author figure placeholder and compile citation numbering under separate authorization.\n')
    # Explicitly record scope conflicts rather than resurrecting old coherent-precipitation plans.
    out('POLICY_AND_STAGE.md','# Policy and stage\n\nWRITING_IN_REVIEW / CITATION_SCIENCE_PENDING. Latest author A-D and direct-evidence limits override historical seven-VC/coherent-precipitation assumptions in older planning. Issue36/PR37 author file is the sole wording baseline, not PR35. Ten body paragraphs preserved, heading is the eleventh block.\n\nRoot handoff is protected by this research-only instruction; the task action is recorded in AUDIT_HANDOFF_RECORD.md only. Formal integration, bibliography edits, compilation and merge are not authorized. No credentials were passed to Crossref, DOI, publisher, repositories or OpenAlex. No copyrighted fulltext PDF is included in this branch.\n')
    out('AUDIT_HANDOFF_RECORD.md','# Research-only handoff 2026-11-04\n\nIssue36 / PR37 pinned '+PIN+'. Full author 4.3 and all29 citation appearances reviewed. Fifteen original identities confirmed; ten original sources reviewed at L3, four at L2 abstract-only and An at identity plus secondary abstract only. G01/G02 filled at L3; G03 pending. Seven evidence-required scope edits are visible in a research-copy-only patch. Formal sources/figures/PDF/models/data remain unchanged. Next decision: author reviews scope edits, supplies/obtains five pending primary fulltexts, decides G03 wording. No automatic integration/build/merge.\n')
    counts=dict(original_unique_keys=15,original_citation_appearances=29,original_fulltext_reviewed=10,original_abstract_only=4,original_identity_plus_secondary_abstract=1,original_pending_occurrences=sum(x['verdict']=='PENDING' for x in allclaims),review_unique_keys=len(used),review_citation_appearances=sum(len(g.split(',')) for g in citations(proposed)),new_cited_identities=2,reviewed_nonadopted_candidate=1,gaps_confirmed_L3=2,gaps_pending=1,literal_empty_brackets_remaining=0,explicit_pending_markers=1,body_paragraphs=10,blocks_including_heading=11,bib_proposals=len(bibdraft),formal_build='NOT_RUN_NOT_AUTHORIZED')
    out('COUNTS.json',json.dumps(counts,indent=2));print(json.dumps(counts,indent=2))

if __name__=='__main__':build()
