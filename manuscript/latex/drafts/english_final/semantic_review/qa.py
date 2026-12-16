"""Re-audit the revised English copy against the same locked science and PDFs."""
from pathlib import Path
import json
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
import audit

D=Path("drafts/english_final")
REAL=audit.source


def semantic_source(p):
    return REAL(HERE/"abstract_semantic_review.tex") if p==D/"abstract_approved.tex" else REAL(p)


audit.source=semantic_source
audit.B=D/"build/semantic_review"
data={"static":audit.static(),"build":audit.compile_audit(Path(sys.argv[1])/audit.CN)}
old=json.loads((D/"FINAL_QA.json").read_text(encoding="utf8"))["build"]
for job,res in data["build"].items():
    print(job,res["pages"],res["references"],res["overfull"],res["underfull"])
    print("page shifts",[(k,p,q) for (k,n,p),(j,m,q) in zip(
        old[job]["figure_table_positions"],res["figure_table_positions"]) if p!=q])
(HERE/"FINAL_QA.json").write_text(json.dumps(data,indent=2)+"\n",encoding="utf8")
