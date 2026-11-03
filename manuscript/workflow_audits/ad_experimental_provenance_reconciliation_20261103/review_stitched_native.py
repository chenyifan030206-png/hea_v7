"""Decode existing stitched TIFF byte streams losslessly; never repair originals."""
from reconcile_core import *
from PIL import Image

def run():
    rows=[]
    for a in 'AB':
        p=EXP/f'多道/{a}1/{a}1_vertical_SEM_stitched_raw.tif';dest=OUT/f'review_candidates/{a}_stitched_native_full.png'
        with Image.open(io.BytesIO(p.read_bytes())) as im:
            im.load();data=im.tobytes();mode=im.mode;size=im.size;im.save(dest,format='PNG')
        with Image.open(dest) as im:assert im.mode==mode and im.size==size and im.tobytes()==data
        rows.append(dict(alloy_family=a,source_path=p.relative_to(ROOT).as_posix(),source_sha256=sha(p),mode=mode,width=size[0],height=size[1],pixel_sha256=hashlib.sha256(data).hexdigest(),output=dest.relative_to(ROOT).as_posix(),output_sha256=sha(dest),pixel_identity=True,decoder='PIL read-only BytesIO; bypass native filename decoder; no original resave',coupon='UNRESOLVED; family not a unique coupon'))
    table('STITCHED_NATIVE_PIXEL_QA.csv',rows)
    out('STITCHED_NATIVE_DECODE_RECOVERY.md','''# Existing A/B full stitched-source decode recovered

The prior PR31 filename-based nativeTIFF decoder terminated before scientific inspection. This task tested a different read-only path: bytes from the unchanged TIFF are opened through an in-memory BytesIO container. Both original A/B full stitched rasters decode successfully. PNG review-container copies retain exact dimensions, grayscale mode and complete decoded pixel-array bytes; no resizing/cropping/filtering/annotation. Source TIFF SHA256 stays unchanged. No original repaired or resaved.

Native full-stitch images may help author locate middle/transition regions, but a stitched image without shared coupon/indent IDs does not close the actual physical registration. A/B grayscaleSEM stitches cannot be treated as a same-scale four-alloy comparison with C/D optical or differently composed derived images. Original scale calibration and segment provenance remain distinct from apparent total image height. No numerical dilution/porosity/cell size or hardness-point values extracted.
''')
    print(json.dumps(rows),flush=True)

if __name__=='__main__':run()
