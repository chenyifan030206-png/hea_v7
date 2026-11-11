"""Source-first integration support; no model loading or scientific output writes."""
from pathlib import Path
import sys, json, csv, hashlib, base64, subprocess, shutil, re, difflib
ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
POOL=ROOT/'manuscript/material_pool_repository/literature_pools/s4_5_experimental_overview_20261111'
sys.path.insert(0,str(ROOT/'manuscript/workflow_audits/s44_approved_integration_20261109'))
from integrate44 import h,git,G,sha
BRANCH='codex/s44-s45-approved-manuscript-integration-20261111'
BASE='86d5bd7264d006a8c25f088df772b0a1d92bfecc'
S4='manuscript/latex/sections/04_results_discussion.tex'
BIB='manuscript/latex/bib/references.bib'
WRAP='manuscript/latex/figures/fig9/fig9.tex'
HAND='manuscript/PROJECT_HANDOFF_LOG.md'
PDF='manuscript/latex/main_elsevier.pdf'
def write(n,s):
    p=OUT/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s,encoding='utf-8')
def table(n,rows):
    rows=list(rows)
    with (OUT/n).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for row in rows for k in row)));w.writeheader();w.writerows(rows)
def intake():
    assert not (OUT/'BASELINE.json').exists()
    assert h.gh('')['private']
    protected=[]
    for row in csv.DictReader((POOL/'CODEX_PROTECTED_BEFORE.csv').open(encoding='utf-8-sig')):
        p=Path(row['path']);p=p if p.is_absolute() else ROOT/p
        if p.is_file():protected.append(dict(path=p.relative_to(ROOT).as_posix(),sha256=sha(p)))
    for p in (ROOT/'manuscript/latex').rglob('*'):
        if p.is_file() and p.suffix in ['.tex','.bib','.png','.pdf','.svg'] and not any(x in p.parts for x in ['exp','drafts','planning']):
            rel=p.relative_to(ROOT).as_posix()
            if not any(r['path']==rel for r in protected):protected.append(dict(path=rel,sha256=sha(p)))
    table('PROTECTED_BEFORE.csv',protected)
    for rel in [S4,BIB,WRAP,HAND,PDF,'manuscript/latex/main_elsevier.tex','manuscript/latex/main_elsevier.log']:
        p=ROOT/rel;q=OUT/'backups'/rel;q.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,q)
    write('AUTHOR_APPROVED_TASK.txt',Path(r'C:\Users\user\.codex\attachments\d8f86c98-0a4e-4309-b435-a54b0cbd0b5e\已粘贴的文本.txt').read_text(encoding='utf-8-sig'))
    write('BASELINE.json',json.dumps(dict(head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),index=sha(ROOT/'.git/index'),base=BASE,branch=BRANCH),indent=2))
    rules=[]
    for ref in ['codex/s44-approved-manuscript-integration-20261109','research/s45-experiment-overview-litpool-20261111']:
        pin=h.gh('/git/ref/heads/'+ref)['object']['sha']
        for p in ['README.md','AGENTS.md','manuscript/README.md']:
            r=h.gh('/contents/'+p,params={'ref':pin});raw=base64.b64decode(r['content']);name='live_rules/'+pin[:8]+'_'+p.replace('/','_');write(name,raw.decode('utf-8-sig'));rules.append(dict(ref=ref,commit=pin,path=p,sha256=hashlib.sha256(raw).hexdigest()))
    ref='docs/cn-materials-writing-skill-20261111';pin=h.gh('/git/ref/heads/'+ref)['object']['sha']
    tree=h.gh('/git/trees/'+pin,params={'recursive':'1'})['tree']
    for r in tree:
        p=r['path']
        if p.startswith('local_skills/cn-materials-top-journal-writing/') and p.endswith('.md'):
            raw=base64.b64decode(h.gh('/git/blobs/'+r['sha'])['content']);write('live_rules/skill_'+Path(p).name,raw.decode('utf-8-sig'));rules.append(dict(ref=ref,commit=pin,path=p,sha256=hashlib.sha256(raw).hexdigest()))
    table('RULES_READ.csv',rules)
    print('Intake: preserved',len(protected),'hashes; live rules',len(rules))
def metadata():
    import requests
    s=requests.Session();s.trust_env=False;s.auth=None
    ds=['10.1016/j.jmrt.2025.10.074','10.1016/j.vacuum.2020.109875','10.1007/s11666-024-01902-4','10.1016/j.jallcom.2025.180999','10.1038/s43246-024-00542-z','10.1016/j.addma.2020.101340','10.1007/s40195-021-01252-y']
    for d in ds:
        r=s.get('https://api.crossref.org/works/'+d,timeout=60);r.raise_for_status();m=r.json()['message'];write('metadata/'+d.replace('/','_')+'.json',json.dumps(m,ensure_ascii=False,indent=2));print(d,m.get('title'),m.get('volume'),m.get('page'),m.get('article-number'),'; '.join(x.get('given','')+' '+x.get('family','') for x in m.get('author',[])))
def worktree():
    wt=Path.home()/'.codex/worktrees/hea-s445-20261111'
    assert not wt.exists()
    print(git('worktree','add','--no-checkout','-b',BRANCH,str(wt),BASE))
    def run(*args):return subprocess.check_output(['git',*args],cwd=wt,text=True,encoding='utf-8').strip()
    run('sparse-checkout','init','--no-cone')
    run('sparse-checkout','set','--no-cone','/README.md','/AGENTS.md','/.github/','/review/','/manuscript/latex/','!/manuscript/latex/exp/','!/manuscript/latex/drafts/','/manuscript/PROJECT_HANDOFF_LOG.md','/manuscript/README.md')
    run('checkout',BRANCH)
    copied=[]
    for p in (ROOT/'manuscript/latex').rglob('*'):
        if not p.is_file() or p.suffix not in ['.tex','.bib','.sty','.cls','.bst']:continue
        if any(x in p.relative_to(ROOT/'manuscript/latex').parts for x in ['exp','drafts','planning']):continue
        rel=p.relative_to(ROOT);q=wt/rel;q.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,q);copied.append(rel.as_posix())
    for rel in [HAND,'manuscript/README.md']:
        shutil.copyfile(ROOT/rel,wt/rel);copied.append(rel)
    run('add','--',*copied)
    run('commit','-m','chore: preserve latest official local manuscript baseline before S4.4-S4.5 integration')
    base=run('rev-parse','HEAD');basebranch='codex/s44-s45-local-source-baseline-20261111';run('branch',basebranch,base)
    write('WORKTREE.json',json.dumps(dict(path=str(wt),base_commit=base,base_branch=basebranch,branch=BRANCH,remote_parent=BASE),indent=2));print('Independent worktree',wt,'source-preservation baseline',base)
def propose_text_patch():
    task=(OUT/'AUTHOR_APPROVED_TASK.txt').read_text(encoding='utf-8')
    p1=task.split('**第一段：**\n\n')[1].split('\n\n')[0]
    p2=task.split('**第二段：**\n\n')[1].split('\n\n')[0]
    paras=task.split('### 4.5 作者批准正文')[1].split('上一节',1)[1].split('\n\n以上为')[0]
    paras='上一节'+paras
    assert len(paras.split('\n\n'))==7
    def tex(s):
        s=re.sub(r'图 9(\([a-d]\))?',lambda m:'图~\\ref{fig:validation_evidence_heatmap}'+(m[1] or ''),s)
        s=s.replace('Table 5','Table~\\ref{tab:validation_compositions}')
        s=s.replace('–','--').replace('＞',r'\(>\)').replace('%',r'\%').replace('σ',r'\(\sigma\)')
        return s
    raw=(ROOT/S4).read_bytes();old=raw.decode('utf-8').replace('\r\n','\n')
    start=old.index('\\subsection{Applicability-aware')
    prefix=old[:start]
    s44=old[start:old.index('\\subsection{Composition transfer',start)]
    tstart=s44.index('\\begin{table*}');tend=s44.index('\\end{table*}')+len('\\end{table*}')
    tableblock=s44[tstart:tend]
    before=s44[:s44.index('在 Pareto 优先级的基础上')]
    before=before.replace('Applicability-aware candidate prioritization and validation-composition selection','Multi-objective prioritization of candidate compositions and assignment of validation roles')
    tail=old[old.index('\\subsection{Composition transfer'):]
    assert tail.count('\\placeholder{')==3 and len(re.findall(r'\\subsection\{',tail))==3
    for line in tail.splitlines():assert not line.strip() or line.startswith(('\\subsection{','\\label{','\\placeholder{'))
    new=prefix+before+tex(p1)+'\n\n'+tableblock+'\n\n'+tex(p2)+'\n\n'+r'\subsection{Experimental validation and mechanisms underlying the strength--ductility response of laser-clad alloys}'+'\n'+r'\label{subsec:composition-transfer-phase-constitution}'+'\n\n'
    converted=tex(paras).split('\n\n');new+=converted[0]+'\n\n'+r'\input{figures/fig9/fig9}'+'\n\n'+'\n\n'.join(converted[1:])+'\n'
    write('APPROVED_SECTION_4_5.tex','\n\n'.join(converted)+'\n')
    write('TEXT_PATCH.diff',''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile=S4+'.before',tofile=S4)))
    print('*** Begin Patch\n*** Update File: '+S4)
    for line in list(difflib.unified_diff(old.splitlines(),new.splitlines(),n=3))[2:]:
        print('@@' if line.startswith('@@') else line)
    print('*** End Patch')
def bib_patch():
    import bibtexparser
    old=(ROOT/BIB).read_text(encoding='utf-8-sig');db=bibtexparser.loads(old);dois={e.get('doi','').lower():e['ID'] for e in db.entries if e.get('doi')}
    keys=['Gao2025_LDEDEnergyDensity','Huang2021_AlxCoCrFeNiLMD','Gerdt2025_AlCoCrFeNiTiLDED','Song2025_AlCoCrFeNiTiCracking','Mooraj2024_CrackMitigation','Lin2020_SiFeCoCrNiSLM','Fan2021_StrengthHardnessHEA']
    ds=['10.1016/j.jmrt.2025.10.074','10.1016/j.vacuum.2020.109875','10.1007/s11666-024-01902-4','10.1016/j.jallcom.2025.180999','10.1038/s43246-024-00542-z','10.1016/j.addma.2020.101340','10.1007/s40195-021-01252-y']
    rows=[];add=[]
    for key,d in zip(keys,ds):
        m=json.loads((OUT/'metadata'/ (d.replace('/','_')+'.json')).read_text(encoding='utf-8'))
        actual=dois.get(d,key);rows.append(dict(requested_key=key,actual_key=actual,doi=d,action='REUSE_EXISTING_DOI' if d in dois else 'APPEND_VERIFIED_METADATA',title=m['title'][0],source='https://api.crossref.org/works/'+d))
        assert actual==key,(key,actual)
        if d in dois:continue
        title=m['title'][0]
        if key.startswith('Huang'):title='Microstructure evolution and mechanical properties of Al$_x$CoCrFeNi high-entropy alloys by laser melting deposition'
        title=title.replace('AlCoCrFeNi2.1','AlCoCrFeNi$_{2.1}$').replace('AlCoCrFeNiTi0.2','AlCoCrFeNiTi$_{0.2}$').replace('AlCrFe2Ni2','AlCrFe$_2$Ni$_2$')
        author=' and '.join(x.get('given','')+' '+x.get('family','') for x in m['author'])
        year='2021' if key.startswith('Huang') else str(m.get('published',m['issued'])['date-parts'][0][0])
        page=m.get('page',m.get('article-number','')).replace('-','--')
        fields=dict(author=author,title='{'+title+'}',journal=m['container-title'][0],year=year,volume=m.get('volume',''),pages=page,doi=d)
        add.append('@article{'+key+',\n'+',\n'.join('  '+k+' = {'+v+'}' for k,v in fields.items() if v)+'\n}\n')
    table('BIBLIOGRAPHY_CHANGES.csv',rows)
    print('*** Begin Patch\n*** Update File: '+BIB+'\n@@')
    for line in old.splitlines()[-5:]:print(' '+line)
    for line in ('\n'+'\n'.join(add)).splitlines():print('+'+line)
    print('*** End Patch')
def qa():
    import bibtexparser
    from PIL import Image, ImageOps, ImageDraw
    from pypdf import PdfReader
    old=(OUT/'backups'/S4).read_bytes();new=(ROOT/S4).read_bytes()
    marker=b'\\subsection{';a=old.index(b'\\subsection{Applicability-aware');b=new.index(b'\\subsection{Multi-objective prioritization')
    assert old[:a]==new[:b],'Protected S4.1-S4.3 bytes changed'
    def tbl(s):return s[s.index(b'\\begin{table*}'):s.index(b'\\end{table*}')+len(b'\\end{table*}')]
    assert tbl(old[a:])==tbl(new[b:]),'Table5 modified'
    body=new.decode('utf-8').replace('\r\n','\n').split('\\label{subsec:composition-transfer-phase-constitution}')[1].strip()
    body=body.replace('\\input{figures/fig9/fig9}','').strip()
    expected=(OUT/'APPROVED_SECTION_4_5.tex').read_text(encoding='utf-8').strip()
    assert re.split(r'\n\s*\n',body)==re.split(r'\n\s*\n',expected),'Locked prose differs'
    assert len(re.split(r'\n\s*\n',body))==7
    db=bibtexparser.loads((ROOT/BIB).read_text(encoding='utf-8-sig'));previous=bibtexparser.loads((OUT/'backups'/BIB).read_text(encoding='utf-8-sig'))
    assert db.entries[:len(previous.entries)]==previous.entries
    assert len({e['ID'] for e in db.entries})==len(db.entries)
    counts={}
    for e in db.entries:
        if e.get('doi'):counts.setdefault(e['doi'].lower(),[]).append(e['ID'])
    newdois=[r['doi'] for r in csv.DictReader((OUT/'BIBLIOGRAPHY_CHANGES.csv').open(encoding='utf-8-sig'))]
    assert all(len(counts[d])==1 for d in newdois)
    log=(ROOT/'manuscript/latex/main_elsevier.log').read_text(encoding='utf-8',errors='replace')
    prevlog=(OUT/'backups/manuscript/latex/main_elsevier.log').read_text(encoding='utf-8',errors='replace')
    pats=dict(fatal=r'(?:Fatal error|Emergency stop|^! )',undefined_citations=r'Citation .* undefined',undefined_references=r'Reference .* undefined',duplicate_labels=r'(?:multiply defined|Label .*multiply)',overfull_hbox=r'Overfull \\hbox',underfull_hbox=r'Underfull \\hbox',overfull_vbox=r'Overfull \\vbox',missing_characters=r'Missing character:')
    metrics={k:len(re.findall(v,log,re.M)) for k,v in pats.items()};before={k:len(re.findall(v,prevlog,re.M)) for k,v in pats.items()}
    aux=(ROOT/'manuscript/latex/main_elsevier.aux').read_text(encoding='utf-8')
    assert re.search(r'\\newlabel\{tab:validation_compositions\}\{\{5\}',aux)
    assert re.search(r'\\newlabel\{fig:validation_evidence_heatmap\}\{\{9\}',aux)
    labels=re.findall(r'\\newlabel\{([^}]+)\}\{\{([^}]+)\}\{([^}]+)',aux)
    write('LABELS.json',json.dumps([dict(key=k,number=n,printed_page=p) for k,n,p in labels],indent=2))
    nums=dict(re.findall(r'\\bibcite\{([^}]+)\}\{\{(\d+)\}',aux))
    rows=list(csv.DictReader((OUT/'BIBLIOGRAPHY_CHANGES.csv').open(encoding='utf-8-sig')))
    table('FINAL_CITATION_NUMBERS.csv',[dict(**r,final_number=nums[r['actual_key']]) for r in rows])
    pdf=PdfReader(ROOT/PDF);beforepdf=PdfReader(OUT/'backups'/PDF)
    pages=[]
    for i,p in enumerate(pdf.pages,1):
        t=p.extract_text() or '';write(f'page_text/page-{i:02}.txt',t)
        hits=[s for s in ['Multi-objective prioritization','Experimental validation and','Table 5','Fig. 9.','376.77','472.60','1040.35','180999'] if s in t]
        pages.append(dict(physical_page=i,characters=len(t),hits='; '.join(hits)))
    table('PDF_PAGE_MAP.csv',pages)
    write('BUILD_QA.json',json.dumps(dict(command='latexmk -xelatex -interaction=nonstopmode -file-line-error -halt-on-error main_elsevier.tex',exit_code=0,pages=len(pdf.pages),previous_pages=len(beforepdf.pages),warning_counts=metrics,previous_warning_counts=before,bib_entries=len(db.entries),cited_references=len(nums),pdf_sha256=sha(ROOT/PDF),protected_S41_S43_identical=True,table5_bytes_identical=True,author_seven_paragraphs_exact=True,temporary_jobname=False),indent=2))
    for n in ['main_elsevier.log','main_elsevier.blg','main_elsevier.fdb_latexmk','main_elsevier.aux','main_elsevier.bbl']:
        shutil.copyfile(ROOT/'manuscript/latex'/n,OUT/('build_'+n))
    diff=''
    for rel in [S4,BIB,WRAP]:
        x=(OUT/'backups'/rel).read_text(encoding='utf-8-sig');y=(ROOT/rel).read_text(encoding='utf-8-sig');diff+=''.join(difflib.unified_diff(x.splitlines(True),y.splitlines(True),fromfile=rel+'.before',tofile=rel))
    write('FORMAL_SOURCE_CHANGES.diff',diff)
    p=ROOT/'manuscript/latex/figures/fig9/fig9.png'
    with Image.open(p) as im: info=dict(path=p.relative_to(ROOT).as_posix(),sha256=sha(p),pixels=im.size,dpi=im.info.get('dpi'),bytes=p.stat().st_size,panels=['a scores','b hardness','c tensile','d XRD'],pixels_modified=False)
    write('FIG9_IDENTITY.json',json.dumps(info,indent=2))
    render=OUT/'pdf_pages';render.mkdir(exist_ok=True)
    subprocess.run(['pdftoppm','-scale-to','1100','-png',str(ROOT/PDF),str(render/'page')],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    images=sorted(render.glob('page-*.png'));thumbs=[]
    for p in images:
        im=Image.open(p).convert('RGB');im.thumbnail((390,540));tile=Image.new('RGB',(410,570),'#eeeeee');tile.paste(im,((410-im.width)//2,22));ImageDraw.Draw(tile).text((12,4),p.stem,fill='black');thumbs.append(tile)
    for start in range(0,len(thumbs),6):
        sheet=Image.new('RGB',(1230,1140),'white')
        for j,tile in enumerate(thumbs[start:start+6]):sheet.paste(tile,((j%3)*410,(j//3)*570))
        sheet.save(render/f'contact-{start//6+1}.jpg')
    print(json.dumps(dict(metrics=metrics,pages=len(pdf.pages),references=len(nums),figure=info),indent=2))
def baseline_worktree():
    wt=Path.home()/'.codex/worktrees/hea-s445-20261111'
    def run(*args):return subprocess.check_output(['git',*args],cwd=wt,text=True,encoding='utf-8').strip()
    assert run('diff','--cached','--name-only')==''
    copied=[]
    for p in (ROOT/'manuscript/latex').rglob('*'):
        if not p.is_file() or p.suffix not in ['.tex','.bib','.sty','.cls','.bst']:continue
        if any(x in p.relative_to(ROOT/'manuscript/latex').parts for x in ['exp','drafts','planning']):continue
        rel=p.relative_to(ROOT);q=wt/rel;q.parent.mkdir(parents=True,exist_ok=True)
        src=OUT/'backups'/rel if rel.as_posix() in [S4,BIB,WRAP] else p
        shutil.copyfile(src,q);copied.append(rel.as_posix())
    for rel in [HAND,'manuscript/README.md']:
        src=OUT/'backups'/rel if rel==HAND else ROOT/rel
        shutil.copyfile(src,wt/rel);copied.append(rel)
    run('add','--sparse','--',*copied)
    run('commit','-m','chore: preserve latest official local source before approved S4.4-S4.5 integration')
    base=run('rev-parse','HEAD');basebranch='codex/s44-s45-local-source-baseline-20261111';run('branch',basebranch,base)
    write('WORKTREE.json',json.dumps(dict(path=str(wt),base_commit=base,base_branch=basebranch,branch=BRANCH,remote_parent=BASE,checkout_recovery='First bulk partial-clone checkout failed with schannel EOF; sparse source-only read-tree -mu HEAD restored this new isolated worktree. Original checkout/index never altered.'),indent=2))
    print('Independent baseline',base,'changed files',run('diff','--name-only',BASE,base))
def evidence_and_protection():
    import pandas as pd
    rows=list(csv.DictReader((OUT/'BIBLIOGRAPHY_CHANGES.csv').open(encoding='utf-8-sig')))
    levels=[('RELEVANT_FULLTEXT_CONFIRMED','PR46 publisher-indexed Results3.4, Fig19/20, Table4','LDED AlCoCrFeNi2.1; distinct energy densities give different UTS and elongation optima','Do not transfer HV0.5 or processing-state values to A-D; no universal precision claim'),('ABSTRACT_CONFIRMED','Publisher abstract and highlights; original figures not independently acquired','LMD AlxCoCrFeNi, x0/.2/.45/.7/1; increasing Al changes FCC to mixed FCC/BCC to BCC/B2','Thermal history is not independently isolated by this composition series'),('RELEVANT_FULLTEXT_CONFIRMED','PR46 local primary PDF pp4-6, Fig4/6','LDED Co2CrFeNi2-Al-Ti after homogenization and aging; tensile and phase-resolved nanoindentation','Not as-clad A-D; interface localization language is broader than a phase-fraction correlation'),('ABSTRACT_CONFIRMED','Publisher abstract/highlights; original result figure numbers not confirmed','LPBF AlCoCrFeNiTi0.2; solid-state and solidification cracks with distinct stress/particle associations','Not sole B2 cause; not direct fracture mechanism of A-D'),('RELEVANT_FULLTEXT_CONFIRMED','Publisher Results Fig7a, Fig8, Fig13; PR46 evidence card','AlCrFe2Ni2 LPBF versus LDED; FCC affects crack-path/strain accommodation','Different chemistry/process and no demonstration that A-D contain no B2'),('ABSTRACT_CONFIRMED','Publisher abstract/highlights','SLM FeCoCrNi+1.5at.%Si; FCC subgrains, solid-solution and dislocation-loop interpretation','No original result panels independently verified; not A-D quantitative mechanism'),('PUBLISHER_TABLES_AND_ABSTRACT_CONFIRMED','Journal Table1 and abstract, not entire original paper read','Comparative data on hundreds of HEAs; FCC work hardening and strength/hardness/elongation ranges','Not a new laser-deposition experiment; cannot alone prove every mechanism in combined sentence')]
    table('CITATION_EVIDENCE_REVIEW.csv',[dict(**r,evidence_level=l,locator=loc,supports=s,does_not_support=n,author_text_action='PRESERVED_APPROVED_TEXT_WITH_EXPLICIT_REVIEW_STATUS') for r,(l,loc,s,n) in zip(rows,levels)])
    ranked=ROOT/'reports/derived_rep_cand_v1/11_REP_CAND_FULL_RANKING.csv';d=pd.read_csv(ranked)
    taskcols=['O1_hardness_benefit','O2_strength_threshold','O3_ductility_safety','O4_phase_safety','O5_applicability_boundary']
    t=ROOT/'manuscript/latex/exp/拉伸测试（江西）/拉伸/fig/ABCD_new_tensile_summary.csv';tensile=pd.read_csv(t).set_index('Group')
    expected=pd.read_csv(POOL/'CODEX_AD_FROZEN_AND_EXPERIMENT_VERSION_CHECK.csv')
    checked=[]
    for _,e in expected.iterrows():
        f=d[d.candidate_id_or_row==e.candidate_id].iloc[0];z=tensile.loc[e.alloy]
        for i,col in enumerate(taskcols,1):assert abs(float(f[col])-float(e['T'+str(i)]))<1e-12
        for x,y in [('Rp0.2_MPa','Rp02_MPa'),('UTS_MPa','UTS_MPa'),('Total_elongation_pct','EL_total_pct')]:assert abs(float(z[x])-float(e[y]))<1e-10
        checked.append(dict(alloy=e.alloy,candidate_id=e.candidate_id,pareto_rank=f.pareto_front_rank,**{f'T{i}':f[c] for i,c in enumerate(taskcols,1)},HV_mean=e.current_figure_HV_mean,HV_SD=e.current_figure_HV_SD,CV_percent=100*e.current_figure_HV_SD/e.current_figure_HV_mean,Rp02=z['Rp0.2_MPa'],UTS=z.UTS_MPa,total_EL=z.Total_elongation_pct))
    table('AD_READ_ONLY_VALUE_CHECK.csv',checked)
    trace=[]
    sources=[ranked,t,POOL/'CODEX_AD_FROZEN_AND_EXPERIMENT_VERSION_CHECK.csv',POOL/'CODEX_T4_NUMERICAL_IDENTITY_CHECK.json',POOL/'CODEX_HARDNESS_POINT_PROVENANCE_CHECK.csv',POOL/'CODEX_A_EXISTING_IDENTIFIER_BLOCK_CHECK.csv',ROOT/'manuscript/workflow_audits/experimental_feedback_candidate_route_v1_20260720/CURRENT_EXPERIMENTAL_DATA_V1.csv',ROOT/'manuscript/workflow_audits/ad_experimental_provenance_reconciliation_20261103/HARDNESS_FIXED10_RECONCILIATION.csv',ROOT/'outputs/feature_optimized_mainline_v2_refreeze_completion/build_refreeze_completion.py',ROOT/'outputs/feature_optimized_mainline_final_innovation_seal/build_final_innovation_seal.py',ROOT/'manuscript/workflow_audits/_rep_cand_v1_collaborative_screening/scripts/run_rep_cand_v1.py',ROOT/'manuscript/workflow_audits/_rep_cand_v1_collaborative_screening/scripts/rep_cand_utils.py',ROOT/'manuscript/latex/figures/fig9/fig9.png']
    sources+=list((OUT/'metadata').glob('*.json'))
    for p in sources:
        assert p.is_file(),p
        trace.append(dict(path=p.relative_to(ROOT).as_posix(),sha256=sha(p),bytes=p.stat().st_size,use='READ_ONLY_PROVENANCE',limitation='C/D original ten-point sets unresolved; no new model/SHAP execution'))
    table('SOURCE_TRACE_MAP.csv',trace)
    changes=[];allowed={S4,BIB,WRAP,HAND,PDF}
    for r in csv.DictReader((OUT/'PROTECTED_BEFORE.csv').open(encoding='utf-8-sig')):
        p=ROOT/r['path'];now=sha(p) if p.exists() else 'MISSING'
        auxiliary=p.parent==ROOT/'manuscript/latex' and p.name.startswith('main_elsevier.') and p.suffix in ['.aux','.bbl','.blg','.log','.out','.fls','.fdb_latexmk','.xdv','.gz','.toc']
        external=r['path']=='manuscript/latex/figures/fig9/fig9.psd' and now!=r['sha256']
        changes.append(dict(path=r['path'],before=r['sha256'],after=now,unchanged=now==r['sha256'],authorized=r['path'] in allowed or auxiliary,external_edit_observed=external))
    forbidden=[r for r in changes if not r['unchanged'] and not r['authorized'] and not r['external_edit_observed']]
    assert not forbidden,forbidden
    baseline=json.loads((OUT/'BASELINE.json').read_text());assert sha(ROOT/'.git/index')==baseline['index'];assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()==baseline['head']
    table('PROTECTED_HASH_COMPARISON.csv',changes)
    write('PROTECTED_ARTIFACT_CHECK.json',json.dumps(dict(files_checked=len(changes),unchanged=sum(r['unchanged'] for r in changes),authorized_modified=[r['path'] for r in changes if not r['unchanged'] and r['authorized']],external_changes=[r for r in changes if r['external_edit_observed']],unauthorized_agent_modified=forbidden,original_HEAD_unchanged=True,original_index_unchanged=True,fig9_PNG_unchanged=True,PSD_never_written_or_published_by_agent=True,models_loaded=False,models_trained=False,SHAP_recomputed=False,rankings_recomputed=False),indent=2))
    print('Numerical and protection checks passed;',len(changes),'hashes checked')
def stage_publication():
    cfg=json.loads((OUT/'WORKTREE.json').read_text());wt=Path(cfg['path'])
    def run(*args):return subprocess.check_output(['git',*args],cwd=wt,text=True,encoding='utf-8').strip()
    assert run('rev-parse','HEAD')==cfg['base_commit']
    files=[S4,BIB,WRAP,HAND,'manuscript/latex/figures/fig9/fig9.png',PDF]
    for rel in files:
        p=wt/rel;p.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(ROOT/rel,p)
    for p in OUT.rglob('*'):
        if not p.is_file() or any(x in p.relative_to(OUT).parts for x in ['backups','__pycache__']):continue
        if p.name in ['PUBLICATION.json']:continue
        rel=p.relative_to(ROOT);q=wt/rel;q.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,q);files.append(rel.as_posix())
    # The actual PDF is below GitHub's100MB limit. Store its real blob, not a pointer.
    others=[x for x in files if x!=PDF]
    run('-c','core.autocrlf=false','add','--sparse','-f','--',*others)
    obj=run('hash-object','-w','--no-filters',PDF);run('update-index','--add','--cacheinfo','100644',obj,PDF)
    assert int(run('cat-file','-s',obj))==(ROOT/PDF).stat().st_size
    names=run('-c','core.quotepath=false','diff','--cached','--name-only').splitlines()
    allowed=set(files)
    assert set(names)<=allowed,(set(names)-allowed)
    assert not any('/exp/' in x or '/models/' in x or x.endswith('.psd') for x in names)
    listing=[dict(path=x,sha256=sha(ROOT/x),bytes=(ROOT/x).stat().st_size) for x in names]
    table('FILES_MODIFIED.csv',listing)
    rel=(OUT/'FILES_MODIFIED.csv').relative_to(ROOT);shutil.copyfile(ROOT/rel,wt/rel);run('-c','core.autocrlf=false','add','--sparse','-f','--',rel.as_posix())
    run('commit','-m','manuscript: integrate author-approved S4.4-S4.5 and four-panel experimental Figure9')
    commit=run('rev-parse','HEAD');write('PUBLICATION.json',json.dumps(dict(commit=commit,branch=BRANCH,base_branch=cfg['base_branch'],base_commit=cfg['base_commit'],pdf_blob=obj),indent=2));print('Commit',commit);print(run('diff','--stat',cfg['base_commit'],commit))
def push_publication():
    cfg=json.loads((OUT/'WORKTREE.json').read_text());pub=json.loads((OUT/'PUBLICATION.json').read_text())
    args=['-c','http.version=HTTP/1.1','-c','http.postBuffer=157286400','-c','pack.window=0','-c','http.lowSpeedLimit=0','push','--no-thin','origin',cfg['base_branch']+':'+cfg['base_branch'],BRANCH+':'+BRANCH]
    print(git(*args))
    assert h.gh('/git/ref/heads/'+BRANCH)['object']['sha']==pub['commit']
    body='''## Scope\nSource-first integration of the author-approved S4.4 ending and seven-paragraph S4.5 opening. English headings only; no prose rewriting. Latest official Figure9 PNG retained byte-for-byte and synchronized with (a) scores, (b) hardness, (c) tensile, (d) XRD; full-width English caption. Table5 and S4.1-S4.3 retained. Six verified-identity references appended, Gerdt reused.\n\n## Verification\nActual official XeLaTeX/latexmk/BibTeX build:21 physical pages,71 cited references. Fatal/undefined citations/undefined references/duplicate labels/missing characters/overfull hbox:0. Existing overfull vbox2 unchanged; underfull hbox17 vs18. Table5 and S4.5 physical16; Figure9 physical17. All pages rendered/reviewed.\n\n## Review boundaries\nC/D original ten-point hardness/SD provenance remains open. Huang/Song/Lin remain abstract-level rather than full-text-confirmed; exact claim boundaries recorded. Approved wording retained for independent review. A concurrent local PSD edit was observed but never made, exported, reverted or uploaded by this task; active PNG unchanged.\n\n## Baseline and protection\nCompared against a separately preserved latest-local-source baseline (stacked on PR43), not stale master. Original dirty HEAD/index untouched. No models, predictions, rankings, SHAP, raw experiments or other image edits. No automatic merge. Audit: manuscript/workflow_audits/s44_s45_approved_integration_20261111/.'''
    prs=h.gh('/pulls',params={'state':'open','head':'chenyifan030206-png:'+BRANCH})
    pr=prs[0] if prs else h.gh('/pulls',method='POST',json={'title':'S4.4-S4.5: author-approved formal integration and experimental Figure9','head':BRANCH,'base':cfg['base_branch'],'body':body,'draft':True})
    pub.update(pr=pr['html_url'],pr_number=pr['number'],draft=pr['draft'],merged=pr.get('merged',False));write('PUBLICATION.json',json.dumps(pub,indent=2));print(json.dumps(pub,indent=2))
if __name__=='__main__':{'intake':intake,'metadata':metadata,'worktree':worktree,'text_patch':propose_text_patch,'bib_patch':bib_patch,'qa':qa,'baseline_worktree':baseline_worktree,'evidence':evidence_and_protection,'stage':stage_publication,'push':push_publication}[sys.argv[1]]()
