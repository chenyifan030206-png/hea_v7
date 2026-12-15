"""Apply two pinned author edits; preserve the existing Fig. 7 and float setup."""
from pathlib import Path
import difflib
import hashlib
import json
import re
import subprocess

ROOT=Path(__file__).resolve().parents[6]
P=Path("manuscript/latex/drafts/condensed_20261209")
R=P/"revision_20261215"
Q=R/"R09_text_v2"
BASE="4c310b285d974adaac6384b858f694f533659b16"
SOURCE="e81e27513294c85cad5aca7c2cb7523e3c34408e"
INSTRUCTION="d65dca2905759f4bcce4e795ad7047a907341e89"


def git(*args):
    return subprocess.check_output(["git",*args],cwd=ROOT)


def archive(p,rev):
    ref=f"{rev}:{p.as_posix()}"
    data=git("show",ref)
    print(ref,git("rev-parse",ref).decode().strip(),hashlib.sha256(data).hexdigest())
    return data.decode()


def current(p):
    s=(ROOT/p).read_text(encoding="utf8")
    assert s==git("show",f"{BASE}:{p.as_posix()}").decode(),p
    return s


def target(s,old,new):
    assert s.count(old)==1,old
    return s.replace(old,new)


def prose(s):
    s=re.sub(r"\\begin\{figure\*?\}.*?\\end\{figure\*?\}", "", s, flags=re.S)
    s=re.sub(r"\\input\{[^}]+\}|\\FloatBarrier","",s)
    return re.sub(r"\s+"," ",s).strip()


def main():
    assert git("rev-parse","HEAD").decode().strip()==BASE
    archive(R/"R09_integration/CODEX_APPROVED_ABSTRACT_D_EDS_V2.md",INSTRUCTION)
    abstract=archive(R/"R01_abstract/APPROVED_ABSTRACT_V2.tex",SOURCE).strip()
    patch=json.loads(archive(R/"R06_discussion/D_EDS_SENTENCE_PATCH_V2.json",SOURCE))
    whole=archive(R/"R06_discussion/APPROVED_SECTION_3_5_V2.tex",SOURCE)
    assert r"0.60\% 增至 8.69\%" in abstract
    assert patch["base"]==BASE and patch["expected_occurrences"]==1
    main,si,result=P/"main_elsevier.tex",P/"supplementary_information.tex",Path(patch["target"])
    assert result==P/"sections/04_results_discussion.tex"
    before={p:current(p) for p in (main,result,si)}
    pattern=r"\\begin\{abstract\}.*?\\end\{abstract\}"
    matches=re.findall(pattern,before[main],re.S)
    assert len(matches)==1 and re.fullmatch(pattern,abstract,re.S)
    assert re.findall(r"\\cite\{([^}]+)\}",patch["old"])==re.findall(r"\\cite\{([^}]+)\}",patch["new"])==patch["reference_keys"]
    after=dict(before)
    after[main]=target(before[main],matches[0],abstract)
    after[result]=target(before[result],patch["old"],patch["new"])
    heading=r"\subsection{Experimental validation and strength--ductility mechanisms}"
    assert prose(after[result][after[result].index(heading):])==prose(whole[whole.index(heading):])
    diff="".join("".join(difflib.unified_diff(before[p].splitlines(True),after[p].splitlines(True),
        "a/"+p.as_posix(),"b/"+p.as_posix())) for p in (main,result))
    (ROOT/Q/"APPROVED_TEXT.diff").write_bytes(diff.encode())
    after[main]=target(after[main],"review_400dpi_layout_v5/HEA_v7_SI_400dpi_layout_v5","review_400dpi_text_v2/HEA_v7_SI_400dpi_layout_v3_text_v2")
    after[si]=target(after[si],"review_400dpi_layout_v5/HEA_v7_review_400dpi_layout_v5","review_400dpi_text_v2/HEA_v7_review_400dpi_layout_v3_text_v2")
    for p,s in after.items():
        (ROOT/p).write_bytes(s.encode())
    print("PASS: both exact edits; complete 3.5 prose matches supplied control.")


if __name__=="__main__":
    main()
