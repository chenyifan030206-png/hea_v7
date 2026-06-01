# 02_BEFORE_AFTER_PATCH_LOG.md — Detailed Before/After for Every Change

## Change 1: Section 3.1

```latex
% BEFORE
\subsection{Data foundation and task-role design}
\label{subsec:data-foundation-task-role}

% AFTER
\subsection{Data foundation and task-role definition}
\label{subsec:data-foundation-task-role}
```

## Change 2: Section 3.2

```latex
% BEFORE
\subsection{Feature-optimized multi-task ML implementation}
\label{subsec:feature-optimized-ml}

% AFTER
\subsection{Feature-optimized surrogate modelling}
\label{subsec:feature-optimized-surrogate-modelling}
```

## Change 3: Section 3.3

```latex
% BEFORE
\subsection{Candidate-space construction and prioritization protocol}
\label{subsec:candidate-space-prioritization}

% AFTER
\subsection{Validation-composition prioritization}
\label{subsec:validation-composition-prioritization}
```

## Change 4: Section 3.4

```latex
% BEFORE
\subsection{Laser cladding and characterization}
\label{subsec:laser-cladding-characterization}

% AFTER
\subsection{Laser-cladding validation and characterization}
\label{subsec:laser-cladding-validation-characterization}
```

## Change 5: Section 4.1

```latex
% BEFORE
\subsection{Data adequacy and task-role support}
\label{subsec:data-adequacy-task-role}

% AFTER
\subsection{Data readiness for task-role screening}
\label{subsec:data-readiness-task-role-screening}
```

## Change 6: Section 4.2

```latex
% BEFORE
\subsection{Feature-optimized model performance}
\label{subsec:feature-optimized-performance}

% AFTER
\subsection{Screening performance of feature-optimized models}
\label{subsec:screening-performance-feature-optimized}
```

## Change 7: Section 4.3

```latex
% BEFORE
\subsection{Descriptor interpretation and applicability evidence}
\label{subsec:descriptor-interpretation-applicability}

% AFTER
\subsection{Descriptor interpretation and applicability domain}
\label{subsec:descriptor-interpretation-applicability-domain}
```

## Change 8: Section 4.4 (CRITICAL)

```latex
% BEFORE
\subsection{Applicability-aware CAND discovery}
\label{subsec:applicability-aware-cand-discovery}
\placeholder{Results placeholder.}

% AFTER
\subsection{Selection of validation compositions}
\label{subsec:selection-of-validation-compositions}
\placeholder{Results placeholder.}
```

## Change 9: Section 4.5

```latex
% BEFORE
\subsection{Actual composition and phase constitution validation}
\label{subsec:actual-composition-phase-validation}

% AFTER
\subsection{Composition transfer and phase constitution}
\label{subsec:composition-transfer-phase-constitution}
```

## Change 10: Section 4.6

```latex
% BEFORE
\subsection{Mechanical response and strength--toughness validation}
\label{subsec:mechanical-response-validation}

% AFTER
\subsection{Mechanical response and crack resistance}
\label{subsec:mechanical-response-crack-resistance}
```

## Change 11: Section 4.7

```latex
% BEFORE
\subsection{Mechanism-informed design rule}
\label{subsec:mechanism-informed-design-rule}

% AFTER
\subsection{Mechanistic interpretation and transferability criteria}
\label{subsec:mechanistic-interpretation-transferability}
```

## Change 12: Table 2

```latex
% BEFORE (table2_cand_shortlist.tex)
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

% AFTER (table2_vc_shortlist.tex)
\begin{table}[t]
\centering
\caption{Role-defined validation compositions.}
\label{tab:vc-shortlist}
\begin{tabular}{llll}
\hline
VC ID & Nominal at.\% composition & Validation role & Evidence-line support \\
\hline
\placeholder{VC ID} & \placeholder{Nominal composition} & \placeholder{Validation role} & \placeholder{Evidence-line support} \\
\hline
\end{tabular}
\end{table}
```

## Change 13: Macros

```latex
% BEFORE
\newcommand{\cand}{CAND}
\newcommand{\phasecompat}{phase-compatibility filter}

% AFTER
\newcommand{\vc}{VC}
\newcommand{\phasecompat}{phase compatibility}
```

## Change 14: Main file input

```latex
% BEFORE
\input{tables/table2_cand_shortlist}

% AFTER
\input{tables/table2_vc_shortlist}
```

## Change 15: Archived draft header

```latex
% ADDED at top of file:
% ARCHIVED OLD-ROUTE DRAFT — DO NOT REACTIVATE.
% This file contains historical CAND-route terminology and is not input by main_elsevier.tex.
% Use only as internal reference. Do not copy manuscript-facing prose from this file.
```
