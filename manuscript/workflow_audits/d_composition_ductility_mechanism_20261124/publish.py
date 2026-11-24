"""Publish only the research outputs and a branch-local handoff entry."""
from audit import *
import requests,bibtexparser
B='research/d-composition-ductility-mechanism-20261124'
def literature():
 db=bibtexparser.loads((R/'manuscript/latex/bib/references.bib').read_text(encoding='utf-8-sig'))
 bib={x['doi'].lower():x['ID'] for x in db.entries if x.get('doi')}
 tex='\n'.join(re.sub(r'(?<!\\)%[^\n]*','',p.read_text(encoding='utf-8-sig')) for p in (R/'manuscript/latex/sections').glob('*.tex'))
 cited={k.strip() for g in re.findall(r'\\cite\w*\{([^}]+)\}',tex) for k in g.split(',')}
 pp49='manuscript/workflow_audits/d_alloy_sem_eds_xrd_mechanics_synthesis_20261118/'
 pp51='manuscript/workflow_audits/a_fine_substructure_literature_round_20261118/'
 past={}
 for n,p in [(49,pp49+'README.md'),(51,pp51+'LITERATURE_POOL.csv')]:
  ref=h.gh('/pulls/'+str(n))['head']['sha'];past[n]=get(p,ref).decode('utf-8-sig').lower()
  if n==49:
   eds=get(pp49+'DERIVED_EDS_VECTORS.csv',ref);print('PR49 historical EDS:',eds.decode('utf-8-sig')[:500])
 prior=(R/'manuscript/material_pool_repository/literature_pools/s4_5_experimental_overview_20261111/CODEX_VERIFIED_LITERATURE_POOL.csv').read_text(encoding='utf-8-sig').lower()
 data=list(csv.DictReader((O/'literature.tsv').open(encoding='utf-8'),delimiter='\t')); rows=[]
 with requests.Session() as s:
  s.trust_env=False
  for r in data:
   d=r['doi'].lower()
   try:
    resp=s.get('https://api.crossref.org/works/'+d,timeout=12);resp.raise_for_status();m=resp.json()['message']
    md=dict(title=m['title'][0],authors='; '.join(x.get('given','')+' '+x['family'] for x in m.get('author',[])),journal=m['container-title'][0],year=m.get('published-print',m['issued'])['date-parts'][0][0],volume=m.get('volume',''),page=m.get('page',m.get('article-number','')),identity='CROSSREF_OK')
   except (requests.RequestException,KeyError,ValueError) as e:md=dict(identity='PENDING_'+type(e).__name__)
   rows.append(dict(**r,**md,publisher_url='https://doi.org/'+d,bib_key=bib.get(d,''),currently_cited=bib.get(d) in cited,pr49=d in past[49],pr51=d in past[51],prior45=d in prior))
   print(d,md.get('identity'),flush=True)
 assert len(rows)==len({r['doi'].lower() for r in rows})
 table('LITERATURE_POOL.csv',rows)
 print('DOIs',len(rows),'Crossref',sum(r['identity']=='CROSSREF_OK' for r in rows))
def publish():
 for r in csv.DictReader((O/'PROTECTED_HASHES.csv').open(encoding='utf-8-sig')):
  assert digest((R/r['path']).read_bytes())==r['sha256_before'],r['path']
 pr47=h.gh('/pulls/47'); ref=pr47['head']['sha']
 for rel in ['manuscript/latex/sections/04_results_discussion.tex','manuscript/latex/figures/fig9/fig9.tex']:
  b=get(rel,ref);print('Approved PR47',ref,rel,digest(b))
 hand='manuscript/PROJECT_HANDOFF_LOG.md'
 b=get(hand)
 line=b'\n\n## D composition and ductility research - 2026-11-24\n\n- Research only: authoritative tensile PDFs and manifest-matching CSV bytes, D EDS and SEM/fracture review, literature evidence and Chinese working draft. See `manuscript/workflow_audits/d_composition_ductility_mechanism_20261124/`. Unresolved items remain under review. No formal text, reference, image, raw data, model or ranking changes.\n'
 payload={p.relative_to(R).as_posix():p.read_bytes() for p in O.iterdir() if p.is_file() and p.name!='PUBLICATION.json'}
 payload[hand]=b.rstrip()+line
 entries=[]
 for p,b in payload.items():
  o=h.gh('/git/blobs',method='POST',json={'content':base64.b64encode(b).decode(),'encoding':'base64'})
  entries.append(dict(path=p,mode='100644',type='blob',sha=o['sha']))
 base=h.gh('/git/commits/'+BASE)
 tree=h.gh('/git/trees',method='POST',json={'base_tree':base['tree']['sha'],'tree':entries})
 c=h.gh('/git/commits',method='POST',json={'message':'research: audit D-alloy composition and ductility evidence','tree':tree['sha'],'parents':[BASE]})
 h.gh('/git/refs',method='POST',json={'ref':'refs/heads/'+B,'sha':c['sha']})
 pr=h.gh('/pulls',method='POST',json={'title':'Research: D-alloy composition and ductility evidence','head':B,'base':'master','draft':True,'body':'Research-only dossier, independent tensile integration and EDS replay. Pending figure registration, frozen descriptors and full-text items explicitly flagged. No changes to official manuscript, images, data or models. Do not merge before author review.'})
 result=dict(commit=c['sha'],pr=pr['html_url'],draft=pr['draft'],branch=B,files=len(entries));(O/'PUBLICATION.json').write_text(json.dumps(result,indent=2));print(result)
if __name__=='__main__':{'literature':literature,'publish':publish}[sys.argv[1]]()
