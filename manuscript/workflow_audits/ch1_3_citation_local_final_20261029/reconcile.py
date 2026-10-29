from task import *
import re,bibtexparser,difflib
L=ROOT/'manuscript/latex';B=A/'.local_backup/manuscript/latex'
def text(p):return p.read_text(encoding='utf-8-sig')
def run():
    info=json.loads((A/'REMOTE_REVISIONS.json').read_text());pr9=info['9']['sha'];remote=[]
    for rel in ['manuscript/latex/sections/01_introduction.tex','manuscript/latex/sections/02_collaborative_screening_framework.tex','manuscript/latex/sections/03_materials_methods.tex','manuscript/latex/sections/04_results_discussion.tex','manuscript/latex/main_elsevier.tex','manuscript/latex/bib/references.bib']:
        old=git('show',pr9+':'+rel);now=text(ROOT/rel);diff=''.join(difflib.unified_diff(old.splitlines(True),now.splitlines(True),fromfile='PR9/'+rel,tofile='latest_formal/'+rel))
        (A/('PR9_VS_FORMAL_'+Path(rel).name+'.diff')).write_text(diff,encoding='utf-8')
        remote.append({'path':rel,'pr9_commit':pr9,'same_after_line_ending_normalization':old.strip()==now.strip(),'decision':'retain latest formal source; do not restore historical wording','diff_file':'PR9_VS_FORMAL_'+Path(rel).name+'.diff'})
    table('PR9_VS_LATEST_FORMAL.csv',remote)
    bib={e['ID']:e for e in bibtexparser.loads(text(L/'bib/references.bib')).entries};intro=text(L/'sections/01_introduction.tex');s2=text(L/'sections/02_collaborative_screening_framework.tex');s3=text(L/'sections/03_materials_methods.tex')
    checks=[
        ('He DOI',bib['He2016_PrecipitationHEA']['doi']=='10.1016/j.actamat.2015.08.076','He2016_PrecipitationHEA'),
        ('False Xu removed; real Wu retained','Xu2022_CoCrFeNiAlTiPrecipitation' not in bib and bib['Wu2022_CoCrFeNiAlTiCodoping']['doi']=='10.1016/j.jallcom.2022.166751','Wu2022_CoCrFeNiAlTiCodoping'),
        ('Wen actual authors','Wen, Cheng' in bib['Wen2019_HEAML']['author'] and 'Lookman, Turab' in bib['Wen2019_HEAML']['author'],'Wen2019_HEAML'),
        ('Wen seven loops not seven specimens','7 轮实验迭代' in intro,'Wen2019_HEAML'),
        ('Gong Na author','Gong, Na' in bib['Gong2023_LaserCladdingOverview']['author'],'Gong2023_LaserCladdingOverview'),
        ('Yeh volume/pages',bib['Yeh2004_HEA']['volume']=='6' and bib['Yeh2004_HEA']['pages']=='299--303','Yeh2004_HEA'),
        ('Cantor volumes/pages',bib['Cantor2004_Equiatomic']['volume']=='375--377' and bib['Cantor2004_Equiatomic']['pages']=='213--218','Cantor2004_Equiatomic'),
        ('Dunn volume/article',bib['Dunn2020_Matbench']['volume']=='6' and bib['Dunn2020_Matbench']['pages']=='138','Dunn2020_Matbench'),
        ('Li tensile not yield','抗拉强度超过 2.2' in intro and '均匀延伸率仍超过 20' in intro,'Li2023_Ductile2GPaSteels'),
        ('No own-study coherent nanoprecipitation claim','共格' not in intro.split('\n\n')[-2] and 'XRD、SEM/EDS' in intro,'Introduction final paragraph'),
        ('S2 Giles and real authors','Giles2022_RHEA' in s2 and 'Wen2019_HEAML' not in s2 and 'Sengupta, Debasis' in bib['Giles2022_RHEA']['author'],'Giles2022_RHEA'),
        ('S31 Zhao; Alvi retained in S2','Zhao2025_HEAMachineLearningReview' in s3.split('\\subsection{Descriptor')[0] and 'Alvi2025_UncertaintyAwareHEA' in s2,'Zhao2025_HEAMachineLearningReview'),
    ]
    assert all(x[1] for x in checks),checks
    table('PR8_PR9_REPAIR_ADOPTION_CHECKLIST.csv',[{'repair':x[0],'status':'FORMAT_ALIGNED_THIS_ROUND' if x[2]=='Cantor2004_Equiatomic' else 'ALREADY_APPLIED_AND_PRESERVED','verified':x[1],'key':x[2],'action_this_round':'375-377 ->375--377; canonical TeX range, values unchanged' if x[2]=='Cantor2004_Equiatomic' else 'no redundant source edit; retain newer PR11 refinement'} for x in checks])
    candidate=[]
    proposals=bibtexparser.loads(text(A/'upstream_review_material/PR9/PROPOSED_FORMAL_NEW_SOURCES.bib')).entries
    out=A/'.local_metadata';out.mkdir(exist_ok=True)
    for e in proposals:
        url='https://api.crossref.org/works/'+e['doi']
        try:
            r=h.public_get(url);data=r.json() if r.status_code==200 else {};p=out/(e['ID']+'.json');p.write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8');m=data.get('message',{})
            candidate.append({'key':e['ID'],'doi':e['doi'],'crossref_status':r.status_code,'registered_title':';'.join(m.get('title',[])),'registered_authors':json.dumps(m.get('author',[]),ensure_ascii=False),'registered_year':str(m.get('published',{}).get('date-parts','')),'registered_volume':m.get('volume',''),'registered_page':m.get('page',''),'in_current_bib':any(x.get('doi','').lower()==e['doi'].lower() for x in bib.values()),'evidence_level':'L1 only; no full-text adoption check in this round','decision':'NOT_ADOPTED: optional older alternative; current source already has distinct original experiments. No need to change named-study attribution or restore superseded paragraphs.','metadata_source':url})
        except Exception as ex:candidate.append({'key':e['ID'],'doi':e['doi'],'crossref_status':type(ex).__name__,'decision':'not adopted; no speculation'})
    table('OPTIONAL_CANDIDATE_DISPOSITION.csv',candidate)
    # Preserve all scientific prose; only the PR8 range-encoding difference remains.
    diff=''
    for rel in ['sections/01_introduction.tex','sections/02_collaborative_screening_framework.tex','sections/03_materials_methods.tex','bib/references.bib','main_elsevier.tex']:
        diff+=''.join(difflib.unified_diff(text(B/rel).splitlines(True),text(L/rel).splitlines(True),fromfile='before/'+rel,tofile='after/'+rel))
    (A/'FORMAL_SOURCE_DIFF.patch').write_text(diff,encoding='utf-8')
    for rel in ['sections/01_introduction.tex','sections/02_collaborative_screening_framework.tex','sections/03_materials_methods.tex','main_elsevier.tex']:assert (B/rel).read_bytes()==(L/rel).read_bytes(),rel
    assert text(B/'bib/references.bib').replace('volume = {375-377}','volume = {375--377}')==text(L/'bib/references.bib')
    print(json.dumps({'repairs_confirmed':len(checks),'new_prose_edits':0,'bib_format_fields_aligned':1,'optional_candidates_screened':len(candidate),'later_PR11_preserved':True}))
if __name__=='__main__':run()
