"""Apply the pinned author handoff once; preserve the existing working-tree bytes."""
import csv
import hashlib
import re
import subprocess
import tempfile
from difflib import unified_diff
from pathlib import Path

out = Path(__file__).resolve().parent
root = out.parents[2]
latex = root / 'manuscript/latex'
commit = '6a6e0076ea3b92a32711a3df60e5b520709ca4cc'
spec = commit + ':manuscript/latex/drafts/s45_d_author_handoff_20261124/D_FINAL_HANDOFF.md'
blob = '20c1f5ff7c8d2f9db60665a8211460559caa82e1'
def git(*args):
    return subprocess.check_output(['git', *args], cwd=root)

def sha(path):
    with path.open('rb') as file:
        return hashlib.file_digest(file, 'sha256').hexdigest()

def record(name, text):
    (out / name).write_text(text, encoding='utf-8')

def append_bytes(path, extra):
    before = path.read_bytes()
    eol = b'\r\n' if b'\r\n' in before else b'\n'
    return before + (b'' if before.endswith(b'\n') else eol) + extra.encode().replace(b'\n', eol)

sources = {
    'D1': ('Varvenne2016_StrengtheningFCC', '10.1016/j.actamat.2016.07.040', 'Varvenne, Luque and Curtin', 'Theory of strengthening in fcc high entropy alloys', 'Elastic solute/dislocation interaction model; not a measurement on D.'),
    'D2': ('Kaspar2023_LaserCladdedAlCoCrFeNiTi', '10.1007/s44210-023-00023-x', 'Kaspar et al.', 'Combinatorial Alloy Design and Microstructure Evolution in Laser-cladded Al–Co–Cr–Fe–Ni–Ti Compositionally Complex Alloys', 'Microstructural results and hardness discussion, Fig. 8; Al and Ti co-varied in that series.'),
    'D3': ('Wang2020_CoCrFeNiTiCladding', '10.3390/ma13102209', 'Wang et al.', 'Effect of Ti Content on the Microstructure and Corrosion Resistance of CoCrFeNiTix High Entropy Alloys Prepared by Laser Cladding', 'Section 3.2, Fig. 5 and Table 2: x=0.1, dendrite Ti 0.96 and interdendrite Ti 15.78 at.%; Fe and Cr higher in dendrites. Not a quantitative prediction for D.'),
    'D4': ('Schneiderman2021_InSituMnFeCoNiCu', '10.1038/s41598-021-85430-z', 'Schneiderman et al.', 'In situ synchrotron diffraction and modeling of non-equilibrium solidification of a MnFeCoNiCu alloy', 'Figs. 2–4 and results: FCC solidification, fringe chemistry and diffusion/model comparison. Different alloy.'),
    'D5': ('Guo2025_CellDislocation', '10.1038/s41467-025-56710-3', 'Guo et al.', 'Segregation-dislocation self-organized structures ductilize a work-hardened medium entropy alloy', 'Dislocation-cell and segregation analysis and tensile response for LPBF Ni35Co35Cr25Ti3Al2; not direct dislocation imaging of D.'),
    'D6': ('Zhao2024_LDEDCrCoNiHardening', '10.1007/s12598-024-02628-6', 'Zhao et al.', 'Microstructures and mechanical properties of laser-directed energy deposited CrCoNi medium-entropy alloy', 'Rare Metals, Figs. 7–8 and Table 3: fcc and as-built dislocation-density differences; different true-stress work-hardening curves by process condition. Not a measurement of D.'),
    'D7': ('Pardoen2000_VoidCoalescence', '10.1016/S0022-5096(00)00019-3', 'Pardoen and Hutchinson', 'An extended model for void growth and coalescence', 'Void growth and internal necking of intervoid ligaments; does not establish void initiation sites in D.'),
}

def apply():
    assert git('rev-parse', spec).decode().strip() == blob
    handoff = git('show', spec).decode('utf-8')
    body = handoff.split('## 正文开始（完整七段）', 1)[1].split('## 正文结束', 1)[0].strip()
    paragraphs = re.split(r'\n\s*\n', body)
    assert len(paragraphs) == 7 and re.findall(r'\[(D[1-7])\]', body) == list(sources)
    caption = re.search(r'^Microstructural characteristics,.*$', handoff, re.M)[0]
    assert caption.endswith('along the indicated scanning path.')
    held = 'Al、Ni 和 Co 并未随末端 Ti 信号共同增强，与面扫中枝晶间 Ti 的选择性增强相对应。'
    assert paragraphs[2].count(held) == 1
    selected = paragraphs.copy()
    selected[2] = selected[2].replace(held, '')
    labels = {'9': 'validation_evidence_heatmap', '10': 'alloy_d_microstructure_fracture_eds'}
    def tex(text):
        text = re.sub(r' \[(D[1-7])\]', lambda m: r'~\cite{' + sources[m[1]][0] + '}', text)
        text = re.sub(r'Fig\. (9|10)(\([a-d]1?\))', lambda m: r'Fig.~\ref{fig:' + labels[m[1]] + '}' + m[2], text)
        text = re.sub(r'([A-Za-z]+)([₀₁₂₃₄₅₆₇₈₉]+(?:\.[₀₁₂₃₄₅₆₇₈₉]+)?)', lambda m: m[1] + r'\(_{' + m[2].translate(str.maketrans('₀₁₂₃₄₅₆₇₈₉', '0123456789')) + r'}\)', text)
        return text.replace('%', r'\%').replace('–', '--').replace('±', r'\(\pm\)').replace('MJ/m³', r'MJ/m\(^3\)')
    lines = [tex(p) for p in selected]
    fig = ('\\begin{figure*}[!t]\n\\centering\n'
           '\\includegraphics[width=\\textwidth,height=0.77\\textheight,keepaspectratio]{figures/sem/D/Dcombo.png}\n'
           '\\caption{' + caption + '}\n\\label{fig:' + labels['10'] + '}\n\\end{figure*}')
    lines.insert(2, fig)
    extra = ('\n' + '\n\n'.join(lines) + '\n\n% Pending author review (Fig. 10(d), sealed paragraph 3):\n% ' + held + '\n'
             '% TODO(S4.5-A): strength-ductility mechanism and figure.\n'
             '% TODO(S4.5-B): hardness, early failure, and figure.\n'
             '% TODO(S4.5-C): local composition perturbation and figure.\n'
             '% TODO(S4.5-summary): synthesis after A, B, and C.\n')
    section = latex / 'sections/04_results_discussion.tex'
    bib = latex / 'bib/references.bib'
    mainpdf = latex / 'main_elsevier.pdf'
    prior = root / 'manuscript/workflow_audits/s45_d_formal_intake_20261124/README.md'
    figure = latex / 'figures/sem/D/Dcombo.png'
    assert sha(figure) == '2857f9fbaabc81c6e2c2de3ed09a9884b5469d021b93e194e872802e8b7a4ade'
    assert b'fig:alloy_d_microstructure_fracture_eds' not in section.read_bytes()
    before = [section, bib, mainpdf, prior, root / 'manuscript/PROJECT_HANDOFF_LOG.md']
    backup = Path(tempfile.mkdtemp(prefix='hea-s45-d-backup-'))
    for path in before:
        (backup / path.name).write_bytes(path.read_bytes())
    print('Restorable local backup:', backup)
    new_bib = (out / 'APPROVED_BIB_ADDITIONS.bib').read_text(encoding='utf-8')
    for label, (key, doi, *_) in sources.items():
        if label in ('D1', 'D2', 'D5'):
            assert ('{' + key + ',') in bib.read_text(encoding='utf-8')
        else:
            assert doi.lower() not in bib.read_text(encoding='utf-8').lower()
            assert ('{' + key + ',') in new_bib
    protection = sorted(set([figure, latex / 'main_elsevier.tex', *latex.glob('sections/*.tex'),
                             *latex.glob('figures/fig[1-9]/*'), *latex.glob('exp/tensile_authoritative_20261124/**/*'),
                             *root.glob('manuscript/workflow_audits/d_composition_ductility_mechanism_20261124/*.csv')]) - {section})
    record('PROTECTED_BEFORE.csv', 'path,sha256\n' + ''.join(f'"{p.relative_to(root).as_posix()}",{sha(p)}\n' for p in protection if p.is_file()))
    patched = [(section, append_bytes(section, extra)), (bib, append_bytes(bib, '\n' + new_bib)),
               (prior, append_bytes(prior, f'\n## Intake resolved\n\nVerified Git commit `{commit}`, blob `{blob}`: seven nonempty paragraphs and exactly one each of D1--D7, complete Fig. 10 caption. Missing-text blocker cleared. See `../{out.name}/README.md` for scientific exceptions and build state.\n'))]
    deltas = []
    for path, data in patched:
        rel = path.relative_to(root).as_posix()
        deltas.extend(unified_diff(path.read_text(encoding='utf-8').splitlines(True), data.decode().replace('\r\n','\n').splitlines(True), 'a/'+rel, 'b/'+rel))
        path.write_bytes(data)
    record('TEXT_PATCH.diff', ''.join(deltas))
    record('SEALED_BODY.md', body + '\n\n' + caption + '\n')
    with (out / 'CITATION_MAP.csv').open('w', encoding='utf-8-sig', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(('marker', 'bib_key', 'doi', 'authors', 'title', 'evidence'))
        writer.writerows((key, *value) for key, value in sources.items())

if __name__ == '__main__':
    apply()
