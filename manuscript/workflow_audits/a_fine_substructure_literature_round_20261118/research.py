"""Issue50 research only. External requests never receive GitHub authentication."""
from pathlib import Path
import sys,json,csv,re,hashlib,base64,requests,subprocess,zipfile
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'manuscript/workflow_audits/s44_approved_integration_20261109'))
from integrate44 import h
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def put(n,s):
 p=OUT/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s,encoding='utf-8')
def table(n,rs):
 rs=list(rs)
 with (OUT/n).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in rs for k in r)));w.writeheader();w.writerows(rs)
def intake():
 state=dict(head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),index=sha(ROOT/'.git/index'),master=h.gh('/git/ref/heads/master')['object']['sha'])
 put('BASELINE.json',json.dumps(state,indent=2));put('ISSUE50.md',h.gh('/issues/50')['body'])
 paths=['README.md','AGENTS.md','manuscript/README.md','manuscript/skills/claim_evidence_alignment_protocol.md','manuscript/skills/literature_round_protocol.md','manuscript/skills/reviewer_self_check_protocol.md']
 for p in paths:
  r=h.gh('/contents/'+p,params={'ref':state['master']});put('rules/'+p.replace('/','_'),base64.b64decode(r['content']).decode('utf-8-sig'))
 p='manuscript/workflow_audits/d_alloy_sem_eds_xrd_mechanics_synthesis_20261118/README.md';r=h.gh('/contents/'+p,params={'ref':'7e5aa7e46d56bf204c4cab42274109da9a94fb94'});put('PR49_README_READ_ONLY.md',base64.b64decode(r['content']).decode('utf-8-sig'))
 protected=[]
 for root in [ROOT/'manuscript/latex',ROOT/'models']:
  if root.exists():
   for p in root.rglob('*'):
    if p.is_file():protected.append(dict(path=p.relative_to(ROOT).as_posix(),sha256=sha(p)))
 table('PROTECTED_BEFORE.csv',protected)
 sources=[]
 for p in (ROOT/'manuscript/latex/exp').rglob('A1-02.tif'):
  sources.append(dict(path=p.relative_to(ROOT).as_posix(),sha256=sha(p),bytes=p.stat().st_size,status='LOCAL_VARIANT_NOT_AUTOMATICALLY_MATCHED_TO_ATTACHMENT'))
 table('A_IMAGE_VARIANTS.csv',sources)
 from PIL import Image
 p=ROOT/'manuscript/latex/exp/多道/A1/A1-02.tif';im=Image.open(p);im.convert('RGB').save(OUT/'A1-02_readonly_preview.png');put('IMAGE_READ.json',json.dumps(dict(path=str(p),size=im.size,sha256=sha(p),attachment_A_png_available=False,exact_identity_with_mnt_data_attachment_unconfirmed=True),indent=2))
 for name in ['A1-M1','A1-X']:
  p=ROOT/f'manuscript/latex/exp/20260722-DUAN1/EDS/{name}.docx'
  with zipfile.ZipFile(p) as z:
   import xml.etree.ElementTree as ET
   t=ET.fromstring(z.read('word/document.xml'));text='\n'.join(''.join(n.itertext()) for n in t.iter('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}t'))
  put(name+'_native_text.txt',text)
 print('Intake protected',len(protected))
def collect():
 ds=['10.1016/j.ijplas.2024.104081','10.1038/nmat5021','10.1016/j.jallcom.2025.178461','10.1038/s41598-021-85430-z','10.3390/met16020183','10.1016/j.jmrt.2023.06.110','10.1016/j.jmrt.2024.12.125','10.3390/ma17081851','10.1016/j.mattod.2024.10.004','10.3390/coatings10040373','10.3390/coatings14081068','10.1016/j.jmrt.2026.04.207','10.1016/j.matchar.2022.112586','10.1016/j.msea.2023.145650','10.1016/j.corsci.2021.109695','10.1016/j.jallcom.2024.173998','10.1016/j.msea.2026.150603','10.1016/j.jmst.2024.07.010','10.1038/s41467-025-56710-3','10.1038/s41467-023-43563-x','10.1038/s43246-024-00542-z']
 s=requests.Session();s.trust_env=False;s.auth=None;rows=[];edges=[]
 import bibtexparser
 bib=bibtexparser.loads((ROOT/'manuscript/latex/bib/references.bib').read_text(encoding='utf-8-sig'));bd={e.get('doi','').lower():e['ID'] for e in bib.entries}
 tex='\n'.join(p.read_text(encoding='utf-8-sig') for p in (ROOT/'manuscript/latex/sections').glob('*.tex'))
 for d in ds:
  try:
   r=s.get('https://api.crossref.org/works/'+d,timeout=25);r.raise_for_status();m=r.json()['message'];put('metadata/'+d.replace('/','_')+'.json',json.dumps(m,ensure_ascii=False,indent=2))
   key=bd.get(d,'');row=dict(doi=d,title=m['title'][0],authors='; '.join(a.get('given','')+' '+a.get('family','') for a in m.get('author',[])),year=m.get('published',m['issued'])['date-parts'][0][0],journal=m.get('container-title',[''])[0],volume=m.get('volume',''),pages=m.get('page',m.get('article-number','')),publisher_url='https://doi.org/'+d,verification_tier='METADATA_ONLY_PENDING_RESULT_REVIEW',experimental_composition='NOT_YET_FULLTEXT_VERIFIED',fabrication_treatments='NOT_YET_FULLTEXT_VERIFIED',methods='NOT_YET_FULLTEXT_VERIFIED',quantitative_results='NOT_YET_FULLTEXT_VERIFIED',figure_locator='UNVERIFIED_DO_NOT_INVENT',relevance='Cellular architecture or competing precipitation hypothesis; see evidence notes',existing_bib_key=key,already_cited=bool(key and re.search(r'\\cite[^\{]*\{[^}]*\b'+re.escape(key)+r'\b',tex)),limitations='External result is not A measurement; no inference of coherency from SEM')
   rows.append(row)
   for ref in m.get('reference',[]):
    if ref.get('DOI'):edges.append(dict(from_doi=d,to_doi=ref['DOI'],direction='BACKWARD_CROSSREF_REFERENCE_METADATA_NOT_FULLTEXT'))
   print(d,m['title'][0],flush=True)
  except Exception as e:print('FAILED',d,type(e).__name__,flush=True)
 table('LITERATURE_POOL.csv',rows);table('CITATION_GRAPH.csv',edges)
 put('REJECTED_AND_PENDING.md','Wrong sibling DOI 10.1016/j.jmst.2023.06.110 excluded as explicitly unverified, not substituted for JMRT seed. Seed13 has no DOI; remains pending rather than guessed. Metadata-only rows are candidates, not accepted claim evidence.\n')
def review():
 rows=list(csv.DictReader((OUT/'LITERATURE_POOL.csv').open(encoding='utf-8-sig')))
 evidence={
 '10.1038/s41598-021-85430-z':('RELEVANT_FULLTEXT_AND_CAPTIONS_CONFIRMED','Mn35Fe5Co20Ni20Cu20','laser remelting; cold-rolled precursor, not LDED A','in-situ synchrotron XRD; SEM/EDS; modeling','Two FCC compositions solidify sequentially; etching preferentially removes interdendritic material','Fig2 SEM/EDS; Fig3-4 in-situ peaks; Methods laser104W/50mm/s','同为FCC的枝晶与枝晶间仍可有化学差异；SE图形貌受选择性腐蚀显影影响。'),
 '10.3390/met16020183':('RELEVANT_FULLTEXT_AND_CAPTIONS_CONFIRMED','CoCrNi-AlTi; exact at.% pending','LPBF as-built versus500-900C1h aging','SEM/EBSD; TEM; STEM-EDS; tension','As-built HV339+/-14; aging800C HV501+/-7; aged particles identified by STEM-EDS, not as-built SEM morphology','Fig3 EBSD; Fig4 aged TEM; Fig5-8 STEM-EDS; Fig9 HV; Fig10 tension/Table1','沉积态胞状结构与时效析出需要按材料状态分开讨论；元素富集不等于晶格共格性已直接证明。'),
 '10.3390/ma17081851':('RELEVANT_FULLTEXT_AND_CAPTIONS_CONFIRMED','316L','LPBF two scan/process conditions','SEM, EBSD, TKD, TEM, Kikuchi patterns','About400nm cells; neighboring-cell angles0-0.9deg; ordinary EBSD may not resolve them','Fig2 SEM; Fig5-6 TEM/TKD; Fig7-8 Kikuchi-derived angles','胞状边界不必是高角晶界；形貌间距不能直接套用常规晶粒强化系数。'),
 '10.3390/coatings14081068':('RELEVANT_FULLTEXT_AND_CAPTIONS_CONFIRMED','Fe20Co25Ni31Cr8Al9Ti7','laser cladding; six-layer multipass;304SS and other substrates','SEM/BSE/EDS/XRD/EBSD','FCC96.4%,BCC3.6% by EBSD in this external alloy','Fig3 sections/EDS; Fig4 XRD/BSE/line scan/EBSD','同组元熔覆中的少量竞争相需要联合表征，不能从A的FCC主峰排除微量相。'),
 '10.1016/j.jmrt.2026.04.207':('RELEVANT_FULLTEXT_AND_CAPTIONS_CONFIRMED','(FeCoNi)86Al7Ti7','SLM180W800mm/s; aged780C4h water quench','TEM/BF-STEM/SAED; neutron Rietveld;SANS;line profile','Aged~35vol% ordered nanoprecipitates; mismatch~0.050%;SANSradius~10.2nm;as-built YS790+/-10MPa versus aged1300+/-20','Methods2.1-2.3; Fig3 SEM;Fig4 STEM/SAED;Fig5 SANS;Fig6 ND;Fig8 tension','共格纳米相鉴别应依靠晶体学、成分和体积统计的互补证据，不能由A的低倍SEM代替。'),
 '10.1038/nmat5021':('ABSTRACT_AND_PUBLIC_FIGURE_TITLES_CONFIRMED','316L','LPBF; exact test conditions require complete text','SEM/TEM;in-situ synchrotron; tension','Hierarchical microstructure links strength and ductility; exact mechanical numbers not independently checked','Public Fig1 microstructure;Fig2 tension;Fig3 SXRD;Fig4 deformation','层级亚结构可为强化与持续塑性提供类比；不能把316L机制定量移植至A。'),
 '10.1016/j.matchar.2022.112586':('PUBLISHER_ABSTRACT_AND_PARTIAL_RESULTS_CONFIRMED','CoCrFeMnNi','LPBF single-track wall versus cube different heights','chemical segregation/misorientation/dislocation characterization','Chemical and dislocation cells coexist; thermal cycling changes dislocations and segregation differently','Publisher abstract/conclusion; exact original panels pending','化学胞与位错胞可以叠加，但二者演化与胞尺寸没有简单一一对应。'),
 '10.1016/j.jallcom.2025.178461':('PUBLISHER_ABSTRACT_CONFIRMED','CoCrNi(Al0.6TiFe)x;3B is70%CoCrNi+30%alloy powder','LDED dual powder feed','microstructure and tensile/fracture study; detailed protocol pending','3B YS689.3MPa UTS1004.3MPa EL30.2%; B2 cell-boundary cracking noted','Publisher abstract/highlights; original figure numbers pending','细胞组织与强塑性关系须同时考虑边界竞争相及断裂，不是胞越细必然越好。'),
 '10.1016/j.ijplas.2024.104081':('PUBLISHER_PARTIAL_CONCLUSION_CONFIRMED','FeCoNiAlTi; exact atom fractions pending','SLM; precise heat-treatment/test conditions pending','in-situ neutron diffraction and cellular microstructure characterization','Publisher conclusion confirms dislocation network and segregation; >64% contribution not independently located','Publisher conclusion; full quantitative figure/formula remains pending','同类合金可用原位中子与显微结构联合分析胞状强化；不将其贡献比例当A定量结果。'),
 '10.1016/j.msea.2023.145650':('PUBLISHER_ABSTRACT_CONFIRMED','CoCrFeMnNi','LPBF;annealing400-1300C1h','microstructure/recrystallization/hardness;original figures pending','Stored energy1.31MJ/m3 and recrystallization activation353kJ/mol reported','Publisher abstract; OSTI legal PDF502; original panels pending','亚结构稳定性与热循环有关；该材料的位错回复结果不是A的测量。'),
 '10.1016/j.corsci.2021.109695':('PUBLISHER_ABSTRACT_CONFIRMED','CoCrFeMnNi','SLM versus controlled annealing; hydrogen context','cell/dislocation and hydrogen-embrittlement tests','Annealing retains cells while reducing dislocation density; strength slightly reduced and ductility enhanced','Publisher abstract/highlights; figures pending','胞形貌保留不代表位错状态不变；氢环境结果不等于A常规拉伸失效。'),
 '10.1016/j.msea.2026.150603':('PUBLISHER_ABSTRACT_CONFIRMED','CoCrNiNb0.1','LPBF as-printed;RT and873K','multiscale microstructure/tension','RT UTS1289MPa with25% uniform elongation; Nb partitioning and dislocation storage discussed','Publisher abstract; figures pending','化学分配稳定的胞状结构可与持续位错储存相关，具体锁和层错不能直接赋予A。'),
 '10.1016/j.jmst.2024.07.010':('PUBLISHER_ABSTRACT_CONFIRMED','Co18Cr15Fe50Ni10Mo6.5C0.5','LPBF;900C10min anneal','microstructure/precipitates/tension','Cell walls replaced by mu/M6C precipitates;UTS~1.02 to~1.15GPa after anneal','Publisher abstract/highlights; original figures pending','热处理可改变胞界载体及硬化过程，不能将时效后的析出机制称作A的沉积态事实。'),
 '10.1016/j.mattod.2024.10.004':('PUBLISHER_ABSTRACT_AND_HIGHLIGHTS_CONFIRMED','CrCoNi','pulsed-wave LPBF;not LDED','dislocation/twinning and tensile study','Extra thermal cycles increase intragranular dislocations; reported early deformation twinning; no numerical transfer','Publisher highlights; original panels pending','胞内与胞壁障碍分布可能影响持续硬化；A中孪晶仍未经直接鉴定。'),
 '10.1016/j.jmrt.2023.06.110':('PUBLISHER_ABSTRACT_CONFIRMED','CoCrFeNi+B4C microparticles','LPBF in-situ modified alloy','hierarchical microstructure/nanoborides and carbides','Core-shell boride/carbide nanoparticles; not the unmodified A chemistry','Publisher abstract; HRTEM/SAED/coherency locators still pending','不同纳米相必须明确化学来源和鉴定层级，不以一般颗粒形貌证明A析出强化。'),
 '10.1016/j.jallcom.2024.173998':('PUBLISHER_ABSTRACT_CONFIRMED','CoCrFeMnNi','SLM varying power/speed','microstructure/densification/hardness/fracture toughness','HV230-280; nonmonotonic process response; toughness units in abstract require full-text check','Publisher abstract; figures pending','性能与致密化、组织的关系未必单调；不能将硬度或总延伸率视作韧性。')}
 notes=[];claims=[]
 for r in rows:
  if r['doi'] in evidence:
   lev,comp,proc,methods,num,loc,claim=evidence[r['doi']];r.update(verification_tier=lev,experimental_composition=comp,fabrication_treatments=proc,methods=methods,quantitative_results=num,figure_locator=loc)
   notes.append('## '+r['title']+'\nDOI: '+r['doi']+'\n\n'+lev+'; '+proc+'; '+methods+'. '+num+'. Locator: '+loc+'.\n\n论点：'+claim+'\n\n边界：'+r['limitations']+'\n')
   claims.append(dict(doi=r['doi'],candidate_claim=claim,A_source='A1-02 TIFF + A1-M1/A1-X original report; mapping remains partial',external_locator=loc,proposed_Chinese=claim,confidence='Analogy only; no A-specific mechanism proof',status=lev,boundary=r['limitations']))
  else:notes.append('## '+r['title']+'\nDOI: '+r['doi']+'\n\nMETADATA_ONLY: identity checked; original methods/results/figure numbers still pending. Not promoted as claim evidence.\n')
  r['original_figure_pixels_reviewed']=False
 table('LITERATURE_POOL.csv',rows);table('CLAIM_EVIDENCE_MATRIX.csv',claims);put('QUOTED_EVIDENCE_NOTES.md','# Evidence notes: own paraphrases, no verbatim excerpts\n\n'+'\n'.join(notes))
 import pandas as pd
 p=ROOT/'manuscript/workflow_audits/s4_3_shap_formal_final_v4_20260609/final_display_feature_table.csv';d=pd.read_csv(p);d[d.task.isin(['YS-high','UTS-high','EL-good'])].to_csv(OUT/'SHAP_GLOBAL_FEATURE_CONTEXT.csv',index=False,encoding='utf-8-sig')
 pending=[dict(doi=r['doi'],status=r['verification_tier'],missing='Original figure pixels; complete methods if abstract tier',action='Do not promote stronger causal or quantitative claims') for r in rows if r['verification_tier']!='RELEVANT_FULLTEXT_AND_CAPTIONS_CONFIRMED'];table('PENDING_FULLTEXT.csv',pending)
 pool=ROOT/'manuscript/material_pool_repository/literature_pools/s4_5_experimental_overview_20261111/CODEX_VERIFIED_LITERATURE_POOL.csv';old={r['doi'].lower() for r in csv.DictReader(pool.open(encoding='utf-8-sig'))}
 table('DOI_DUPLICATION_CHECK.csv',[dict(doi=r['doi'],existing_bib_key=r['existing_bib_key'],already_cited=r['already_cited'],prior45_pool=r['doi'] in old) for r in rows])
 assert len(rows)==len({r['doi'] for r in rows})
 trace=[]
 for p in [ROOT/'manuscript/latex/exp/多道/A1/A1-02.tif',ROOT/'manuscript/latex/exp/20260722-DUAN1/EDS/A1-M1.docx',ROOT/'manuscript/latex/exp/20260722-DUAN1/EDS/A1-X.docx',ROOT/'manuscript/latex/bib/references.bib',p,pool]:
  trace.append(dict(path=p.relative_to(ROOT).as_posix(),sha256=sha(p),action='READ_ONLY'))
 table('SOURCE_TRACE_MAP.csv',trace)
 before=list(csv.DictReader((OUT/'PROTECTED_BEFORE.csv').open(encoding='utf-8-sig')));changed=[r['path'] for r in before if sha(ROOT/r['path'])!=r['sha256']];assert not changed,changed
 put('VALIDATION.json',json.dumps(dict(unique_dois=len(rows),relevant_fulltext_and_caption=sum(r['verification_tier']=='RELEVANT_FULLTEXT_AND_CAPTIONS_CONFIRMED' for r in rows),original_figure_pixels_fully_checked=0,pending_fulltext=len(pending),protected_files=len(before),changed_protected=changed,formal_latex_modified=False,compiled=False),indent=2))
 print((OUT/'VALIDATION.json').read_text())
def publish():
 b=json.loads((OUT/'BASELINE.json').read_text());branch='research/a_fine_substructure_literature_round_20261118';entries=[]
 for p in OUT.rglob('*'):
  if not p.is_file() or '__pycache__' in p.parts or p.name=='PUBLICATION.json':continue
  blob=h.gh('/git/blobs',method='POST',json={'content':base64.b64encode(p.read_bytes()).decode(),'encoding':'base64'})
  entries.append(dict(path=p.relative_to(ROOT).as_posix(),mode='100644',type='blob',sha=blob['sha']))
 parent=h.gh('/git/commits/'+b['master']);tree=h.gh('/git/trees',method='POST',json={'base_tree':parent['tree']['sha'],'tree':entries});commit=h.gh('/git/commits',method='POST',json={'message':'research: Issue50 A fine-substructure competing hypotheses and evidence review','tree':tree['sha'],'parents':[b['master']]})
 h.gh('/git/refs',method='POST',json={'ref':'refs/heads/'+branch,'sha':commit['sha']})
 pr=h.gh('/pulls',method='POST',json={'title':'Research Issue50: A fine substructure evidence and competing hypotheses','head':branch,'base':'master','draft':True,'body':'Research-only response to #50.21 DOI identities verified;5 relevant original-text/caption reviews, other papers explicitly abstract/metadata tiers. Original figure pixels not fully reviewed; unresolved quantitative/figure locators retained rather than invented. Local A1-02 TIFF inspected; exact identity with attached TIFF not presumed. Three competing hypotheses and A-D/SHAP integration, duplicate audit and907 protected-file checks. No formal TeX/BibTeX/PDF, image/data/model changes, no compile/training/SHAP rerun. Only new Issue50 audit directory changed. Do not merge; independent review required.'})
 put('PUBLICATION.json',json.dumps(dict(commit=commit['sha'],pr=pr['html_url'],branch=branch,files=len(entries)),indent=2));print((OUT/'PUBLICATION.json').read_text())
if __name__=='__main__':{'intake':intake,'collect':collect,'review':review,'publish':publish}[sys.argv[1]]()
