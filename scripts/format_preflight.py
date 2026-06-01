"""
Format Preflight Script — hea_v7
Checks main_elsevier.tex for common formatting issues.
No heavy dependencies. Read-only. Does not modify files.
"""
import os, sys, re, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LATEX_DIR = os.path.join(ROOT, "manuscript", "latex")
MAIN_TEX = "main_elsevier.tex"

def find_log():
    for ext in [".log"]:
        path = os.path.join(LATEX_DIR, MAIN_TEX.replace(".tex", ext))
        if os.path.exists(path):
            return path
    return None

def check_log(log_path):
    """Parse LaTeX log for errors and warnings."""
    if not log_path or not os.path.exists(log_path):
        return {"status": "WARN", "msg": "No .log found — compile first"}
    with open(log_path, "r", encoding="utf-8", errors="replace") as f:
        text = f.read()
    results = []
    # Errors
    errors = re.findall(r"^! (.+)$", text, re.MULTILINE)
    if errors:
        results.append(("FAIL", f"{len(errors)} LaTeX errors"))
    else:
        results.append(("PASS", "No LaTeX errors"))
    # Undefined citations
    undef_cite = re.findall(r"Citation [`']([^'`]+)' undefined", text)
    if undef_cite:
        results.append(("FAIL", f"Undefined citations: {len(undef_cite)}"))
    else:
        results.append(("PASS", "No undefined citations"))
    # Undefined references
    undef_ref = re.findall(r"Reference [`']([^'`]+)' undefined", text)
    if undef_ref:
        results.append(("FAIL", f"Undefined references: {len(undef_ref)}"))
    else:
        results.append(("PASS", "No undefined references"))
    # Duplicate labels
    dup = re.findall(r"multiply defined", text)
    if dup:
        results.append(("FAIL", f"Duplicate labels: {len(dup)}"))
    else:
        results.append(("PASS", "No duplicate labels"))
    # Overfull boxes
    overfull = re.findall(r"Overfull \\hbox \(([0-9.]+)pt", text)
    major_overfull = [float(x) for x in overfull if float(x) > 5]
    if major_overfull:
        results.append(("WARN", f"Overfull hbox >5pt: {len(major_overfull)}"))
    elif overfull:
        results.append(("PASS", f"Minor overfull boxes: {len(overfull)} (<5pt each)"))
    else:
        results.append(("PASS", "No overfull boxes"))
    return results

def check_figures(tex_path):
    """Check that all includegraphics files exist."""
    with open(tex_path, "r", encoding="utf-8", errors="replace") as f:
        text = f.read()
    # Find all \includegraphics paths
    includes = re.findall(r"\\includegraphics(?:\[.*?\])?\{(.+?)\}", text)
    missing = []
    for inc in includes:
        # Try with common extensions
        base = inc.split("{")[-1].split("}")[0] if "{" in inc else inc
        base = os.path.join(LATEX_DIR, base)
        found = False
        for ext in ["", ".png", ".pdf", ".svg", ".jpg", ".jpeg", ".eps"]:
            if os.path.exists(base + ext):
                found = True
                break
        if not found:
            missing.append(inc)
    return missing

def check_caption_label_order(tex_path):
    """Check that \caption appears before \label inside floats."""
    with open(tex_path, "r", encoding="utf-8", errors="replace") as f:
        text = f.read()
    # Find figure/table environments and check order
    figs = re.findall(r"\\begin\{figure\*?\}.*?\\end\{figure\*?\}", text, re.DOTALL)
    tabs = re.findall(r"\\begin\{table\*?\}.*?\\end\{table\*?\}", text, re.DOTALL)
    wrong = 0
    for env in figs + tabs:
        cap_pos = env.find("\\caption")
        lab_pos = env.find("\\label")
        if cap_pos >= 0 and lab_pos >= 0 and lab_pos < cap_pos:
            wrong += 1
    if wrong:
        return ("WARN", f"{wrong} float(s) have \\label before \\caption")
    return ("PASS", "\\caption before \\label in all floats")

def check_forbidden_terms(tex_path):
    """Check for forbidden manuscript-facing terms."""
    forbidden = ["CAND", "REP-CAND", "best alloy", "global optimum",
                 "AI-discovered", "HPO", "Optuna"]
    with open(tex_path, "r", encoding="utf-8", errors="replace") as f:
        text = f.read()
    found = []
    for term in forbidden:
        if term.lower() in text.lower():
            found.append(term)
    if found:
        return ("WARN", f"Forbidden terms found: {', '.join(found)}")
    return ("PASS", "No forbidden terms")

def main():
    tex_path = os.path.join(LATEX_DIR, MAIN_TEX)
    if not os.path.exists(tex_path):
        print(f"FAIL: {tex_path} not found")
        return 1

    print(f"=== hea_v7 Format Preflight ===")
    print(f"Main file: {tex_path}\n")

    # 1. Build tool check
    bib_path = os.path.join(LATEX_DIR, MAIN_TEX.replace(".tex", ".bbl"))
    log_path = find_log()
    print(f"Log file: {log_path or 'NOT FOUND'}")
    print(f"BBL file: {bib_path} {'(exists)' if os.path.exists(bib_path) else 'NOT FOUND'}\n")

    # 2. Log analysis
    print("--- Log Check ---")
    log_results = check_log(log_path)
    for status, msg in log_results:
        print(f"  [{status}] {msg}")

    # 3. Figure file check
    print("\n--- Figure Files ---")
    missing = check_figures(tex_path)
    if missing:
        for m in missing:
            print(f"  [FAIL] Missing: {m}")
    else:
        print(f"  [PASS] All figure files found")

    # 4. Caption/label order
    print("\n--- Caption/Label Order ---")
    status, msg = check_caption_label_order(tex_path)
    print(f"  [{status}] {msg}")

    # 5. Forbidden terms
    print("\n--- Forbidden Terms ---")
    status, msg = check_forbidden_terms(tex_path)
    print(f"  [{status}] {msg}")

    # Summary
    all_results = [r[0] for r in log_results]
    fail_count = all_results.count("FAIL")
    warn_count = all_results.count("WARN")
    print(f"\n=== Summary: {fail_count} FAIL, {warn_count} WARN ===")
    return 0 if fail_count == 0 else 1

if __name__ == "__main__":
    sys.exit(main())
