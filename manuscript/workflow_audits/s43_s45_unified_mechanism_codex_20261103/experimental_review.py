"""Inventory/read-only extraction and unenhanced contact previews of existing originals."""
from core_review import *
import zipfile,xml.etree.ElementTree as ET,io
import numpy as np,pandas as pd
from PIL import Image,ImageDraw,ImageFont
from scipy.signal import find_peaks
EXP=LATEX/'exp'
def run():
    inv=[];views=[];documents=[];contactdir=OUT/'contact_sheets';contactdir.mkdir(exist_ok=True);font=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',20)
    for p in sorted(EXP.rglob('*')):
        if p.is_file():inv.append(dict(path=p.relative_to(ROOT).as_posix(),sha256=sha(p),bytes=p.stat().st_size,suffix=p.suffix))
    table('EXPERIMENT_ALL_FILE_INVENTORY.csv',inv)
    batches={
      'fracture_20260911':[p for p in (EXP/'raw data/20260911-DUAN(1)/20260911-DUAN').glob('*.tif') if re.match(r'(A2|B2|C1|D1)-',p.name)],
      'later_20261014':list((EXP/'20261014-DUAN/20261014-DUAN').glob('*.tif')),
      'middle_and_highmag':[EXP/'20260715-DUAN(1)/20260715-DUAN/A1-09中间层.tif',EXP/'20260715-DUAN(1)/20260715-DUAN/B1-10中间层.tif']+[EXP/'20260722-DUAN1'/n for n in ['A1-01.tif','A1-02.tif','B1-11.tif','B1-12.tif']]+[EXP/'多道/C1/C1.JPG',EXP/'多道/D1/D1.JPG',EXP/'多道/A1/硬度1星.JPG'],
    }
    # Extract EDS report text and every embedded image without editing native DOCX.
    mediadir=CACHE/'docx_media';mediadir.mkdir(exist_ok=True)
    for p in sorted(EXP.rglob('*.docx')):
        if '/raw data/' in p.as_posix():continue
        try:
            with zipfile.ZipFile(p) as z:
                root=ET.fromstring(z.read('word/document.xml'));text='\n'.join(''.join(x.itertext()) for x in root.iter('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}t'))
                documents.append(dict(path=p.relative_to(ROOT).as_posix(),sha256=sha(p),extracted_text=text))
                media=[]
                for n in z.namelist():
                    if (n.startswith('word/media/') or n.startswith('media/')) and Path(n).suffix.lower() in ['.png','.jpg','.jpeg','.tif','.emf']:
                        q=mediadir/(sha(p)[:8]+'_'+p.stem+'_'+n.replace('/','_'));q.write_bytes(z.read(n))
                        if q.suffix.lower()!='.emf':media.append(q)
                if media:batches['EDS_'+p.stem]=media
        except Exception as e:documents.append(dict(path=p.relative_to(ROOT).as_posix(),error=str(e)))
    table('DOCX_NATIVE_TEXT.csv',documents)
    for batch,paths in batches.items():
        paths=sorted(paths,key=lambda p:(p.stem.split('-')[0],int(m.group()) if (m:=re.search(r'(?<=-)\d+',p.stem)) else 0))
        for start in range(0,len(paths),4):
            canvas=Image.new('RGB',(1800,1500),'white');draw=ImageDraw.Draw(canvas)
            for j,p in enumerate(paths[start:start+4]):
                try:
                    original=Image.open(p);im=original.convert('RGB');width,height=im.size;im.thumbnail((880,700));x=(j%2)*900+(900-im.width)//2;y=(j//2)*750+40;canvas.paste(im,(x,y));draw.text(((j%2)*900+10,(j//2)*750+8),p.name[:75],font=font,fill='black')
                    views.append(dict(view_id=batch+'_'+str(start+j+1),batch=batch,source_path=str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p),sha256=sha(p),width_px=width,height_px=height,mode=original.mode,contact_sheet=f'contact_sheets/{batch}_{start//4+1:02d}.jpg',scale_bar='VISUAL_REVIEW_REQUIRED',sample_identity='Filename family only; acquisition/date and position must be kept distinct'))
                except Exception as e:views.append(dict(batch=batch,source_path=str(p),status='DECODE_FAILED',error=str(e)))
            canvas.save(contactdir/(batch+f'_{start//4+1:02d}.jpg'),quality=93)
    table('ORIGINAL_MICROGRAPH_VIEW_MAP.csv',views)
    # Native scan metadata and peaks only: no fitted width, phase fraction or new plot.
    scans=[]
    for name,p in [('A',EXP/'XRD(1)/XRD/A.uxd'),('B',EXP/'XRD(1)/XRD/B.uxd'),('C',EXP/'XRD CD/20260923-DUAN/C.uxd'),('D',EXP/'XRD CD/20260923-DUAN/D.uxd')]:
        text=p.read_text(encoding='latin-1');meta=dict(re.findall(r'^(_[A-Z0-9]+)\s*=\s*(.*)$',text,re.M));pairs=[]
        for line in text.splitlines():
            m=re.fullmatch(r'\s*([\d.]+)\s+([\d.]+)\s*',line)
            if m:pairs.append(tuple(map(float,m.groups())))
        arr=np.asarray(pairs);peaks=find_peaks(arr[:,1],prominence=(arr[:,1].max()-arr[:,1].min())*.05,distance=20)[0] if len(arr) else []
        scans.append(dict(alloy=name,path=p.relative_to(ROOT).as_posix(),sha256=sha(p),sample_field=meta.get('_SAMPLE',''),date=meta.get('_DATEMEASURED',''),anode=meta.get('_ANODE',''),WL1=meta.get('_WL1',''),tube_kV=meta.get('_KV',''),tube_mA=meta.get('_MA',''),step=meta.get('_STEPSIZE',''),records=len(arr),angle_min=arr[:,0].min() if len(arr) else '',angle_max=arr[:,0].max() if len(arr) else '',major_peak_2theta=';'.join(f'{arr[k,0]:.4f}' for k in peaks),sample_mapping='Filename/chain-of-custody required; header generic',phase_boundary='Peak screening only; no definitive phase identity/fraction or rho inferred'))
    table('XRD_NATIVE_SCAN_CHECK.csv',scans)
    for alloy in 'ABCD':
        p=EXP/f'拉伸测试（江西）/拉伸/{alloy}.is_metal.pdf';out('native_reports/'+alloy+'_instrument_report.txt',command(['pdftotext','-layout',str(p),'-']))
    hardness=ROOT/'manuscript/workflow_audits/experimental_feedback_candidate_route_v1_20260720/CURRENT_EXPERIMENTAL_DATA_V1.csv';df=pd.read_csv(hardness);hs=[]
    for sample,g in df[(df.measurement_type=='hardness_indent')&(df.valid_for_candidate_summary.astype(str).str.lower()=='true')].groupby('sample_alias'):
        values=pd.to_numeric(g.value);hs.append(dict(alloy=sample,registered_points=len(g),mean=float(values.mean()),sample_sd=float(values.std(ddof=1)),first10_mean=float(values.iloc[:10].mean()),last10_mean=float(values.iloc[-10:].mean()),source=hardness.relative_to(ROOT).as_posix(),point_mapping='Registered user rows, not original instrument spatial index; no subset chosen'))
    table('HARDNESS_REGISTER_READONLY_CHECK.csv',hs)
    print('Inventoried',len(inv),'files;',len(views),'previewed views;',len(documents),'native DOCX texts;',len(scans),'XRD scans',flush=True)
if __name__=='__main__':run()
