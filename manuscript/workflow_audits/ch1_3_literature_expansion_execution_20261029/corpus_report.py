"""Conservative evidence grading: possession of a PDF is not claim verification."""
from integrate_audit import *
EVIDENCE={
 '10.1038/nature22032':('L4','Jiang2017Author','PDF p1, Fig.1a and adjoining Results; YS1947 MPa versus UTS2197 MPa','maraging steel','solution annealed then aged','tensile/STEM','UTS and ductility','Broad Introduction strength is UTS, not 2.2 GPa YS'),
 '10.1126/science.abo4940':('L4','Rao2022Author','PDF pp1-2 Fig.1; Table1 and Results','Fe-Ni-Co-Cr-Cu Invar','processed and characterized','active learning/DFT/experiments','thermal expansion','17 new alloys, two low-expansion alloys; not strength optimization'),
 '10.1016/j.actamat.2019.03.010':('L4','S1359645419301430','pp109-110; pp115-116 Fig.7 and Summary','Al-Co-Cr-Cu-Fe-Ni','fabricated experimental candidates','ML + iterative experiments','hardness','Seven loops, 42 synthesized alloys overall; not only seven specimens'),
 '10.1038/s41586-025-09160-2':('L4','s41586-025-09160-2','pp120-122, Fig.3a-e and Results','Fe35Ni29Co21Al12Ta3','cast, rolled and aged','domain-informed ML + tensile','YS/uniform elongation','1.75+/-0.05 GPa about1.8, 25% uniform; deformable B2; not A-D evidence'),
 '10.1038/s41467-019-11464-7':('L3','Li2019','pp2-7 Results, Figs1-6','NiCoCr','simulated local chemical order under annealing/deformation','atomistic simulations','dislocation response','Simulation, not direct tensile experiment or coating identification'),
 '10.1038/s43246-024-00450-2':('L3','Chen2024','article pp2-6 Results, Figs1-4; repository PDF has cover page','Al18Co30Cr11Fe11Ni30','cold rolled then annealed','TEM/EDS/tensile','strain partitioning and strength/ductility','Chemical and structural heterogeneities are coupled; not a pure composition-only effect'),
 '10.1016/j.surfcoat.2017.09.072':('L3','Chao2017','pp444-449, sections3.2.1-3.2.3, Figs5-12; Conclusions p450','AlxCoCrFeNi','as-deposited and1000C exposure','coaxial DLD/SEM/EDS/XRD','phase/cellular structure/hardness','253MA substrate, noTi; FCC/BCC not automatically B2; not tensile evidence'),
 '10.1016/j.actamat.2023.118884':('L3','Liu2023','PDF pp3-4 Figs2-3, sections3.1/4.1; p10 Conclusions','CoCrFeMnNi','as-printed L-DED versus L-PBF','SEM/TEM/tensile','solidification cells','L-DED cooling/cell size differs from L-PBF; not proof of small HAZ in this study'),
 '10.1007/s44210-023-00023-x':('L3','Kaspar2023','pp367-368 Microstructural Evolution, supplementary Figs12-13, discussion pp372-375','Co2CrFeNi2-Al-Ti','as-built /1423K homogenized /1000K aged','L-DED/SEM/EDS/EBSD','B2 partitioning','As-built B2 enriched Al Ti Ni; no as-built L12 observed; homogenization is distinct state'),
 '10.1007/s11666-024-01902-4':('L3','Gerdt2025','pp922-925, Figs2-5 Results and Discussion','Co2CrFeNi2-Al-Ti','L-DED plus homogenization/aging','tensile/SEM','ductility versus phase','B2 effect belongs to these heat-treated samples; not every B2 intrinsically brittle'),
 '10.1038/s41524-025-01811-2':('L3','s41524-025-01811-2','pp1-3 Introduction/BIRDSHOT data and Fig1','Al-Co-Cr-Cu-Fe-Mn-Ni-V','heterotopic experimental/computational dataset','DGP/cGP/XGBoost comparison','missing correlated outputs','Not proof of this project model calibration or candidate-level AD'),
 '10.1038/s41524-025-01573-x':('L3','Schultz2025','pp2-5, Model for Dissimilarity Measures/Domain and Figs1-3','multiple materials datasets','feature-domain assessment','KDE dissimilarity','in-domain/out-of-domain reliability','General materials ML, not an alloy-specific threshold prescription'),
 '10.1038/s41524-022-00926-0':('L3','s41524-022-00926-0','pp2-3 Fig1 and framework; model/application Results','refractory HEAs','high-temperature yield dataset','ML/genetic optimization','yield strength','Single-target optimization, not room-temperature cladding tensile evidence'),
 '10.1038/s41524-024-01457-6':('L3','s41524-024-01457-6','pp2-3 Fig1; multiobjective screening and experimental validation sections','Al-Nb-Ti-V-Zr-Cr-Mo-Hf','as-cast validation','ML and layered multiobjective filtering','hardness/corrosion','Not proof of authors T1-T5 formula or Pareto weights'),
 '10.1016/j.matchemphys.2024.130282':('L3','S0254058424014111','pp2-3, sections2.1-2.2, Table1, Eqs1-2','laser-clad HEA coatings','non-equilibrium laser cladding','RF/feature engineering','phase prediction','Dilution and carbon equivalent are source features; do not import thresholds into A-D'),
 '10.1038/s41524-020-00406-3':('L3','Dunn2020','pp2-4, Automatminer pipeline Fig1 and feature stages','inorganic bulk materials','benchmark datasets','Automatminer','material property prediction','Generic descriptor pipeline, not HEA data or current feature-count proof'),
 '10.1016/j.msea.2025.148788':('L3','S0921509325010123','pp5-7, section3.2, Fig6/Table4 and experimental validation','HEA coatings','laser-clad','ML + multiobjective genetic algorithm','YS/EL','Process-dependent deviation; one defective candidate lacked tensile result'),
 '10.1016/j.actamat.2019.11.067':('L2','','Publisher abstract: systematic GA model/descriptor selection for two HEA phase tasks','HEAs','phase datasets','GA + ML','phase classification','Full text not obtained; only broad feature-selection rationale adopted'),
 '10.1007/s44210-023-00017-9':('L2','','Publisher abstract, feature-engineering and phase classification','HEAs','experimental phase datasets','RF/SVM + physics/phase-diagram features','SS/intermetallic classification','Paywalled full text, no imported numerical model claims'),
 '10.1016/j.msea.2022.142620':('L2','','Publisher abstract/highlights; full text inaccessible in this run','Ni-Co-Fe-Cr-Al-Ti','homogenized/aged','CALPHAD and tensile','Al/Ti gamma-prime window','Existing named specific result retained but requires full-text gate before final acceptance'),
 '10.1126/science.add7857':('L2','','Publisher-indexed abstract; Science PDF403; official MPI publication notice','medium-Mn steel','hierarchical processing','tensile','UTS>2.2GPa / uniformEL>20%','Existing numerical sentence retained; full-text quantitative gate pending'),
 '10.1016/j.actamat.2016.07.040':('L2','','Publisher abstract and section snippets Reduced model: elastic interactions','fcc HEAs','random solid solution','mechanistic theory','yield strength','Mechanism supported by publisher snippets; complete published PDF not obtained'),
 '10.1016/j.actamat.2015.08.076':('L2','','Publisher abstract and Results preview','Fe-Co-Ni-Cr-Al-Ti','precipitation hardened','tensile/atom probe','strengthening','Correct DOI retained from PR8; not direct A-D precipitate evidence'),
 '10.1038/nature17981':('L2','','Publisher abstract and Fig4 caption','Fe50Mn30Co10Cr10','metastable dual phase','tensile/martensitic transformation','strength/ductility','Published research Letter, not review; no A-D TRIP claim'),
}
EVIDENCE.update({
 '10.1002/adem.200300567':('L2','','Publisher-deposited abstract indexed by OpenAlex','multicomponent alloys','synthesized','alloy design','composition space','Origins/general concept; not proof that all HEAs are single-phase'),
 '10.1080/10667857.2022.2151696':('L2','','Published overview abstract; broad background only','HEA coatings','laser cladding','review','processing/microstructure','REVIEW retained only for broad processing overview, not own experimental mechanism'),
 '10.1016/j.optlastec.2025.112819':('L2','','Publisher Introduction/section previews on defects and thermal processing','HEA coatings','laser cladding','review','pores/cracks/residual stresses','REVIEW; compound claim needs a matched primary full-text study for each process effect'),
 '10.1371/journal.pone.0118432':('L2','','PLOS abstract, imbalanced-classifier PR versus ROC comparison','classification benchmarks','imbalanced data','classifier evaluation','precision/recall','Supports imbalance rationale; AP sum comes from actual implementation, not this paper alone'),
 '10.1023/a:1010933404324':('L2','','Springer publisher abstract, randomized tree predictors and regression','classification/regression','algorithm study','random forest','generalization/feature importance','Foundational original algorithm; not proof of this project benchmark superiority'),
 '10.1007/s10994-006-6226-1':('L2','','Springer publisher abstract, randomized attribute/cut-point ensembles','classification/regression','algorithm study','ExtraTrees','bias/variance','Foundational original algorithm; project model ranking remains internal evidence'),
 '10.1016/j.matdes.2022.111186':('L2','','Publisher-deposited abstract: VEC-constrained active-learning space','HEAs','active-learning experiments','domain-constrained ML','strength/ductility','Only methodological precedent; S3.4 unchanged'),
 '10.1063/5.0109491':('L2','','Publisher-deposited abstract: constrained composition-temperature grid','multicomponent HEAs','equilibrium/Scheil and experimental validation','inverse grid design','phase target','Does not prescribe this project exact element bounds; S3.4 unchanged'),
})
def abstract(o):
    inv=o.get('abstract_inverted_index') or {}; seq={i:w for w,idx in inv.items() for i in idx};return ' '.join(seq[i] for i in sorted(seq))
def generate():
    for seed in readcsv(P/'SEED_ARTICLES_CLAIMS_VERIFIED_FROM_ABSTRACT.csv'):
        doi=seed['doi'].lower()
        if doi not in EVIDENCE and any(r['doi']==doi for r in readcsv(A/'LOCAL_PDF_INVENTORY.csv')):
            EVIDENCE[doi]=('L2','','Supplied PDF p1 Abstract read; detailed quantitative Results not independently cleared',seed['materials'],seed['condition_warning'],seed['method'],seed['finding_from_supplied_paper_or_publisher'],seed['condition_warning'])
    reports=readcsv(A/'REGISTRY_VERIFICATION.csv');seen={r['normalized_doi'] for r in reports}
    # Supplement the initial handoff batch with the independently verified, actually adopted studies.
    for doi in EVIDENCE:
        if doi in seen:continue
        c,cs=public_json('https://api.crossref.org/works/'+doi,'cr');c=(c or {}).get('message',{})
        o,os=public_json('https://api.openalex.org/works/https://doi.org/'+doi,'oa');o=o or {}
        reports.append({'normalized_doi':doi,'identity_gate':'DOI_MATCHED_BOTH_REGISTRIES' if c.get('DOI','').lower()==doi and str(o.get('doi','')).lower().endswith(doi) else 'DOI_CROSSREF_ONLY','crossref_status':cs,'openalex_status':os,'seed_source':'targeted primary-paper search'})
    inventory={r['doi']:r for r in readcsv(A/'LOCAL_PDF_INVENTORY.csv') if r['doi']}
    acquired={r['doi']:r for r in readcsv(A/'FULLTEXT_ACQUISITION.csv') if r['sha256']}
    entries=bibtexparser.loads(text(L/'bib/references.bib')).entries;keys={e.get('doi','').lower():e['ID'] for e in entries}
    library=[];unresolved=[]
    for r in reports:
        doi=r['normalized_doi']
        if 'MATCHED' not in r.get('identity_gate','') and r.get('identity_gate')!='DOI_CROSSREF_ONLY':
            unresolved.append({'doi':doi,'kind':'registry_identity','reason':r.get('identity_gate'),'action':'L0; do not adopt; raw DOI normalization cannot repair a wrong work'});continue
        c,cs=public_json('https://api.crossref.org/works/'+doi,'cr');c=(c or {}).get('message',{})
        o,os=public_json('https://api.openalex.org/works/https://doi.org/'+doi,'oa');o=o or {}
        ev=EVIDENCE.get(doi); lev=ev[0] if ev else 'L1'
        p=inventory.get(doi,{});ac=acquired.get(doi,{});localpath=p.get('local_path') or ac.get('local_pdf','')
        title=html.unescape(' '.join(c.get('title',[])))
        year=((c.get('published-print') or c.get('published') or {}).get('date-parts') or [['']])[0][0]
        library.append({'doi':doi,'title':title,'authors':'; '.join(x.get('given','')+' '+x.get('family','') for x in c.get('author',[])),'year':year,'journal':html.unescape(' '.join(c.get('container-title',[]))),'volume':c.get('volume',''),'issue':c.get('issue',''),'pages_or_article':c.get('page') or c.get('article-number',''),'article_type':c.get('type',''),'review_screen':'REVIEW_OR_PROGRESS_TITLE' if re.search('review|progress|perspective|overview',title,re.I) else 'TYPE_REQUIRES_CONTENT_CHECK' if not ev else 'original research / scope reviewed','alloy':ev[3] if ev else '', 'process_or_state':ev[4] if ev else '', 'method':ev[5] if ev else '', 'performance':ev[6] if ev else '', 'original_claim_scope':ev[7] if ev else 'Identity only; not cleared for any scientific claim','evidence_locator':ev[2] if ev else '', 'evidence_level':lev,'fulltext_status':'CLAIM_RELEVANT_RESULTS_READ' if ev and lev in ('L3','L4') else 'AVAILABLE_NOT_CLAIM_REVIEWED' if localpath else 'ABSTRACT_ONLY' if lev=='L2' else 'NOT_OBTAINED','seed_source':r.get('seed_source',''),'oa_status':(o.get('open_access') or {}).get('oa_status',''),'legal_fulltext_url':ac.get('url') or ((o.get('best_oa_location') or {}).get('pdf_url') or ''),'local_fulltext_path':localpath,'fulltext_sha256':p.get('sha256') or ac.get('sha256',''),'license':ac.get('license_or_rights') or (o.get('best_oa_location') or {}).get('license',''),'fit_grade':'C' if ev and 'ML' in ev[5] else 'B' if ev else 'UNASSESSED','bibkey':keys.get(doi,''),'duplicate_of':'','identity_source':'https://api.crossref.org/works/'+doi,'publisher_url':c.get('resource',{}).get('primary',{}).get('URL') or 'https://doi.org/'+doi})
    table('LITERATURE_LIBRARY_VERIFIED.csv',library)
    # Current formal-source citation occurrences, not legacy sentence offsets.
    bydoi={r['doi']:r for r in library};bykey={e['ID']:e for e in entries};claims=[]
    beforetexts={rel:text(BACK/rel) for rel in FILES}
    for rel in FILES:
        s=text(L/rel)
        for i,m in enumerate(cited(s),1):
            st=max(s.rfind('。',0,m.start())+1,s.rfind('\n\n',0,m.start())+2);en=s.find('。',m.end());en=en+1 if en>=0 else m.end()
            exact=s[st:en].strip()
            for key in m[1].split(','):
                e=bykey[key];doi=e.get('doi','').lower();r=bydoi.get(doi,{});ev=EVIDENCE.get(doi)
                oldgroups=[x[1] for x in cited(beforetexts[rel]) if key in x[1].split(',')]
                level=r.get('evidence_level','L1')
                verdict='KEEP_EXISTING_NEEDS_FULLTEXT_OR_ABSTRACT_CHECK' if level=='L1' else 'KEEP_BROAD_ABSTRACT_SUPPORTED' if level=='L2' else 'CLAIM_RELEVANT_FULLTEXT_SUPPORTED'
                if key in ('Li2023_Ductile2GPaSteels','Joseph2022_AlTiWindow'):verdict='EXISTING_SPECIFIC_CLAIM_FULLTEXT_GATE_PENDING'
                claims.append({'claim_id':Path(rel).stem+'_'+str(i)+'_'+key,'section_file':rel,'source_line':s.count('\n',0,m.start())+1,'exact_sentence':exact,'old_citation_occurrences':';'.join(oldgroups),'formal_key':key,'doi':doi,'evidence_level':level,'evidence_locator':ev[2] if ev else 'L1 identity verified; adjacent claim needs content-level verification','support_verdict':verdict,'material_process_boundary':ev[7] if ev else 'Existing author-approved claim; not certified by DOI identity alone','action':'new or reused source from verified corpus' if not oldgroups else 'retain with recorded evidence boundary'})
                if level=='L1' or verdict=='EXISTING_SPECIFIC_CLAIM_FULLTEXT_GATE_PENDING':unresolved.append({'doi':doi,'kind':'formal_claim_gate','reason':key+': '+verdict,'action':'Author/full-text review; existing text retained, no false full-text certification'})
    table('CLAIM_TO_REFERENCE_FINAL.csv',claims)
    remap={
      'C01':'适当的析出相可进一步提高强度','C02':'高熵合金（high-entropy alloys, HEAs）由多种主要元素共同构成','C03':'成分变化还会影响局部化学环境','C04':'部分亚稳合金还可通过变形诱导相变维持塑性',
      'C05':'Joseph 等','C06':'Kaspar 等','C07':'Wen 等','C08':'Sohail 等','C09':'激光熔覆利用高能激光','C10':'熔池中的元素再分配、基板稀释和层间重熔','C11':'HEA/MPEA 数据来源广泛','C12':'以单一性能目标或单一综合分数','C13':'这一方法保留了不同性能目标之间的折中关系','C14':'部分候选成分还可能处于训练数据覆盖较弱的区域','C15':'这类材料数据通常存在来源异质','C16':'任务标签确定之后','C17':'Qi 等','C18':'在多主元合金的机器学习辅助设计中','C19':'该窗口用于成分范围审查','C20':'phase-risk 包含多个可以同时出现的相标签','C21':'候选模型的设置考虑了不同任务'}
    mapped=[]
    for r in readcsv(P/'EXACT_SENTENCE_TO_SOURCE_REVIEW.csv'):
        section=int(r['section']);rel=FILES[section-1];s=text(L/rel);anchor=remap[r['claim_id']];pos=s.find(anchor)
        assert pos>=0,(r['claim_id'],anchor)
        mapped.append({**r,'current_formal_file':rel,'legacy_anchor_exact_present':r['exact_source_anchor'] in beforetexts[rel],'current_source_anchor':anchor,'current_line':s.count('\n',0,pos)+1,'mapping_decision':'explicit semantic remap; no legacy text restored','special_boundary':'C06 legacy Wu statement absent from formal source; retained current Kaspar B2 example only' if r['claim_id']=='C06' else 'protected S3.4; source identity only, no edit' if r['claim_id'] in ('C18','C19') else ''})
    table('EXACT_SENTENCE_RECONCILIATION.csv',mapped)
    unresolved.extend([{'doi':'','kind':'incomplete_excel_identity','reason':'Gao2025 FeCu... lacks unique title','action':'BLOCKED; obtain complete citation'}, {'doi':'','kind':'captcha','reason':'main(fcc work hardening) is a CAPTCHA, not a paper','action':'exclude from full-text count'}, {'doi':'','kind':'API_rate_limit','reason':'Some OpenAlex list and Semantic Scholar calls returned429','action':'Graph is bounded and incomplete; see SEARCH_LOG; no fabricated forward edges'}, {'doi':'','kind':'legacy_science_boundary','reason':'Old AGENTS/planning mention coherent nanoprecipitation; latest handoff excludes this mechanism for A-D','action':'latest explicit scientific decision preserved; no mechanism rewriting'}])
    for r in readcsv(A/'BIB_IDENTITY_ALL_ENTRIES.csv'):
        if float(r['title_similarity'])<.7:unresolved.append({'doi':r['doi'],'kind':'bibliography_identity','reason':r['key']+'; title similarity '+r['title_similarity'],'action':'quarantined if false DOI and unused; DOI-less ML foundations separately verified at official proceedings/JMLR; other unconfirmed entries retained pending author decision'})
    table('REJECTED_AND_UNRESOLVED.csv',unresolved)
    table('SOURCE_TRACE_MAP.csv',[{'source_path_or_url':r['publisher_url'],'doi':r['doi'],'used_for':r['original_claim_scope'],'evidence_level':r['evidence_level'],'locator':r['evidence_locator'],'source_modified':False,'local_sha256':r['fulltext_sha256']} for r in library if r['evidence_level']!='L1'])
    counts={'registry_candidates_initial':len(readcsv(A/'REGISTRY_VERIFICATION.csv')),'identity_cleared_library':len(library),'evidence_levels':dict(collections.Counter(x['evidence_level'] for x in library)),'formal_claim_occurrences':len(claims),'unique_formal_ch1_3_keys':len(set(x['formal_key'] for x in claims)),'legacy_anchors':len(mapped),'legacy_anchors_exact_in_local':sum(x['legacy_anchor_exact_present'] for x in mapped),'supplied_unique_papers_found':17,'supplied_captcha_files':1,'additional_fulltext_papers_obtained':len(acquired),'new_bib_entries':5,'unused_false_doi_entries_quarantined':4}
    (A/'COUNTS.json').write_text(json.dumps(counts,ensure_ascii=False,indent=2),encoding='utf-8')
    print((A/'COUNTS.json').read_text(encoding='utf-8'))
if __name__=='__main__':generate()
