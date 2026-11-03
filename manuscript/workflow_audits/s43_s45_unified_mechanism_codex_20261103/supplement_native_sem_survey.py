"""Prepare additional native section contacts, deduplicating previously reviewed SHA."""
from core_review import *
from PIL import Image,ImageDraw,ImageFont

def run():
    seen={r['sha256'] for r in readcsv(OUT/'ORIGINAL_MICROGRAPH_VIEW_MAP.csv') if r.get('review_status')=='VISUALLY_REVIEWED'};paths=[];exp=LATEX/'exp'
    for folder in ['20260715-DUAN(1)/20260715-DUAN','20260722-DUAN1']:
        for p in sorted((exp/folder).glob('*.tif')):
            if sha(p) not in seen:paths.append(p);seen.add(sha(p))
    font=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',20);rows=[]
    for start in range(0,len(paths),4):
        canvas=Image.new('RGB',(1800,1500),'white');d=ImageDraw.Draw(canvas)
        for j,p in enumerate(paths[start:start+4]):
            im=Image.open(p).convert('RGB');w,h=im.size;im.thumbnail((880,685));xx=j%2*900;yy=j//2*750;canvas.paste(im,(xx+(900-im.width)//2,yy+60));d.text((xx+8,yy+5),str(p.relative_to(exp)).split('\\')[0],font=font,fill='black');d.text((xx+8,yy+30),p.name,font=font,fill='black');rows.append(dict(source_path=p.relative_to(ROOT).as_posix(),sha256=sha(p),width=w,height=h,contact_sheet=f'contact_sheets/additional_native_sections_{start//4+1:02d}.jpg',status='PREVIEW_PREPARED_PENDING_VISUAL_REVIEW'))
        canvas.save(OUT/f'contact_sheets/additional_native_sections_{start//4+1:02d}.jpg',quality=93)
    table('ADDITIONAL_NATIVE_SECTION_SURVEY.csv',rows)
    stitched=[]
    for n in ['A1','B1']:
        p=exp/f'多道/{n}/{n}_vertical_SEM_stitched_raw.tif'
        with Image.open(p) as im:w,h=im.size
        stitched.append(dict(source_path=p.relative_to(ROOT).as_posix(),sha256=sha(p),width=w,height=h,status='HEADER_ONLY; A native decoder terminated Windows process3221226505; no repair/resave; B not decoded after failure'))
    table('STITCHED_TIFF_DECODE_BOUNDARY.csv',stitched);print('Additional unique native frames',len(rows),flush=True)
if __name__=='__main__':run()
