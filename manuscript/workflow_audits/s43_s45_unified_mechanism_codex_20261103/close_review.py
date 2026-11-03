"""Close audit, verify source hashes and emit scope-limited research deliverables."""
from core_review import *
import numpy as np,pandas as pd

def run():
    # Reconcile newly inspected PR29 with prior pools without changing the formal bibliography.
    p=OUT/'intake/pr29/S43_DOI_CLAIM_EVIDENCE_POOL.csv';old=readcsv(p);ds=readcsv(OUT/'CHAPTER_DOI_DEDUP.csv')
    for r in ds:r['PR29_prior_rows']=';'.join(x['id'] for x in old if x['doi'].lower()==r['doi'])
    table('CHAPTER_DOI_DEDUP.csv',ds)
    current={r['doi'] for r in ds}
    table('PR29_CARRYOVER_NOT_PROMOTED.csv',[dict(**r,current_action='PR29 provenance retained; not re-reviewed or promoted in this mechanism-specific40-DOI set') for r in old if r['doi'].lower() not in current])
    # Existing stored SHAP values only: assert the ten displayed magnitudes really match.
    hv=ROOT/'reports/derived_shap_for_manuscript_v1';sv=pd.read_csv(hv/'hv_regression_shap_values.csv');ranks=readcsv(OUT/'FIG7_TASKWISE_RANK_DIRECTION.csv')
    for r in ranks:
        if r['task']=='HV regression':
            mean=float(sv[r['feature']].abs().mean());diff=abs(mean-float(r['mean_abs_shap']));assert diff<1e-10
            r['legacy_array_scope']=f'EXISTING_ARRAY_MATCH:530 rows, mean_abs difference={diff:.3g}; not newly computed SHAP'
        r['explanation_n']={'HV regression':530,'HV-high':530,'YS-high':1067,'UTS-high':538,'EL-good':617,'phase-risk':1500}[r['task']]
        r['feature_units_boundary']='Modulus_GPa and melting_K explicit in source names; radius/ratios require elemental-property convention, not inferred from SHAP axis'
    table('FIG7_TASKWISE_RANK_DIRECTION.csv',ranks)
    modelmeta=json.loads((hv/'hv_regression_shap_metadata.json').read_text());model=ROOT/modelmeta['source_model_path'];table('HV_EXISTING_ARRAY_LINEAGE_CHECK.csv',[dict(source_model_path=modelmeta['source_model_path'],metadata_model_sha256=modelmeta['file_hashes_sha256']['model'],current_model_sha256=sha(model),matches=sha(model)==modelmeta['file_hashes_sha256']['model'],n_samples=len(sv),n_features=len(sv.columns)-1,no_model_loaded=True,max_display_mean_abs_difference=max(abs(float(sv[r['feature']].abs().mean())-float(r['mean_abs_shap'])) for r in ranks if r['task']=='HV regression'))])
    # Reopen historical fit tables; no peak fit or candidate prediction is rerun.
    xp=ROOT/'manuscript/workflow_audits/xrd_vc4_vc1_analysis_20260723/XRD_FCC_DOUBLET_FITS.csv'
    table('EXISTING_XRD_FIT_PROVENANCE.csv',[dict(**r,source_path=xp.relative_to(ROOT).as_posix(),source_sha256=sha(xp),scope='Historical uncorrected pseudo-Voigt Cu-doublet fit; no refitting or rho inference') for r in readcsv(xp)])
    sf=ROOT/'manuscript/workflow_audits/xrd_vc4_vc1_analysis_20260723/XRD_SAMPLE_SUMMARY.csv';ss=readcsv(sf);wa=float(ss[0]['mean_fcc_fwhm_deg']);wb=float(ss[1]['mean_fcc_fwhm_deg'])
    out('XRD_WIDTH_SOURCE_RECONCILIATION.md',f'# Existing width source reopened\n\n{sf.relative_to(ROOT)} SHA256 `{sha(sf)}` reports A meanFWHM{wa}deg and B{wb}deg; ratio{wb/wa:.8f}. Six original fit rows and source hash are in EXISTING_XRD_FIT_PROVENANCE.csv. This closes the earlier missing fit-table locator, not the instrumental-calibration or sample-height/strain problem. The original report explicitly states no standard-corrected width, phase fraction or Rietveld. No new fit performed.\n')
    cp=ROOT/'reports/feature_optimized_mainline_v2_refreeze_completion/03_v2_candidate_scores.csv';cdf=pd.read_csv(cp);ids={r['candidate_id']:r['alloy'] for r in readcsv(OUT/'FIG7_GLOBAL_LOCAL_SHAP_LINKS.csv')};cc=cdf[cdf.candidate_id.isin(ids)&(cdf.dilution_level==0)].copy();assert len(cc)==4
    cc.insert(0,'alloy',cc.candidate_id.map(ids));table('AD_EXISTING_FROZEN_PHASE_CONTEXT.csv',[dict(**r,source_path=cp.relative_to(ROOT).as_posix(),source_sha256=sha(cp)) for r in cc.to_dict('records')])
    out('PHASE_SCORE_DOMAIN_SCOPE_RECONCILIATION.md','# Frozen phase/context scope\n\nAD_EXISTING_FROZEN_PHASE_CONTEXT.csv extracts only four nominal(dilution0) rows from the existing03_v2 table, without rescore. A/B B2 probabilities in this source are both0; this is not proof of measured absence and cannot support B-specific B2-driven fracture. The historical03 aggregate OOD category and the11_REP reference-registry OOD/T5 labels are different constructs; e.g.A03 aggregate near_domain versus11 out_of_domain/T5=.35. Both original fields are preserved, not silently equated or overwritten. A-D localSHAP remains unlocated.\n')
    # Add original DOCX container identities to extracted-media previews.
    docs=readcsv(OUT/'DOCX_NATIVE_TEXT.csv');vs=readcsv(OUT/'ORIGINAL_MICROGRAPH_VIEW_MAP.csv')
    for r in vs:
        pp=Path(r['source_path']);d=next((d for d in docs if pp.name.startswith(d['sha256'][:8]+'_')),None)
        if d:
            r['original_DOCX_container']=d['path'];r['original_DOCX_sha256']=d['sha256'];r['package_member']=('word/media/' if '_word_media_' in pp.name else 'media/')+pp.name.split('_')[-1]
    table('ORIGINAL_MICROGRAPH_VIEW_MAP.csv',vs)
    # Preserve actual searches, including all nine primary mechanism clusters.
    qs=[('E1','("high entropy alloy" OR "multi-principal element") SHAP hardness yield strength ductility'),('E2','FCC high entropy alloy solute strengthening elastic misfit Varvenne random alloy dislocation'),('E3','laser cladding AlCoCrFeNi dilution SS316 EDS line composition transfer'),('E4','additive manufacturing NiCoCrTiAl cellular subgrain segregation in situ neutron dislocation cell wall'),('E5','CoCrNi Al Ti laser directed energy deposition B2 Laves fracture cleavage'),('E6','high entropy alloy microhardness yield ultimate tensile strength elongation laser directed deposition energy density'),('E7','high entropy alloy in situ EBSD strain coordination cellular hetero deformation induced loading unloading DIC additive'),('E8','laser directed energy deposition high entropy alloy fracture surface pores in situ tensile'),('E9','materials machine learning applicability domain out of distribution experimental validation high entropy multi objective')]
    logs=readcsv(OUT/'SEARCH_LOG.csv');logs += [dict(date='2026-11-03',tool='web search',query=q,edge=e,outcome='EXECUTED; publisher/institution matches screened; reviews/preprints/irrelevant results excluded; not all discoveries promoted to reviewed papers') for e,q in qs];table('SEARCH_LOG.csv',logs)
    papers=readcsv(OUT/'VERIFIED_PAPERS_30PLUS.csv');stats=dict(doi_identities=len(papers),fulltext_cached=sum(bool(x['local_legal_fulltext']) for x in papers),targeted_fulltext_L3_or_L4=sum(x['scientific_evidence_level'] in ['L3','L4'] for x in papers),quantitative_L4=sum(x['scientific_evidence_level']=='L4' for x in papers),L2=sum(x['scientific_evidence_level']=='L2' for x in papers),L1=sum(x['scientific_evidence_level']=='L1' for x in papers),official_2025_JIF_pass=sum(x['jif_status']=='PASS' for x in papers),evidence_reviewed_and_JIF_pass=sum(x['shortlist_status']=='EVIDENCE_REVIEWED_JIF_PASS' for x in papers),reference_edges=len(readcsv(OUT/'DOI_REFERENCE_NETWORK.csv')),raw_experimental_files=len(readcsv(OUT/'EXPERIMENT_ALL_FILE_INVENTORY.csv')),native_DOCX_reports=len(docs),visually_reviewed_native_frames=sum(x.get('review_status')=='VISUALLY_REVIEWED' for x in vs),displayed_shap_ranks=len(ranks),labelwise_existing_rows=len(readcsv(OUT/'PHASE_LABELWISE_EXISTING_TOP10.csv')))
    out('REVIEW_COUNTS.json',json.dumps(stats,indent=2))
    out('MECHANISM_ALTERNATIVE_TESTS.md', '''# 统一机制的证据审查结论（非论文定稿）

## 总判断
“局部强化—塑性协调—损伤局域化”可作为贯穿四组的**竞争机制框架**。现有资料足以支持宏观性能差异、若干胞状组织和局部断裂形貌；尚不能将各环节唯一归因于相同的微观过程。应保留连续性判断，不用材料学上合理的故事填补原始证据的断点。

### 1. 成分、模型与本征滑移阻力
冻结T1排序B>C>A>D与已报告硬度均值排序一致，但A的10/20点口径及C/D原始点列未闭合，不能称为统一统计验证。T2排序C>B>A>D与UTS排序A>C>B>D仅部分一致。T3排序D>A>C>B与江西At顺序一致；这四个单件观测是局部排序对应，不能外推到整个候选域。

尺寸/弹性错配可以通过随机溶质—位错相互作用提高滑移阻力，Yin2019给出有明确参数和对照的理论实例。Figure7中的原子半径统计量和模量统计量只是相关描述符；闭合成分约束使Fe/Co/Ni/Cr、VEC、稳定化元素和半径均值/方差并非独立变量。高SHAP重要性不是已测强化份额，正号也不是某相已形成。

### 2. 相同设定工艺不等于相同局部凝固历史
A/B中间层SEM可见胞状/枝晶对比；OctoberC2/D2提供额外截面原图，但与中间层位置/同一拉伸试样的配准仍待原登记。不同成分的吸收、导热、熔池对流和溶质分配可改变局部凝固；Ren2023是计算—传输机制类比，Surfcoat131828是SS316稀释的实验摘要证据，不能给出我方冷却速率或稀释率。

EDS需要区分整体稀释与局部元素分配、Wt%与at.%、强度counts与浓度。JulyA1-X/X2的Fe/Ni积分值确有差异，单凭两张局部扫描图不能把它唯一解释为基板过渡宽度。OctoberC/D的报告补齐了“存在原始EDS”的事实，但跨月份/样件批次不能自动拼为同一沉积体的数据。

### 3. 局部强化不直接等价于拉伸承载能力
Guo2025原位衍射/TEM说明，胞壁可同时提供障碍与位错源；Wang2018展示不同LPBF316L状态的胞状结构、化学分配与持续加工硬化。二者是有条件的解释依据，不是A–D直接TEM证据。B较高HV0.2而UTS低于A/C，可以与高局部变形阻力、较早宏观失稳同时相容，不能用固定硬度换算式“校正”拉伸数据。

JMRT2025.10.074摘要中最大HV0.5/UTS与最大伸长率出现在不同AED；这支持各性能最优点不必重合，但其载荷、合金相组成及工艺不同，不用于量化我方HV0.2—UTS关系。

### 4. 塑性协调与持续硬化的证据等级
A最高UTS、D最高At，可描述为不同承载/延性响应。UTS−Rp分别375.16、94.77、318.59、333.63MPa只是工程强度增量，不是加工硬化率，也不能据此计算背应力。江西原始报告自动杨氏模量跨158–479GPa，其自动拟合条件未经核准，不作为跨组弹性机制定量依据。

Gao2025用加载—卸载—再加载评价HDI，Acta120498用TEM、DIC及校正后的原位CMWP考察储存/回复竞争。这些方法说明机制论证需要何种直接观测；本任务不提出新增实验，不把我方未测HDI、GND、位错密度或局部应变场写成结果。

### 5. 损伤局域化的竞争解释
现有A/B高倍断口都存在韧窝状特征。因此“B低At→纯解理→连续B2致脆”的三步推断不成立。低宏观伸长率与局部塑性撕裂可以共存；大腔洞可能是原有孔隙、拉出、腐蚀或断裂过程中形成，尚不能选定起裂机制。SeptemberC/D大多是侧面，OctoberCT/DT才提供断口候选，需要既有试样登记对应。

Chen178461的相近LDED体系提供胞壁B2/断裂假说，但本轮没有取得真实断口图全文，故保持L2。另一方面，23689-6的多组元B2具有塑性和相变能力；不能将“任何BCC/B2必然脆断”写成普遍规律。XRD重叠主峰和SEM暗网络不独立证明B2或Laves。

### 6. B–C局部扰动与适用域外结果
B/C名义上是1at.%Fe→Co扰动。两者At0.60→8.69%、UTS740.93→896.69MPa是现有单件结果差异。尚未排除实际成分转移、缺陷、取样方向、残余应力和批次效应；不能称为1at.%Co的因果增益。A/D适用域外的实际结果可作为角色验证记录，不能推导适用域外整体误差下降或重写冻结排序。

## 仅利用已完成资料的审阅动作
核对样件/取样位置/批次登记；定位既有压痕点位表；将CT/DT与江西报告样号对应；核对XRD原始样品标签；复核现有EDS取线图和单位；取得合法已发表全文。以上都是资料与解释审阅，不是新实验、重复拉伸或新模型执行任务。
''')
    out('OPEN_GAPS_AND_STOP.md', '''# 未闭合证据与停止点

1. 文献40个独立DOI已核身份；仅12篇完成本轮特定结果全文核查（其中6篇量化L4）。15份合法全文可用/复用不等于15篇已审核。目标16L3/8L4未达到，不能宣布全部完成全文审查。高优先级178461、148303、181630、104081等仍未获得足够全文/真实图表；120516机构文件公开页面显示禁运已结束，但PDF仍403，不绕过。
2. 其他Elsevier/Wiley期刊明确年份官方2025JIF未全部核定，保留PENDING。ScientificReports4.9低于门槛，不冒充达标。期刊指标不是论据真实性。
3. A压痕20点与PPT10点均值有可计算联系，但对应中间层的原始点位链未建立；C/D原始10点列与SD未定位。不得挑点锁定或从图猜SD。
4. 四份江西仪器报告各有1件可追溯结果。平均/最大/最小汇总行不是第二件。不能把旧A/B曲线补入新版重复样本；原自动E拟合范围不支持跨组弹性结论。
5. SeptemberC1/D1并非已核高低倍断口组合。OctoberCT/DT存在真实断口候选，但其与江西试样的对应需既有登记。A/B局部韧窝不能定量代表整个断口，也不能识别起裂顺序。
6. C/D UXD和EDS原始报告实际已找到，纠正交接“缺失”前提；泛化样品头、采集日期与批次配准仍保留。C低信噪比不能支持确定相鉴定。不能从未校正峰宽或EDS通道counts计算rho/相分数。
7. Fig7实际(c)UTS/(d)YS与图注顺序冲突；六任务图面为经过过滤的显示排名，不是完整模型全局排名。五任务保存的带符号数组、A–D组成级localSHAP未定位，未补算。候选评价温度context需冻结特征记录；历史candidate_scoring.py显示UNKNOWN/NaN只作历史线索，不作为当前部署状态的定论。
8. 没有我方TEM/LUR/DIC等直接证据可定量闭合位错储存、HDI和损伤局域化；不复活共格析出主线，不把其它论文的L12移植到我方。

停止于研究审查。没有新实验、模型加载/训练、SHAP重算、候选重筛、图件改动、正式LaTeX/BibTeX/PDF修改或编译。不给出4.3–4.5定稿，不自动合并任何PR。目标数量不足和未决事项供作者独立审阅，不用不相关论文补数。
''')
    out('README.md',f'''# §§4.3–4.5统一机制：文献与原始证据审查

日期：2026-11-03。来源PR30固定提交`{PIN}`；以最新本地正式稿只读核对。**研究审查材料，不是正文定稿/科学结论封板。**

## 实际完成与数量
- {stats['doi_identities']}个独立已发表DOI身份；L3或L4特定结果全文审查{stats['targeted_fulltext_L3_or_L4']}篇，其中L4 {stats['quantitative_L4']}篇；其余L2 {stats['L2']}篇、L1 {stats['L1']}篇。合法全文缓存/复用{stats['fulltext_cached']}份，未读部分不升级证据。
- 官方明确2025JIF达标{stats['official_2025_JIF_pass']}篇，其中证据已审且JIF达标{stats['evidence_reviewed_and_JIF_pass']}篇。其他期刊年份待核；未达到16L3/8L4目标已明示。
- 执行E1–E9检索及Crossref/OpenAlex单跳追溯，{stats['reference_edges']}条引文关系。检索失败、无关结果、预印本排除均留痕。
- 登记{stats['raw_experimental_files']}个实验文件及SHA；读取{stats['native_DOCX_reports']}份DOCX原始数值；逐张审查{stats['visually_reviewed_native_frames']}个原生图像视场（包括SEM/OM）。{len(vs)}个预览项目不等于同等数量完成科学判读的显微图；附加截面审查见ADDITIONAL_NATIVE_SECTION_SURVEY.csv。
- 核对六任务60条显示排名及9相标签90条既有排名；HV回归保存数组与显示值一致。未加载模型，未运行SHAP。

## 最重要的源事实纠正
1. C/D原始UXD与OctoberEDS报告存在；不能继续称为未测或缺原始文件，但同一批次/试样对应需登记。
2. SeptemberC1/D1多数为侧面或边缘，不能冒充断口；OctoberCT/DT提供断口候选。
3. A、B高倍图均有韧窝状起伏；B低At不证明纯解理或B2致脆。
4. Fig7图面(c)UTS-high/(d)YS-high与现有caption相反。这里只报告，不改正式图。
5. A前10登记值均值可复现376.770，20值均值378.935；中间层点位来源仍未闭合。C/D不编造SD。
6. July15/22同名视场按日期区分并逐张复核；原始A拼接TIFF导致解码库退出，A/B拼接文件只登记头信息与SHA，不修复/重存，不将派生拼图冒充已解码原图。

## 阅读入口
- `MECHANISM_ALTERNATIVE_TESTS.md`：分环节判断与竞争解释。
- `AD_PRIMARY_EVIDENCE_LEDGER.csv`、`FRACTOGRAPHY_A_B_C_D_REVIEW.md`、`EDS_XRD_BOUNDARY.md`：四组同标准原始证据卡。
- `VERIFIED_PAPERS_30PLUS.csv`、`L3_L4_FIGURE_EXCERPT_LEDGER.csv`、`EXACT_CLAIM_TO_PAPER.csv`：身份、材料/制备/测试状态、量化发现、真实定位与不能支持的推论。
- `FIG7_TASKWISE_RANK_DIRECTION.csv`、`PHASE_GLOBAL_LABELWISE.md`、`SHAP_TO_MECHANISM_EVIDENCE_MAP.md`：排序/方向与实验之间的证据边界。
- `OPEN_GAPS_AND_STOP.md`：未决问题；不是补做实验清单。

## 范围、保密与日志
只新增本审计目录。所有原始实验、冻结模型/候选/SHAP、正式章节、参考文献、图件和PDF均保护；本阶段明确禁止正式编译。版权全文仅保留本地合规缓存，不提交GitHub；GitHub只含研究释义、定位、元数据和用户原图的审阅接触表。

一般项目规则要求交接日志更新，但本次任务书更窄地仅允许新审查目录，因此采用`AUDIT_HANDOFF.md`，不改正式PROJECT_HANDOFF_LOG或仓库管理文件。原工作区本来是dirty master，独立对象库/index发布仅本目录，不能把当前dirty工作区提交。
''')
    out('AUDIT_HANDOFF.md','# Audit-local handoff\n\n2026-11-03: PR30 research-only literature and A–D original-source review delivered. See README and OPEN_GAPS_AND_STOP. Formal handoff file intentionally unchanged because the specific task authorizes new review files only. No source writeback, PDF build, model/SHAP/candidate execution or new experiment. All current manuscript decisions remain with the author; no unique mechanism has been promoted to established fact.\n')
    out('SKILLS_AND_SCOPE.md','# Skills and source authority\n\nRead current AGENTS/handoff/intro/planning/rulebook and citation evidence/discovery/auditor/writer skills; local literature-audit, figure-style, and archived Results-and-Discussion skill. Current author A–D and no-unverified-L12 instructions supersede historic planning coherent-precipitation prose. The referenced local methods_quantitative_reproducibility_standard.md is absent; no invented rule file. Results gate and actual protocol/source records were used. PR29 intake is provenance, not source data.\n\nTools: requests with trust_env=False/auth=None for public publishers/Crossref/OpenAlex, scoped GitHub helper only for GitHub, native XML/PIL/read-only pandas/Poppler. No protected scientific pipeline is imported/executed. Existing SHAP arrays are summarized, not recomputed. Fulltext files stay outside repository; failedSSRN location was excluded and yielded no article.\n')
    trace=[]
    paths=[LATEX/'sections/04_results_discussion.tex',LATEX/'sections/03_materials_methods.tex',LATEX/'figures/fig7/fig7.tex',LATEX/'figures/fig7/fig7.png',LATEX/'bib/references.bib',ROOT/'manuscript/PROJECT_HANDOFF_LOG.md',ROOT/'reports/derived_rep_cand_v1/11_REP_CAND_FULL_RANKING.csv',ROOT/'scripts/generate_shap_formal_final.py',ROOT/'scripts/generate_hv_reg_shap_only.py',ROOT/'src/hea_v7/candidate_scoring.py']
    paths+=list((ROOT/'manuscript/workflow_audits/fig7_shap_descending_order_redraw_20260917').glob('*.csv'))+list(hv.glob('*'))
    paths += [ROOT/r['path'] for r in readcsv(OUT/'EXPERIMENT_ALL_FILE_INVENTORY.csv')]
    for q in sorted(set(paths)):
        if q.is_file():trace.append(dict(source_path=str(q.relative_to(ROOT)),source_type='LOCAL_ORIGINAL_OR_EXISTING_AUDIT',sha256=sha(q),used_for='Read-only provenance; directory inventory is not full scientific interpretation',modified='NO'))
    for r in papers:
        trace.append(dict(source_path=r['metadata_source'],source_type='PUBLIC_CROSSREF_IDENTITY',sha256=next(x['metadata_sha256'] for x in readcsv(OUT/'METADATA_ACQUISITION.csv') if x['doi']==r['doi']),used_for=r['doi'],modified='NO'))
        if r['local_legal_fulltext']:trace.append(dict(source_path=r['fulltext_url'],source_type='LAWFUL_FULLTEXT_LOCAL_CACHE_NOT_UPLOADED',sha256=r['fulltext_sha256'],used_for=r['doi']+' '+r['scientific_evidence_level'],modified='NO'))
    trace.append(dict(source_path='GitHub PR30 '+PIN,source_type='PINNED_HANDOFF',sha256='',used_for='Task authorization; five intake files saved verbatim',modified='NO'))
    table('SOURCE_TRACE_MAP.csv',trace)
    baseline=json.loads((OUT/'BASELINE.json').read_text());hashes=[]
    for r in readcsv(OUT/'PROTECTED_BEFORE.csv'):
        q=Path(r['path']);q=q if q.is_absolute() else ROOT/q;after=sha(q) if q.exists() else 'MISSING';hashes.append(dict(path=r['path'],sha256_before=r['sha256_before'],sha256_after=after,status='UNCHANGED' if r['sha256_before']==after else 'CHANGED_OR_MISSING'))
    table('PROTECTED_HASHES.csv',hashes);assert all(r['status']=='UNCHANGED' for r in hashes)
    assert command(['git','rev-parse','HEAD']).strip()==baseline['head'];assert hashlib.sha256(subprocess.check_output(['git','ls-files','--stage','-z'],cwd=ROOT)).hexdigest()==baseline['index_sha256']
    out('PROTECTED_ARTIFACT_CONFIRMATION.md',f'# Protection check\n\n{len(hashes)} pre-snapshot protected paths SHA256 unchanged, including formal PDF, chapters, bibliography, figures, all inventoried experiment files and frozen source artifacts. Original HEAD and logical index unchanged. Only new audit files. No retraining, model loading, SHAP recomputation, candidate rescoring, raw data modification, formal figure redraw, manuscript edit, BibTeX edit, build or PR merge.\n')
    metadata=readcsv(OUT/'METADATA_ACQUISITION.csv')
    for r in metadata:
        if r.get('abstract'):r['abstract']='OMITTED_FROM_DELIVERY: consult publisher URL; original metadata cached locally, not reproduced'
    table('METADATA_ACQUISITION.csv',metadata)
    print(json.dumps(stats),flush=True);print('Protected unchanged',len(hashes),flush=True)
if __name__=='__main__':run()
