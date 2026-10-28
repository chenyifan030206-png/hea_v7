"""Independent read-only verification of release statistics and Figure 4a membership."""
import s41_task as t
import pandas as pd,numpy as np,json
TASKS={'HV regression':'performance_hv_regression.csv','HV-high':'performance_hv_high_cls.csv','YS-high':'performance_ys_high_cls.csv','UTS-high':'performance_uts_high_cls.csv','EL-good':'performance_elong_good_cls.csv','phase-risk':'phase_risk_internal.csv'}
EL=['Fe','Co','Ni','Cr','Al','Ti'];AXES=EL+['Al+Ti','Al/Ti','Ni/(Al+Ti)']
frames=[];summary=[];sources=[]
for task,name in TASKS.items():
    p=t.ROOT/'data/releases'/name;df=pd.read_csv(p)
    x=df[['at_frac_'+e for e in EL]].apply(pd.to_numeric,errors='coerce')*100;x.columns=EL
    x=x.dropna(subset=EL);x=x[(x[EL]>=0).all(axis=1)]
    x['Al+Ti']=x.Al+x.Ti
    x['Al/Ti']=np.where(x.Ti>0,x.Al/x.Ti,np.nan)
    x['Ni/(Al+Ti)']=np.where(x['Al+Ti']>0,x.Ni/x['Al+Ti'],np.nan)
    x=x.replace([np.inf,-np.inf],np.nan)
    x['comp_key']=x[EL].round(4).astype(str).agg('|'.join,axis=1);x['task']=task;frames.append(x)
    item={'task':task,'rows':len(df),'valid_six_element_rows':len(x),'unique_six_element_projection':x.comp_key.nunique()}
    if 'target_value' in df:
        y=pd.to_numeric(df.target_value,errors='coerce').dropna();item.update({'min':float(y.min()),'max':float(y.max()),'median':float(y.median())})
    else:item.update({'min':'','max':'','median':''})
    if 'label' in df:
        threshold={'HV-high':586,'YS-high':1170,'UTS-high':1344,'EL-good':27.5}[task]
        assert (pd.to_numeric(df.target_value).ge(threshold).astype(int)==df.label).all(),task
        item.update({'positive_rows':int(df.label.sum()),'positive_fraction':float(df.label.mean())})
    else:item.update({'positive_rows':'','positive_fraction':''})
    summary.append(item);sources.append({'source_path':str(p.relative_to(t.ROOT)).replace('\\','/'),'sha256':t.sha(p),'columns':'at_frac_Fe/Co/Ni/Cr/Al/Ti; target_value; label; phase indicators','used_for':task+' count and Figure4 membership audit','modified':False})
allx=pd.concat(frames,ignore_index=True);first=allx.drop_duplicates('comp_key').copy()
first['group']=first.task.replace({'HV regression':'HV (reg.+high)','HV-high':'HV (reg.+high)'})
allx['group']=allx.task.replace({'HV regression':'HV (reg.+high)','HV-high':'HV (reg.+high)'})
right=allx.drop_duplicates(['group','comp_key']);rows=[];quant=[]
for group in ['HV (reg.+high)','YS-high','UTS-high','EL-good','phase-risk']:
    a=first[first.group==group];b=right[right.group==group];aa=a.dropna(subset=AXES);bb=b.dropna(subset=AXES)
    rows.append({'plot_group':group,'true_unique_task_compositions':len(b),'legacy_first_assigned_compositions':len(a),'lost_cross_task_membership':len(b)-len(a),'legacy_complete_cases_before_minimum_three_gate':len(aa),'legacy_drawn_trajectories':min(140,len(aa)) if len(aa)>=3 else 0,'legacy_summary_drawn':len(aa)>=3,'correct_membership_complete_cases':len(bb),'true_Ti_zero':int(b.Ti.eq(0).sum()),'true_AlTi_zero':int(b['Al+Ti'].eq(0).sum()),'correct_complete_case_fraction':len(bb)/len(b)})
    for col in AXES:
        for q in [.25,.5,.75]:quant.append({'group':group,'axis':col,'quantile':q,'legacy_complete_case_value':aa[col].quantile(q),'correct_membership_complete_case_value':bb[col].quantile(q),'difference':aa[col].quantile(q)-bb[col].quantile(q)})
t.table('TASK_RELEASE_COUNTS.csv',summary);t.table('FIG4A_MEMBERSHIP_AUDIT.csv',rows);t.table('FIG4A_QUANTILE_BIAS.csv',quant);t.table('SOURCE_TRACE_MAP.csv',sources)
df=pd.read_csv(t.ROOT/'data/releases/performance_elong_good_cls.csv');v=pd.to_numeric(df.target_value,errors='coerce');windows=[]
for delta in [0,.5,1,2.5,5]:
    mask=v.between(27.5-delta,27.5+delta)
    windows.append({'threshold_percent':27.5,'half_width_percentage_points':delta,'lower_inclusive':27.5-delta,'upper_inclusive':27.5+delta,'n_records':int(mask.sum()),'fraction_of_617':float(mask.mean()),'unique_source_compositions':int(df.loc[mask,'composition_fingerprint_1e-3'].nunique()),'interpretation':'descriptive count only; no predeclared criterion for sufficient density'})
t.table('EL_THRESHOLD_NEIGHBORHOOD.csv',windows)
phase=pd.read_csv(t.ROOT/'data/releases/phase_risk_internal.csv');counts={c:int(phase[c].fillna(0).sum()) for c in phase if c.endswith('_present') or c=='unknown_phase'}
t.js('PHASE_LABEL_COUNTS.json',counts)
print(json.dumps({'tasks':summary,'membership':rows,'EL_windows':windows,'phase_counts':counts},ensure_ascii=False,indent=2))
