"""Read existing numerical artifacts; no prediction, fitting, SHAP calculation or raw writes."""
from core_review import *
import pandas as pd,numpy as np
from scipy.stats import spearmanr
from PIL import Image,ImageDraw,ImageFont

def run():
    a=ROOT/'manuscript/workflow_audits/fig7_shap_descending_order_redraw_20260917'
    ranks=pd.concat([pd.read_csv(a/n) for n in ['hv_reg_display_feature_table.csv','final_display_feature_table.csv','phase_risk_display_feature_table.csv']],ignore_index=True)
    deps=pd.concat([pd.read_csv(a/n) for n in ['hv_reg_dependence_feature_table.csv','final_dependence_feature_table.csv','phase_risk_dependence_feature_table.csv']],ignore_index=True)
    hv=ROOT/'reports/derived_shap_for_manuscript_v1';sv=pd.read_csv(hv/'hv_regression_shap_values.csv');x=pd.read_csv(hv/'hv_regression_feature_values.csv')
    rows=[]
    units={'HV regression':'HV model-output contribution','phase-risk':'Mean of positive-class signed SHAP across label estimators; NOT phase fraction'}
    for _,r in ranks.iterrows():
        task=r['task'];feature=r['feature'];local=deps[(deps.task==task)&(deps.feature==feature)]
        rho='';agreement='NOT_ASSESSED_NO_SAVED_ARRAY'
        if task=='HV regression' and feature in sv and feature in x:
            rho=float(spearmanr(pd.to_numeric(x[feature],errors='coerce'),sv[feature],nan_policy='omit').statistic)
            mean=float(sv[feature].abs().mean());agreement=f'Legacy saved-array mean_abs={mean:.10g}; displayed source={r.mean_abs_shap:.10g}; distinct lineage unless identical'
        if task=='HV regression':direction='Existing dependence plots: radius means hump-shaped; radius std rises then flattens; modulus std rises then falls. Top stabilizer bars unsigned; no universal sign inferred.'
        elif task=='HV-high':direction='Visual only: radius means hump-shaped; metallic-radius std mostly rising/nonlinear; modulus std rises then falls. No numerical signed arrays located.'
        elif task=='YS-high':direction='Visual only: radius std step/rising then plateau; radius mean nonmonotonic; melting std peaked; modulus std rising then plateau. No numerical signed arrays located.'
        elif task=='UTS-high':direction='Visual only: electronegativity std generally rising/nonlinear; radius mean nonmonotonic; melting std peaked; modulus std stepped/nonmonotonic. No numerical signed arrays located.'
        elif task=='EL-good':direction='Visual only: radius std and melting std predominantly falling after low-value peak; other dependencies nonmonotonic. No numerical signed arrays located.'
        else:direction='Visual only: VEC/modulus means change sign near central range; atomic-radius/electronegativity means peaked then lower. Aggregate sign cannot be assigned to B2.'
        panel={'HV regression':'a','HV-high':'b','UTS-high':'c','YS-high':'d','EL-good':'e','phase-risk':'f'}[task]
        rows.append(dict(task=task,actual_image_panel=panel,caption_panel={'UTS-high':'d','YS-high':'c'}.get(task,panel),rank=int(r['rank']),feature=feature,display=r['display'],mean_abs_shap=r['mean_abs_shap'],units=units.get(task,'Positive-class output contribution; verify estimator SHAP output scale before probability units'),dependence_panel=';'.join(str(i) for i in local.panel),direction_evidence=direction,legacy_array_spearman_x_signed_shap=rho,legacy_array_scope=agreement,source_path=str(a.relative_to(ROOT)),rank_scope='Intrinsic-filtered display subset; not full feature-importance ranking',AD_local_shap='NOT_LOCATED; no inference performed'))
    table('FIG7_TASKWISE_RANK_DIRECTION.csv',rows)
    phase=ROOT/'manuscript/workflow_audits/s4_3_fig7_source_package_20260610/S4_3_PHASE_RISK_LABELWISE_SHAP_TOP10.csv'
    table('PHASE_LABELWISE_EXISTING_TOP10.csv',[dict(**r,source_path=phase.relative_to(ROOT).as_posix(),source_sha256=sha(phase)) for r in readcsv(phase)])
    candidates=ROOT/'reports/derived_rep_cand_v1/11_REP_CAND_FULL_RANKING.csv';df=pd.read_csv(candidates);link=[]
    for alloy,vc,cid in [('A','VC-4','CAND_28842'),('B','VC-1','CAND_46825'),('C','VC-5','CAND_41073'),('D','VC-6','CAND_13154')]:
        z=df[df.candidate_id_or_row==cid];assert len(z)==1;z=z.iloc[0]
        link.append(dict(alloy=alloy,upstream_vc=vc,candidate_id=cid,**{e:int(z[e]) for e in ['Fe','Co','Ni','Cr','Al','Ti']},**{f'T{i}':z[col] for i,col in enumerate(['O1_hardness_benefit','O2_strength_threshold','O3_ductility_safety','O4_phase_safety','O5_applicability_boundary'],1)},pareto_rank=z.pareto_front_rank,OOD_warning=z.OOD_warning,local_shap='NOT_LOCATED',source_path=candidates.relative_to(ROOT).as_posix(),source_sha256=sha(candidates),boundary='Frozen historical upstream candidate identity; not experimental causal attribution'))
    table('FIG7_GLOBAL_LOCAL_SHAP_LINKS.csv',link)
    # DOCX package-root media is used by absolute relationships; word/media contains mostly logos.
    media=CACHE/'docx_media';pics=sorted(media.glob('*_media_image3.png'));font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',22)
    for start in range(0,len(pics),4):
        canvas=Image.new('RGB',(1800,1500),'white');d=ImageDraw.Draw(canvas)
        for j,p in enumerate(pics[start:start+4]):
            im=Image.open(p).convert('RGB');im.thumbnail((880,700));xx=j%2*900;yy=j//2*750;canvas.paste(im,(xx+(900-im.width)//2,yy+40));d.text((xx+8,yy+8),p.name,font=font,fill='black')
        canvas.save(OUT/f'contact_sheets/EDS_real_overview_{start//4+1:02d}.jpg',quality=93)
    # Numerical screening of native diffraction arrays, NOT a fitted phase/width analysis.
    rows=[]
    for r in readcsv(OUT/'XRD_NATIVE_SCAN_CHECK.csv'):
        p=ROOT/r['path'];pairs=[]
        for line in p.read_text(encoding='latin-1').splitlines():
            m=re.fullmatch(r'\s*([\d.]+)\s+([\d.]+)\s*',line)
            if m:pairs.append(tuple(map(float,m.groups())))
        arr=np.array(pairs);r.pop('major_peak_2theta',None);r.update(intensity_min=float(arr[:,1].min()),intensity_max=float(arr[:,1].max()),intensity_median=float(np.median(arr[:,1])))
        for lo,hi in [(43,46),(49,53),(72,77)]:
            z=arr[(arr[:,0]>=lo)&(arr[:,0]<=hi)];v=z[z[:,1].argmax()];r[f'window_{lo}_{hi}_max_angle']=float(v[0]);r[f'window_{lo}_{hi}_max_I']=float(v[1])
        r['phase_boundary']='Fixed-window maxima only, not assigned Bragg peaks; especially C low SNR. No phase fraction/width/rho fitting.';rows.append(r)
    table('XRD_NATIVE_SCAN_CHECK.csv',rows)
    out('PHASE_GLOBAL_LABELWISE.md', '''# Phase global and label-wise attribution

The formal plotting source `scripts/generate_shap_formal_final.py`, lines171–186, averages the signed positive-class TreeSHAP arrays across the multilabel estimators **before** taking mean absolute contributions for the display. This is not the mean of per-label absolute importances: cancellation is possible. It is not B2 probability, phase fraction, measured phase content, or the transformed T4 compatibility score.

The existing nine-label top10 CSV is preserved in source; this audit registers its90 rows in PHASE_LABELWISE_EXISTING_TOP10.csv. Feature rank and unsigned magnitude can be checked per label, but that CSV alone does not establish the sign, an A–D local attribution, or a phase identity in any micrograph. Positive risk-model attribution cannot be called positive compatibility without checking the frozen target transformation.

Formal image inspection finds an independent mapping discrepancy: the actual image labels (c) UTS-high and (d) YS-high; the wrapper caption says (c) YS-high and (d) UTS-high. The audit reports the conflict; no image, caption or manuscript was edited. The image's intrinsic ranking intentionally excludes context descriptors. A caption or old prose describing these bars as full-model processing/testing importance would be inaccurate.

No model was loaded; no SHAP was recomputed. Full signed arrays for five tasks and composition-specific A–D local SHAP were not located in the searched source sets. Existing HV-regression arrays were only summarized read-only and remain a separate lineage until numerical identity is demonstrated.
''')
    print('60 display ranks; candidate4; labelwise',len(readcsv(phase)),flush=True)
if __name__=='__main__':run()
