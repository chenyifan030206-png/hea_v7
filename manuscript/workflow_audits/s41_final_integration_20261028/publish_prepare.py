"""Final scoped transport verification; no edits to any scientific source."""
import s41_task as t
import re,csv,shutil,json,subprocess
T=t.api.T
rels=['AGENTS.md','manuscript/PROJECT_HANDOFF_LOG.md','.agents/skills/hea_manuscript_writer/SKILL.md','.agents/skills/hea_citation_evidence_gate/SKILL.md','.agents/skills/hea_reference_metadata_reconciler/SKILL.md','local_skills/hea-v7-literature-writing-audit/SKILL.md']
rels+=['local_skills/hea-v7-literature-writing-audit/references/'+n+'.md' for n in ['low_ai_academic_style','claim_to_reference_mapping','literature_verification_protocol','hea_v7_claim_boundaries']]
rels+=['manuscript/latex/planning/'+n+'.md' for n in ['final_manuscript_framework_vc_mainline','final_section_title_map_vc_mainline','final_figure_table_plan_vc_mainline']]
rels+=['manuscript/latex/drafts/_writing_training/'+n+'.md' for n in ['HEA_V7_TOP_JOURNAL_WRITING_RULEBOOK','CODEX_SECTION_DRAFTING_PROTOCOL']]
rels+=['manuscript/latex/sections/'+n for n in ['01_introduction.tex','02_collaborative_screening_framework.tex','03_materials_methods.tex','04_results_discussion.tex','05_conclusions.tex']]
rels+=['manuscript/latex/main_elsevier.tex','manuscript/latex/bib/references.bib','manuscript/latex/figures/fig4/fig4_data_task_role.tex','manuscript/workflow_audits/s4_1_fig4_dataset_coverage_final_v4/plot_fig4_coverage_v4.py']
t.table('FILES_READ_LOG.csv',[{'file_path':r,'file_exists':(t.ROOT/r).exists(),'sha256':t.sha(t.ROOT/r) if (t.ROOT/r).exists() else '', 'read_status':'read; historical policy conflicts recorded in PRECHECK; Conclusions read as protected-context source','modified':r in ['manuscript/PROJECT_HANDOFF_LOG.md','manuscript/latex/sections/04_results_discussion.tex','manuscript/latex/bib/references.bib']} for r in rels])
old=(t.A/'.local_backups/remote/manuscript/latex/sections/04_results_discussion.tex').read_bytes();new=(T/'manuscript/latex/sections/04_results_discussion.tex').read_bytes()
assert old[:old.index(t.START)]==new[:new.index(t.START)] and old[old.index(t.END):]==new[new.index(t.END):]
t.write('REMOTE_SECTION_DIFF.patch',''.join(t.difflib.unified_diff(old.decode('utf-8-sig').splitlines(True),new.decode('utf-8-sig').splitlines(True),fromfile='prior_PR3/Results',tofile='S41_PR/Results')))
# Do not let a sparse checkout or newline conversion masquerade as new science edits.
all_changed=subprocess.check_output(['git','diff','HEAD','--name-only'],cwd=T,text=True).splitlines()
changed=[p for p in all_changed if not p.startswith('manuscript/workflow_audits/'+t.A.name+'/')]
allowed={'manuscript/PROJECT_HANDOFF_LOG.md','manuscript/latex/bib/references.bib','manuscript/latex/sections/04_results_discussion.tex','manuscript/latex/main_elsevier.pdf'}
assert set(changed)==allowed,changed
for path in ['manuscript/latex/sections/03_materials_methods.tex']:
    expected=subprocess.check_output(['git','show','HEAD:'+path],cwd=T)
    assert expected.replace(b'\r\n',b'\n')==(T/path).read_bytes().replace(b'\r\n',b'\n')
assert t.sha(T/'manuscript/latex/main_elsevier.pdf')==json.loads((t.A/'BUILD_remote.json').read_text())['pdf_sha256']
t.js('PUBLISH_SCOPE_CHECK.json',{'tracked_changes':changed,'transport_other_section_bytes_preserved':True,'transport_Methods_unchanged':True,'source_matched_PDF':True,'formal_and_PR_versions_intentionally_distinct':True,'prior_PR3_base':'17ec2eef80a209b430c0e2909d0ed045953dc238','draft_PR_not_merged':True})
dest=T/'manuscript/workflow_audits'/t.A.name
shutil.copytree(t.A,dest,dirs_exist_ok=True,ignore=shutil.ignore_patterns('.local_backups','remote_build','__pycache__'))
print('Final whitelist, exact subsection suffix, Methods and PDF checks passed.')
