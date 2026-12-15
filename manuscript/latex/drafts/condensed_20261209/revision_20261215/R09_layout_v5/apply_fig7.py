"""Use the author-supplied Fig. 7 and release the column after selection."""
import hashlib
from pathlib import Path
import shutil
import subprocess
import sys

ROOT=Path(__file__).resolve().parents[6]
D="drafts/condensed_20261209"
P=Path("manuscript/latex")/D
R="revision_20261215"
Q=P/R/"R09_layout_v5"
BASE="79fdc60aa498983104ec4b21de99cca763547d14"
ASSET=f"{D}/assets_400dpi/source/fig7_author.png"


def read(name):
    p=P/name
    return subprocess.check_output(["git","show",f"{BASE}:{p.as_posix()}"],cwd=ROOT).decode()


def write(path,s):
    (ROOT/path).write_bytes(s.encode())


if __name__=="__main__":
    src=Path(sys.argv[1])
    assert hashlib.sha256(src.read_bytes()).hexdigest()=="4dea40ecafab4b495c90be3daec0b21ccf8c0fa950f082750d03dbde22d8bc0c"
    shutil.copyfile(src,ROOT/"manuscript/latex"/ASSET)
    for name in ("main_elsevier.tex","supplementary_information.tex"):
        s=read(name).replace("review_400dpi_layout_v4/HEA_v7_","review_400dpi_layout_v5/HEA_v7_").replace("_400dpi_layout_v4}","_400dpi_layout_v5}")
        if name=="main_elsevier.tex":
            s=s.replace(r"\input{"+D+"/"+R+"/R09_layout_v3/float_layout}",r"\input{"+D+"/"+R+"/R09_layout_v3/float_layout}"+
                "\n\\renewcommand{\\Rgraphicmap}{"+D+"/assets_400dpi/graphics_map_layout_v5.tex}")
        write(P/name,s)
    name="sections/04_results_discussion.tex"
    s=read(name).replace("R09_layout_v3/fig7","R09_layout_v5/fig7")
    assert s.count("\\FloatBarrier\n\n")==1
    write(P/name,s.replace("\\FloatBarrier\n\n",""))
    fig=read(R+"/R09_layout_v3/fig7.tex")
    write(Q/"fig7.tex",fig.replace(f"{D}/assets_400dpi/source/fig7.png",ASSET))
