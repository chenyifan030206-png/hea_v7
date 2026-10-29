"""Retrieve only publisher OA or institutional copies; never republish full papers."""
from acquire import *
ITEMS=[
 ('Chao2017','10.1016/j.surfcoat.2017.09.072','https://researchmgt.monash.edu/ws/portalfiles/portal/242350725/242350472_oa.pdf','institutional repository; availability does not grant redistribution'),
 ('Liu2023','10.1016/j.actamat.2023.118884','https://zhugroup.gatech.edu/paper/AM23a.pdf','author institutional website; no redistribution'),
 ('Chen2024','10.1038/s43246-024-00450-2','https://scholars.cityu.edu.hk/ws/portalfiles/portal/224685545/221739905.pdf','CC BY; publisher PDF in institutional repository'),
 ('Li2019','10.1038/s41467-019-11464-7','https://www.nature.com/articles/s41467-019-11464-7.pdf','publisher OA'),
 ('Kaspar2023','10.1007/s44210-023-00023-x','https://link.springer.com/content/pdf/10.1007/s44210-023-00023-x.pdf','publisher OA'),
 ('Schultz2025','10.1038/s41524-025-01573-x','https://www.nature.com/articles/s41524-025-01573-x.pdf','publisher OA'),
 ('Dunn2020','10.1038/s41524-020-00406-3','https://www.nature.com/articles/s41524-020-00406-3.pdf','publisher OA'),
 ('Li2023Steel','10.1126/science.add7857','https://www.science.org/doi/pdf/10.1126/science.add7857','publisher; access may be restricted'),
 ('Rao2022','10.1126/science.abo4940','https://www.science.org/doi/pdf/10.1126/science.abo4940','publisher; access may be restricted'),
 ('Alvi2026','10.1038/s41524-026-01981-7','https://www.nature.com/articles/s41524-026-01981-7.pdf','publisher OA'),
 ('Rao2022Author','10.1126/science.abo4940','https://faculty.ustb.edu.cn/_resources/group1/M00/00/15/cxk8b2l2DhCAF9ZnABW2bAP1nYE783.pdf','author university repository; no redistribution'),
 ('Jiang2017Author','10.1038/nature22032','https://www.dierk-raabe.com/app/download/5808969105/Ultrastrong%2Bsteel%2Bvia%2Bminimal%2Blattice%2Bmisfit%2B-%2BNature%2B2017.pdf','author institutional copy; no redistribution'),
 ]
def run():
    rows=[];out=A/'.local_fulltext';out.mkdir(exist_ok=True)
    for name,doi,url,rights in ITEMS:
        p=out/(name+'.pdf');status=''
        try:
            if not p.exists():
                r=h.public_get(url);status='http_'+str(r.status_code)
                if r.status_code==200 and r.content.startswith(b'%PDF'):p.write_bytes(r.content)
            if p.exists():
                subprocess.run(['pdftotext','-layout',str(p),str(p.with_suffix('.txt'))],check=True,capture_output=True)
                status='PDF_ACQUIRED_NOT_YET_CLAIM_REVIEWED'
        except Exception as e:status=type(e).__name__
        rows.append({'name':name,'doi':doi,'url':url,'access_status':status,'license_or_rights':rights,'sha256':digest(p) if p.exists() else '', 'local_pdf':str(p) if p.exists() else ''})
        table('FULLTEXT_ACQUISITION.csv',rows);print(name,status,flush=True)
if __name__=='__main__':run()
