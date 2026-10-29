"""Read-only closure checks and generated audit metadata; never scientific computation."""
from execution import *
import openpyxl

def run():
    rows=list(csv.DictReader((A/'EXCEL_ORIGINAL_READ_LOG.csv').open(encoding='utf-8-sig')))
    wb=openpyxl.load_workbook(rows[0]['path'],read_only=True,data_only=True)
    for r in rows:
        values=list(wb[r['sheet']].values)
        r['rows']=len(values);r['columns']=max((len(v) for v in values),default=0)
    wb.close();table('EXCEL_ORIGINAL_READ_LOG.csv',rows)
    read=[]
    paths=[ROOT/'AGENTS.md',ROOT/'manuscript/PROJECT_HANDOFF_LOG.md',ROOT/'.agents/skills/hea-v7-literature-discovery/SKILL.md']
    paths+=list((ROOT/'manuscript/latex/sections').glob('*.tex'))
    paths+=[ROOT/'manuscript/latex/main_elsevier.tex',ROOT/'manuscript/latex/bib/references.bib']
    paths+=list((ROOT/PREFIX).glob('*'))
    for p in paths:
        if p.is_file():read.append({'path':p.relative_to(ROOT).as_posix(),'exists':True,'sha256':digest(p),'role':'formal source, rules or handoff; read during task'})
    p=ROOT/'local_skills/hea-v7-literature-writing-audit/references/methods_quantitative_reproducibility_standard.md'
    read.append({'path':p.relative_to(ROOT).as_posix(),'exists':p.exists(),'sha256':digest(p) if p.exists() else '', 'role':'requested advisory not found; no replacement facts invented'})
    table('FILES_READ.csv',read)
    from publish import git
    # Validate that the handoff's unchanged protected sections match current
    # source after only line-ending normalization; never sync old sections.
    base=json.loads((A/'REMOTE_BASE.json').read_text())['sha'];out=[]
    for rel in ['manuscript/latex/sections/04_results_discussion.tex','manuscript/latex/sections/05_conclusions.tex']:
        remote=subprocess.run(['git','--git-dir='+str(A/'.local_publication.git'),'show',base+':'+rel],capture_output=True,check=True).stdout.replace(b'\r\n',b'\n')
        local=(ROOT/rel).read_bytes().replace(b'\r\n',b'\n')
        out.append({'path':rel,'handoff_matches_formal_normalized':remote==local})
        assert remote==local,rel
    table('REMOTE_PROTECTED_SOURCE_CHECK.csv',out)
    print(json.dumps({'read_files_registered':len(read),'excel_sheets_read':len(rows),'remote_protected_sections':'PASS'}))
if __name__=='__main__':run()
