# LaTeX build QA: distinguish two independent baselines

Formal source retains P08 and prior PR14 repairs; GitHub hea_v7 master is historically older outside3.4. Never substitute one whole Methods/BIB file for the other. Both received exactly the same FINAL_SECTION_3_4 and two new bibliographic records, preserving their own other bytes.

Actual requested engine order: XeLaTeX(no-pdf), BibTeX, XeLaTeX(no-pdf), XeLaTeX(no-pdf), then normal latexmk XeLaTeX conversion/convergence. XDV-only first passes avoid redundant PDF conversion, not citation passes. No manual BBL edits or temporary jobname. Reader lock on formal PDF detected; owner closed it before the successful serialized build.

## Formal latest-source result
```json
{
  "mode": "formal",
  "success": true,
  "commands": [
    {
      "command": [
        "xelatex",
        "-no-pdf",
        "-interaction=nonstopmode",
        "-file-line-error",
        "-halt-on-error",
        "main_elsevier.tex"
      ],
      "exit_code": 0
    },
    {
      "command": [
        "bibtex",
        "main_elsevier"
      ],
      "exit_code": 0
    },
    {
      "command": [
        "xelatex",
        "-no-pdf",
        "-interaction=nonstopmode",
        "-file-line-error",
        "-halt-on-error",
        "main_elsevier.tex"
      ],
      "exit_code": 0
    },
    {
      "command": [
        "xelatex",
        "-no-pdf",
        "-interaction=nonstopmode",
        "-file-line-error",
        "-halt-on-error",
        "main_elsevier.tex"
      ],
      "exit_code": 0
    },
    {
      "command": [
        "latexmk",
        "-xelatex",
        "-interaction=nonstopmode",
        "-file-line-error",
        "-halt-on-error",
        "main_elsevier.tex"
      ],
      "exit_code": 0
    }
  ],
  "pages": 21,
  "counts": {
    "fatal": 0,
    "undefined_citations": 0,
    "undefined_references": 0,
    "duplicate_labels": 0,
    "overfull_hbox": 0,
    "underfull_hbox": 19,
    "overfull_vbox": 2,
    "missing_characters": 0
  },
  "citation_keys": 73,
  "first_use_order": true,
  "new_citation_numbers": {
    "Li2022_DomainConstrainedHEA": 29,
    "Zeng2022_ConstrainedHEAInverseDesign": 30
  },
  "s34_labels": [
    "eq:vc_percentile_rank",
    "eq:vc_objective_scores",
    "eq:vc_profile_score",
    "tab:vc_reference_profiles",
    "eq:vc_window_deviation",
    "eq:vc_penalty",
    "eq:vc_perturbed_score",
    "eq:vc_consensus_score"
  ],
  "pdf_sha256": "9dd4b79e02b5f4541f362b07380de5c540a10d9bc9d8e5dc6371a4bfc54cde8f",
  "pdf_bytes": 72789791,
  "temporary_jobname": false
}
```

## Exact GitHub PR source result
```json
{
  "mode": "remote",
  "success": true,
  "commands": [
    {
      "command": [
        "xelatex",
        "-no-pdf",
        "-interaction=nonstopmode",
        "-file-line-error",
        "-halt-on-error",
        "main_elsevier.tex"
      ],
      "exit_code": 0
    },
    {
      "command": [
        "bibtex",
        "main_elsevier"
      ],
      "exit_code": 0
    },
    {
      "command": [
        "xelatex",
        "-no-pdf",
        "-interaction=nonstopmode",
        "-file-line-error",
        "-halt-on-error",
        "main_elsevier.tex"
      ],
      "exit_code": 0
    },
    {
      "command": [
        "xelatex",
        "-no-pdf",
        "-interaction=nonstopmode",
        "-file-line-error",
        "-halt-on-error",
        "main_elsevier.tex"
      ],
      "exit_code": 0
    },
    {
      "command": [
        "latexmk",
        "-xelatex",
        "-interaction=nonstopmode",
        "-file-line-error",
        "-halt-on-error",
        "main_elsevier.tex"
      ],
      "exit_code": 0
    }
  ],
  "pages": 20,
  "counts": {
    "fatal": 0,
    "undefined_citations": 0,
    "undefined_references": 0,
    "duplicate_labels": 0,
    "overfull_hbox": 1,
    "underfull_hbox": 28,
    "overfull_vbox": 2,
    "missing_characters": 0
  },
  "citation_keys": 73,
  "first_use_order": true,
  "new_citation_numbers": {
    "Li2022_DomainConstrainedHEA": 26,
    "Zeng2022_ConstrainedHEAInverseDesign": 27
  },
  "s34_labels": [
    "eq:vc_percentile_rank",
    "eq:vc_objective_scores",
    "tab:vc_reference_profiles",
    "eq:vc_profile_score",
    "eq:vc_window_deviation",
    "eq:vc_penalty",
    "eq:vc_perturbed_score",
    "eq:vc_consensus_score"
  ],
  "pdf_sha256": "4d8abecc95c412c55b715199b3e87bd0bc4628bc45a48b739292af7830063039",
  "pdf_bytes": 65597322,
  "temporary_jobname": false
}
```

## Original GitHub control
Overfull hbox 1; underfull hbox 30; overfull vbox 2. PR retains exactly one0.22649pt overfull hbox in the unmodified S3.5 placeholder; no S3.4 overfull hbox. Formal P08 baseline21 underfull hbox/2 overfull vbox becomes19/2. GitHub baseline30/2 becomes28/2. No global spacing/font/margin/layout modifications. Exact full logs and physical-page label tables retained.

The published GitHub PDF MUST be the20-page exact-PR-source PDF, never the21-page local-P08 PDF. Both compile; that does not mean inherited scientific/citation issues elsewhere are resolved.
