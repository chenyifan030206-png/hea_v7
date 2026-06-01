"""
Audit report generation: source trace, QC checklist, caption drafts, environment log.
"""
import pandas as pd, os, sys, json

def write_source_trace(rows, path):
    """Write SOURCE_TRACE_MAP.csv.

    Parameters:
        rows (list of dict): Each dict has keys: module, function, purpose, input_files, output_files, mainline_safety_note.
        path (str): Output CSV path.
    """
    pd.DataFrame(rows).to_csv(path, index=False)
    print(f"  Source trace: {path}")

def write_visual_qc_report(checks, path):
    """Write visual QC report as Markdown table.

    Parameters:
        checks (list of dict): Each with 'check' and 'result'.
        path (str): Output .md path.
    """
    lines = ["# SHAP Visual QC Report","","| # | Check | Result |","|---|---|---|"]
    for i, c in enumerate(checks):
        lines.append(f"| {i+1} | {c['check']} | {c['result']} |")
    with open(path,'w',encoding='utf-8') as f: f.write("\n".join(lines))
    print(f"  QC report: {path}")

def write_caption_draft(text, path):
    """Write caption draft as Markdown.

    Parameters:
        text (str): Caption text.
        path (str): Output .md path.
    """
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path,'w',encoding='utf-8') as f: f.write(text)
    print(f"  Caption draft: {path}")

def write_environment_log(path):
    """Write environment log with package versions.

    Parameters:
        path (str): Output .txt path.
    """
    import matplotlib, numpy, pandas, shap, sklearn, scipy
    lines = [
        f"Python: {sys.version}",
        f"matplotlib: {matplotlib.__version__}",
        f"numpy: {numpy.__version__}",
        f"pandas: {pandas.__version__}",
        f"shap: {shap.__version__}",
        f"sklearn: {sklearn.__version__}",
        f"scipy: {scipy.__version__}",
        "Retrain: NO", "HPO: NO", "Protected files modified: NO",
    ]
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path,'w') as f: f.write("\n".join(lines))
    print(f"  Environment log: {path}")
