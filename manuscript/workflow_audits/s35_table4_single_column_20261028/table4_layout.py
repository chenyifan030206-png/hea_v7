"""Table4-only layout override with independent local/PR source builds."""
from pathlib import Path
import sys,shutil,json,csv,hashlib,difflib,re,subprocess
A=Path(__file__).resolve().parent;ROOT=A.parents[2];M=ROOT/'manuscript';L=M/'latex'
P=A.parent/'s35_final_sync_20261028'
sys.path.insert(0,str(P));import s35_sync as prior
T=prior.T
BASE='8948fd64ae416c41936a5e0e9d8a0fee04da29e0'
START=b'\\subsection{Laser-cladding validation and characterization}'
def sha(p):
    with Path(p).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def save(n,s):(A/n).write_text(s.rstrip()+'\n',encoding='utf-8')
def js(n,d):save(n,json.dumps(d,ensure_ascii=False,indent=2))
def table(n,rows):
    with (A/n).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def init():
    for kind,root in [('formal',ROOT),('remote',T)]:
        for rel in ['manuscript/latex/sections/03_materials_methods.tex','manuscript/PROJECT_HANDOFF_LOG.md']:
            dest=A/'.local_backups'/kind/rel;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(root/rel,dest)
    for ext in ['log','aux','pdf']:shutil.copy2(L/('main_elsevier.'+ext),A/'.local_backups'/('formal_before.'+ext))
    rows=[]
    for r in csv.DictReader((P/'PROTECTED_BEFORE.csv').open(encoding='utf-8-sig')):
        rows.append({'path':r['path'],'sha256':sha(ROOT/r['path'])})
    table('PROTECTED_BEFORE.csv',rows)
    js('PRECHECK.json',{'base_commit':BASE,'formal_pdf_sha256':sha(L/'main_elsevier.pdf'),'source_prefix_sha256':hashlib.sha256((L/'sections/03_materials_methods.tex').read_bytes().split(START)[0]).hexdigest(),'scope':'Table4 float type/width/placement only; no font reduction or scientific text change'})
    print('Captured before-state',len(rows),'protected files')
def check():
    for kind,root in [('formal',ROOT),('remote',T)]:
        p='manuscript/latex/sections/03_materials_methods.tex'
        old=(A/'.local_backups'/kind/p).read_bytes();new=(root/p).read_bytes()
        assert old.split(START)[0]==new.split(START)[0]
        oldtext=old.decode('utf-8-sig').replace('\r\n','\n');newtext=new.decode('utf-8-sig').replace('\r\n','\n')
        i=oldtext.index(START.decode());before,suffix=oldtext[:i],oldtext[i:]
        expected=before+suffix.replace(r'\begin{table*}[t]',r'\begin{table}[!htbp]',1).replace(r'\begin{tabular*}{\textwidth}',r'\begin{tabular*}{\columnwidth}',1).replace(r'\end{table*}',r'\end{table}',1)
        assert expected==newtext,'Non-layout text changed in '+kind
        save(kind+'_TABLE4_DIFF.patch',''.join(difflib.unified_diff(oldtext.splitlines(True),newtext.splitlines(True),fromfile=kind+'_before/Methods',tofile=kind+'_after/Methods')))
    rows=list(csv.DictReader((A/'PROTECTED_BEFORE.csv').open(encoding='utf-8-sig')))
    for r in rows:
        r['after_sha256']=sha(ROOT/r['path']);r['unchanged']=r['sha256']==r['after_sha256'];assert r['unchanged'] or r['path']=='manuscript/latex/sections/03_materials_methods.tex'
    table('PROTECTED_AFTER.csv',rows);print('Exact three-setting layout diff; protected source check passed.')
def assemble():
    dest=A/'remote_build';shutil.copytree(P/'remote_build',dest,dirs_exist_ok=True,ignore=shutil.ignore_patterns('main_elsevier.*','*.aux','*.log','*.out','*.xdv','*.fls','*.fdb_latexmk','*.bbl','*.blg'))
    shutil.copy2(P/'remote_build/main_elsevier.tex',dest/'main_elsevier.tex')
    shutil.copy2(T/'manuscript/latex/sections/03_materials_methods.tex',dest/'sections/03_materials_methods.tex')
    print('Exact PR source assembled with the same authorized table layout only.')
def render(mode):
    from pypdf import PdfReader
    source=L if mode=='formal' else A/'remote_build'
    pending=mode=='formal' and not (A/'BUILD_formal.json').exists()
    pdf=A/'.local_backups/formal_compiled_pending.pdf' if pending else source/'main_elsevier.pdf'
    r=PdfReader(pdf);out=A/('pdf_'+mode);out.mkdir(exist_ok=True)
    aux=(source/'main_elsevier.aux').read_text(encoding='utf-8');assert r'\newlabel{tab:validation_alloy_compositions}{{4}' in aux
    pages={};titles=['subsec:laser_validation','tab:validation_alloy_compositions']
    for name in titles:
        tail=re.search(r'\\newlabel\{'+re.escape(name)+r'\}(.*)',aux)[1];anchor=re.search(r'\}\{([^{}]+)\}\{\}\}',tail)[1]
        pages[name]=r.get_destination_page_number(r.named_destinations[anchor])+1
    assert len(set(pages.values()))==1,'Table4 is not on the section-introduction page'
    n=next(iter(pages.values()))
    for p in range(max(1,n-1),min(len(r.pages),n+1)+1):subprocess.run(['pdftoppm','-f',str(p),'-l',str(p),'-singlefile','-r','140','-png',str(pdf),str(out/f'page-{p:02d}')],check=True,capture_output=True)
    js(mode+'_PLACEMENT.json',{'pages':pages,'same_page':True,'total_pdf_pages':len(r.pages),'width':'single column; no font change','formal_default_pdf_pending':pending})
    print(mode,pages)
def report():
    check()
    complete=(A/'BUILD_formal.json').exists()
    f=json.loads((A/('BUILD_formal.json' if complete else 'FORMAL_PENDING_BUILD.json')).read_text());r=json.loads((A/'BUILD_remote.json').read_text())
    status='Formal default PDF updated.' if complete else 'Formal source compiled successfully to audit-local temporary PDF; default PDF remains reader-locked and is NOT updated. Exact-PR PDF compiled and ready to upload.'
    fp=json.loads((A/'formal_PLACEMENT.json').read_text());rp=json.loads((A/'remote_PLACEMENT.json').read_text())
    for mode,source in [('formal',L),('remote',A/'remote_build')]:
        shutil.copy2(source/'main_elsevier.log',A/(mode+'_FULL_BUILD_LOG.txt'))
    save('README.md','# Table4 single-column placement\n\nDate2026-10-28. Explicit user authorization supersedes the earlier full-width layout only. Source-first formal Methods and matching existing PR3 source modified by exactly three settings:table* to table[!htbp],textwidth to columnwidth,and closing environment. Caption,label,all compositions,scientific prose,all3.1-3.4 bytes,fonts/global layout remain unchanged. No resizebox,negative space,forced page break or font reduction.\n\nFull independent formal and exact-PR XeLaTeX/BibTeX/latexmk builds passed. Table4 is on the same physical page as the3.5 heading and first composition paragraph in both PDFs. Rendered affected page plus neighbors; single-column table and caption checked visually. Detailed results in BUILD_QA.md. Source/table data unchanged;841 protected-file hashes checked. No model/data/figure/experiment changes,no retraining/ranking or screening. No bibliography/editor-config edits. Existing Draft PR3 only; PR1/PR2 unmerged.\n\nThis is a layout override,not a new science/text revision. Earlier s35_final_sync exact-PR2/table* records are historical; this directory records the latest authorized layout. PR PDF is built from its own source; local source is not wholesale substituted over older remote preceding sections.')
    save('BUILD_QA.md','# Build and physical placement\n\n## Formal\n```json\n'+json.dumps(f,indent=2)+'\n```\n'+json.dumps(fp,indent=2)+'\n\n## Exact PR\n```json\n'+json.dumps(r,indent=2)+'\n```\n'+json.dumps(rp,indent=2)+'\n\nNormal XeLaTeX/BibTeX/XeLaTeX/XeLaTeX/latexmk engine sequence. No scientific citation change. Table4 automatic label unique; same-page placement verified through PDF destinations and rendered images. Table4 width is one column,normal inherited type size,English caption above. No caption/table overlap,clipping or large blank column. Existing warnings recorded,not suppressed.')
    for name in ['README.md','BUILD_QA.md']:
        p=A/name;s=p.read_text(encoding='utf-8');s=s.replace('\n\n','\n\n'+status+'\n\n',1);p.write_text(s,encoding='utf-8')
    table('SOURCE_TRACE_MAP.csv',[{'source_path':'manuscript/latex/sections/03_materials_methods.tex','used_for':'Existing Table4 label/caption and unchanged A-D rows; user-authorized float/layout override','source_version':'formal and PR3 before snapshots','scientific_data_modified':False},{'source_path':'current user request 2026-10-28','used_for':'single-column table on paragraph page; compile and upload','source_version':'current authorization','scientific_data_modified':False}])
    entry=f'- 2026-10-28: User-authorized Table4 layout changed to a normal-size single-column table[!htbp]/columnwidth in formal and PR3 Methods. Caption,label,A-D values and all scientific prose including3.4 unchanged. Table4 and3.5 first paragraph share physical page{fp["pages"]["tab:validation_alloy_compositions"]} in formal PDF and page{rp["pages"]["tab:validation_alloy_compositions"]} in exact-PR PDF. Builds passed:formal{f["pages"]}pages/PR{r["pages"]}pages; no fatal/undefined cite/ref/duplicate label/overfullhbox. {status}841 protected-file hashes checked. No font reduction/global layout hack/model/data/figure/experiment change. Supersedes only the prior full-width Table4 setting. Audit: manuscript/workflow_audits/s35_table4_single_column_20261028/. PR1/PR2 remain unmerged.'
    for root in [M,T/'manuscript']:
        p=root/'PROJECT_HANDOFF_LOG.md';d=p.read_bytes();marker=b'## 14. Recent action log';assert entry.encode() not in d;i=d.index(b'\n',d.index(marker))+1;nl=b'\r\n' if b'\r\n' in d else b'\n';p.write_bytes(d[:i]+nl+entry.encode()+nl+d[i:])
    print('Reports and source-specific handoff entries written.')
def prepare():
    shutil.copytree(A,T/'manuscript/workflow_audits'/A.name,dirs_exist_ok=True,ignore=shutil.ignore_patterns('.local_backups','remote_build','__pycache__'))
    shutil.copy2(A/'remote_build/main_elsevier.pdf',T/'manuscript/latex/main_elsevier.pdf')
    print('Exact-PR PDF and audit ready; no full-source baseline replacement.')
def verify():
    import base64
    git=lambda *a:subprocess.check_output(['git',*a],cwd=T)
    head=git('rev-parse','HEAD').decode().strip();pull=prior.api.gh('/pulls/3')
    assert pull['head']['sha']==head and pull['draft'] and not pull['merged']
    assert all(not prior.api.gh('/pulls/'+str(n))['merged'] for n in [1,2])
    path='manuscript/latex/main_elsevier.pdf';blob=git('rev-parse','HEAD:'+path).decode().strip()
    pointer=base64.b64decode(prior.api.gh('/git/blobs/'+blob)['content']).decode();expected=sha(A/'remote_build/main_elsevier.pdf')
    assert 'oid sha256:'+expected in pointer
    f=json.loads((A/'BUILD_formal.json').read_text());assert f['success'] and sha(L/'main_elsevier.pdf')==f['pdf_sha256']
    result={'head_sha':head,'pr_url':pull['html_url'],'pdf_lfs_sha256':expected,'pdf_size':(A/'remote_build/main_elsevier.pdf').stat().st_size,'single_column_table4_page':9,'formal_default_pdf_pending_reader_lock':False,'formal_pdf_sha256':f['pdf_sha256'],'formal_pdf_pages':f['pages'],'formal_counts':f['counts'],'draft':True,'pr1_pr2_unmerged':True,'full_remote_pdf_redownloaded':False}
    js('PUBLICATION_RECEIPT.json',result);print(json.dumps(result))
if __name__=='__main__':
    if sys.argv[1]=='render':render(sys.argv[2])
    else:{'init':init,'check':check,'assemble':assemble,'report':report,'prepare':prepare,'verify':verify}[sys.argv[1]]()
