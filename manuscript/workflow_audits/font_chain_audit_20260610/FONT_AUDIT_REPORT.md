# HEA_v7 LaTeX Font Chain Audit
## 2026-06-10

### 1. Current documentclass

```latex
\documentclass[final,5p,times]{elsarticle}
```

Located at `main_elsevier.tex:23`.

### 2. Current compile recipe (VS Code LaTeX Workshop)

**Active recipe**: `HEA_v7: xelatex → bibtex → xelatex×2` (first/default)

Engine: **XeLaTeX** (not pdfLaTeX)

`% !TEX program = xelatex` magic comment at `main_elsevier.tex:3`.

### 3. Current PDF font inventory (from pdffonts)

| Font | Type | Role |
|---|---|---|
| LMRoman12-Regular | CID Type 0C | **Body text roman (MAIN)** |
| LMRoman10-Bold | CID Type 0C | Body text bold |
| LMRoman10-Regular | CID Type 0C | Body text |
| LMRoman10-Italic | CID Type 0C | Body text italic |
| LMRoman9-Regular | CID Type 0C | Small body text |
| LMRoman8-Regular | CID Type 0C | Footnotes/captions |
| LMRoman8-Italic | CID Type 0C | Footnote italic |
| LMRoman7-Regular | CID Type 0C | Tiny text |
| LMRoman7-Italic | CID Type 0C | Tiny italic |
| LMMono10-Regular | CID Type 0C | Typewriter |
| **SimSun** | CID TrueType | **CJK body text** |
| rtxr | Type 1C | txfonts roman (math) |
| rtxmi | Type 1C | txfonts math italic |
| txsy | Type 1C | txfonts math symbol |
| txex | Type 1C | txfonts math extension |
| NimbusRomNo9L-Regu | Type 1C | Times-like (figures/labels) |
| NimbusRomNo9L-ReguItal | Type 1C | Times-like italic |
| TimesNewRomanPSMT | Type 3 | Figure-embedded (PNG→PDF) |
| TimesNewRomanPS-BoldMT | Type 3 | Figure-embedded (PNG→PDF) |

### 4. Font package audit — font-overriding packages found

#### Active packages that affect fonts:

| Package | Loaded by | Effect under XeLaTeX |
|---|---|---|
| `[T1]{fontenc}` | elsarticle.cls:47 | **Ineffective** — XeLaTeX uses Unicode, not T1 |
| `txfonts.sty` | elsarticle.cls:89 (`times` option → `\AtEndOfClass`) | Partially effective — math fonts (rtxr, rtxmi, txsy, txex) ARE embedded, but **roman text font is overridden** |
| `xeCJK` | main_elsevier.tex:75 | Loads `fontspec` → **resets main roman font to LMRoman** |
| `fontspec` (implicit) | loaded by xeCJK | Overrides NFSS `\rmdefault` → LMRoman |
| `SimSun` | main_elsevier.tex:76 (`\setCJKmainfont{SimSun}`) | CJK text font |

#### Loading order and override chain:

```
1. elsarticle.cls: \RequirePackage[T1]{fontenc}     ← ineffective under XeLaTeX
2. elsarticle.cls: \AtEndOfClass{\RequirePackage{txfonts}}  ← sets \rmdefault=txr
3. main_elsevier.tex: \usepackage{xeCJK}            ← loads fontspec
4. fontspec: sets main font = Latin Modern Roman     ← OVERRIDES txr → LMRoman
```

### 5. Verdict: CURRENT FONTS ARE NOT ELSEVIER SPECIMEN

| Component | Current (XeLaTeX) | Elsevier specimen (pdfLaTeX) |
|---|---|---|
| Body roman | **LMRoman** ✗ | Times New Roman (txfonts) ✓ |
| Body bold | **LMRoman10-Bold** ✗ | Times New Roman Bold (txfonts) ✓ |
| Body italic | **LMRoman10-Italic** ✗ | Times New Roman Italic (txfonts) ✓ |
| Math | txfonts ✓ | txfonts ✓ |
| CJK | SimSun | N/A (English only) |

**Body text is LMRoman, NOT Times.** The tex source declares `[times]` but under XeLaTeX the fontspec package (loaded by xeCJK) overrides the txfonts roman font, falling back to Latin Modern Roman. This means the current PDF does NOT match the Elsevier specimen font chain (which requires Times New Roman via txfonts under pdfLaTeX).

### 6. Root cause

```latex
% main_elsevier.tex lines 71-77
\usepackage{iftex}
\ifPDFTeX
  \usepackage[UTF8]{ctex}
\else
  \usepackage{xeCJK}       % ← loads fontspec → resets roman to LMRoman
  \setCJKmainfont{SimSun}
\fi
```

When the XeLaTeX branch runs, `xeCJK` loads `fontspec`. fontspec's default behavior is to set the main roman font to Latin Modern Roman, which **overwrites** the `\rmdefault{txr}` that elsarticle's `times` option set via txfonts. The math fonts from txfonts survive because fontspec doesn't touch math font definitions.

The `fontenc[T1]` loaded by elsarticle.cls is a no-op under XeLaTeX (it may even cause warnings but is silently ignored).

### 7. Recommended VS Code recipes (UPDATED in settings.json)

**a) Chinese draft recipe (current, XeLaTeX):**
```json
"HEA_v7 Chinese draft: xelatex → bibtex → xelatex×2"
Tools: xelatex, bibtex, xelatex, xelatex
```
Use this for all Chinese drafting work. Accepts LMRoman+SimSun font chain.

**b) Elsevier submission recipe (future, pdfLaTeX):**
```json
"HEA_v7 Elsevier submission: pdflatex → bibtex → pdflatex×2"
Tools: pdflatex, bibtex, pdflatex, pdflatex
```
Use this ONLY after full English translation. Produces Times New Roman (txfonts) body text matching Elsevier specimen.

### 8. Can we switch to pdfLaTeX now? **NO**

**Reason**: The manuscript body text is currently written in **Chinese** (all sections 01–05 use Chinese prose). pdfLaTeX + ctex can handle Chinese, but:

1. The current `\ifPDFTeX` branch uses `ctex` with `[UTF8]` option — this would work under pdfLaTeX for Chinese rendering
2. However, ctex under pdfLaTeX uses **SimSun** as CJK font, which maps differently than under XeLaTeX
3. The `fontspec`-dependent `\setCJKmainfont{SimSun}` command in the XeLaTeX branch will cause an error under pdfLaTeX (fontspec requires XeLaTeX or LuaLaTeX)
4. The current preamble's `\ifPDFTeX...\else` branch is correct in structure, so pdfLaTeX WOULD take the ctex path

Actually — let me re-check. Under pdfLaTeX:
- `\ifPDFTeX` is true → loads `\usepackage[UTF8]{ctex}` → ctex sets up CJK fonts
- `\else` branch (xeCJK, fontspec, SimSun) is skipped
- elsarticle's `times` option + txfonts → Times New Roman for body text ✓
- ctex provides CJK fonts for Chinese text

**Revised answer**: Technically YES — the preamble already has the `\ifPDFTeX` guard that selects ctex for pdfLaTeX. **BUT**: 
- All figure captions are in English already
- Body text in all sections is Chinese — this would render in ctex's default CJK font (not SimSun, typically Fandol or similar under pdfLaTeX)
- The Chinese text needs to be translated to English before submission anyway

**Practical answer: NO** — do not switch to pdfLaTeX until the manuscript is fully translated to English. Once translated:
1. Remove the `\ifPDFTeX...\else...\fi` block entirely
2. Remove xeCJK, fontspec, SimSun references
3. Compile with pdfLaTeX using the "Elsevier submission" recipe
4. Verify with pdffonts that body text = Times New Roman (txr)

### 9. Migration path (when ready for English submission)

After full English translation of body text:

```latex
% Remove lines 68-77 (the entire Chinese draft support block):
% \usepackage{iftex}
% \ifPDFTeX
%   \usepackage[UTF8]{ctex}
% \else
%   \usepackage{xeCJK}
%   \setCJKmainfont{SimSun}
% \fi

% Keep only:
\documentclass[final,5p,times,twocolumn,number]{elsarticle}
\usepackage{amsmath}
\usepackage{amssymb}
% ... (no ctex, no xeCJK, no fontspec, no lmodern, no newtx, no unicode-math)
```

### 10. Files changed

- `.vscode/settings.json` — added pdflatex tool, bibtex8 tool; renamed recipes; added "Elsevier submission" pdflatex recipe
- `manuscript/latex/FONT_REPORT_CURRENT.txt` — saved pdffonts output

### 11. Files NOT changed (protected)

- `main_elsevier.tex` — NOT modified (body text, preamble, font config untouched)
- All section `.tex` files — NOT modified
- All figure `.tex`/`.png` files — NOT modified
- All model, data, candidate, ranking files — NOT modified
- `references.bib` — NOT modified

### Status: AUDIT COMPLETE — font discrepancy CONFIRMED
