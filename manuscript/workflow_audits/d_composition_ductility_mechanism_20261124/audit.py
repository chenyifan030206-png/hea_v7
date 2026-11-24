"""Read-only source intake and numerical replay for the D mechanism audit."""
import base64,csv,hashlib,io,json,re,subprocess,sys,zipfile
from pathlib import Path
import xml.etree.ElementTree as ET
import numpy as np
import pandas as pd
R=Path(__file__).resolve().parents[3]; O=Path(__file__).parent
sys.path.insert(0,str(R/'manuscript/workflow_audits/s44_approved_integration_20261109'))
from integrate44 import h
BASE='4d605e858e0e81e57bc406e8afdda0ec5ca72744'
P='manuscript/latex/exp/tensile_authoritative_20261124/'
def get(path,ref=BASE):
 return base64.b64decode(h.gh('/contents/'+path,params={'ref':ref})['content'])
def digest(b):return hashlib.sha256(b).hexdigest()
def table(n,rows):pd.DataFrame(rows).to_csv(O/n,index=False,encoding='utf-8-sig')
def guarded():
 for p in [R/'manuscript/latex',R/'models',R/'reports/derived_rep_cand_v1']:
  for f in p.rglob('*'):
   if f.is_file():yield f.relative_to(R).as_posix(),digest(f.read_bytes())
def numerical():
 pre=dict(guarded()); trace=[]; rows=[]; facts=[]
 def source(path,b,loc):trace.append(dict(path=str(path),sha256=digest(b),locator=loc))
 manifest=list(csv.DictReader(io.StringIO(get(P+'SOURCE_MANIFEST.csv').decode('utf-8-sig'))))
 from pypdf import PdfReader
 targets=[(665.19,1040.35,26.61),(646.16,740.93,.60),(578.10,896.69,8.69),(384.23,717.86,42.83)]
 for a,(ys,u,el) in zip('ABCD',targets):
  files={}
  for f in [f'raw/{a}.is_metal.pdf',f'raw/{a}_1.csv']:
   b=get(P+f); m=next(m for m in manifest if m['path']==f)
   if digest(b)!=m['sha256'] and f.endswith('.csv'):
    remote=digest(b)
    local=R/f'manuscript/latex/exp/拉伸测试（江西）/拉伸/{a}.is_metal_Exports/{a}_1.csv'
    b=local.read_bytes()
    source(local.relative_to(R),b,f'Exact byte match to authoritative source manifest; remote blob hash {remote} differs')
   assert digest(b)==m['sha256'],(f,len(b),digest(b),m)
   files[f]=b;source(P+f,b,'master pinned; instrument report p1 or full raw CSV')
  t=PdfReader(io.BytesIO(files[f'raw/{a}.is_metal.pdf'])).pages[0].extract_text().replace(',','.')
  assert all(f'{v:.2f}' in t for v in (ys,u,el)),t
  d=pd.read_csv(io.BytesIO(files[f'raw/{a}_1.csv']),encoding='gb18030',skiprows=2,header=None)
  x=d[3].to_numpy()/100;s=d[4].to_numpy(); k=int(np.argmax(s));j=int(np.argmin(abs(x-el/100)))
  assert np.isfinite(d.to_numpy()).all() and (d[0].diff().dropna()>=0).all() and k<=j
  area=lambda n: float(np.trapezoid(s[:n+1],x[:n+1])) if hasattr(np,'trapezoid') else float(np.trapz(s[:n+1],x[:n+1]))
  rows.append(dict(alloy=a,Rp02_report=ys,UTS_report=u,EL_report_pct=el,n_specimens=1,raw_rows=len(d),raw_peak_MPa=s[k],strain_at_peak_pct=100*x[k],peak_index=k,EL_nearest_index=j,EL_nearest_pct=100*x[j],EL_nearest_stress_MPa=s[j],first_strain_pct=100*x[0],negative_steps_to_endpoint=int(sum(np.diff(x[:j+1])<0)),work_to_peak_MJ_m3=area(k),work_to_EL_nearest_MJ_m3=area(j),work_to_last_MJ_m3=area(len(x)-1),gain_MPa=u-ys,gain_over_yield_pct=100*(u-ys)/ys,method='trapezoid in acquisition order; raw engineering strain /100; no smoothing'))
  for name,v in [('Rp02_MPa',ys),('UTS_MPa',u),('EL_pct',el)]:facts.append(dict(sample=a,field=name,value=v,tier='instrument PDF p1',source=P+f'raw/{a}.is_metal.pdf'))
 raw=R/'manuscript/latex/exp/20261014-DUAN/20261014-DUAN/EDS'
 metals=['Fe','Co','Ni','Cr','Al','Ti']; masses=[55.845,58.933194,58.6934,51.9961,26.9815385,47.867];vec=[8,9,10,6,3,4]
 for n in ['D2-M1','D2-X1','D2-X2']:
  p=raw/(n+'.docx');source(p.relative_to(R),p.read_bytes(),'integrated spectrum table')
  with zipfile.ZipFile(p) as z:
   root=ET.fromstring(z.read('word/document.xml'))
  ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'};vals={}
  for row in root.findall('.//w:tr',ns):
   cells=[''.join(t.text or '' for t in c.findall('.//w:t',ns)) for c in row.findall('w:tc',ns)]
   if len(cells)>2 and cells[0] in metals:vals[cells[0]]=float(cells[2])
  mol=np.array([vals[m] for m in metals])/masses;at=100*mol/mol.sum()
  for field,value in list(vals.items())+[(m+'_at_pct',x) for m,x in zip(metals,at)]+[('Al+Ti_at_pct',sum(at[-2:])),('VEC',np.dot(at/100,vec))]:
   facts.append(dict(sample=n,field=field,value=value,tier='instrument wt.%' if field in metals else 'derived 6-metal renormalization',source=p.relative_to(R).as_posix()))
 rank=R/'reports/derived_rep_cand_v1/11_REP_CAND_FULL_RANKING.csv'
 d=pd.read_csv(rank).set_index('candidate_id_or_row')
 for a,cid in zip('ABCD',['CAND_28842','CAND_46825','CAND_41073','CAND_13154']):
  for col in metals+['pareto_front_rank']+[c for c in d if re.match('O[1-5]_',c)]:
   facts.append(dict(sample=a,field=col,value=d.loc[cid,col],tier='frozen nominal at.% or score',source=rank.relative_to(R).as_posix()))
 for p in [rank,R/'manuscript/latex/figures/sem/D/Dcombo.png',raw.parent/'D2-0.tif',raw.parent/'D2-2.tif']:
  source(p.relative_to(R),p.read_bytes(),'frozen evidence or original image')
 table('D_TENSILE_CURVE_ANALYSIS.csv',rows);table('D_COMPOSITION_FACT_LOCK.csv',facts);table('SOURCE_TRACE_MAP.csv',trace)
 post=dict(guarded());assert pre==post
 table('PROTECTED_HASHES.csv',[dict(path=p,sha256_before=x,sha256_after=post[p]) for p,x in pre.items()])
 print(pd.DataFrame(rows).to_string(index=False));print('Protected files:',len(pre))
if __name__=='__main__':numerical()
