"""Publish supplemental decoder/container verification to the same unmerged draft."""
from reconcile_core import *
from publish_registration import protected,write_commit,push,BRANCH

def run():
    result=json.loads((OUT/'PUBLICATION_RESULT.json').read_text());parent=result['commit'];pr=h.gh('/pulls/'+str(result['number']));assert pr['head']['sha']==parent and pr['draft'] and not pr['merged'];protected()
    for f,addition in {
        'README.md':'''\n## Supplemental native-container review\n\nThe sole byte-distinct remote-onlyG1TIFF has identical decoded full raster and palette to the local canonical copy; retain both containers and do not count it as an independent scientific field. Read-only BytesIO decoding also recovered both previously unviewable A/B original stitches. Lossless review PNGs retain complete native grayscale arrays; no original repair/resave. SeeG1_REMOTE_ONLY_VERSION_REVIEW.md andSTITCHED_NATIVE_DECODE_RECOVERY.md. The17th uniqueEDSreport, SeptemberD1 point spectrum, is registered in ALL_NATIVE_DOCX_TEXT_RECHECK/EDS_ALL_NATIVE_REPORT_REGISTRATION with bothWt%/At%; it is not a C/Dhardness record. Prior16report assumption is not treated as complete.\n''',
        'VISUAL_QA.md':'''\n## Supplemental whole-stitch inspection\n\nTwo full A/B stitched native arrays were additionally actually viewed after safe read-onlyBytesIO decode:940x4637 and954x4651 grayscale. Both show a long polished section outline with scattered dark features and edge relief. No unique coating/substrate boundary, indent-value numbering or shared tensile-couponID is encoded in the full raster; total-image height is not a calibrated coating thickness. These images cannot supply C/D hardpoints or prove uniform four-sample depth registration. PNG pixel arrays equal the source decoded arrays; full original images retained.\n''',
        'CANDIDATE_PANEL_GROUPS.md':'''\n## A/B full native stitched fields — calibration and coupon links pending\n\nA full grayscale stitch | B full grayscale stitch\n--- | ---\n![A native full raster](review_candidates/A_stitched_native_full.png) | ![B native full raster](review_candidates/B_stitched_native_full.png)\n\nBoth recovered by read-only byte-stream decoding; no crop or resampling. Their total image heights are not matched physical lengths or layer thicknesses. Do not compare to C/D optical images as if a same-scale SEM quartet.\n''',
        'TASK_HANDOFF.md':'''\nSupplement: actual GitHub delivery verified at98original additions /356expfiles; all inherited files unchanged. G1container-only difference resolved by exact decoded raster/palette comparison. A/Bwhole stitches decoded throughBytesIO without repair and actually viewed. Physicalcoupon/fixed10/C-Dpoints/SD gates remain open; stop before scientific writeback.\n''',
    }.items():
        p=OUT/f;text=p.read_text(encoding='utf-8');marker=addition.strip().splitlines()[0]
        if marker not in text:out(f,text+addition)
    out('AUTHOR_REVIEW_SUMMARY_ZH.md','''# 作者审阅摘要：实验原件完整性及A–D样件配准

## 已闭合的文件问题

本地349、基准GitHub258；147个本地独有路径、56个远端独有路径均逐项登记。18处同路径大小差异全部由CRLF/LF解释，其中旧AB.csv为GBK文本，AB.doc实为ANSI-RTF，并非二进制Word文档。比较仅在内存规范化换行，原件没有改写。远端独有G1 TIFF与本地版本仅容器不同，解码像素与调色板相同，不是新增实验。

新增同步98个原始文件路径，GitHub实验目录现356个文件；51个优先资料包括October SEM/EDS29个、C/D XRD6个、江西仪器文件/导出及原始报告16个。全部旧文件保留。两个ZIP共35个成员已有字节相同的解压原件；46个派生图/分析/PSD暂不追加，1个Office锁文件排除。没有用接触图替代原件。

## 压痕点与样件链不能伪装为已闭合

| 合金 | 已找回的有效登记点 | 登记均值 ± 样本SD /HV0.2 | 尚待配准 |
|---|---:|---|---|
| A |20|378.935 ±8.324236965|固定中间层10点的原始位置索引未闭合；前10点复现376.770不等于批准选点|
| B |10，另保留5个历史边缘排除点|472.600 ±3.186778241|有效10点与原始位置图未闭合；未改变历史排除规则|
| C |未找到原始10点|不估计SD|399.92仅有既有汇总，不能逆推出点值|
| D |未找到原始10点|不估计SD|288.44仅有既有汇总，不能逆推出点值|

A/B登记文件是此前用户数据来源，不冒称新找回的仪器原始硬度表。已读所有现有原生DOCX、实验XLSX单元格、PPT原生XML及压缩包成员；没有模拟、筛选或新增压痕值。江西报告每组可追溯一件有效试样；均值/最大/最小重复行不算重复试样。A1/A2等家族标签与跨日期物理试样/切割位置尚未形成唯一编号链，因此不能自动把所有断口绑定到江西对应拉伸试样。

## 图件与机制证据

四组200倍/50微米截面图可供审阅，但A/B明确中间层、C/D具体深度仍待原始位置记录确认。B/C October局部图同为3000倍/3微米。A/B断口500倍/20微米，C/D断口200倍/50微米，分别成对展示，不能作同倍率四组定量对比。A/B原始拼接TIFF已用只读字节流恢复显示；PNG审阅副本保持完整像素。原生EDS内嵌图像逐字节提取，不重画、不改变标尺。

B/C名义上仅Fe−1、Co+1 at.%，但October M1原始EDS为Wt%，Ti/Ni/Cr及ROI也存在差异，不能宣称真实涂层仅发生1 at.% Fe→Co。全局SHAP只能提供描述符归因线索，不是A–D局部因果证明。已登记60条Figure7归因与28条L3/L4文献—实验机制对应；保留不支持项和反例，不把相风险写成实测相分数，也不把形貌直接定为B2致裂、纯解理、量化位错强化或共格析出。

正式TeX/BibTeX/PDF、模型、候选得分/排序、正式图件和所有本地实验原件均未改动。1494个保护文件SHA256相同；不编译、不新增实验、不合并PR。请先审阅样件链和机制证据，之后再决定4.3–4.5正文。
''')
    source=readcsv(OUT/'SOURCE_TRACE_MAP.csv')
    for r in readcsv(OUT/'STITCHED_NATIVE_PIXEL_QA.csv'):
        source.append(dict(source_path=r['source_path'],source_type='NATIVE_STITCH_SAFE_BYTE_STREAM_DECODE',sha256=r['source_sha256'],used_for='Full unchanged grayscale field viewed; source not repaired/resaved',modified='NO'))
    table('SOURCE_TRACE_MAP.csv',source)
    # Explicit integrity gates for supplemental results.
    assert all(r['original_container_matches']=='True' for r in readcsv(OUT/'FULLTEXT_CACHE_IDENTITY_RECHECK.csv'))
    assert len(readcsv(OUT/'FIG7_ALL60_ATTRIBUTION_EVIDENCE_LINKS.csv'))==60
    assert len(readcsv(OUT/'PREEXISTING_EXCLUDED_HARDNESS_POINTS.csv'))==5
    for p in OUT.glob('*.py'):compile(p.read_text(encoding='utf-8'),str(p),'exec')
    protected()
    files={}
    for p in sorted(OUT.rglob('*')):
        if not p.is_file() or '__pycache__' in p.parts or p.name.startswith('PUBLICATION_') or p.name in ['FILES_PUBLISHED.csv','AUDIT_FINAL_FILE_MANIFEST.csv']:continue
        files[p.relative_to(ROOT).as_posix()]=p.read_bytes()
    table('AUDIT_FINAL_FILE_MANIFEST.csv',[dict(path=p,bytes=len(data),sha256=hashlib.sha256(data).hexdigest()) for p,data in files.items()]);p=OUT/'AUDIT_FINAL_FILE_MANIFEST.csv';files[p.relative_to(ROOT).as_posix()]=p.read_bytes()
    commit=write_commit(parent,files,'audit: close G1 image-container identity and recover unchanged A-B stitched views')
    changed=git('-c','core.quotepath=false','diff-tree','--no-commit-id','--name-only','-r',commit).splitlines();ap=OUT.relative_to(ROOT).as_posix()+'/'
    assert changed and all(p.startswith(ap) for p in changed)
    push(commit,parent);protected()
    rt=h.gh('/git/trees/'+commit,params={'recursive':'1'});assert not rt.get('truncated');by={r['path']:r for r in rt['tree'] if r['type']=='blob'}
    for path,data in files.items():assert by[path]['sha']==blobid(data),path
    oldtree={r['path']:r for r in json.loads((OUT/'PINNED_GIT_TREE.json').read_text())['tree'] if r['type']=='blob'}
    assert all(by[p]['sha']==r['sha'] for p,r in oldtree.items());assert sum(p.startswith(PREFIX) for p in by)==356
    body=pr['body']+'\n\n## Supplemental native container verification\nG1 remote/local TIFF containers are byte-distinct but full decoded pixels and palette equal, so not independent image evidence. Both prior unviewable original A/B stitches were decoded via read-onlyBytesIO, visually inspected and delivered as exact-pixel PNG review containers; no original repair.17unique nativeEDSreports are now represented (SeptemberD1 includesWt% andAt%, not hardness).60global attribution links and28fulltext-graded mechanism links; all15 cited cache containers hash-matched their original HTML/PDF, not derivedTXT. Chinese author-review summary and full final audit manifest included. Physical coupon/fixed10/C-D SD gates remain open.\n'
    h.gh('/pulls/'+str(result['number']),method='PATCH',json={'body':body})
    checks=h.gh('/commits/'+commit+'/check-runs');result.update(commit=commit,previous_commit=parent,remote_all_parent_files_unchanged=True,remote_exp_files=356,check_runs=[dict(name=r['name'],status=r['status'],conclusion=r.get('conclusion'),url=r.get('html_url')) for r in checks.get('check_runs',[])])
    out('PUBLICATION_RESULT.json',json.dumps(result,indent=2));print(json.dumps(result),flush=True)

if __name__=='__main__':run()
