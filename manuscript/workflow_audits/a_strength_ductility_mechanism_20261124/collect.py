"""Build read-only research ledgers; never modify an experimental input."""
import concurrent.futures
import csv
import hashlib
import html
import re
import struct
import subprocess
import zipfile
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree as ET

import bibtexparser
import numpy as np
import pandas as pd
import requests
from pypdf import PdfReader

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[2]
L = ROOT / 'manuscript/latex'
BASE = '0d24d5a1ed81a925b6c3daf97646a4abdcd5d62a'
RANK = ROOT / 'reports/derived_rep_cand_v1/11_REP_CAND_FULL_RANKING.csv'
RAW = L / 'exp/拉伸测试（江西）/拉伸'
EDS = L / 'exp/20260722-DUAN1/EDS'
FIG = L / 'figures/sem/A'
metals = ['Fe', 'Co', 'Ni', 'Cr', 'Al', 'Ti']
masses = np.array([55.845, 58.933194, 58.6934, 51.9961, 26.9815385, 47.867])
valence = np.array([8, 9, 10, 6, 3, 4])

def relative(p):
    return p.relative_to(ROOT).as_posix()

def sha(p):
    with p.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()

def write(name, rows):
    rows = list(rows)
    fields = list(dict.fromkeys(k for row in rows for k in row))
    with (OUT / name).open('w', newline='', encoding='utf-8-sig') as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)

def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT)

def docs(p):
    ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
    with zipfile.ZipFile(p) as z:
        xml = ET.fromstring(z.read('word/document.xml'))
    return [[''.join(t.text or '' for t in c.findall('.//w:t', ns)) for c in row.findall('w:tc', ns)]
            for row in xml.findall('.//w:tr', ns)]

def main():
    paper_paths = [L / 'main_elsevier.tex', L / 'main_elsevier.pdf', L / 'bib/references.bib',
                   *sorted((L / 'sections').glob('*.tex')), L / 'figures/sem/D/Dcombo.png']
    exp_paths = [FIG/'Acombo.png', FIG/'Element.docx', *sorted((FIG/'A_EDS_7_PNG').glob('*.png')),
                 *(EDS/n for n in ['A1-M1.docx', 'A1-X.docx', 'A1-X2.docx']),
                 L/'exp/多道/A1/A1-02.tif', L/'exp/20260715-DUAN(1)/20260715-DUAN/A1-02.tif',
                 RANK, L/'figures/fig7/fig7.png', L/'figures/fig9/fig9.png']
    tensile = [f for a in 'ABCD' for f in (RAW/f'{a}.is_metal.pdf', RAW/f'{a}.is_metal_Exports/{a}_1.csv')]
    paths = [p for p in paper_paths + exp_paths + tensile if p.is_file()]
    before = {p: sha(p) for p in paths}
    if (len(__import__('sys').argv) > 1) and __import__('sys').argv[1]=='inspect':
        for p in [FIG/'Element.docx', *(EDS/n for n in ['A1-M1.docx', 'A1-X.docx', 'A1-X2.docx'])]:
            print(relative(p), [r for r in docs(p) if any(c.strip() in metals for c in r)], flush=True)
        return
    trace = [dict(source=relative(p), sha256=before[p], kind='local read-only input') for p in exp_paths+tensile if p in before]
    findings = []
    def fact(specimen, metric, value, unit, source, status, locator=''):
        findings.append(dict(specimen=specimen, metric=metric, value=value, unit=unit, source=source, status=status, locator=locator))
    frozen = pd.read_csv(RANK, dtype={'candidate_id_or_row': str}).set_index('candidate_id_or_row')
    for a, cid in [('A','CAND_28842'),('D','CAND_13154')]:
        row = frozen.loc[cid]
        for k in metals+['pareto_front_rank','OOD_warning']+[x for x in row.index if re.match('O[1-5]_',x)]:
            fact(a,k,row[k], 'at.% nominal' if k in metals else '',relative(RANK),'FROZEN',cid)
        fact(a,'nominal_VEC',np.dot(row[metals].astype(float),valence)/100,'e/atom',relative(RANK),'DERIVED',cid)
    for name in ['A1-M1','A1-X']:
        p=EDS/(name+'.docx')
        vals={r[0].strip():float(r[2]) for r in docs(p) if len(r)>3 and r[0].strip() in metals and r[1]=='EDS'}
        mol=np.array([vals[m] for m in metals])/masses
        at=100*mol/sum(mol)
        for m, x, y in zip(metals,at,[vals[m] for m in metals]):
            fact(name,m,y,'wt.%',relative(p),'REPORT_NATIVE','Integrated spectrum')
            fact(name,m,x,'at.%',relative(p),'DERIVED','Six-metal renormalized excluding C')
        fact(name,'Al+Ti',sum(at[-2:]),'at.%',relative(p),'DERIVED')
        fact(name,'VEC',np.dot(at,valence)/100,'e/atom',relative(p),'DERIVED')
    with zipfile.ZipFile(FIG/'Element.docx') as z:
        root_xml = ET.fromstring(z.read('word/document.xml'))
    tokens = [t.text for t in root_xml.iter() if t.tag.endswith('}t') and t.text]
    new = [float(tokens[tokens.index(f'{m} K', tokens.index('33.35')-6 if m=='Fe' else 0)+2]) for m in metals]
    assert new == [33.35,14.86,27.38,16.86,3.74,3.82], new
    for m,x in zip(metals,new):
        fact('Area387 Live Map1',m,x,'at.%',relative(FIG/'Element.docx'),'REPORT_NATIVE','2026-11-23 report p. 8')
    fact('Area387 Live Map1','Al+Ti',sum(new[-2:]),'at.%',relative(FIG/'Element.docx'),'DERIVED_FROM_REPORT_P8')
    fact('Area387 Live Map1','VEC',np.dot(new,valence)/sum(new),'e/atom',relative(FIG/'Element.docx'),'DERIVED_FROM_REPORT_P8')
    trace.append(dict(source=relative(FIG/'Acombo.png'),kind='local variant; not pinned author upload',sha256=before[FIG/'Acombo.png'],locator=str(struct.unpack('>II',(FIG/'Acombo.png').open('rb').read(24)[16:24]))))
    formal={'A':(665.19,1040.35,26.61),'B':(646.16,740.93,0.60),'C':(578.10,896.69,8.69),'D':(384.23,717.86,42.83)}
    manifest=pd.read_csv(pd.io.common.StringIO(git('show','origin/master:manuscript/latex/exp/tensile_authoritative_20261124/SOURCE_MANIFEST.csv').decode('utf-8-sig'))).set_index('path')
    curves=[]
    for a,(ys,uts,el) in formal.items():
        pdf=RAW/f'{a}.is_metal.pdf'
        source=RAW/f'{a}.is_metal_Exports/{a}_1.csv'
        assert before[pdf]==manifest.loc[f'raw/{pdf.name}','sha256']
        assert before[source]==manifest.loc[f'raw/{source.name}','sha256']
        page=PdfReader(pdf).pages[0].extract_text().replace(',','.')
        assert all(f'{n:.2f}' in page for n in (ys,uts,el)),a
        d=pd.read_csv(source,skiprows=2,encoding='gb18030',header=None)
        x,s=d[3].to_numpy(),d[4].to_numpy()
        assert np.isfinite(d.to_numpy()).all() and (d[0].diff().dropna()>=0).all()
        k=int(np.argmax(s)); j=next(i for i in range(k,len(x)) if x[i]>=el)
        edge=s[j-1]+(el-x[j-1])*(s[j]-s[j-1])/(x[j]-x[j-1])
        curves.append(dict(alloy=a,n=1,Rp02_MPa=ys,UTS_report_MPa=uts,EL_report_pct=el,source_pdf=relative(pdf),
                           source_csv=relative(source),rows=len(x),raw_peak_MPa=s[k],strain_at_raw_peak_pct=x[k],
                           peak_to_report_EL_pp=el-x[k],engineering_stress_gain_MPa=uts-ys,
                           work_to_report_EL_MJ_m3=np.trapezoid(np.r_[s[:j],edge],np.r_[x[:j],el]/100),
                           method='native acquisition order; trapezoids; first post-peak crossing of report EL linearly interpolated'))
        for m,v,u in [('Rp0.2',ys,'MPa'),('UTS',uts,'MPa'),('EL',el,'%')]:
            fact(a,m,v,u,relative(pdf),'MANIFEST_MATCH_REPORT','Page 1')
    fact('A','hardness mean',376.77,'HV0.2','manuscript/latex/figures/fig9/fig9.png','FORMAL_SUMMARY','Panel b')
    fact('A','hardness SD',8.98,'HV0.2','manuscript/latex/figures/fig9/fig9.png','FORMAL_SUMMARY','Panel b')
    fact('A','task feature row','','',relative(RANK),'NOT_LOCATED','Score registry is not task-wise feature matrix')
    for m,v in zip(metals,[2,5,-2,-8,0,3]):
        delta = frozen.loc['CAND_28842',m]-frozen.loc['CAND_13154',m]
        assert delta==v
        fact('A minus D',m,delta,'nominal at.% points',relative(RANK),'DERIVED')
    a,d=curves[0],curves[-1]
    for metric in ('Rp02_MPa','UTS_report_MPa','EL_report_pct','engineering_stress_gain_MPa'):
        fact('A minus D',metric,a[metric]-d[metric],'pp' if metric=='EL_report_pct' else 'MPa','A_TENSILE_CURVE_ANALYSIS.csv','DERIVED')
    write('A_TENSILE_CURVE_ANALYSIS.csv',curves)
    write('A_FACT_LOCK.csv',findings)
    with (OUT/'literature_evidence.psv').open(encoding='utf-8') as f:
        selection=list(csv.DictReader(f,delimiter='|'))
    assert len(selection)==len({r['doi'].casefold() for r in selection})
    active_bib=git('show', BASE+':manuscript/latex/bib/references.bib').decode('utf-8-sig')
    bib={x.get('doi','').casefold():x['ID'] for x in bibtexparser.loads(active_bib).entries}
    sections=git('grep','-h','-I','-E',r'\\cite',BASE,'--','manuscript/latex/sections','manuscript/latex/figures').decode('utf-8')
    cited={k.strip() for g in re.findall(r'\\cite\w*(?:\[[^\]]*\])*\{([^}]+)\}',sections) for k in g.split(',')}
    prior={}
    for entry in ['a_fine_substructure_literature_round_20261118','d_composition_ductility_mechanism_20261124',
                  's45_d_formal_integration_20261124']:
        for file in (OUT.parent/entry).glob('*'):
            if file.name in ('LITERATURE_POOL.csv','CITATION_MAP.csv'):
                with file.open(encoding='utf-8-sig') as f:
                    for rr in csv.DictReader(f):
                        prior.setdefault(rr['doi'].casefold(),[]).append(entry)
    def metadata(r):
        d=r['doi']
        for _ in range(3):
            try:
                with requests.Session() as s:
                    s.trust_env=False
                    res=s.get('https://api.crossref.org/works/'+d,timeout=15)
                    res.raise_for_status()
                    m=res.json()['message']
                assert m['DOI'].casefold()==d.casefold() and m['type']=='journal-article',d
                def clean(v):
                    return html.unescape(re.sub('<[^>]*>','',v))
                return dict(**r,authors='; '.join((x.get('given','')+' '+x['family']).strip() for x in m['author']),
                            title=clean(m['title'][0]),journal=clean(m['container-title'][0]),
                            year=m.get('published-print',m['issued'])['date-parts'][0][0],
                            volume=m.get('volume',''),issue=m.get('issue',''),pages=m.get('page',m.get('article-number','')),
                            bib_key=bib.get(d,''),already_cited=bib.get(d) in cited,prior_sources='; '.join(prior.get(d,[])),
                            identity='CROSSREF_JOURNAL_ARTICLE',doi_link='https://doi.org/'+d)
            except requests.RequestException:
                pass
        raise RuntimeError(d)
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
        papers=list(pool.map(metadata,selection))
    matrix=[dict(paragraph=p,doi=r['doi'],source=r['fulltext_or_publisher_url'],locator=r['locator'],
                 observed_or_reported=r['finding'],tier=r['access'],transfer_boundary=r['transfer_limit'],
                 author_review='Open; no formal claim approved') for r in papers for p in r['paragraphs'].split()]
    matrix.append(dict(paragraph='P7',doi='',source='PR54 Table 5 and Fig. 9; A_TENSILE_CURVE_ANALYSIS.csv',
                       locator='A–D formal comparison',observed_or_reported='Use task ordering and measured responses separately',
                       tier='PROJECT_SOURCE',transfer_boundary='OOD cases do not establish generalization',author_review='Open'))
    write('LITERATURE_POOL.csv',papers)
    write('CLAIM_EVIDENCE_MATRIX.csv',matrix)
    write('SOURCE_TRACE_MAP.csv',trace+[dict(source=r['fulltext_or_publisher_url'],kind=r['access'],locator=r['locator']) for r in papers])
    protected=[dict(path=relative(p),sha256_before=before[p],sha256_after=sha(p)) for p in paths]
    assert all(r['sha256_before']==r['sha256_after'] for r in protected)
    write('PROTECTED_HASHES.csv',protected)
    print('Tiers:',Counter(r['access'] for r in papers),'Streams:',Counter(s for r in papers for s in r['streams'].split()))
    print('A:',curves[0], 'D:',curves[3], 'Protected:',len(paths))

if __name__=='__main__':
    main()
