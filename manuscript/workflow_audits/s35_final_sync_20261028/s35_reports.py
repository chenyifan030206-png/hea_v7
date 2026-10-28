"""Build/source audit and publication preparation; no experimental inference."""
import json,re,csv,shutil,subprocess,sys,hashlib
from pathlib import Path
from pypdf import PdfReader
from PIL import Image,ImageDraw
import s35_sync as t

def render(mode):
    pdf=(t.L/'main_elsevier.pdf') if mode=='formal' else (t.A/'.local_backups/formal_compiled_pending.pdf') if mode=='pending' else (t.A/'remote_build/main_elsevier.pdf')
    dest=t.A/('pdf_'+mode);dest.mkdir(exist_ok=True)
    reader=PdfReader(pdf)
    for n in range(1,len(reader.pages)+1):
        subprocess.run(['pdftoppm','-f',str(n),'-l',str(n),'-singlefile','-r','110','-png',str(pdf),str(dest/f'page-{n:02d}')],check=True,capture_output=True)
    for start in range(1,len(reader.pages)+1,6):
        sheet=Image.new('RGB',(1800,1720),'#ddd');d=ImageDraw.Draw(sheet)
        for j,n in enumerate(range(start,min(start+6,len(reader.pages)+1))):
            im=Image.open(dest/f'page-{n:02d}.png');im.thumbnail((580,810));x=j%3*600+(600-im.width)//2;y=j//3*860+30;sheet.paste(im,(x,y));d.text((j%3*600+12,j//3*860+8),f'{mode} physical page {n}',fill='black')
        sheet.save(dest/f'contact-{(start-1)//6+1}.png')
    print(mode,'rendered',len(reader.pages),'pages')

def run():
    t.check()
    final=t.A/'BUILD_formal.json'
    formal=json.loads(final.read_text()) if final.exists() else json.loads((t.A/'FORMAL_PENDING_BUILD.json').read_text())
    remote=json.loads((t.A/'BUILD_remote.json').read_text())
    completed=final.exists() and formal['success']
    status='Default formal PDF updated and checked.' if completed else 'Fresh formal source fully compiled to audit-local temporary PDF; default formal PDF remains reader-locked and has NOT been updated.'
    aux=(t.L/'main_elsevier.aux').read_text(encoding='utf-8')
    assert len(re.findall(r'\\newlabel\{subsec:laser_validation\}',aux))==1
    assert len(re.findall(r'\\newlabel\{tab:validation_alloy_compositions\}',aux))==1
    assert r'\newlabel{tab:validation_alloy_compositions}{{4}' in aux
    assert 'tab:experimental_compositions' not in (t.L/'sections/03_materials_methods.tex').read_text(encoding='utf-8')
    old=(t.A/'.local_backups/main_elsevier.aux').read_text(encoding='utf-8')
    eq=lambda a:{k:tail for k,tail in re.findall(r'\\newlabel\{(eq:[^}]+)\}(.*)',a)}
    assert {k:v.split('}{')[0] for k,v in eq(old).items()}=={k:v.split('}{')[0] for k,v in eq(aux).items()}
    keys=lambda p:re.findall(r'\\bibitem(?:\[[^]]*\])?\{([^}]+)\}',p.read_text(encoding='utf-8'))
    assert keys(t.L/'main_elsevier.bbl')==keys(t.A/'.local_backups/main_elsevier.bbl')
    t.js('LABEL_CITATION_SCOPE_QA.json',{'table_number':4,'table_label_unique':True,'subsection_label_unique':True,'equation_numbers_unchanged':True,'citation_order_and_keys_unchanged':True,'bibitems':len(keys(t.L/'main_elsevier.bbl')),'formal_default_pdf_updated':completed})
    trace=[]
    def add(item,value,source,location,grade):trace.append({'item':item,'value':value,'source':source,'source_field_or_section':location,'evidence_grade':grade,'source_modified':False})
    package='manuscript/latex/drafts/ch03_s35_review_20261028/'
    add('A-D nominal compositions','A22/21/32/16/4/5;B25/19/23/23/4/6;C24/20/23/23/4/6;D20/16/34/24/4/2',package+'SECTION_3_5_REVISED_DRAFT.tex','composition table','AUTHOR_APPROVED; matches formal previous table')
    add('substrate and laser settings','316L;200x200x5mm;1800W;5mm/s;3layers;thickness>=6mm',package+'CODEX_INTEGRATION_INSTRUCTIONS.md','3; user-authorized confirmation','AUTHOR_CONFIRMED; no native laser-process log located')
    for r in csv.DictReader((t.A/'XRD_INSTRUMENT_METADATA.csv').open(encoding='utf-8-sig')):
        add('XRD '+r['alloy'],f"Cu;{r['voltage_kV']}kV;{r['current_mA']}mA;step{r['step_degrees']}deg;observed{r['min_2theta']}-{r['max_2theta']}deg",r['path'],'_ANODE,_KV,_MA,_STEPSIZE; angle rows','INSTRUMENT_EXPORT_CONFIRMED')
    add('etching','HCl:HNO3=3:1;30s twice',package+'SECTION_3_5_REVISED_DRAFT.tex','OM/SEM paragraph','AUTHOR_APPROVED; independent preparation log not located')
    add('EDS orientation','B/C/D transverse middle layer about50x;A longitudinal transition',package+'SECTION_3_5_REVISED_DRAFT.tex; EDS_SOURCE_REPORT_EXTRACT.txt','EDS paragraph; instrument report provenance','AUTHOR_APPROVED; source reports contain wt% tables, embedded image settings not independently decoded')
    for alloy,count in [('A',20),('B',10),('C','UNVERIFIED'),('D','UNVERIFIED')]:
        add('HV0.2 valid indent '+alloy,str(count),'manuscript/workflow_audits/experimental_feedback_candidate_route_v1_20260720/CURRENT_EXPERIMENTAL_DATA_V1.csv','sample_alias;measurement_type;valid_for_candidate_summary','REGISTERED_USER_MEASUREMENT_ROWS' if isinstance(count,int) else 'NO_POINT_TABLE_LOCATED')
    add('HV0.2 load and statistics','0.2kgf=1.961N;arithmetic mean;sampleSD;per-alloy valid indent count',package+'SECTION_3_5_REVISED_DRAFT.tex','hardness paragraph','AUTHOR_APPROVED; no new scope-wide n=10 claim')
    add('tensile machining and settings','wire-cut dogbone;target1.5x2mm;0.8mm/min',package+'CODEX_INTEGRATION_INSTRUCTIONS.md; TENSILE_NATIVE_METADATA.csv','author confirmation; nativeZONE_RAMP1_ZONE_RATE','AUTHOR_CONFIRMED; native rate0.8; actual dimensions differ by specimen')
    add('traceable tensile results','one completed slot per alloy;second slot lacks completion timestamps','TENSILE_NATIVE_METADATA.csv; original A-D .is_metal files','TestedState;TestStartUtc;TestEndUtc','NATIVE_RECORD_CONFIRMED; do not claim n=2')
    add('post-tensile fracture SEM','reported method only',package+'SECTION_3_5_REVISED_DRAFT.tex','last paragraph','AUTHOR_APPROVED; no new fracture finding asserted')
    t.table('SOURCE_TRACE_MAP.csv',trace)
    t.save('SOURCE_AND_OPEN_ISSUES.md',f'''# Source and scientific boundaries

{status}

GO for exact approved3.5 synchronization only. Local3.1-3.4 prefix preserved byte-for-byte, including approved3.4. PR2 already contains this exact3.5; publication adds audit/build results on a child branch, not a duplicate rewrite. Original repository retains its other historically older subsections. No whole Methods transplant.

A/B registered valid HV0.2 counts are20/10, independently counted from individual valid rows and compared with the summary. These are indentation repetitions, not20/10 independent alloy specimens. The older P01 selection used only A's first10 registered rows, giving a distinct statistic; it is preserved, not overwritten by the20-point archive mean. Neither scope is relabelled as the other. B edge-affected excluded rows remain excluded for location reasons. C/D no exact source point tables located in the current formal exp tree or prior evidence register; no count/value is inferred from the T1-vs-HV plot or SEM pictures. The approved paragraph records per-alloy effective counts without inventing them.

Four UXD files directly corroborate Cu/40kV/40mA, step0.019448deg (rounded0.01945 in approved text). Actual sampled endpoints: A/B10.0001-89.99123; C/D10.0001-90.010678deg, compatible with nominal10-90 scan. No phase identification or phase fractions are recomputed.

Native Jiangxi records: each alloy has completed specimen1 (timestamps, state8) and an uncompleted slot2 (state2, no timestamps). Slot count is not replicate count. Instrument reports give actual thickness1.42-1.62mm and width2.02-2.07mm. Approved1.5/2mm machining dimensions are retained; they should not be treated as the individual measured cross sections. Rate value0.8 is present in the native ramp-rate fields; author confirms mm/min. No tensile values or original cross sections changed.

3layers, >=6mm, wire-cut dogbone, laser power/speed, etching and remaining nominal preparation parameters are author-approved facts. No independent signed laser log found. Missing fields are audit-only: powder COA/batch/size and actual mixing protocol; spot size, feed, shielding gas/flow, overlap and interlayer treatment; unconfirmed SEM/EDS instrument settings; HV dwell/spacing, C/D valid indent counts; complete tensile gauge length/dogbone geometry and independent replication. No additional experiment is proposed and no metadata is invented. EDS DOCX text extraction supplies source identity/wt% context, not a new quantitative at.% composition or proof of scanning geometry.

The original-repository bibliography's historical aliases/comment conflict markers and S4 seven-VC narrative are outside scope. Latest handoff1E excludes coherent-nanoprecipitation claims; historical AGENTS/plans do not reauthorize them. No mechanism rewrite or new citation.
''')
    t.save('BUILD_QA.md','# Build QA\n\n'+status+'\n\n## Formal source\n```json\n'+json.dumps(formal,indent=2,ensure_ascii=False)+'\n```\n\n## Exact PR2 source\n```json\n'+json.dumps(remote,indent=2,ensure_ascii=False)+'\n```\n\nBaseline formal warning counts: overfullhbox0/underfullhbox19/overfullvbox2. Prior PR1:1/28/2, including0.22649pt in the old S3.5 placeholder; new PR2:0/27/2. No new overfull boxes. No global font/margin/style changes. Engine conversion warnings about preexisting page.1/page.2 anchors are distinct from duplicate labels; they predate this task. No bibliography source, keys/order or equation numbers changed. Default formal PDF reader lock is explicitly recorded; temporary output is not called the updated default until unlocked.')
    t.save('PROTECTED_ARTIFACT_CHECK.md','# Protection\n\n841 before/after SHA256 entries checked; only the authorized Methods file changed. Its complete3.1-3.4 prefix is byte-identical. All figure images/wrappers, bibliography source, other sections, experimental files, frozen candidate/source-score/rank/profile/SHAP artifacts unchanged. No models loaded/fitted; no screening, SHAP or metric recomputation; no experimental source edited. The dirty original Git workspace is not staged, switched or committed. A clean separate transport branch is used; no pull, merge, rebase, reset, clean or force push. PR1 and PR2 stay open/unmerged.')
    t.save('README.md',f'''# Section3.5 final synchronization and review

Date2026-10-28. Immutable approved PR2 source:{t.REF}. Formal authoring root:{t.M}. Authorized scope: exact approved3.5, booktabs composition Table4, source/count audit, full build/render and handoff. No new polishing. Latest task instruction and writing/provenance/PDF skills read before editing. Source-first: the local21-page baseline was patched by subsection only; PR2's full older Methods was not copied over it.

{status}

Read: rootAGENTS, formal/PR2 handoffs, Introduction/planning/rulebook/writer/literature/lowAI/quantitative/protocol, all four handoff files, latest S34audit, main/Methods/BIB and existing build config, individual valid/excluded HV records, XRD UXD, EDS DOCX and Jiangxi PDF/native reports. Original source hashes and exact diff retained. Full parameter trace and unresolved metadata in SOURCE_TRACE_MAP.csv / SOURCE_AND_OPEN_ISSUES.md. Complete subsection: FINAL_SECTION_3_5.tex. Formal diff: FORMAL_SECTION_3_5.diff. Scope/citation/label/protection checks passed; original data/models/figures/ranking untouched.

PR2 already contains approved3.5; separate Codex verification branch is stacked on it, preserving PR1 and PR2 unmerged. Its PDF is compiled from its own exact source, not copied from a different local baseline. No automatic merge, no CI-success claim if workflow absent.
''')
    entry=f'- 2026-10-28: Author-approved Section3.5 from review/s35-polish-20261028 ({t.REF}) synchronized into the formal local Methods by subsection only;3.1-3.4 prefix preserved byte-for-byte. Kept A-D compositions,3layers,thickness>=6mm and wire-cut dogbone; automatic booktabs Table4 label tab:validation_alloy_compositions. Registered HV valid counts A20/B10;C/D remain unverified and no plotted value/count was inferred. XRD native settings and Jiangxi completed-test slots checked; source/metadata limitations retained. {status} Exact PR2 source build21pages, fatal/undefined citations/references/duplicate labels/overfullhbox=0. No bibliography, models, frozen scores/ranks/profiles/SHAP, images or experimental sources changed. PR1/PR2 remain unmerged. Audit:manuscript/workflow_audits/s35_final_sync_20261028/.'
    for root in [t.M,t.T/'manuscript']:
        p=root/'PROJECT_HANDOFF_LOG.md';data=p.read_bytes();anchor=b'## 14. Recent action log';i=data.index(b'\n',data.index(anchor))+1
        nl=b'\r\n' if b'\r\n' in data else b'\n'
        marker=b'- 2026-10-28: Author-approved Section3.5 from review/s35-polish-20261028'
        lines=data.splitlines(keepends=True);data=b''.join(x for x in lines if not x.startswith(marker));i=data.index(b'\n',data.index(anchor))+1
        p.write_bytes(data[:i]+nl+entry.encode()+nl+data[i:])
    print(status)

if __name__=='__main__':
    if sys.argv[1]=='render':render(sys.argv[2])
    else:run()
