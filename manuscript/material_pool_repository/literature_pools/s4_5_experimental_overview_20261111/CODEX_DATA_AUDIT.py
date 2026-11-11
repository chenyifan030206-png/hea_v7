"""Frozen-file arithmetic identity checks and experiment version registration only."""
from CODEX_AUDIT_WORKFLOW import *
import pandas as pd,numpy as np
def run():
    sources=[
      'outputs/feature_optimized_mainline_v2_refreeze_completion/build_refreeze_completion.py',
      'outputs/feature_optimized_mainline_final_innovation_seal/build_final_innovation_seal.py',
      'manuscript/workflow_audits/_rep_cand_v1_collaborative_screening/scripts/run_rep_cand_v1.py',
      'manuscript/workflow_audits/_rep_cand_v1_collaborative_screening/scripts/rep_cand_utils.py',
      'configs/candidate_scoring.yaml',
      'reports/feature_optimized_mainline_v2_refreeze_completion/03_v2_candidate_scores.csv',
      'reports/feature_optimized_mainline_final_innovation_seal/05_candidate_scores.csv',
      'reports/derived_rep_cand_v1/11_REP_CAND_FULL_RANKING.csv',
      'manuscript/latex/figures/fig9/fig9.png','manuscript/latex/figures/fig9/fig9.tex',
      'manuscript/latex/figures/fig9/Microhardness_ABCD.png',
      'manuscript/latex/figures/fig9/Tensile_ABCD.png',
      'manuscript/latex/figures/fig9/XRD_ABCD.png',
      'manuscript/latex/exp/拉伸测试（江西）/拉伸/fig/ABCD_new_tensile_summary.csv',
      'manuscript/workflow_audits/experimental_feedback_candidate_route_v1_20260720/CURRENT_EXPERIMENTAL_DATA_V1.csv',
      'manuscript/workflow_audits/ad_experimental_provenance_reconciliation_20261103/HARDNESS_FIXED10_RECONCILIATION.csv',
      'manuscript/latex/sections/04_results_discussion.tex','manuscript/latex/bib/references.bib']
    table('CODEX_SOURCE_TRACE_MAP.csv',[dict(path=p,sha256=sha(ROOT/p),bytes=(ROOT/p).stat().st_size,action='READ_ONLY') for p in sources if (ROOT/p).exists()])
    v=pd.read_csv(ROOT/sources[5]);f=pd.read_csv(ROOT/sources[6]);f=f.set_index('candidate_id');full=pd.read_csv(ROOT/sources[7]).set_index('candidate_id_or_row')
    # Audit identities on existing releases; do not import/execute generator scripts or publish new scores.
    observed=.45*v.B2_present_probability_v2+.35*v.Laves_present_probability_v2+.20*v.Sigma_present_probability_v2
    raw_err=float(np.max(np.abs(observed-v.phase_risk_penalty_v2)))
    nominal=v[v.dilution_level.eq(0)].set_index('candidate_id')
    nominal_err=float(np.max(np.abs(nominal.loc[f.index,'phase_risk_penalty_v2']-f.phase_risk_penalty_v2)))
    t4_expected=1-f.phase_risk_penalty_v2.rank(method='average',pct=True)
    t4_err=float(np.max(np.abs(t4_expected.loc[full.index]-full.O4_phase_safety)))
    assert raw_err<1e-12 and nominal_err<1e-12 and t4_err<1e-12
    ids=dict(A='CAND_28842',B='CAND_46825',C='CAND_41073',D='CAND_13154')
    hv=dict(A=(376.77,8.98),B=(472.60,3.19),C=(402.54,24.15),D=(311.58,16.82))
    tensile=pd.read_csv(ROOT/'manuscript/latex/exp/拉伸测试（江西）/拉伸/fig/ABCD_new_tensile_summary.csv').set_index('Group')
    ad=[]
    for alloy,cid in ids.items():
        row=full.loc[cid];p=nominal.loc[cid];t=tensile.loc[alloy]
        ad.append(dict(alloy=alloy,candidate_id=cid,nominal_composition=''.join(e+str(int(row[e])) for e in ['Fe','Co','Ni','Cr','Al','Ti']),pareto_rank=int(row.pareto_front_rank),T1=float(row.O1_hardness_benefit),T2=float(row.O2_strength_threshold),T3=float(row.O3_ductility_safety),T4=float(row.O4_phase_safety),T5=float(row.O5_applicability_boundary),p_B2=float(p.B2_present_probability_v2),p_Laves=float(p.Laves_present_probability_v2),p_Sigma=float(p.Sigma_present_probability_v2),raw_phase_risk=float(p.phase_risk_penalty_v2),current_figure_HV_mean=hv[alloy][0],current_figure_HV_SD=hv[alloy][1],Rp02_MPa=float(t['Rp0.2_MPa']),UTS_MPa=float(t.UTS_MPa),EL_total_pct=float(t.Total_elongation_pct),strain_at_UTS_pct=float(t.Strain_at_UTS_pct)))
    table('CODEX_AD_FROZEN_AND_EXPERIMENT_VERSION_CHECK.csv',ad)
    ranks={c:'>'.join(x['alloy'] for x in sorted(ad,key=lambda x:x[c],reverse=True)) for c in ['T1','current_figure_HV_mean','T2','Rp02_MPa','UTS_MPa','T3','EL_total_pct']}
    save('CODEX_T4_NUMERICAL_IDENTITY_CHECK.json',json.dumps(dict(existing_v2_rows=len(v),nominal_candidates=len(f),frozen_ranked_candidates=len(full),max_abs_risk_formula_difference=raw_err,max_abs_nominal_risk_copy_difference=nominal_err,max_abs_T4_rank_identity_difference=t4_err,phase_risk_coefficients={'B2':.45,'Laves':.35,'Sigma':.20},BCC_in_risk_formula=False,rank_formula='1 - pandas.Series.rank(method=average,pct=True)',normalization_population='75885 nominal candidates in frozen final score release',rankings=ranks,generator_executed=False,new_predictions_or_scores_written=False),indent=2))
    reg=pd.read_csv(ROOT/'manuscript/workflow_audits/experimental_feedback_candidate_route_v1_20260720/CURRENT_EXPERIMENTAL_DATA_V1.csv')
    rows=[]
    for alloy in ['A','B','C','D']:
        g=reg[(reg.sample_alias==alloy)&(reg.measurement_type=='hardness_indent')]
        if len(g):
            valid=g[g.valid_for_candidate_summary.astype(str).str.lower().eq('true')]
            rows.append(dict(alloy=alloy,preexisting_registered_n=len(g),preexisting_valid_n=len(valid),mean_existing_valid=valid.value.mean(),SD_existing_valid=valid.value.std(ddof=1),approved_figure_mean=hv[alloy][0],approved_figure_SD=hv[alloy][1],status='READ_ONLY_EXISTING_FLAGS_NO_NEW_SELECTION'))
        else:rows.append(dict(alloy=alloy,preexisting_registered_n=0,approved_figure_mean=hv[alloy][0],approved_figure_SD=hv[alloy][1],status='CURRENT_FIGURE_CONFIRMED_RAW_POINT_SET_NOT_LOCATED'))
    table('CODEX_HARDNESS_POINT_PROVENANCE_CHECK.csv',rows)
    # A's pre-existing identifier blocks are compared, not selected as a new fixed-ten sample.
    a=reg[(reg.sample_alias=='A')&(reg.measurement_type=='hardness_indent')].copy()
    a['id_suffix']=a.measurement_id.str.extract(r'_(\d+)$').astype(int)
    blocks=[]
    for lo,hi in [(1,10),(11,20)]:
        g=a[a.id_suffix.between(lo,hi)];blocks.append(dict(identifier_block=f'{lo:02d}-{hi:02d}',n=len(g),mean=g.value.mean(),sample_SD=g.value.std(ddof=1),interpretation='Existing identifier-block audit only; middle-layer spatial registration and fixed10 authorization not established by arithmetic.'))
    table('CODEX_A_EXISTING_IDENTIFIER_BLOCK_CHECK.csv',blocks)
    table('CODEX_HARDNESS_VERSION_CROSSWALK.csv',[dict(alloy=a,old_PPT_mean={'C':399.92,'D':288.44}.get(a,hv[a][0]),new_author_figure_mean=hv[a][0],new_author_figure_SD=hv[a][1],delta_new_minus_old=hv[a][0]-{'C':399.92,'D':288.44}.get(a,hv[a][0]),decision='Current figure values for review; never substitute old PPT values; raw point provenance remains separate gate') for a in ids])
    peaks=[]
    for alloy,path in [('A','XRD(1)/XRD/A.uxd'),('B','XRD(1)/XRD/B.uxd'),('C','XRD CD/20260923-DUAN/C.uxd'),('D','XRD CD/20260923-DUAN/D.uxd')]:
        p=ROOT/'manuscript/latex/exp'/path;text=p.read_text(encoding='latin-1');data=[]
        for line in text.splitlines():
            fields=line.split()
            if len(fields)==2:
                try:data.append([float(fields[0]),float(fields[1])])
                except ValueError:pass
        if data:
            arr=np.asarray(data)
            for lo,hi in [(40,46),(48,54),(70,80)]:
                w=arr[(arr[:,0]>=lo)&(arr[:,0]<=hi)];pos=w[np.argmax(w[:,1])]
                peaks.append(dict(alloy=alloy,path=p.relative_to(ROOT).as_posix(),sha256=sha(p),window_degrees=f'{lo}-{hi}',raw_max_2theta=float(pos[0]),raw_intensity=float(pos[1]),n_raw_points=len(arr),boundary='Window maximum only; no fitting, phase fraction, detection limit or B2 exclusion.'))
        else:peaks.append(dict(alloy=alloy,path=p.relative_to(ROOT).as_posix(),sha256=sha(p),boundary='UXD numeric format not parsed; inspect native file without conversion.'))
    table('CODEX_XRD_RAW_WINDOW_CHECK.csv',peaks)
    print(json.dumps(dict(risk_formula_max_error=raw_err,T4_identity_max_error=t4_err,rankings=ranks,A_identifier_blocks=blocks),ensure_ascii=False,indent=2))
if __name__=='__main__':run()
