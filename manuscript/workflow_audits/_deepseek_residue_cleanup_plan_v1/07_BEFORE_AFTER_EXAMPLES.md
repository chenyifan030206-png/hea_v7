# 07_BEFORE_AFTER_EXAMPLES.md — Key Transformation Examples

## Example 1: Most critical residue — Subsection 4.4

**Before (active file: `04_results_discussion.tex` line 16):**
```latex
\subsection{Applicability-aware CAND discovery}
\label{subsec:applicability-aware-cand-discovery}
\placeholder{Results placeholder.}
```

**After:**
```latex
\subsection{Selection of validation compositions}
\label{subsec:selection-of-validation-compositions}
\placeholder{Results placeholder.}
```

**Why:** "Applicability-aware CAND discovery" contains the forbidden term CAND, implies discovery rather than selection, and uses old-route terminology. The VC title map specifies "Selection of validation compositions" — consistent with validation-composition mainline.

---

## Example 2: Section 3.3 major rename

**Before (active file: `03_materials_methods.tex` line 12):**
```latex
\subsection{Candidate-space construction and prioritization protocol}
\label{subsec:candidate-space-prioritization}
```

**After:**
```latex
\subsection{Validation-composition prioritization}
\label{subsec:validation-composition-prioritization}
```

**Why:** Removes "candidate-space" terminology (old-route) and aligns with VC title map. "Prioritization protocol" is replaced with "prioritization" for conciseness.

---

## Example 3: Table 2 full transformation

**Before (`table2_cand_shortlist.tex`):**
```latex
\begin{table}[t]
\centering
\caption{\placeholder{CAND validation-priority shortlist.}}
\label{tab:cand-shortlist}
\begin{tabular}{llll}
\hline
Candidate & Nominal composition & Manuscript role & Validation use \\
\hline
\placeholder{CAND ID} & \placeholder{Nominal composition} & \placeholder{Role} & \placeholder{Validation use} \\
\hline
\end{tabular}
\end{table}
```

**After (proposed `table2_vc_shortlist.tex`):**
```latex
\begin{table}[t]
\centering
\caption{Role-defined validation compositions.}
\label{tab:vc-shortlist}
\begin{tabular}{llll}
\hline
VC ID & Nominal at.\% composition & Validation role & Evidence-line support \\
\hline
VC-1 & Fe25Co19Ni23Cr23Al4Ti6 & Pareto-prioritized validation composition & Strengthening + ductility + phase \\
VC-2 & Fe18Co15Ni29Cr24Al7Ti7 & L1\textsubscript{2}-targeted validation composition & Strengthening + precipitation \\
VC-3 & Fe22Co15Ni35Cr18Al5Ti5 & Precipitation-targeted validation composition & Strengthening + phase \\
VC-4 & Fe22Co21Ni32Cr16Al4Ti5 & Phase-conservative validation composition & Phase compatibility \\
VC-5 & Fe24Co20Ni23Cr23Al4Ti6 & Local-perturbation validation composition & Transferability \\
VC-6 & Fe20Co16Ni34Cr24Al4Ti2 & Ductility-preserving validation composition & Ductility safety \\
VC-S1 & Fe19Co16Ni28Cr23Al6Ti8 & Composition-space reference & All-line reference \\
\hline
\end{tabular}
\end{table}
```

**Why:** Replaces all CAND terminology with VC IDs and current mainline compositions. Populates from the framework plan VC table.

---

## Example 4: Macro cleanup

**Before (`journal_macros.tex` line 3):**
```latex
\newcommand{\cand}{CAND}
```

**After:**
```latex
\newcommand{\vc}{VC}
```

**Why:** CAND is a forbidden term. VC (validation composition) is the current mainline term. However, this change requires checking that no active `.tex` file uses `\cand{}` before proceeding.

---

## Example 5: Section 4.7 rename

**Before (`04_results_discussion.tex` line 28):**
```latex
\subsection{Mechanism-informed design rule}
\label{subsec:mechanism-informed-design-rule}
\placeholder{Discussion placeholder.}
```

**After:**
```latex
\subsection{Mechanistic interpretation and transferability criteria}
\label{subsec:mechanistic-interpretation-transferability}
\placeholder{Discussion placeholder.}
```

**Why:** Aligns with VC title map. "Mechanism-informed design rule" is too prescriptive (implies a rule is proven). "Mechanistic interpretation" preserves the analytical role without overclaiming. Adding "transferability criteria" reflects the L1_2/fallback dual-outcome structure.

---

## Example 6: Section 4.6 rename (removes strength-toughness overclaim)

**Before (`04_results_discussion.tex` line 24):**
```latex
\subsection{Mechanical response and strength--toughness validation}
```

**After:**
```latex
\subsection{Mechanical response and crack resistance}
```

**Why:** "Strength--toughness validation" overclaims if only hardness and crack observations are available. The VC title map specifies "crack resistance" as the more conservative, defensible term. The framework plan explicitly warns: "Hardness enhancement supports first-round strengthening validation, but not strength--ductility synergy by itself."
