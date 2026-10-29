from execution import *
import difflib
def run():
    sha=json.loads((A/'REMOTE_BASE.json').read_text())['sha'];rows=[]
    for rel in ['manuscript/latex/sections/01_introduction.tex','manuscript/latex/sections/02_collaborative_screening_framework.tex','manuscript/latex/sections/03_materials_methods.tex','manuscript/latex/sections/04_results_discussion.tex','manuscript/latex/bib/references.bib','manuscript/latex/main_elsevier.tex']:
        x=h.gh('/contents/'+rel,params={'ref':sha});data=base64.b64decode(x['content'])
        p=A/'.remote_baseline'/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data)
        local=A/'.local_backups'/rel
        if not local.exists():local=ROOT/rel
        diff=''.join(difflib.unified_diff(data.decode('utf-8-sig').splitlines(True),local.read_text(encoding='utf-8-sig').splitlines(True),fromfile='handoff/'+rel,tofile='formal-before/'+rel))
        if diff:(A/('REMOTE_FORMAL_BASELINE_'+Path(rel).name+'.diff')).write_text(diff,encoding='utf-8')
        rows.append({'path':rel,'remote_sha256':digest(p),'formal_before_sha256':digest(local),'equal_normalized_text':data.decode('utf-8-sig').replace('\r\n','\n')==local.read_text(encoding='utf-8-sig'),'diff_lines':len(diff.splitlines())})
    table('REMOTE_FORMAL_BASELINE_COMPARISON.csv',rows)
    print(json.dumps(rows,ensure_ascii=False))
if __name__=='__main__':run()
