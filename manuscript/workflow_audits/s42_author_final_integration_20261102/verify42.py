"""Read-only diagnostics of existing prediction CSVs; never load or fit models."""
from core42 import *
import pandas as pd
from sklearn.metrics import average_precision_score,r2_score,mean_absolute_error,mean_squared_error,precision_score,recall_score,brier_score_loss,confusion_matrix
from scipy.stats import spearmanr

def run():
    d=LATEX/'drafts/s4_1_surrogate_performance_diagnostics_20260603';rows=[];trace=readcsv(OUT/'SOURCE_TRACE_MAP.csv')
    def load(name):
        p=d/name;trace.append(dict(source_path=p.relative_to(ROOT).as_posix(),revision='EXISTING_DIAGNOSTIC_CSV_READ_ONLY',sha256=sha(p),role='Audit only; no model loading or inference'));return pd.read_csv(p)
    hv=load('S4_1_HV_REGRESSION_OOF_PREDICTIONS.csv');binary=load('S4_1_BINARY_OOF_PREDICTIONS.csv');phase=load('S4_1_PHASE_RISK_OOF_PREDICTIONS.csv');lab=load('S4_1_PHASE_RISK_LABELWISE_METRICS.csv')
    a=hv.groupby('sample_id').agg(y_true=('y_true','first'),y_pred=('y_pred','mean'))
    for metric,val,printed in [('R2',r2_score(a.y_true,a.y_pred),'.811'),('MAE_HV',mean_absolute_error(a.y_true,a.y_pred),'59.5'),('RMSE_HV',mean_squared_error(a.y_true,a.y_pred)**.5,'92.4'),('Spearman',spearmanr(a.y_true,a.y_pred).statistic,'.907')]:rows.append(dict(figure='6(a1)',task='HV regression',metric=metric,approved_value=printed,existing_csv_check=val,source_file=str(d/'S4_1_HV_REGRESSION_OOF_PREDICTIONS.csv'),aggregation='Mean existing prediction over two seeds per sample, then metric',records=len(a),status='READ_ONLY_NUMERIC_CHECK'))
    for task,g in binary.groupby('task',sort=False):
        a=g.groupby('sample_id').agg(y_true=('y_true','first'),y_score=('y_score','mean'));yp=(a.y_score>=.5).astype(int);tn,fp,fn,tp=confusion_matrix(a.y_true,yp).ravel()
        for name,val in [('PR_AUC',average_precision_score(a.y_true,a.y_score)),('precision',precision_score(a.y_true,yp)),('recall',recall_score(a.y_true,yp)),('Brier',brier_score_loss(a.y_true,a.y_score)),('TN',tn),('FP',fp),('FN',fn),('TP',tp),('positive_records',sum(a.y_true)),('negative_records',sum(a.y_true==0))]:rows.append(dict(figure='6',task=task,metric=name,existing_csv_check=val,source_file=str(d/'S4_1_BINARY_OOF_PREDICTIONS.csv'),aggregation='Mean existing score over two seeds; threshold >=0.5',records=len(a),status='READ_ONLY_NUMERIC_CHECK'))
    a=phase.groupby(['sample_id','phase_label']).agg(y_true=('y_true','first'),y_score=('y_score','mean')).reset_index();labelrows=[]
    for label,g in a.groupby('phase_label'):
        table_label='unknown_phase_present' if label=='unknown_phase' else label
        old=lab[lab.phase_label==table_label].iloc[0]
        labelrows.append(dict(label=label,records=len(g),positives=int(sum(g.y_true)),actual_prevalence=float(g.y_true.mean()),labelwise_table_prevalence=float(old.prevalence),AP_of_seed_mean_predictions=average_precision_score(g.y_true,g.y_score),mean_seed_AP_from_existing_table=float(old.pr_auc_mean),source_file=str(d/'S4_1_PHASE_RISK_LABELWISE_METRICS.csv'),status='PREVALENCE_CONFLICT_AUTHOR_DECISION_PENDING' if abs(g.y_true.mean()-old.prevalence)>.001 else 'MATCH'))
    micro=average_precision_score(a.y_true,a.y_score);macro=sum(x['AP_of_seed_mean_predictions'] for x in labelrows)/len(labelrows)
    eight=sum(x['AP_of_seed_mean_predictions'] for x in labelrows if x['label']!='unknown_phase')/8
    for name,val in [('micro_PR_AUC',micro),('macro_PR_AUC_all_9_labels',macro),('macro_PR_AUC_8_labels_omitting_unknown_due_to_name_mismatch',eight),('mean_of_displayed_labelwise_seed_APs',sum(x['mean_seed_AP_from_existing_table'] for x in labelrows)/len(labelrows))]:rows.append(dict(figure='6(d)',task='phase-risk',metric=name,existing_csv_check=val,source_file=str(d/'S4_1_PHASE_RISK_OOF_PREDICTIONS.csv'),aggregation='Existing per-sample scores averaged over seeds; micro pools all labels; macro averages label AP',records=a.sample_id.nunique(),status='AUTHOR_SCIENCE_DECISION_PENDING' if 'macro' in name else 'AGGREGATION_LAYERS_DIFFER'))
    table('FIG5_FIG6_CLAIM_NUMERIC_CHECK.csv',rows);table('PHASE_LABEL_DENOMINATOR_CHECK.csv',labelrows)
    sourcepaths=[ROOT/'scripts/plot_fig5a_aligned.py',ROOT/'scripts/plot_fig5a_stacked.py',ROOT/'manuscript/workflow_audits/fig4_surrogate_diagnostics_20260603/plot_corrected_two.py',ROOT/'manuscript/workflow_audits/fig4_surrogate_diagnostics_20260603/plot_per_task_figures_final.py',ROOT/'manuscript/workflow_audits/fig4_surrogate_diagnostics_20260603/recompute_oof_predictions.py',ROOT/'manuscript/workflow_audits/_ml_manuscript_data_package_v1/06_FEATURE_OPTIMIZATION_BEFORE_AFTER_PERFORMANCE.csv',ROOT/'manuscript/workflow_audits/s4_2_phase_risk_same_protocol_rerun_20260609/PHASE_RISK_FEATUREOPT_RERUN_MICRO_MACRO_SUMMARY.csv']
    base=ROOT/'manuscript/workflow_audits/s4_2_fig5_plotting_layer_alignment_20260609'
    for p in sorted(base.glob('*.csv')):
        if 'SOURCE' in p.name or 'METRICS' in p.name:sourcepaths.append(p)
    for p in sourcepaths:
        if p.exists():trace.append(dict(source_path=p.relative_to(ROOT).as_posix(),revision='READ_ONLY_EXISTING_SOURCE',sha256=sha(p),role='Provenance only; scripts not executed'))
    table('SOURCE_TRACE_MAP.csv',trace)
    print(json.dumps(dict(micro=micro,macro=macro,phase_records=a.sample_id.nunique(),phase_label_rows=len(a),phase_prevalence_conflicts=sum(x['status'].startswith('PREVALENCE') for x in labelrows)),indent=2))
if __name__=='__main__':run()
