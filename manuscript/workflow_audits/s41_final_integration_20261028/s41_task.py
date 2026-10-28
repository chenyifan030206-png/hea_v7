"""Scoped author-text integration and read-only evidence auditing; no model imports."""
from pathlib import Path
import sys,json,csv,hashlib,shutil,re,subprocess,base64,difflib
ROOT=Path(__file__).resolve().parents[3]
A=Path(__file__).resolve().parent
L=ROOT/'manuscript/latex'
sys.path.insert(0,str(A.parent/'s34_final_integration_20261028'))
import s34_task as api
PIN='2515c4bb0fbd10b3fe17d0297f39d747c374cfc0'
START=b'\\subsection{Data adequacy and task-role support}'
END=b'\\subsection{Feature-optimized surrogate performance and final out-of-fold diagnostics}'
KEYS=['SmallDataMaterialsML2023','Alvi2025_UncertaintyAwareHEA','CompositionHardnessHEA2023','Liu2025_MLCladdingStrengthDuctility','Guo2025MLPhaseFramework','Wu2025GANPhasePrediction','B2AnalyticalParameterHEA2025']
DOIS=['10.1038/s41524-023-01000-z','10.1038/s41524-025-01811-2','10.1016/j.jallcom.2023.171735','10.1016/j.msea.2025.148788','10.1007/s40745-025-00657-1','10.1039/D4CP04496G','10.1016/j.jallcom.2025.179950']
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def write(n,s):
    p=A/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s,encoding='utf-8')
def js(n,v):write(n,json.dumps(v,ensure_ascii=False,indent=2)+'\n')
def table(n,rows):
    p=A/n;p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def fetch(path):
    v=api.gh('/contents/'+path,params={'ref':PIN});data=base64.b64decode(v['content'])
    assert hashlib.sha1(f'blob {len(data)}\0'.encode()+data).hexdigest()==v['sha']
    return data
def init():
    assert api.gh('')['private']
    write('.gitignore','.local_backups/\nremote_build/\n__pycache__/\n')
    package=A/'handoff_package';package.mkdir(exist_ok=True)
    rows=[]
    for name in ['README.md','AUTHOR_APPROVED_SECTION_4_1.tex','CODEX_TASK_S41_FINAL.md','BIBLIOGRAPHY_VERIFICATION.csv','SOURCE_SCOPE_AND_QA.md']:
        path='manuscript/latex/drafts/ch04_s41_codex_final_handoff_20261028/'+name
        p=package/name;p.write_bytes(fetch(path));rows.append({'path':path,'commit':PIN,'sha256':sha(p),'role':'immutable author handoff'})
    assert sha(package/'AUTHOR_APPROVED_SECTION_4_1.tex')=='5e7db7253f5b1306ee42a7bc754d12e03a80c09b91e6d0549f32e494e8b13e4d'
    for path in ['local_skills/hea-v7-results-discussion-writing/SKILL.md']+['local_skills/hea-v7-results-discussion-writing/references/'+x+'.md' for x in ['section_4_logic_and_evidence_gates','chinese_rhetoric_and_paragraph_protocol','journal_benchmark_analysis']]:
        p=A/'handoff_package'/path;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(fetch(path));rows.append({'path':path,'commit':PIN,'sha256':sha(p),'role':'read-only writing governance; author text takes precedence'})
    table('HANDOFF_PROVENANCE.csv',rows)
    for path in ['manuscript/latex/sections/04_results_discussion.tex','manuscript/latex/bib/references.bib','manuscript/PROJECT_HANDOFF_LOG.md','manuscript/latex/main_elsevier.pdf','manuscript/latex/main_elsevier.log','manuscript/latex/main_elsevier.aux','manuscript/latex/main_elsevier.bbl']:
        p=A/'.local_backups/formal'/path;p.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(ROOT/path,p)
    before=[]
    for p in sorted(L.rglob('*')):
        if p.is_file() and (len(p.relative_to(L).parts)>1 or p.suffix=='.tex'):
            before.append({'path':p.relative_to(ROOT).as_posix(),'sha256':sha(p)})
    for rel in ['reports/feature_optimized_mainline_v2_refreeze_completion/03_v2_candidate_scores.csv','reports/derived_rep_cand_v1/11_REP_CAND_FULL_RANKING.csv']:
        before.append({'path':rel,'sha256':sha(ROOT/rel)})
    for p in sorted((ROOT/'data/releases').glob('*.csv')):before.append({'path':p.relative_to(ROOT).as_posix(),'sha256':sha(p)})
    table('PROTECTED_BEFORE.csv',before)
    write('README.md','# Section 4.1 final integration\n\nAuthor-approved text only; formal source-first. No figure redraw or data/model computation. Source and layout gate remains provisional until known Figure 4a membership bias and approved-wording evidence questions are reviewed. Full results will be appended after actual checks.\n')
    print('Immutable handoff archived, exact author SHA verified, protected files snapshotted:',len(before))
def metadata():
    out=[]
    for key,doi in zip(KEYS,DOIS):
        response=api.public_get('https://api.crossref.org/works/'+doi);response.raise_for_status();v=response.json()['message']
        fields={x:v.get(x) for x in ['DOI','title','author','container-title','volume','issue','page','article-number','published','published-online','published-print','URL','link']}
        js('metadata/'+key+'.json',fields)
        out.append({'key':key,'doi':v['DOI'],'title':'; '.join(v.get('title',[])),'authors':'; '.join(x.get('given','')+' '+x.get('family','') for x in v.get('author',[])),'journal':'; '.join(v.get('container-title',[])),'volume':v.get('volume',''),'issue':v.get('issue',''),'pages_or_article':v.get('page',v.get('article-number','')),'published':v.get('published',{}),'source':'https://api.crossref.org/works/'+doi})
    table('CROSSREF_IDENTITY_CHECK.csv',out);print(json.dumps(out,ensure_ascii=False))
def integrate():
    p=L/'sections/04_results_discussion.tex';old=p.read_bytes();author=(A/'handoff_package/AUTHOR_APPROVED_SECTION_4_1.tex').read_bytes()
    i=old.index(START);j=old.index(END);assert i<j
    new=old[:i]+author.rstrip()+b'\n\n'+old[j:]
    assert new.count(b'\\input{figures/fig4/fig4_data_task_role}')==1
    assert set(re.findall(rb'\\cite\{([^}]+)\}',author))
    p.write_bytes(new)
    write('FORMAL_SECTION_DIFF.patch',''.join(difflib.unified_diff(old.decode('utf-8-sig').splitlines(True),new.decode('utf-8-sig').splitlines(True),fromfile='before/04_results_discussion.tex',tofile='after/04_results_discussion.tex')))
    js('AUTHOR_TEXT_CHECK.json',{'approved_sha256':sha(A/'handoff_package/AUTHOR_APPROVED_SECTION_4_1.tex'),'integrated_body_matches_approved':new[i:new.index(END)].strip()==author.strip(),'suffix_4_2_onward_unchanged':new[new.index(END):]==old[j:],'prefix_unchanged':new[:i]==old[:i]})
    print('Only Section 4.1 span replaced; approved text exact, prefix and 4.2 onward bytes preserved.')
if __name__=='__main__':{'init':init,'metadata':metadata,'integrate':integrate}[sys.argv[1]]()
