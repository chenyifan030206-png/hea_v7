"""Source-first, subsection-only integration; no experimental or model mutation."""
from pathlib import Path
import sys,json,csv,hashlib,subprocess,base64,shutil,difflib,re
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'s34_final_integration_20261028'))
import s34_task as api
A=Path(__file__).resolve().parent
ROOT=A.parents[2];M=ROOT/'manuscript';L=M/'latex'
PREV=A.parent/'s34_final_integration_20261028'
REF='1807077218d528444fb8b3de03b4804dd07a074f'
T=api.T
START=b'\\subsection{Laser-cladding validation and characterization}'

def sha(p):
    with Path(p).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def save(n,s):(A/n).write_text(s.rstrip()+'\n',encoding='utf-8')
def js(n,v):save(n,json.dumps(v,ensure_ascii=False,indent=2))
def table(n,rows):
    with (A/n).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def remote(p):
    v=api.gh('/contents/'+p,params={'ref':REF})
    data=base64.b64decode(v['content'])
    assert hashlib.sha1(f'blob {len(data)}\0'.encode()+data).hexdigest()==v['sha']
    return data

def init():
    backup=A/'.local_backups';backup.mkdir(exist_ok=True)
    package=A/'handoff_package';package.mkdir(exist_ok=True)
    pref='manuscript/latex/drafts/ch03_s35_review_20261028/'
    rows=[]
    for n in ['CODEX_INTEGRATION_INSTRUCTIONS.md','SECTION_3_5_REVISED_DRAFT.tex','REVIEW_AND_SOURCE_QA.md','SOURCE_TRACE_MAP.csv']:
        data=remote(pref+n);(package/n).write_bytes(data)
        rows.append({'path':pref+n,'commit':REF,'sha256':sha(package/n)})
    for path in ['manuscript/latex/sections/03_materials_methods.tex','manuscript/PROJECT_HANDOFF_LOG.md']:
        p=backup/'remote'/path;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(remote(path))
        p=backup/'formal'/path;p.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(ROOT/path,p)
    for ext in ['pdf','aux','log','bbl','blg']:shutil.copy2(L/('main_elsevier.'+ext),backup/('main_elsevier.'+ext))
    js('HANDOFF_PROVENANCE.json',rows)
    paths=set(p for p in L.rglob('*') if p.is_file() and (len(p.relative_to(L).parts)>1 or p.suffix=='.tex'))
    for r in csv.DictReader((PREV/'PROTECTED_BEFORE.csv').open(encoding='utf-8-sig')):
        if (ROOT/r['path']).exists():paths.add(ROOT/r['path'])
    rows=[{'path':p.relative_to(ROOT).as_posix(),'sha256':sha(p),'bytes':p.stat().st_size} for p in sorted(paths)]
    table('PROTECTED_BEFORE.csv',rows)
    formal=(L/'sections/03_materials_methods.tex').read_bytes()
    upstream=(backup/'remote/manuscript/latex/sections/03_materials_methods.tex').read_bytes()
    draft=(package/'SECTION_3_5_REVISED_DRAFT.tex').read_text(encoding='utf-8-sig')
    assert upstream.split(START)[1].decode().replace('\r\n','\n').strip()==draft.split(START.decode())[1].strip()
    baseline=json.loads((PREV/'BUILD_formal.json').read_text())
    js('PRECHECK.json',{'handoff_ref':REF,'formal_pdf_pages_at_last_build':baseline['pages'],'formal_current_pdf_sha256':sha(L/'main_elsevier.pdf'),'formal_matches_last_built_pdf':sha(L/'main_elsevier.pdf')==baseline['pdf_sha256'],'formal_s31_s34_sha256':hashlib.sha256(formal.split(START)[0]).hexdigest(),'remote_s31_s34_sha256':hashlib.sha256(upstream.split(START)[0]).hexdigest(),'standalone_matches_remote_active_s35':True,'protected_files':len(rows),'pr1':api.gh('/pulls/1')['state'],'pr2':api.gh('/pulls/2')['state']})
    print('Snapshot complete:',len(rows),'protected files; approved draft matches PR2 active subsection.')

def patch():
    p=L/'sections/03_materials_methods.tex';before=(A/'.local_backups/formal/manuscript/latex/sections/03_materials_methods.tex').read_bytes()
    assert p.read_bytes()==before,'Formal source changed since intake; stop'
    draft=(A/'handoff_package/SECTION_3_5_REVISED_DRAFT.tex').read_text(encoding='utf-8-sig')
    assert draft.count(START.decode())==1
    nl='\r\n' if b'\r\n' in before else '\n'
    suffix=(draft.rstrip()+'\n').replace('\n',nl).encode()
    after=before[:before.index(START)]+suffix
    assert before.split(START)[0]==after.split(START)[0]
    p.write_bytes(after)
    save('FORMAL_SECTION_3_5.diff',''.join(difflib.unified_diff(before.decode('utf-8-sig').splitlines(True),after.decode('utf-8-sig').splitlines(True),fromfile='formal_before/03_materials_methods.tex',tofile='formal_after/03_materials_methods.tex')))
    save('FINAL_SECTION_3_5.tex',draft)
    print('Approved3.5 integrated exactly; entire3.1-3.4 prefix byte-identical.')

def check():
    p=L/'sections/03_materials_methods.tex';old=(A/'.local_backups/formal/manuscript/latex/sections/03_materials_methods.tex').read_bytes();new=p.read_bytes()
    assert old.split(START)[0]==new.split(START)[0]
    assert new[new.index(START):].decode().replace('\r\n','\n').strip()==(A/'handoff_package/SECTION_3_5_REVISED_DRAFT.tex').read_text(encoding='utf-8-sig').strip()
    rows=list(csv.DictReader((A/'PROTECTED_BEFORE.csv').open(encoding='utf-8-sig')))
    for r in rows:
        r['after_sha256']=sha(ROOT/r['path']);r['unchanged']=r['after_sha256']==r['sha256']
        assert r['unchanged'] or r['path']=='manuscript/latex/sections/03_materials_methods.tex',r['path']
    table('PROTECTED_AFTER.csv',rows)
    print('Protection passed',len(rows),'files;3.1-3.4 byte-identical; approved3.5 exact.')

def source_audit():
    import statistics,zipfile,xml.etree.ElementTree as ET
    from pypdf import PdfReader
    src=M/'workflow_audits/experimental_feedback_candidate_route_v1_20260720'
    valid=list(csv.DictReader((src/'CURRENT_EXPERIMENTAL_DATA_V1.csv').open(encoding='utf-8-sig')))
    excluded=list(csv.DictReader((src/'EXCLUDED_MEASUREMENTS_V1.csv').open(encoding='utf-8-sig')))
    rows=[]
    for sample,vc in [('A','VC-4'),('B','VC-1'),('C','VC-5'),('D','VC-6')]:
        v=[float(r['value']) for r in valid if r['sample_alias']==sample and r['measurement_type']=='hardness_indent' and r['valid_for_candidate_summary'].lower()=='true']
        rows.append({'alloy':sample,'upstream_vc':vc,'registered_valid_indent_n':len(v) if v else '', 'registered_excluded_n':sum(r['candidate_id']==vc for r in excluded),'mean_if_registered':statistics.mean(v) if v else '', 'sample_sd_if_registered':statistics.stdev(v) if len(v)>1 else '', 'independent_alloy_specimens':1 if v else '', 'status':'registered_user_measurement_rows; not original instrument export' if v else 'not_verified; no source point table located; do not infer from figure','source_path':str(src/'CURRENT_EXPERIMENTAL_DATA_V1.csv')})
    assert rows[0]['registered_valid_indent_n']==20 and rows[1]['registered_valid_indent_n']==10
    table('HARDNESS_VALID_INDENT_AUDIT.csv',rows)
    xrd=[]
    for sample in 'ABCD':
        p=L/'exp'/('XRD(1)/XRD' if sample in 'AB' else 'XRD CD/20260923-DUAN')/(sample+'.uxd')
        text=p.read_text(errors='replace');fields=dict(re.findall(r'^(_\w+)\s*=\s*(.+)$',text,re.M))
        pairs=[list(map(float,m)) for m in re.findall(r'^\s*([\d.]+)\s+([\d.]+)\s*$',text,re.M)]
        xrd.append({'alloy':sample,'path':p.relative_to(ROOT).as_posix(),'sha256':sha(p),'anode':fields['_ANODE'].strip(),'voltage_kV':fields['_KV'].strip(),'current_mA':fields['_MA'].strip(),'step_degrees':fields['_STEPSIZE'].strip(),'min_2theta':min(x[0] for x in pairs),'max_2theta':max(x[0] for x in pairs),'points':len(pairs),'source_modified':False})
    table('XRD_INSTRUMENT_METADATA.csv',xrd)
    extracts=[]
    for sample in 'ABCD':
        p=L/'exp/拉伸测试（江西）/拉伸'/(sample+'.is_metal.pdf')
        r=PdfReader(p);text='\n'.join(page.extract_text() or '' for page in r.pages)
        extracts.append(f'## {sample}: {p.relative_to(ROOT).as_posix()}\nSHA256: {sha(p)}\n\n{text}')
    save('TENSILE_INSTRUMENT_REPORT_EXTRACT.txt','\n\n'.join(extracts))
    native=[]
    for sample in 'ABCD':
        p=L/'exp/拉伸测试（江西）/拉伸'/(sample+'.is_metal');root=ET.fromstring(p.read_bytes())
        for spec in root.findall('./Specimens/Specimen'):
            prop=spec.find('SpecimenProperties')
            native.append({'alloy':sample,'slot':spec.get('index'),'width_mm':prop.findtext('Width/Value'),'thickness_mm':prop.findtext('Thickness/Value'),'tested_state':prop.findtext('TestedState'),'start_utc':prop.findtext('TestStartUtc'),'end_utc':prop.findtext('TestEndUtc'),'ramp_rate_values':';'.join(sorted(set(x.findtext('Value/ValueItem') or '' for x in root.iter('ZONE_RAMP1_ZONE_RATE')))),'rate_unit_code':'69 (software length/time unit; compare prior protocol and author-confirmed mm/min)','source_path':p.relative_to(ROOT).as_posix(),'sha256':sha(p)})
    table('TENSILE_NATIVE_METADATA.csv',native)
    docpaths=[L/'exp/raw data/EDS/A1-X.docx',L/'exp/20261014-DUAN/20261014-DUAN/EDS/B2-X.docx',L/'exp/20261014-DUAN/20261014-DUAN/EDS/C2-X1.docx',L/'exp/20261014-DUAN/20261014-DUAN/EDS/D2-X1.docx']
    extracts=[]
    for p in docpaths:
        with zipfile.ZipFile(p) as z:xml=ET.fromstring(z.read('word/document.xml'))
        text=' '.join(x.text or '' for x in xml.iter() if x.tag.endswith('}t'))
        extracts.append(f'## {p.relative_to(ROOT).as_posix()}\nSHA256: {sha(p)}\n\n{text}')
    save('EDS_SOURCE_REPORT_EXTRACT.txt','\n\n'.join(extracts))
    files=[src/'CURRENT_EXPERIMENTAL_DATA_V1.csv',src/'CANDIDATE_LEVEL_EXPERIMENTAL_SUMMARY_V1.csv',src/'EXCLUDED_MEASUREMENTS_V1.csv']
    files += [ROOT/x['path'] for x in xrd]+docpaths+[L/'exp/拉伸测试（江西）/拉伸'/(s+ext) for s in 'ABCD' for ext in ['.is_metal.pdf','.is_metal']]
    table('EXPERIMENTAL_SOURCES_READ.csv',[{'path':p.relative_to(ROOT).as_posix(),'sha256':sha(p),'bytes':p.stat().st_size,'modified':False} for p in files])
    print('Registered HV counts A20/B10 verified; C/D unverified. XRD A-D and EDS/tensile reports extracted read-only.')

def assemble():
    dest=A/'remote_build'
    shutil.copytree(PREV/'remote_build',dest,ignore=shutil.ignore_patterns('main_elsevier.*','*.aux','*.log','*.fls','*.fdb_latexmk','*.xdv','*.bbl','*.blg','*.out'),dirs_exist_ok=True)
    # The root .tex was excluded with auxiliary outputs; restore the exact old dependency.
    shutil.copy2(PREV/'remote_build/main_elsevier.tex',dest/'main_elsevier.tex')
    for path in ['sections/03_materials_methods.tex','bib/references.bib']:
        (dest/path).write_bytes(remote('manuscript/latex/'+path))
    assert (dest/'bib/references.bib').read_bytes().replace(b'\r\n',b'\n')==(PREV/'remote_build/bib/references.bib').read_bytes().replace(b'\r\n',b'\n')
    old=(A/'.local_backups/remote/manuscript/latex/sections/03_materials_methods.tex').read_bytes()
    assert (dest/'sections/03_materials_methods.tex').read_bytes()==old
    print('Exact PR2 build assembled, keeping original-repository other subsections, not local newer chapters.')

if __name__=='__main__':{'init':init,'patch':patch,'check':check,'source_audit':source_audit,'assemble':assemble}[sys.argv[1]]()
