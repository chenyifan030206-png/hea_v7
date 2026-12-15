"""Create lossless review assets from measured graphicx boxes, not DPI metadata."""
import csv
import hashlib
import re
import subprocess
from pathlib import Path

from PIL import Image

D = Path("drafts/condensed_20261209")
B = D / "build/review_400dpi_20261215"
A = D / "assets_400dpi"
Q = D / "revision_20261215/R09_integration"


def sha(p):
    with p.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def main(jobs=(("main", 13), ("si", 2)), map_name="graphics_map.tex"):
    mapping = {}
    rows = []
    for doc, expected in jobs:
        log = (B / f"measure_{doc}.log").read_text(encoding="utf8", errors="replace")
        dims = re.findall(r"^R09IMAGE\|([^|\n]+)\|(\d+)\|(\d+)\|(\d+)$", log, re.M)
        names = dict(re.findall(r"^R09FILE\|([^|\n]+)\|([^\n]+)$", log, re.M))
        assert len(dims) == expected, (doc, dims)
        for number, (key, width, height, depth) in enumerate(dims, 1):
            assert int(depth) == 0
            path = Path(names[key])
            digest = sha(path)
            wp, hp = int(width)/65536, int(height)/65536
            pixels = tuple(round(x/72.27*400) for x in (wp,hp))
            label = f"{doc}{number:02}"
            stamp = hashlib.sha256(f"{digest}|{width}|{height}|LANCZOS/Poppler".encode()).hexdigest()[:16]
            dest = A / f"{label}-{stamp}.png"
            if path.suffix.lower() == ".pdf":
                orig = ("vector","vector")
                method = "Poppler p1 media box"
                if not dest.is_file():
                    subprocess.run(["pdftoppm","-f","1","-l","1","-singlefile","-png",
                       "-scale-to-x",str(pixels[0]),"-scale-to-y",str(pixels[1]),str(path),str(dest.with_suffix(""))],check=True)
            else:
                with Image.open(path) as im:
                    orig = im.size
                    method = "Pillow LANCZOS"
                    factor = min(1, pixels[0]/im.width, pixels[1]/im.height)
                    size = tuple(round(k*factor) for k in im.size)
                    if not dest.is_file():
                        opts = {k: im.info[k] for k in ("icc_profile","transparency") if k in im.info}
                        if im.mode == "P":
                            im = im.convert("RGBA" if "transparency" in opts else "RGB")
                            opts.pop("transparency",None)
                        im.resize(size,Image.Resampling.LANCZOS).save(dest,dpi=(400,400),**opts)
            with Image.open(dest) as im:
                ow, oh = im.size
            dx, dy = round(ow*72.27/wp,2), round(oh*72.27/hp,2)
            status = "target" if min(dx,dy) >= 392 and max(dx,dy) <= 408 else "LOW_SOURCE"
            code = rf"\expandafter\def\csname R09@{key}\endcsname{{\Roriginalgraphics[width={width}sp,height={height}sp]{{{dest.as_posix()}}}}}"
            assert key not in mapping or mapping[key] == code
            mapping[key] = code
            rows.append([label,doc,key,path.as_posix(),digest,*orig,round(wp,4),round(hp,4),
                         ow,oh,dx,dy,dest.as_posix(),dest.stat().st_size,method,status])
    (A/map_name).write_text("\n".join(mapping.values())+"\n",encoding="ascii")
    with (Q/"IMAGE_400DPI_MANIFEST.csv").open("w",encoding="utf8",newline="") as f:
        w=csv.writer(f)
        w.writerow(["figure","document","tex_key","source","sha256","source_px_w","source_px_h",
            "display_pt_w","display_pt_h","out_px_w","out_px_h","expected_x_dpi","expected_y_dpi",
            "asset","bytes","method","status"])
        w.writerows(rows)


if __name__ == "__main__":
    main()
