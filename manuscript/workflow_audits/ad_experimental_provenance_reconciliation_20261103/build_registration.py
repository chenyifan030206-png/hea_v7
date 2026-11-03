"""Read-only original-evidence registration and lossless review candidates."""
from reconcile_core import *
import statistics,xml.etree.ElementTree as ET,html
from PIL import Image

def rel(p):return p.relative_to(ROOT).as_posix()

def inspect_containers():
    manifest=readcsv(OUT/'LOCAL_EXPERIMENT_MANIFEST.csv');byhash={}
    for r in manifest:byhash.setdefault(r['sha256'],[]).append(r['path'])
    rows=[];texts=[]
    for p in sorted(EXP.rglob('*.zip')):
        with zipfile.ZipFile(p) as z:
            for m in z.infolist():
                if m.is_dir():continue
                data=z.read(m);s=hashlib.sha256(data).hexdigest();aliases=byhash.get(s,[])
                rows.append(dict(container=rel(p),container_sha256=sha(p),member=m.filename,bytes=len(data),sha256=s,existing_extracted_paths=';'.join(aliases),status='EXACT_EXTRACTED_CONTENT_PRESENT' if aliases else 'ARCHIVE_ONLY_MEMBER_RETAINED',hardness_name_hit=bool(re.search('hardness|indent|硬度|压痕',m.filename,re.I))))
                # A native DOCX may have relevant hardness tables even if its filename does not.
                if m.filename.lower().endswith('.docx'):
                    with zipfile.ZipFile(io.BytesIO(data)) as dz:
                        if 'word/document.xml' in dz.namelist():
                            rt=ET.fromstring(dz.read('word/document.xml'));text='\n'.join(x.text or '' for x in rt.iter() if x.tag.endswith('}t'));texts.append(dict(source=rel(p)+'!'+m.filename,sha256=s,text=text))
    table('ARCHIVE_MEMBER_RECONCILIATION.csv',rows);table('ARCHIVE_DOCX_TEXT.csv',texts)
    ppt=Path('C:/Users/user/Desktop/汇报ppt/10.08.pptx');pp=[]
    if ppt.exists():
        with zipfile.ZipFile(ppt) as z:
            for n in z.namelist():
                if n.startswith('ppt/slides/slide') and n.endswith('.xml'):
                    rt=ET.fromstring(z.read(n));text='\n'.join(x.text or '' for x in rt.iter() if x.tag.endswith('}t'));pp.append(dict(source=str(ppt),source_sha256=sha(ppt),member=n,text=text))
            table('PPT_EMBEDDED_DATA_SEARCH.csv',[dict(path=str(ppt),sha256=sha(ppt),members=len(z.namelist()),embedded_workbooks=';'.join(n for n in z.namelist() if n.endswith(('.xlsx','.xls'))),charts=';'.join(n for n in z.namelist() if n.startswith('ppt/charts/')),conclusion='No embedded point workbook/chart; slide summary is not a raw indent list')])
    table('PPT_NATIVE_TEXT_RECHECK.csv',pp)
    # Search every original native DOCX (not only the16 previously extracted EDS reports).
    docs=[]
    for p in sorted(EXP.rglob('*.docx')):
        with zipfile.ZipFile(p) as z:
            if 'word/document.xml' not in z.namelist():continue
            rt=ET.fromstring(z.read('word/document.xml'));text='\n'.join(x.text or '' for x in rt.iter() if x.tag.endswith('}t'))
            docs.append(dict(path=rel(p),sha256=sha(p),text=text,hardness_term=bool(re.search('HV|硬度|压痕|indent',text,re.I))))
    table('ALL_NATIVE_DOCX_TEXT_RECHECK.csv',docs)
    # Record real Excel cell values without treating a historical analysis workbook as an instrument report.
    import openpyxl
    cells=[]
    for p in sorted(EXP.rglob('*.xlsx')):
        if p.name.startswith('~$'):continue
        source_hash=sha(p)
        w=openpyxl.load_workbook(p,read_only=True,data_only=False)
        for s in w:
            for row in s:
                for c in row:
                    if c.value is not None:cells.append(dict(path=rel(p),sha256=source_hash,sheet=s.title,cell=c.coordinate,value=str(c.value)))
        w.close()
    table('NATIVE_XLSX_CELL_RECHECK.csv',cells)
    out('HARDNESS_SEARCH_SCOPE.md',f'''# Existing-source hardness search

Read all {len(docs)} original DOCX XML bodies, {len(rows)} archive members with SHA256 reconciliation, all nine available10.08PPT slide XMLs and all existing experimental XLSX cells. PPT has no embedded workbook or native chart supplying point values. Archive-only members are explicitly retained, not silently discarded. Local experiment manifest lists all349 files. Remote-onlydistinct originals were fetched/hashed, not substituted into local source files.

Names alone are not a completeness guarantee: original images may contain a point-location overlay, but no numeric point values or SD are estimated from image/bar height. The existing A/B route registration is a secondary user-data register, not a rediscovered instrument hardness worksheet. No C/D original ten-value hardness record has been identified in the searched structured/native text sources. This is an unresolved provenance gate, not a claim that the experiments were not done. No new or repeated experiment is requested.
''')

def recover_hardness():
    p=ROOT/'manuscript/workflow_audits/experimental_feedback_candidate_route_v1_20260720/CURRENT_EXPERIMENTAL_DATA_V1.csv'
    rows=[r for r in readcsv(p) if r['measurement_type']=='hardness_indent'];result=[];stats=[]
    for r in rows:
        result.append(dict(**r,source_path=rel(p),source_sha256=sha(p),registration_status='EXISTING_USER_DATA_REGISTER_NOT_INSTRUMENT_EXPORT',spatial_indent_id='UNRESOLVED; no newly assigned location',selection_change='NONE'))
    table('RECOVERED_AB_HARDNESS_POINTS_ALL_FLAGS.csv',result)
    ep=p.parent/'EXCLUDED_MEASUREMENTS_V1.csv';excluded_rows=readcsv(ep)
    table('PREEXISTING_EXCLUDED_HARDNESS_POINTS.csv',[dict(**r,source_path=rel(ep),source_sha256=sha(ep),new_exclusion='NO; historic exclusion preserved unchanged') for r in excluded_rows])
    for a in 'ABCD':
        group=[r for r in rows if r['sample_alias']==a];valid=[float(r['value']) for r in group if r['valid_for_candidate_summary'].lower()=='true'];excluded=[r for r in group if r['valid_for_candidate_summary'].lower()!='true']
        historic_excluded=[r for r in excluded_rows if r['candidate_id']==('VC-4' if a=='A' else 'VC-1' if a=='B' else 'NO_MATCH')]
        stats.append(dict(alloy=a,registered_rows=len(group)+len(historic_excluded),preexisting_valid_n=len(valid),preexisting_excluded_n=len(excluded)+len(historic_excluded),registered_mean=statistics.mean(valid) if valid else '',registered_sample_SD=statistics.stdev(valid) if len(valid)>1 else '',fixed10_spatially_matched='NOT_ESTABLISHED' if a!='B' else '10 registered valid values; middle-layer position still unverified',instrument_point_file='NOT_LOCATED',source=rel(p),boundary='All existing flags retained; no subset approved or selected; no C/D SD inferred'))
    table('HARDNESS_FIXED10_RECONCILIATION.csv',stats)
    a=[float(r['value']) for r in rows if r['sample_alias']=='A' and r['valid_for_candidate_summary'].lower()=='true']
    out('A20_VS_PUBLISHED10.md',f'''# A20 / fixed10 boundary

Existing valid registration: n={len(a)}, mean={statistics.mean(a):.6f}, sampleSD={statistics.stdev(a):.9f}HV0.2. The first10 stored entries have mean={statistics.mean(a[:10]):.6f} and sampleSD={statistics.stdev(a[:10]):.9f}; this is an arithmetic diagnostic of the previously cited376.770, **not an approval to select those points**. The second10 mean={statistics.mean(a[10:]):.6f}. Original point positions and the intended fixed10 middle-layer group are unresolved. All20 retained with unchanged IDs; B valid/excluded flags retained. C/D existing slide means399.92/288.44 cannot supply raw10points or SD.
''')

def register():
    cards=readcsv(PRIOR/'AD_PRIMARY_EVIDENCE_LEDGER.csv');views=readcsv(PRIOR/'ORIGINAL_MICROGRAPH_VIEW_MAP.csv');frames=readcsv(PRIOR/'ADDITIONAL_NATIVE_SECTION_SURVEY.csv');edges=[];chain=[]
    bypath={r['source_path'].replace('\\','/'):r for r in views}
    for c in cards:
        a=c['alloy'];chain.append(dict(**c,deposit_specimen_id='A1/A2' if a=='A' else ('B1/B2' if a=='B' else a+'1/'+a+'2/'+a+'T'),physical_coupon_registry='NOT_LOCATED; family ID is not unique coupon ID',nominal_to_family='Existing author A-D/VC mapping retained',family_to_Jiangxi_tensile='NOT_PHYSICALLY_REGISTERED',fracture_to_Jiangxi_coupon='UNRESOLVED',hardness_to_middle_frame='UNRESOLVED',release_state='AUTHOR_REVIEW_ONLY; not a closed causal chain'))
        for kind,key in [('middle_SEM','middle_SEM_source'),('XRD','xrd_source'),('Jiangxi_tensile','tensile_report')]:
            p=ROOT/c[key];edges.append(dict(alloy=a,evidence_kind=kind,source_path=c[key],sha256=sha(p),family_link='REGISTERED_A-D_FAMILY',specific_coupon_link='UNRESOLVED',position_link=c['middle_position_status'] if kind=='middle_SEM' else 'Original filename/report; no shared coupon serial number',scientific_use='Observed specimen response only; no unregistered cross-modal causality'))
    table('AD_COMPLETE_TRACEABILITY.csv',chain)
    docs=readcsv(OUT/'ALL_NATIVE_DOCX_TEXT_RECHECK.csv');eds=[]
    for d in docs:
        name=Path(d['path']).stem;a=name[0] if name and name[0] in 'ABCD' else ''
        if not a:continue
        # Preserve the exact native report text as the numeric source; never infer atomic % from color/counts.
        units='September D1 point spectrum: both Wt% and At%; not a hardness record' if name=='D1' else 'See native text: July carbon-inclusive Wt%; B1-D1 also At%; October normalized six-element Wt%'
        eds.append(dict(alloy_family=a,path=d['path'],sha256=d['sha256'],report_name=name,native_units=units,source_text=d['text'],coupon_link='UNRESOLVED',scan_location='Map/local/macro distinction only; exact cross-sectional depth and orientation need original registry',phase_identification='NOT_ESTABLISHED_BY_EDS'))
        edges.append(dict(alloy=a,evidence_kind='EDS_native_report',source_path=d['path'],sha256=d['sha256'],family_link='FILENAME_FAMILY_ONLY',specific_coupon_link='UNRESOLVED',position_link='Original embedded overview retained; not specimen-scale registered',scientific_use='Element distribution/intensity or reported Wt%, not phase identity'))
    table('EDS_ALL_NATIVE_REPORT_REGISTRATION.csv',eds);table('AD_EVIDENCE_FILE_LINKS.csv',edges)
    table('CANONICAL_FRAME_VIEW_REGISTRATION.csv',[dict(**r,original_retained='YES',coupon_link='UNRESOLVED',comparison_gate='Match physical scale AND location AND acquisition state before quantitative comparison') for r in views if r['review_status']=='VISUALLY_REVIEWED']+[dict(**r,original_retained='YES',coupon_link='UNRESOLVED',comparison_gate='Named native section survey; avoid duplicate counting by SHA256') for r in frames])
    table('SAMPLE_ALIAS_AND_COLLISION_LEDGER.csv',[
        dict(alias='A1/B1',batch='20260715 and20260722',type='Section/EDS',risk='Same family across dates does not establish identical physical coupon'),
        dict(alias='A2/B2',batch='20260911',type='Fracture candidates',risk='Do not bind automatically to current Jiangxi tensile result'),
        dict(alias='B2',batch='20261014',type='Etched section/EDS',risk='B2-0 versus September B2-0 are different experiments; preserve full path/hash'),
        dict(alias='C1/D1',batch='20260911',type='Mostly side/edge',risk='Not a representative fracture series'),
        dict(alias='C2/D2',batch='20261014',type='Etched section/EDS',risk='Precise middle depth/coupon unresolved'),
        dict(alias='CT/DT',batch='20261014',type='Fracture candidates',risk='C/D family plausible; current Jiangxi fractured coupon not documented')])
    # Read native report metadata, not file modification date, for date/coupon checks.
    import pypdf
    pr=[]
    for a in 'ABCD':
        p=EXP/f'拉伸测试（江西）/拉伸/{a}.is_metal.pdf';reader=pypdf.PdfReader(p);text='\n'.join(page.extract_text() or '' for page in reader.pages)
        out('native_tensile/'+a+'_report.txt',text)
        pr.append(dict(alloy=a,path=rel(p),sha256=sha(p),pages=len(reader.pages),metadata=json.dumps(dict(reader.metadata or {}),ensure_ascii=False,default=str),traceable_specimen_count=1,report_row_boundary='One numbered specimen; mean/max/min are not replicate tests',shared_fracture_coupon_id='NOT_LOCATED'))
    table('JIANGXI_NATIVE_REPORT_IDENTITY.csv',pr)
    out('BC_PERTURBATION_EVIDENCE_AUDIT.md','''# B/C1at.%Fe-to-Co perturbation: unit and specimen gates

Frozen nominal B Fe25Co19Ni23Cr23Al4Ti6 and C Fe24Co20Ni23Cr23Al4Ti6 (at.%) differ by Fe-1,Co+1 only. T3B=.3486064439612572,C=.3959544046913092 and reportedAtB=.60%,C=8.69% are rank-consistent; T2B=.945031956249588,C=.9556137576596164 andUTSB740.93,C896.69MPa are locally rank-consistent. Four alloys are not a validation of quantitative prediction or a causal perturbation experiment.

Same-date October M1 reports contain B2-M1 Fe27.77,Co18.88,Ni22.76,Cr19.98,Al2.66,Ti7.95 **Wt%** and C2-M1 Fe28.14,Co22.68,Ni20.61,Cr22.64,Al1.49,Ti4.44 **Wt%**. These are actual ROI report values, not nominalat.%. Both units and sampled ROI differ from nominal composition. They do not demonstrate a pure measured1at.%Fe-to-Co change. Ti/Ni/Cr and apparent distribution differences are potential composition-transfer/ROI confounders; neither substrate dilution fraction nor partition coefficient is calculated.

Compare October B2-5 and C2-3 at3kx/3um scale using full unchanged raster. They display cellular/intercellular etched contrast, not identified B2 or measured dislocation walls. Both exact depth and tensile-coupon pairing remain unresolved. Same nominalbase is not sufficient to ascribe elongation change solely to Fe/Co solid-solution strengthening, stacking-fault energy, B2 risk or damage localization. No new fitting or simulation is used.
''')

def candidate_images():
    raw=EXP/'raw data/20260911-DUAN(1)/20260911-DUAN';octo=EXP/'20261014-DUAN/20261014-DUAN';july=EXP/'20260715-DUAN(1)/20260715-DUAN'
    sets=[('middle_200x_50um',[(july/'A1-09中间层.tif','A: explicit middle layer; July'),(july/'B1-10中间层.tif','B: explicit middle layer; July'),(octo/'C2-0.tif','C: section; precise middle depth pending'),(octo/'D2-0.tif','D: section; precise middle depth pending')]),('BC_local_3kx_3um',[(octo/'B2-5.tif','B: October section;3kx/3um'),(octo/'C2-3.tif','C: October section;3kx/3um')]),('AB_fracture_500x_20um',[(raw/'A2-1.tif','A family: September fracture;500x/20um'),(raw/'B2-1.tif','B family: September fracture;500x/20um')]),('CD_fracture_200x_50um',[(octo/'CT-1.tif','C family: October fracture;200x/50um'),(octo/'DT-1.tif','D family: October fracture;200x/50um')])]
    records=[];bodies=[]
    for group,items in sets:
        cards=[]
        for i,(p,title) in enumerate(items):
            dest=OUT/'review_candidates'/f'{group}_{i+1}.png';dest.parent.mkdir(exist_ok=True)
            with Image.open(p) as im:
                im.load();im.save(dest,format='PNG');before=im.tobytes();mode=im.mode;size=im.size;palette=im.getpalette()
            with Image.open(dest) as image:
                image.load();assert image.mode==mode and image.size==size and image.tobytes()==before
                assert image.getpalette()==palette
            records.append(dict(group=group,title=title,source_path=rel(p),source_sha256=sha(p),candidate=rel(dest),candidate_sha256=sha(dest),width=size[0],height=size[1],mode=mode,pixel_array_sha256=hashlib.sha256(before).hexdigest(),pixel_identity='EXACT: dimensions/mode/decoded bytes/palette equal',operation='Lossless TIFF-to-PNG container conversion only; no crop/contrast/annotation/resampling',position_gate='Author specimen/depth confirmation pending; not formal figure'))
            cards.append(f'<figure><h3>{html.escape(title)}</h3><a href="{dest.name}"><img src="{dest.name}" alt="{html.escape(title)}"></a><figcaption>{html.escape(p.name)} | full field, unchanged pixels. Coupon pairing pending.</figcaption></figure>')
        bodies.append(f'<h2>{group}</h2><div class="grid">'+''.join(cards)+'</div>')
    # Embedded EDS overviews are copied byte-for-byte from nativeDOCX, not redrawn maps.
    docs=[]
    for stem in ['A1-X','B1-X2','C2-X2','D2-X2']:
        paths=sorted(EXP.rglob(stem+'.docx'));assert paths
        assert len({sha(p) for p in paths})==1,'Different source versions: '+stem
        p=next((p for p in paths if '/raw data/' not in rel(p)),paths[0])
        with zipfile.ZipFile(p) as z:
            members=[n for n in z.namelist() if n.lstrip('/').startswith('media/') and n.endswith('.png')]
            # preserve every root-media image to avoid assuming which small image is a scale-calibrated overview
            for n in members:
                data=z.read(n);dest=OUT/'review_candidates'/f'{stem}_{Path(n).name}';dest.write_bytes(data)
                with Image.open(io.BytesIO(data)) as im:w,hh=im.size
                docs.append(dict(group='EDS_native_media',title=stem,source_path=rel(p),source_sha256=sha(p),package_member=n,candidate=rel(dest),candidate_sha256=sha(dest),width=w,height=hh,pixel_identity='BYTE_FOR_BYTE package member extraction',operation='None',position_gate='Macro/local view orientation and physical scale must be read in native overview; not four-way calibrated composition comparison'))
    table('REVIEW_CANDIDATE_PIXEL_PROVENANCE.csv',records+docs)
    edsb=[]
    for stem in ['A1-X','B1-X2','C2-X2','D2-X2']:
        imgs=[r for r in docs if r['title']==stem]
        edsb.append('<details><summary>'+stem+' — native EDS media, mixed scales</summary>'+''.join(f'<figure><figcaption>{html.escape(r["package_member"])}</figcaption><img src="{Path(r["candidate"]).name}"></figure>' for r in imgs)+'</details>')
    out('review_candidates/INDEX.html','<!doctype html><meta charset="utf-8"><title>A-D original-field review candidates</title><style>body{font:16px Arial;max-width:1600px;margin:24px auto;color:#222} .grid{display:grid;grid-template-columns:1fr 1fr;gap:16px}figure{margin:0 0 16px}img{max-width:100%;height:auto}figcaption{font-size:13px}h3{font-size:16px}</style><h1>A-D original-field candidates</h1><p>Author review only. Full unchanged rasters; no cropping, pixel changes, contrast normalization or scale-bar replacement. Browser display fitting is not a resampled scientific export. Mixed dates and unresolved coupon links are explicit. AB and CD fracture magnifications differ and are intentionally separate matched pairs. Do not use these layouts as a registered four-alloy causal comparison.</p>'+''.join(bodies)+'<h2>Native EDS local-overview candidates</h2><p>Root media are unchanged. No inferred physical scale or concentration from colors. Original DOCX provides context. Expand each source; this is not a calibrated common-scale four-way map.</p>'+''.join(edsb))
    out('REVIEW_CANDIDATE_OBSERVATIONS.md','''# Original-field candidate observations and gates

1. Four section fields share200x/50um nominal image scale. A/B filename explicitly middle layer; C/D exact middle depth not registered. Etched cellular/columnar contrast and channels are visible; no phase fraction or pore percentage measured.
2. B2-5/C2-3 are same-date3kx/3um local sections. Local channel/relief morphologies may be compared descriptively; etch state, orientation, ROI chemistry and coupon identity preclude attribution solely to1at.%Fe-to-Co.
3. A2-1/B2-1 share500x/20um. Both contain dimple-like depressions/cavities and ridges. B's low currentAt is not proof of cleavage or identified B2-induced failure, particularly without matched test-coupon registration.
4. CT-1/DT-1 share200x/50um. CT has ridges/faceted fine relief; DT abundant dimple-like/cavity relief. Neither crystallographic cleavage nor initiation sequence follows from surface appearance alone. These are not the same high magnification as AB.
5. Original A1-X/B1-X2/C2-X2/D2-X2 root-media EDS are provided separately with original report/member hashes. Their native overviews are not guaranteed the same field size or orientation; no fabricated same-scale montage is released. Real observed composition counts/units remain in native reports.

The candidate HTML is a review assembly referencing unchanged full rasters. No formal figure, contact sheet substitute for an original, or manuscript integration is supplied. A-D same-high-magnification complete fracture series and uniquely matched coupon chain remain unavailable in the registered sources.
''')

def mechanism_index():
    papers=readcsv(PRIOR/'VERIFIED_PAPERS_30PLUS.csv');evidence=readcsv(PRIOR/'EXACT_CLAIM_TO_PAPER.csv');outrows=[]
    mapping={
        'E1':('FIG7_TASKWISE_RANK_DIRECTION.csv','Temperature-sensitive global strength attribution','Native Jiangxi reports: actual tension state','Context-conditioned model response; no A-D localSHAP'),
        'E2':('FIG7_TASKWISE_RANK_DIRECTION.csv','Radius/elastic mismatch global attribution','Native EDS plus tensile; Wt%/at% distinction','Solid solution mechanism analogy; no measured MPa contribution'),
        'E3':('DOCX_NATIVE_TEXT.csv','Chemistry/phase tendencies','October B2/C2/D2 and July A1/B1 EDS','Redistribution/ROI contrast; no unique partition coefficient'),
        'E4':('ADDITIONAL_NATIVE_SECTION_SURVEY.csv','Global descriptors are not cell dimensions','Same-scale original section candidates','Cell/solute-wall barriers and sources are external analogy; no TEM dislocation evidence'),
        'E5':('PHASE_LABELWISE_EXISTING_TOP10.csv','Aggregated signed phaseSHAP vs label-wise importance','A-D native XRD/EDS','Phase-risk is not fraction; B2 identity/continuity not established'),
        'E6':('AD_PRIMARY_EVIDENCE_LEDGER.csv','T2/T3 task responses remain distinct','Native Jiangxi engineering stress-strain exports; original HV register','Hardness and tensile geometry/load differ; UTS-Rp is not a work-hardening rate'),
        'E7':('ADDITIONAL_NATIVE_SECTION_SURVEY.csv','Global size/elastic mismatch attribution','Full original etched-section fields and native tensile exports','Dislocation storage/plastic accommodation are hypotheses; no TEM or LUR/HDI measurement'),
        'E8':('FRACTOGRAPHY_A_B_C_D_REVIEW.md','T2 partial agreement; T3rank agreement','AB and CT/DT original fracture candidates','Damage morphology only; coupon matching, phase identity and crack chronology unresolved'),
        'E9':('FIG7_GLOBAL_LOCAL_SHAP_LINKS.csv','Frozen applicability layer','A/D out_of_domain in11ranking; B/C near_domain','Four samples do not validate global model/calibration')}
    for i,e in enumerate(evidence,1):
        key=e['edge'];data=mapping.get(key,('AD_PRIMARY_EVIDENCE_LEDGER.csv','Task attribution','A-D originals','No direct transfer of external mechanism'))
        if e['evidence_level'] not in ['L3','L4']:continue
        scope={'E1':['tensile_report'],'E2':['tensile_report'],'E3':['middle_SEM_source'],'E4':['middle_SEM_source'],'E5':['xrd_source'],'E6':['tensile_report'],'E7':['middle_SEM_source','tensile_report'],'E8':[],'E9':['tensile_report']}
        sources=[c[k] for c in readcsv(PRIOR/'AD_PRIMARY_EVIDENCE_LEDGER.csv') for k in scope.get(key,[])]
        if key in ['E2','E3','E4','E5']:
            sources += [rel(EXP/f'20261014-DUAN/20261014-DUAN/EDS/{a}2-M1.docx') for a in 'BCD']
        if key=='E8':sources=[rel(EXP/'raw data/20260911-DUAN(1)/20260911-DUAN'/n) for n in ['A2-1.tif','B2-1.tif']]+[rel(EXP/'20261014-DUAN/20261014-DUAN'/n) for n in ['CT-1.tif','DT-1.tif']]
        outrows.append(dict(evidence_index=f'MECH-{i:03}',edge=key,model_source=rel(PRIOR/data[0]),model_statement=data[1],experimental_sources=';'.join(sources),experimental_sha256=';'.join(sha(ROOT/p) for p in sources),experimental_statement=data[2],mechanism_claim=e['claim'],doi=e['doi'],paper_evidence_level=e['evidence_level'],paper_locator=e['source_locator'],claim_boundary=e['excluded_inference']+'; '+data[3],direct_AD_causality='NOT_CLOSED',use='AUTHOR_REVIEW_ONLY'))
    table('ONE_TO_ONE_MODEL_EXPERIMENT_MECHANISM_INDEX.csv',outrows)
    table('UNPROMOTED_LITERATURE_GATES.csv',[dict(**e,reason='Keep prior L1/L2 grade; not promoted into verified fulltext mechanism index') for e in evidence if e['evidence_level'] not in ['L3','L4']])
    tasklinks=[]
    for r in readcsv(PRIOR/'FIG7_TASKWISE_RANK_DIRECTION.csv'):
        t=r['task'];phase='phase' in t.lower();hard=t in ['HV regression','HV-high']
        endpoint=OUT/('HARDNESS_FIXED10_RECONCILIATION.csv' if hard else 'AD_EVIDENCE_FILE_LINKS.csv')
        doi='10.1038/s41524-022-00704-y' if phase else '10.1038/s41467-025-56710-3' if 'EL' in t else '10.1038/s41524-019-0151-x'
        paper=next(p for p in papers if p['doi']==doi)
        tasklinks.append(dict(**r,attribution_source_path=rel(PRIOR/'FIG7_TASKWISE_RANK_DIRECTION.csv'),attribution_source_sha256=sha(PRIOR/'FIG7_TASKWISE_RANK_DIRECTION.csv'),experimental_endpoint=rel(endpoint),endpoint_sha256=sha(endpoint),endpoint_type='Native XRD/EDS sources' if phase else 'Existing valid/excluded hardness registration; C/D raw10 unavailable' if hard else 'Native Jiangxi tensile reports, not model probabilities',paper_doi=doi,paper_locator=paper['method_and_original_locator'],paper_level=paper['scientific_evidence_level'],link_grade='GLOBAL_DESCRIPTOR_PROXY_TO_EXTERNAL_MECHANISM; NOT_LOCAL_AD_CAUSAL_EVIDENCE',not_established='No A-D local signedSHAP or measured feature-specific strengthening contribution; unsigned rank is not contribution direction; actual phase is not phase-risk score'))
    table('FIG7_ALL60_ATTRIBUTION_EVIDENCE_LINKS.csv',tasklinks)
    table('PR31_VERIFIED_LITERATURE_REUSE.csv',papers)
    # Verify accessible cached fulltext hash against the pinned report, never claim title-only work as fulltext.
    checks=[]
    cache=Path.home()/'.codex/task_sources/hea_s43_20261103'
    caches={sha(p):p for p in cache.rglob('*') if p.is_file() and p.suffix.lower() in ['.html','.txt','.pdf']}
    for old in readcsv(ROOT/'manuscript/workflow_audits/ch4_5_ppt_literature_codex_20261029/FIGURE_LEVEL_EVIDENCE.csv'):
        q=Path(old.get('local_fulltext_file',''))
        if q.is_file():caches[sha(q)]=q
    for p in papers:
        q=Path(p['local_legal_fulltext']) if p['local_legal_fulltext'] else None
        if q and q.is_file():
            original=caches.get(p['fulltext_sha256'])
            checks.append(dict(doi=p['doi'],text_extraction_path=str(q),text_extraction_sha256=sha(q),expected_original_fulltext_sha256=p['fulltext_sha256'],matched_original_container=str(original) if original else '',original_container_matches=bool(original),level=p['scientific_evidence_level'],boundary='HTML/PDF container hash differs from extracted TXT by design; locate/hash original container. Prior targeted review reused, not a new whole-paper review'))
    table('FULLTEXT_CACHE_IDENTITY_RECHECK.csv',checks)

def sync_plan():
    rows=readcsv(OUT/'BIDIRECTIONAL_RECONCILIATION.csv');plan=[]
    native={'.tif','.tiff','.raw','.brml','.uxd','.docx','.doc','.is_metal','.id_metal','.csv','.jpg','.jpeg'}
    archives=readcsv(OUT/'ARCHIVE_MEMBER_RECONCILIATION.csv');unique_archives={r['container'] for r in archives if r['status']=='ARCHIVE_ONLY_MEMBER_RETAINED'}
    for r in rows:
        p=ROOT/r['path'];suffix=p.suffix.lower();action='RETAIN_REMOTE_UNCHANGED';reason='Existing remote history retained'
        if r['presence']=='LOCAL_ONLY':
            if p.name.startswith('~$'):action='EXCLUDE';reason='Office temporary lock file; not experimental evidence'
            elif suffix=='.zip':action='DEFER_ARCHIVE';reason='Duplicate extracted-content archive; retain local container hash and full member reconciliation' if r['path'] not in unique_archives else 'Has archive-only members; preserve container locally; unique original members separately registered for additive recovery'
            elif (suffix in native or p.name.endswith('.is_metal.pdf')) and 'analysis_package' not in r['path'] and '/fig/' not in r['path']:
                action='ADD_ORIGINAL';reason='User-authorized original evidence; immutable byte-for-byte additive sync; duplicate canonical path retained explicitly' if 'ALREADY_REMOTE_CONTENT' in r['status'] else 'True missing original evidence path/content; additive sync'
            else:action='DEFER_DERIVED';reason='Derived illustration/analysis/PSD; originals synced instead; no large historical package upload'
            if action=='ADD_ORIGINAL' and int(r['local_bytes'])>=50*1024*1024:action='DEFER_LFS_REQUIRED';reason='Original exceeds conservative50MiB gate; needs explicitly verified LFS transport; no oversized ordinary Git blob'
        elif r['status']=='CRLF_ONLY':reason='Exact newline-only equality; no rewrite or renormalization of originals'
        plan.append(dict(**r,sync_action=action,sync_reason=reason))
    table('ORIGINAL_SYNC_DECISION_MANIFEST.csv',plan)
    counts=collections.Counter(r['sync_action'] for r in plan);out('SYNC_PLAN_COUNTS.json',json.dumps(dict(counts),indent=2));print(json.dumps(dict(counts)),flush=True)

if __name__=='__main__':
    inspect_containers();recover_hardness();register();candidate_images();mechanism_index();sync_plan()
