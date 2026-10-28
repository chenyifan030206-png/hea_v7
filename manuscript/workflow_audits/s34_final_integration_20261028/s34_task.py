"""Read-only provenance first; never execute screening or model modules."""
from pathlib import Path
import sys,json,csv,base64,hashlib,shutil,re,subprocess,time,ast,requests
A=Path(__file__).resolve().parent;S=A.parents[1];L=S/'latex';ROOT=S.parent
REPO='chenyifan030206-png/hea_v7';BASE='6a6fb47cec7831c617b3436f55c7f28ad6cbfa92'
T=ROOT.parent/'hea-v7-s34-publication-20261028';BRANCH='codex/methods-s34-20261028'
START=b'\\subsection{Candidate prioritization and validation-composition selection}'
END=b'\\subsection{Laser-cladding validation and characterization}'
def sha(p):
    with Path(p).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def proxy():
    r=subprocess.run(['git','config','--get','http.proxy'],cwd=ROOT,capture_output=True,text=True)
    return {'http':r.stdout.strip(),'https':r.stdout.strip()} if r.returncode==0 else {}
def github():
    raw=subprocess.check_output(['git','credential','fill'],input=b'protocol=https\nhost=github.com\n\n',cwd=ROOT)
    fields=dict(x.split('=',1) for x in raw.decode().splitlines() if '=' in x)
    return (fields['username'],fields['password'])
def gh(path,method='GET',**kwargs):
    url='https://api.github.com/repos/'+REPO+path
    assert requests.utils.urlparse(url).hostname=='api.github.com'
    for attempt in range(3):
        try:
            r=requests.request(method,url,auth=github(),headers={'Accept':'application/vnd.github+json'},proxies=proxy(),timeout=60,**kwargs)
            r.raise_for_status();return r.json()
        except requests.RequestException:
            if method!='GET' or attempt==2:raise
            time.sleep(3)
def public_get(url,**kwargs):
    assert 'auth' not in kwargs and 'headers' not in kwargs
    session=requests.Session();session.trust_env=False;session.auth=None
    return session.get(url,proxies=proxy(),timeout=(15,35),**kwargs)
def js(n,v):(A/n).write_text(json.dumps(v,ensure_ascii=False,indent=2),encoding='utf-8')
def write(n,v):(A/n).write_text(v.rstrip()+'\n',encoding='utf-8')
def table(n,rows):
    with (A/n).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def remote(p):
    v=gh('/contents/'+p,params={'ref':BASE});data=base64.b64decode(v['content'])
    assert hashlib.sha1(f'blob {len(data)}\0'.encode()+data).hexdigest()==v['sha']
    return data
def init():
    assert gh('')['private']
    write('.gitignore','.local_backups/\n_sync_runtime/\n__pycache__/\nremote_build/\n')
    package=A/'handoff_package';package.mkdir(exist_ok=True)
    prefix='manuscript/latex/drafts/ch03_s34_codex_handoff_20261028/'
    rows=[]
    for n in ['CODEX_TASK_S34_FULL_WRITING.md','USER_APPROVED_BASELINE_3_4.tex','README.md','SOURCE_TRACE_MAP.csv']:
        p=package/n;p.write_bytes(remote(prefix+n));rows.append({'path':prefix+n,'commit':BASE,'sha256':sha(p)})
    js('HANDOFF_PROVENANCE.json',rows)
    backups=A/'.local_backups';backups.mkdir(exist_ok=True)
    paths=['AGENTS.md','manuscript/PROJECT_HANDOFF_LOG.md','.agents/skills/hea_manuscript_writer/SKILL.md','local_skills/hea-v7-literature-writing-audit/SKILL.md']
    paths+=['local_skills/hea-v7-literature-writing-audit/references/'+n+'.md' for n in ['low_ai_academic_style','methods_quantitative_reproducibility_standard','literature_verification_protocol','claim_to_reference_mapping']]
    paths+=['manuscript/latex/drafts/_writing_training/'+n+'.md' for n in ['HEA_V7_TOP_JOURNAL_WRITING_RULEBOOK','CODEX_SECTION_DRAFTING_PROTOCOL','CITATION_DISCIPLINE_RULES','HEA_V7_FORBIDDEN_AND_ALLOWED_CLAIM_LANGUAGE']]
    paths+=['manuscript/latex/planning/'+n+'.md' for n in ['final_manuscript_framework_vc_mainline','final_section_title_map_vc_mainline','final_figure_table_plan_vc_mainline']]
    paths+=['manuscript/latex/sections/'+n for n in ['01_introduction.tex','02_collaborative_screening_framework.tex','03_materials_methods.tex','04_results_discussion.tex','05_conclusions.tex']]
    paths+=['manuscript/latex/bib/references.bib','manuscript/latex/main_elsevier.tex','configs/candidate_space.yaml','src/hea_v7/candidate_space.py']
    read=[]
    for path in paths:
        data=remote(path);dest=backups/'remote'/path;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(data)
        local=ROOT/path
        if local.exists():
            cp=backups/'formal'/path;cp.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(local,cp)
        read.append({'path':path,'remote_sha256':sha(dest),'local_exists':local.exists(),'local_matches_remote':local.exists() and sha(local)==sha(dest),'read_status':'read; see stored source and comparisons'})
    table('FILES_READ.csv',read)
    for ext in ['pdf','log','aux','bbl','blg']:shutil.copy2(L/('main_elsevier.'+ext),backups/('main_elsevier.'+ext))
    rows=[]
    for p in sorted(L.rglob('*')):
        if p.is_file() and (len(p.relative_to(L).parts)>1 or p.suffix=='.tex'):
            rows.append({'path':p.relative_to(ROOT).as_posix(),'sha256':sha(p)})
    for rel in ['configs/candidate_space.yaml','src/hea_v7/candidate_space.py','reports/feature_optimized_mainline_v2_refreeze_completion/03_v2_candidate_scores.csv','reports/derived_rep_cand_v1/11_REP_CAND_FULL_RANKING.csv','manuscript/workflow_audits/_rep_cand_v1_collaborative_screening/scripts/run_rep_cand_v1.py','manuscript/workflow_audits/_rep_cand_v1_collaborative_screening/scripts/rep_cand_utils.py']:
        rows.append({'path':rel,'sha256':sha(ROOT/rel)})
    table('PROTECTED_BEFORE.csv',rows)
    print('Remote task and mandatory reading preserved; formal/remote differences recorded. No manuscript edit yet.')
def numbers():
    import pandas as pd,numpy as np
    import itertools,yaml
    cfg=yaml.safe_load((ROOT/'configs/candidate_space.yaml').read_text(encoding='utf-8'))
    # Independent integer constraint closure, not candidate generation/screening.
    count=0;narrow=0
    for fe,co,ni,al,ti in itertools.product(range(18,31),range(15,29),range(20,39),range(3,11),range(1,9)):
        cr=100-fe-co-ni-al-ti;s=al+ti
        broad=10<=cr<=24 and 4<=s<=14 and .5<=al/ti<=4 and 2<=ni/s<=7 and fe+co+ni+cr>=82
        if not broad:continue
        count+=1
        if fe<=28 and co<=25 and 23<=ni<=36 and cr>=14 and al>=4 and ti>=2 and 6<=s<=14 and 2<=ni/s<=5 and 86<=fe+co+ni+cr<=94:narrow+=1
    assert count==75884 and narrow==30271,(count,narrow)
    source=ROOT/'reports/derived_rep_cand_v1/11_REP_CAND_FULL_RANKING.csv'
    df=pd.read_csv(source);el=['Fe','Co','Ni','Cr','Al','Ti'];assert len(df)==75885 and len(df[el].drop_duplicates())==75885
    # CSV round-trip contains machine-epsilon drift; restore the documented
    # integer grid only in this audit's memory, never modify a frozen CSV.
    delta=float(np.max(np.abs(df[el].to_numpy()-np.rint(df[el].to_numpy()))))
    assert delta<1e-9
    x=df[el].round().astype(int);s=x.Al+x.Ti
    mask=x.Fe.between(18,28)&x.Co.between(15,25)&x.Ni.between(23,36)&x.Cr.between(14,24)&x.Al.between(4,10)&x.Ti.between(2,8)&s.between(6,14)&(x.Al/x.Ti).between(.5,4)&(x.Ni/s).between(2,5)&x[el[:4]].sum(axis=1).between(86,94)
    assert int(mask.sum())==30271
    assert ((df[el].sum(axis=1)-100).abs()<1e-9).all()
    rows=[]
    for alloy,comp in [('A',[22,21,32,16,4,5]),('B',[25,19,23,23,4,6]),('C',[24,20,23,23,4,6]),('D',[20,16,34,24,4,2])]:
        hit=(x[el].to_numpy()==np.array(comp)).all(axis=1);assert hit.sum()==1
        row=df.loc[hit].iloc[0]
        rows.append({'alloy':alloy,'composition':','.join(map(str,comp)),'candidate_id':row.get('candidate_id',row.get('candidate_id_or_row','')),'in_frozen_75885':True,'in_review_30271':bool(mask.loc[row.name]),'Al_plus_Ti':comp[4]+comp[5],'Al_over_Ti':comp[4]/comp[5],'Ni_over_AlTi':comp[2]/(comp[4]+comp[5]),'boundary':'Ni/(Al+Ti)>5.0' if alloy=='D' else 'all narrow-window constraints satisfied'})
    table('AD_CONSTRAINT_CHECK.csv',rows)
    script=ROOT/'manuscript/workflow_audits/_rep_cand_v1_collaborative_screening/scripts/run_rep_cand_v1.py'
    tree=ast.parse(script.read_text(encoding='utf-8-sig'))
    profiles=next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(x,ast.Name) and x.id=='PROFILES' for x in n.targets))
    assert all(abs(sum(v.values())-1)<1e-12 for v in profiles.values())
    p=ROOT/'manuscript/workflow_audits/_rep_cand_v1_collaborative_screening/09_REFERENCE_PROFILE_SCALARIZATION.csv'
    prof=pd.read_csv(p,usecols=['candidate_id_or_row','profile_name']);assert len(prof)==379425
    assert prof.groupby('profile_name').size().eq(75885).all()
    cons=pd.read_csv(ROOT/'manuscript/workflow_audits/_rep_cand_v1_collaborative_screening/10_WEIGHT_SENSITIVITY_CONSENSUS.csv')
    assert np.allclose(cons.consensus_score,cons.top20_frequency+.5*cons.top50_frequency+.25*cons.top100_frequency)
    info={'grid_constrained':count,'extra_quaternary_baseline':1,'frozen_unique':len(df),'narrow_count_independent':narrow,'narrow_count_existing_frozen_rows':int(mask.sum()),'maximum_integer_grid_csv_roundoff':delta,'profile_records':len(prof),'profiles':profiles,'frozen_front_counts':df.pareto_front_rank.value_counts().to_dict() if 'pareto_front_rank' in df else {},'sensitivity_rows':len(cons),'n_draws_source':200,'seed_source':20260514,'sensitivity_rerun':False}
    js('NUMERICAL_AUDIT.json',info);print(json.dumps(info,ensure_ascii=False))

if __name__=='__main__':{'init':init,'numbers':numbers}[sys.argv[1]]()
