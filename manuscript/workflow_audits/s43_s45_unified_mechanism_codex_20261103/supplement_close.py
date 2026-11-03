"""Register the additional36 actually viewed section fields, plus decoder limitation."""
from core_review import *

def run():
    rows=readcsv(OUT/'ADDITIONAL_NATIVE_SECTION_SURVEY.csv');views=readcsv(OUT/'ORIGINAL_MICROGRAPH_VIEW_MAP.csv');seen={r['sha256'] for r in views if r.get('review_status')=='VISUALLY_REVIEWED'}
    for i,r in enumerate(rows):
        p=Path(r['source_path']);n=p.stem;k=int(re.search(r'-(\d+)',n)[1]);july15='20260715' in str(p)
        mag,scale=(('42x','200um') if n.startswith('A1') else ('43x','200um')) if july15 else ('45x','200um')
        text='Polished broad cross-section/side and surrounding rough edge; isolated dark/bright pits not quantified as pores, phases or cracks'
        if july15 and (n.startswith('A1') and k>=8 or n.startswith('B1') and k>=9):mag,scale='200x','50um';text='Etched cellular/dendritic contrast; filename identifies fusion line or upper/lower middle layer; no quantitative cell size or phase assignment'
        if not july15:
            if n=='A1-03' or n=='B1-13':mag,scale='50x','200um'
            elif n=='A1-04':mag,scale='100x','100um';text='Etched oriented cellular/dendritic contrast; larger-field context, not fracture face'
            elif n in ['B1-08','B1-09','B1-10']:mag,scale='200x','50um';text='Fine etched cellular/intercellular relief and pits; no direct B2/dislocation identification'
        r.update(status='VISUALLY_REVIEWED',magnification=mag,scale_bar=scale,observation=text)
        if r['sha256'] not in seen:
            views.append(dict(view_id=f'additional_native_{i+1}',batch='ADDITIONAL_JULY_NATIVE_SECTIONS',source_path=r['source_path'],sha256=r['sha256'],width_px=r['width'],height_px=r['height'],contact_sheet=r['contact_sheet'],magnification_visual=mag,scale_bar=scale,review_status='VISUALLY_REVIEWED',view_classification='POLISHED_OR_ETCHED_CROSS_SECTION_NOT_FRACTURE',observed_or_limit=text));seen.add(r['sha256'])
    table('ADDITIONAL_NATIVE_SECTION_SURVEY.csv',rows);table('ORIGINAL_MICROGRAPH_VIEW_MAP.csv',views)
    out('ADDITIONAL_SECTION_REVIEW.md','''# Supplementary original-section survey

After the initial51-field review, another36 unique native July15/22 A1/B1 fields were visually inspected in nine contact sheets, including every remaining native frame in those two canonical acquisition folders. Combined total87 reviewed image fields includes84 acquisitionTIF views and3 previously reviewed optical/stitched position images; duplicate copies underraw data are represented by their inventory hashes rather than counted as new experiments.

July15 A1-00…07 andB1-00…08 show broad polished sections with rough surrounding edges; they are not whole fracture faces. A1-08 fusion-line andA1-10 upper-middle fields display cellular/dendritic relief; B1-09 fusion-line andB1-11/12 upper/lower-middle fields show finer/darker etching contrast. These regional distinctions are consistent with the existing middle-layer views, but do not establish phase identity or quantitative porosity. July22 B1-08/09/10 similarly show strong intercellular etch relief, while lower-magnification B1-00…07/13 provide section context. The same basename on different dates must not be interchanged.

Two original stitchedTIFF headers are readable (A940x4637,B954x4651). DecodingA through the installed nativePIL/TIFF library terminated a separate Windows process with code3221226505 and no Python traceback. B was not decoded after that failure. No repair, resave, enhancement or substitute generated image was used. STITCHED_TIFF_DECODE_BOUNDARY.csv preserves hashes and explicit header-only status. This limitation does not invalidate the individual native source frames, but a seamless stitched quantitative depth analysis is not claimed. Historical tensile screenshots, instrument raw binaries and redundant presentation derivatives remain inventoried, not newly interpreted as independent experiments.
''')
    print('Total reviewed native fields',len(seen),flush=True)
if __name__=='__main__':run()
