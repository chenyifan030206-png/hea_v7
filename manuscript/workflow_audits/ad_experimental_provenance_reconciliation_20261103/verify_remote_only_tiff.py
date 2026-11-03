"""Resolve the sole byte-distinct remote-only TIFF without changing either file."""
from reconcile_core import *
from PIL import Image

def run():
    r=next(r for r in readcsv(OUT/'REMOTE_EXPERIMENT_MANIFEST.csv') if r['status']=='REMOTE_ONLY_DISTINCT_CONTENT')
    p=EXP/'raw data/20260911-DUAN(1)/20260911-DUAN/G1-0.tif';q=Path(r['remote_cache'])
    # Byte-stream decoding avoids the filename/native-libtiff exit observed for this file.
    with Image.open(io.BytesIO(p.read_bytes())) as a, Image.open(io.BytesIO(q.read_bytes())) as b:
        a.load();b.load()
        result=dict(remote_path=r['path'],remote_sha256=sha(q),local_path=p.relative_to(ROOT).as_posix(),local_sha256=sha(p),local_bytes=p.stat().st_size,remote_bytes=q.stat().st_size,local_dimensions=a.size,remote_dimensions=b.size,local_mode=a.mode,remote_mode=b.mode,pixel_bytes_equal=a.tobytes()==b.tobytes(),palette_equal=a.getpalette()==b.getpalette(),local_pixel_sha256=hashlib.sha256(a.tobytes()).hexdigest(),remote_pixel_sha256=hashlib.sha256(b.tobytes()).hexdigest(),classification='Different TIFF container bytes; identical decoded full raster and palette; not independent image evidence',AD_scope='G1 is outside A-D; never relabelled',action='Keep both path/container versions unchanged; no recompression or resave')
    assert result['pixel_bytes_equal'] and result['palette_equal'];out('G1_REMOTE_LOCAL_CONTAINER_PIXEL_CHECK.json',json.dumps(result,indent=2))
    out('G1_REMOTE_ONLY_VERSION_REVIEW.md','''# Sole byte-distinct remote-only TIFF resolved

The only remote-only item without a raw or newline-equivalent local content match isG1-0.tif. Raw GitHub blob and local canonical TIFF SHA256 differ, as recorded; this was not a CRLF case. Both native containers were independently decoded without rewriting:1024x768 palette images have identical mode, full pixel-array bytes and palette. The difference is container/encoding, not a newly observed scientific field. Both versions retained; no recompression or overwrite. G1 remains outsideA-D. Raw-hash reconciliation classifications are deliberately not rewritten to pretend binary-byte identity; scientific duplicate classification is supplied here at the decoded-image layer.
''')
    print(json.dumps(result),flush=True)

if __name__=='__main__':run()
