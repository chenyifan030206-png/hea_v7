"""Narrow author-requested heading/response wording correction; no science rerun."""
from pathlib import Path
import sys, json, hashlib, re, shutil, difflib, csv, base64, subprocess
ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'manuscript/workflow_audits/s44_approved_integration_20261109'))
from integrate44 import h, git, blobid
S4='manuscript/latex/sections/04_results_discussion.tex'
HAND='manuscript/PROJECT_HANDOFF_LOG.md'
README='manuscript/README.md'
PDF='manuscript/latex/main_elsevier.pdf'
PARENT='3bb026dd0b7be6848565f9775715dd2dfaf06215'
BRANCH='codex/s44-approved-manuscript-integration-20261109'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def write(name,text): (OUT/name).write_text(text,encoding='utf-8')
def setup():
    assert not (OUT/'before.json').exists()
    rows=[]
    source=ROOT/'manuscript/workflow_audits/s44_approved_integration_20261109/PROTECTED_BEFORE.csv'
    for r in csv.DictReader(source.open(encoding='utf-8-sig')):
        p=ROOT/r['path']
        if p.exists():rows.append(dict(path=r['path'],sha256=sha(p)))
    write('before.json',json.dumps(rows,indent=2))
    for rel in [S4,HAND,README,PDF,'manuscript/latex/main_elsevier.log']:
        dest=OUT/'backups'/rel;dest.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(ROOT/rel,dest)
    for p in ['README.md',README,'AGENTS.md']:
        d=h.gh('/contents/'+p+'?ref='+PARENT)
        write('GITHUB_'+p.replace('/','_'),base64.b64decode(d['content']).decode('utf-8-sig'))
    write('README.md','''# S4.4 heading and response wording correction - 2026-11-10

Author request: read live GitHub README rules before writing; retain English section headings; clarify formal-source versus unmerged-branch visibility; replace the displayed mean equation with the exact author wording.

Scope: Results S4.4 heading and one paragraph only, manuscript README workflow rule, handoff record, actual PDF/build auxiliary outputs, this audit. No references, numeric values, other scientific prose, images or frozen artifacts changed. Before editing, GitHub root README, manuscript README and AGENTS were fetched at PR43 head 3bb026dd0b7be6848565f9775715dd2dfaf06215. Local official source and active inputs were inspected. Historical planning documents disagree with newer A-D/evidence-bounded decisions; they were not reapplied.

The prior approved S4.4 was already present in the official local Results file. GitHub default master was not changed because PR43 remains deliberately unmerged. Source-first is retained; no automatic merge is authorized.

Read: project handoff, Introduction, three required planning files, writing rulebook, main Elsevier entry, current Results, preceding S4.4 audit and PDF skill. Backups are local only. See QA.json, CHANGE.diff and PROTECTION.json for actual post-build results.
''')
    write('SOURCE_TRACE_MAP.csv','item,source,action\nheading,prior S4.4 English heading,restore English heading\nresponse definition,user request 2026-11-10,replace displayed mean with author sentence\nworkflow,GitHub README and user request 2026-11-10,record read-before-write and English-heading rules\n')
    print('Backed up official source/PDF; recorded protection baseline and live GitHub rules')
def check():
    from pypdf import PdfReader
    old=(OUT/'backups'/S4).read_bytes();new=(ROOT/S4).read_bytes()
    a=old.index('\\subsection{适用域约束'.encode());b=old.index(b'\\subsection{',a+12)
    c=new.index(b'\\subsection{Applicability-aware');d=new.index(b'\\subsection{',c+12)
    assert old[:a]==new[:c] and old[b:]==new[d:]
    assert b'\\mathrm{mean}' not in new[c:d]
    for p in (ROOT/'manuscript/latex/sections').glob('*.tex'):
        for title in re.findall(r'\\(?:section|subsection|subsubsection)\{([^{}]*)\}',p.read_text(encoding='utf-8-sig')):
            assert not re.search('[\u4e00-\u9fff]',title),(p,title)
    changed=[]
    for r in json.loads((OUT/'before.json').read_text()):
        p=ROOT/r['path']
        if not p.exists() or sha(p)!=r['sha256']:changed.append(r['path'])
    allowed={S4,HAND,README,PDF}
    unexpected=[p for p in changed if p not in allowed and not (Path(p).parent.as_posix()=='manuscript/latex' and Path(p).name.startswith('main_elsevier.') and Path(p).suffix in ['.aux','.bbl','.blg','.log','.out','.fls','.fdb_latexmk','.xdv','.gz','.toc'])]
    external=[]
    intro='manuscript/latex/sections/01_introduction.tex'
    if intro in unexpected:
        remote=base64.b64decode(h.gh('/contents/'+intro+'?ref='+PARENT)['content']).decode('utf-8-sig')
        assert remote.rstrip().replace('\r\n','\n')==(ROOT/intro).read_text(encoding='utf-8-sig').rstrip()
        external.append(dict(path=intro,reason='External editor saved trailing whitespace only during this task; not edited, reverted or uploaded by this task; normalized text matches published baseline.'))
        unexpected.remove(intro)
    assert not unexpected,unexpected
    write('PROTECTION.json',json.dumps(dict(checked=len(json.loads((OUT/'before.json').read_text())),changed=changed,unexpected=unexpected,external_editor_changes=external,outside_s44_bytes_unchanged=True,all_section_headings_english=True),indent=2))
    log=(ROOT/'manuscript/latex/main_elsevier.log').read_text(encoding='utf-8',errors='replace')
    qa={name:len(re.findall(pattern,log,re.I)) for name,pattern in {'fatal':r'Fatal error','undefined_citation':r'Citation[^\n]*undefined','undefined_reference':r'Reference[^\n]*undefined','duplicate_labels':r'multiply defined','overfull_hbox':r'Overfull \\hbox','underfull_hbox':r'Underfull \\hbox','overfull_vbox':r'Overfull \\vbox','missing_characters':r'Missing character'}.items()}
    doc=PdfReader(ROOT/PDF);qa.update(pages=len(doc.pages),pdf_sha256=sha(ROOT/PDF));hits=[]
    for i,page in enumerate(doc.pages):
        text=page.extract_text();compact=re.sub(r'\s+','',text)
        if '以4项任务的平均值表征响应水平' in compact:
            hits.append(i+1)
            subprocess.run(['pdftoppm','-f',str(i+1),'-l',str(i+1),'-scale-to','1600','-png',str(ROOT/PDF),str(OUT/'page')],check=True)
    assert hits,'New wording not found in fresh PDF'
    qa['new_wording_physical_pages']=hits
    write('QA.json',json.dumps(qa,indent=2))
    write('CHANGE.diff',''.join(difflib.unified_diff(old.decode('utf-8').splitlines(True),new.decode('utf-8').splitlines(True),fromfile='before/'+S4,tofile='after/'+S4)))
    shutil.copyfile(ROOT/'manuscript/latex/main_elsevier.log',OUT/'main_elsevier.log')
    print(json.dumps(qa,indent=2))
def publish():
    from publish44 import put_files
    assert h.gh('/git/ref/heads/'+BRANCH)['object']['sha']==PARENT
    git('fetch','--depth=1','origin','refs/heads/'+BRANCH)
    files={p:(ROOT/p).read_bytes() for p in [S4,HAND,README,PDF]}
    for p in OUT.iterdir():
        if p.is_file() and p.name not in ['PUBLICATION.json']:files[p.relative_to(ROOT).as_posix()]=p.read_bytes()
    commit=put_files(PARENT,files,'s44-heading-fix-20261110.index','manuscript: retain English S4.4 heading and describe response mean in prose')
    local='refs/heads/codex/s44-heading-response-fix-20261110'
    git('update-ref',local,commit)
    git('-c','http.version=HTTP/1.1','-c','http.postBuffer=157286400','-c','pack.window=0','-c','http.lowSpeedLimit=0','push','--no-thin','origin',local+':refs/heads/'+BRANCH)
    assert h.gh('/git/ref/heads/'+BRANCH)['object']['sha']==commit
    tree=h.gh('/git/trees/'+commit+'?recursive=1');remote={x['path']:x['sha'] for x in tree['tree'] if x['type']=='blob'}
    assert all(remote.get(p)==blobid(data) for p,data in files.items())
    write('PUBLICATION.json',json.dumps(dict(commit=commit,pr='https://github.com/chenyifan030206-png/hea_v7/pull/43',all_uploaded_blobs_match=True,pdf_sha256=sha(ROOT/PDF)),indent=2))
    h.gh('/issues/43/comments',method='POST',json={'body':'Author follow-up 2026-11-10: restored English S4.4 heading; replaced displayed mean(T1-T4) equation with the exact requested prose. All active chapter headings checked English. Added live-GitHub-read-before-writing rule to manuscript README. Actual PDF rebuilt; see new audit QA/protection records. Formal source already contained the prior integration; default branch remains unchanged because PR43 is unmerged. Commit: '+commit})
    print('UPLOADED',commit)
if __name__=='__main__':{'setup':setup,'check':check,'publish':publish}[sys.argv[1]]()
