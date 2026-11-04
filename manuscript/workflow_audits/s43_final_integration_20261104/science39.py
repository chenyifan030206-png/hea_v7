"""Retain honest claim evidence status; no author prose correction without authorization."""
from core39 import *
sys.path.insert(0,str(PRIOR))
from evidence43 import PAPERS
import bibtexparser,requests

def audit():
    rs=readcsv(PRIOR/'VERIFIED_REFERENCE_IDENTITIES.csv');by={r['key']:r for r in rs}
    m=json.loads((CACHE/'Zhuang2025.crossref.json').read_bytes())['message']
    z=dict(key='Zhuang2025_TiEnhancedCladding',doi=m['DOI'],title=m['title'][0],authors='; '.join(a.get('given','')+' '+a['family'] for a in m['author']),journal=m['container-title'][0],year='2025',volume=m['volume'],pages=m['page'],publisher_url='https://www.sciencedirect.com/science/article/abs/pii/S0169433225007998',evidence_grade='L2')
    by[z['key']]=z
    papers=dict(PAPERS);papers[z['key']]=('L2','Laser-clad AlCoCrFeNiTix; external material, not A-D','Publisher abstract/highlights plus section previews; no full Methods/figures acquired','Publisher abstract and highlights: Ti/B2 refinement and homogenization, hardness/strength/plasticity association; preview Fig.2 XRD and discussion Fig.19; figure images not inspected','Broad qualitative association of Ti alloying, second-phase scale/distribution and hardness is supported.','No L3 fulltext, no L4 numbers/test geometry/load/statistics. No A-D B2 phase identification or mechanistic measurement established.')
    original=(OUT/'intake/SECTION_4_3_AUTHOR_APPROVED_ZH.md').read_text(encoding='utf-8')
    normalized=split_s43((ROOT/S4).read_bytes())[1].decode('utf-8').replace('\r\n','\n');keys=list(dict.fromkeys(k.strip() for g in re.findall(r'\\cite\{([^}]+)\}',normalized) for k in g.split(',')))
    rows=[]
    for i,p in enumerate([p for p in normalized.split('\n\n') if p.strip() and not p.startswith('\\')],1):
        for match in re.finditer(r'\\cite\{([^}]+)\}',p):
            exact=p[:match.start()].rstrip('~。 \r\n').split('。')[-1]
            for k in match.group(1).split(','):
                v=papers[k];r=by[k];rows.append(dict(occurrence=len(rows)+1,paragraph=i,author_key=k,exact_claim=exact,doi=r.get('doi',''),publisher=r['publisher_url'],grade=v[0],material_process=v[1],method=v[2],evidence_locator=v[3],can_support=v[4],cannot_support=v[5],integration_decision='AUTHOR_APPROVED_TEXT_RETAINED; science limitations explicitly audited; no silent prose change'))
    assert len(rows)>=30
    table('CLAIM_TO_SOURCE.csv',rows);table('REFERENCE_IDENTITIES_USED.csv',[by[k] for k in keys])
    table('ZHUANG_METADATA_VERIFICATION.csv',[dict(**z,metadata_url='https://api.crossref.org/works/10.1016%2Fj.apsusc.2025.163085',metadata_sha256=sha(CACHE/'Zhuang2025.crossref.json'),claim='合金化对硬度的影响还与第二相的形貌、尺寸及分布有关',status='L2_ABSTRACT_SUPPORTED_GENERAL_ASSOCIATION; FULLTEXT_PENDING',fulltext_access='Publisher direct request403; publisher indexed abstract read using web search; not a full-paper download')])
    out('CITATION_SCIENCE_PENDING.md','# Author-approved text retained: unresolved scientific evidence\n\nFormal integration authorized by Issue39 does not upgrade evidence grades. No optional scientific edit below was applied.\n\n1. **Lee2022, paragraph1:** fulltext uses breakdown and Ceteris Paribus, not SHAP. Optional author-only correction: attach Lundberg alone to the SHAP definition, then separately state “多主元合金相分类研究也通过 breakdown 和 Ceteris Paribus 分析局部模型响应” with Lee. Current approved joint citation remains.\n2. **Feng2021, paragraph7:** its large band-like B2 interface crack evidence is cyclic loading; current generic sentence could be read as monotonic tension. Optional author correction: begin “循环加载研究表明，…”. Do not claim A-D B2/crack mechanisms proven.\n3. **Liang2026:** single-phase BCC hypothetical/alchemical simulations; B1/B2 means misfit groups, not crystal B2. Proposed author qualifier “单相 BCC 模型的原子模拟显示…”. Final issue year2026, first online18Dec2025/VOR22Jan2026.\n4. **Ren2023:** supports LPBF superalloy flow/solute trapping, not direct melting-point-STD-to-EL-good causality. Radius proxy likewise is not experimental misfit volume.\n5. **Zhuang2025:** new G03 source identity verified; publisher abstract supports general Ti/B2 refinement/homogenization and hardness association, L2 only. Fulltext figures, test conditions and quantitative mechanism need primary fulltext; no numbers imported.\n6. **Five prior fulltext gaps remain:** Maresca2020, Varvenne2016, Toda2015, Yue2025, An2023. The first four have abstract-level evidence; An has primary identity and a secondary deposited abstract only. No L3 promotion without fulltext reading. See retry log.\n7. **SHAP scope:** intrinsic-filtered displayed ranks are not full context-feature ranks. Mean absolute SHAP is unsigned; all dependence interpretations are model-response associations, not causal proof. No new SHAP/A-D inference.\n8. Official2025 JIF remains PENDING, not fabricated. Existing future-facing/older-mainline wording outside4.3 was not rewritten in this narrowly authorized task.\n')
    out('PENDING_VERIFICATION.md',(OUT/'CITATION_SCIENCE_PENDING.md').read_text(encoding='utf-8'))
    out('ZHUANG_SOURCE_NOTE.md','# New G03 source\n\nCrossref and publisher identity agree on Dong-Dong Zhuang, Wang-Shi Yao, Wang-Wang Tao, Xin-Long Lian, Lian-Sheng Zhang, Xiao-Bing Li; Applied Surface Science698(2025)163085; DOI10.1016/j.apsusc.2025.163085.\n\nPublisher abstract/highlights explicitly associate Ti addition with B2 refinement/homogenization and changed coating hardness/mechanical response. This is sufficient only for the approved broad qualitative G03 sentence. The direct HTML request was403; indexed publisher abstract and section previews were read. No complete paper/figure panels were acquired, no quantitative value imported, gradeL2. Secondary commercial summaries were discovery leads only, not final support.\n\nPrimary URL: https://www.sciencedirect.com/science/article/abs/pii/S0169433225007998\nCrossref: https://api.crossref.org/works/10.1016%2Fj.apsusc.2025.163085\n')
    print('18 reference identities;',len(rows),'claim appearances; grades',dict(collections.Counter(papers[k][0] for k in keys)),flush=True)

def retry():
    urls={
    'Maresca2020_ScrewStrengtheningBCC':'https://www.sciencedirect.com/science/article/pii/S1359645419306676',
    'Varvenne2016_StrengtheningFCC':'https://infoscience.epfl.ch/record/222039/files/Theory_of_Strengthening_in_fcc_High_Entropy_Alloys_pre-print_1.pdf',
    'TodaCaraballo2015_SSH':'https://research.lancaster-university.uk/en/publications/modelling-solid-solution-hardening-in-high-entropy-alloys/',
    'Yue2025_TiSpinodalCladding':'https://www.sciencedirect.com/science/article/pii/S2238785424029260',
    'An2023_MultipleStrainHardening':'https://juser.fz-juelich.de/record/1025106'}
    rows=[]
    for k,u in urls.items():
        s=requests.Session();s.trust_env=False;s.auth=None
        try:
            r=s.get(u,proxies=h.proxy(),timeout=(8,12));p=CACHE/(k+'_retry.bin');p.write_bytes(r.content)
            rows.append(dict(key=k,url=u,http_status=r.status_code,bytes=len(r.content),sha256=sha(p),result='PDF_ACQUIRED_NEEDS_REVIEW' if r.content.startswith(b'%PDF-') else 'NO_FULLTEXT_ACQUIRED; no evidence-grade upgrade'))
        except Exception as e:rows.append(dict(key=k,url=u,http_status='ACCESS_FAILED',bytes=0,sha256='',result=type(e).__name__+'; no grade upgrade'))
        print(k,rows[-1]['http_status'],flush=True);table('FULLTEXT_RETRY_LOG.csv',rows)
if __name__=='__main__':audit();retry()
