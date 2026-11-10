"""Author-locked source-first S4.4 integration; original dirty index is never used."""
from pathlib import Path
import sys,os,json,csv,re,hashlib,shutil,base64,difflib,subprocess,collections
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent;LATEX=ROOT/'manuscript/latex'
sys.path.insert(0,str(ROOT/'manuscript/workflow_audits/s43_final_integration_20261104'))
from core39 import h,git,G,sha,blobid
PRIOR=ROOT/'manuscript/workflow_audits/s44_literature_audit_20261109'
SOURCE=Path(r'C:\Users\user\.codex\attachments\4b7fe565-72ce-4464-a952-8457a3da3f71\已粘贴的文本.txt')
BRANCH='codex/s44-approved-manuscript-integration-20261109'
BASEBRANCH='codex/s44-local-source-baseline-20261109'
BASE='6f9a43376e33e60d288436a52e1d4dfe7276b15c'
S4='manuscript/latex/sections/04_results_discussion.tex';BIB='manuscript/latex/bib/references.bib'
F8='manuscript/latex/figures/fig8/fig8.tex';F9='manuscript/latex/figures/fig9/fig9.tex';PDF='manuscript/latex/main_elsevier.pdf';HAND='manuscript/PROJECT_HANDOFF_LOG.md'
ALLOWED={S4,BIB,F8,F9,PDF,HAND}
KEYS=['Khatamsaz2023_ConstrainedMOBO','Greenacre2021_CompositionalData','Moitzi2024_TradeoffAlloys','Li2023_MaterialsDistributionShift','Wen2025_RHEAMultiObjectiveExperimental','Liao2024_UnsupervisedExtrapolation']
def write(n,s):
    p=OUT/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s,encoding='utf-8')
def table(n,rows):
    rows=list(rows);p=OUT/n;p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(k for r in rows for k in r)));w.writeheader();w.writerows(rows)
def split_s44(data):
    a=data.index(b'\\subsection{Applicability-aware candidate prioritization and validation-composition selection}')
    b=data.index(b'\\subsection{',a+12)
    return data[:a],data[a:b],data[b:]
def norm(b):return b.decode('utf-8-sig').replace('\r\n','\n').replace('\r','')
def original(*args):return subprocess.check_output(['git',*args],cwd=ROOT,text=True,encoding='utf-8').strip()
def setup():
    assert not (OUT/'BASELINE.json').exists()
    write('AUTHOR_APPROVED_TASK.txt',SOURCE.read_text(encoding='utf-8-sig'))
    protected=[]
    for r in csv.DictReader((PRIOR/'PROTECTED_BEFORE.csv').open(encoding='utf-8-sig')):
        p=ROOT/r['path']
        if p.exists():protected.append(dict(path=r['path'],sha256=sha(p),bytes=p.stat().st_size,allowed_change=r['path'] in ALLOWED or (p.parent==LATEX and p.name.startswith('main_elsevier.') and p.suffix in ['.aux','.bbl','.blg','.log','.out','.fls','.fdb_latexmk','.xdv','.gz','.toc'])))
    table('PROTECTED_BEFORE.csv',protected)
    # Back up current official source plus all build-relevant dependencies, not history/data.
    backs=[]
    for p in LATEX.rglob('*'):
        if p.is_file() and (p.suffix in ['.tex','.bib','.cls','.sty','.bst'] or p==ROOT/PDF or (p.parent==LATEX and p.name.startswith('main_elsevier.'))):
            if '/exp/' in p.as_posix() or '/drafts/' in p.as_posix() or '/planning/' in p.as_posix():continue
            rel=p.relative_to(ROOT).as_posix();q=OUT/'backups'/rel;q.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,q);backs.append(dict(path=rel,sha256=sha(p),bytes=p.stat().st_size))
    for rel in [HAND,'manuscript/REPOSITORY_MANAGEMENT.md']:
        p=ROOT/rel;q=OUT/'backups'/rel;q.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,q)
    table('BACKUP_MANIFEST.csv',backs)
    write('BASELINE.json',json.dumps(dict(base=BASE,branch=BRANCH,base_branch=BASEBRANCH,local_head=original('rev-parse','HEAD'),local_index=sha(ROOT/'.git/index'),task_sha256=sha(SOURCE),pdf_before_sha256=sha(ROOT/PDF)),indent=2))
    # Preserve the exact local active baseline as source blobs for a narrowly scoped stacked PR.
    files=[]
    for p in (OUT/'backups/manuscript/latex').rglob('*'):
        if p.is_file() and p.suffix in ['.tex','.bib','.cls','.sty','.bst']:
            files.append(dict(path='manuscript/latex/'+p.relative_to(OUT/'backups/manuscript/latex').as_posix(),backup=p.relative_to(OUT).as_posix()))
    table('LOCAL_SOURCE_BASELINE_FILES.csv',files)
    print('BACKED UP',len(backs),'files; protection baseline',len(protected))
def check_numbers():
    import pandas as pd,numpy as np
    p=ROOT/'reports/derived_rep_cand_v1/11_REP_CAND_FULL_RANKING.csv';d=pd.read_csv(p)
    shortlist=ROOT/'reports/derived_rep_cand_v1/12_REP_CAND_SHORTLIST.csv';ss=pd.read_csv(shortlist)
    scores=['O1_hardness_benefit','O2_strength_threshold','O3_ductility_safety','O4_phase_safety','O5_applicability_boundary']
    rows=[]
    for a,cid,comp in [('A','CAND_28842',[22,21,32,16,4,5]),('B','CAND_46825',[25,19,23,23,4,6]),('C','CAND_41073',[24,20,23,23,4,6]),('D','CAND_13154',[20,16,34,24,4,2])]:
        r=d[d.candidate_id_or_row==cid].iloc[0];v=ss[ss.source_candidate_id_or_row==cid].iloc[0]
        assert np.allclose(r[['Fe','Co','Ni','Cr','Al','Ti']].astype(float),comp)
        assert int(r.pareto_front_rank)==0
        row=dict(alloy=a,candidate_id=cid,composition=''.join(el+str(x) for el,x in zip(['Fe','Co','Ni','Cr','Al','Ti'],comp)),pareto_rank=int(r.pareto_front_rank),domain=r.OOD_warning,frozen_role=v.REP_role,full_rank=int(r.REP_rank),S_1_4=float(r[scores[:4]].astype(float).mean()))
        row.update({f'T{i+1}':float(r[c]) for i,c in enumerate(scores)});rows.append(row)
    b=next(r for r in rows if r['alloy']=='B');c=next(r for r in rows if r['alloy']=='C')
    vals=dict(total=len(d),ranks=d.pareto_front_rank.value_counts().to_dict(),domain=d.OOD_warning.value_counts().to_dict(),BC_T1_drop_full_percent=(b['T1']-c['T1'])/b['T1']*100,BC_T1_drop_display_percent=(.844-.712)/.844*100,author_display_percent=15.6,role_order_from_frozen_shortlist=['B primary','C near-neighbor','D ductility-safe','A phase-safe'],source_sha256=sha(p),shortlist_sha256=sha(shortlist),rerun=False)
    assert len(d)==75885
    table('AD_FROZEN_VALUE_CHECK.csv',rows);write('NUMERICAL_QA.json',json.dumps(vals,indent=2));print(json.dumps(vals,indent=2))
def bibliography():
    import bibtexparser
    raw=(ROOT/BIB).read_bytes();db=bibtexparser.loads(norm(raw));ids=[e['ID'] for e in db.entries]
    assert len(ids)==len(set(ids)) and not re.search(r'^(<<<<<<<|=======|>>>>>>>)',norm(raw),re.M)
    proposals=bibtexparser.loads((PRIOR/'EXTENDED_REFERENCES_REVIEW_ONLY.bib').read_text(encoding='utf-8')).entries
    add=[];audit=[];dois={e.get('doi','').lower():e['ID'] for e in db.entries if e.get('doi')}
    source=(PRIOR/'CODEX_REFERENCE_DOI_AUDIT.csv')
    metadata={r['bib_key']:r for r in csv.DictReader(source.open(encoding='utf-8-sig'))}
    for key in KEYS:
        m=metadata[key];existing=next((e for e in db.entries if e['ID']==key),None)
        if existing:assert existing.get('doi','').lower()==m['doi'].lower()
        else:
            assert m['doi'].lower() not in dois,(key,dois.get(m['doi'].lower()))
            e=next(e for e in proposals if e['ID']==key);b=bibtexparser.bibdatabase.BibDatabase();b.entries=[e]
            add.append(bibtexparser.dumps(b));dois[e['doi'].lower()]=key
        audit.append(dict(key=key,doi=m['doi'],action='KEEP_EXISTING' if existing else 'APPEND_VERIFIED_ENTRY',evidence_status=m['reading_depth'],source=m['primary_url']))
    newline=b'\r\n' if b'\r\n' in raw else b'\n'
    (ROOT/BIB).write_bytes(raw+newline+newline.join(x.encode('utf-8').replace(b'\n',newline) for x in add))
    after=bibtexparser.loads(norm((ROOT/BIB).read_bytes())).entries
    assert after[:len(db.entries)]==db.entries
    table('BIBLIOGRAPHY_CHANGES.csv',audit);print('ADDED',len(add),'entries; originals',len(db.entries),'retained')
if __name__=='__main__':{'setup':setup,'numbers':check_numbers,'bib':bibliography}[sys.argv[1]]()
