# Build and physical placement

Formal source compiled successfully to audit-local temporary PDF; default PDF remains reader-locked and is NOT updated. Exact-PR PDF compiled and ready to upload.

## Formal
```json
{
  "formal_source_compiled": true,
  "default_pdf_updated": false,
  "reason": "Default PDF write blocked by reader; compiled fresh formal source to an audit-local temporary output",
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
        "xdvipdfmx",
        "-E",
        "-o",
        "C:\\Users\\user\\Desktop\\\u79d1\u7814\u5c0f\u8bba\u6587\\hea_v7\\manuscript\\workflow_audits\\s35_table4_single_column_20261028\\.local_backups\\formal_compiled_pending.pdf",
        "main_elsevier.xdv"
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
  "pending_pdf_sha256": "1b32187f820cdd393ef71dbbe845a5193b7c476ae02f1213c9bb5752b0387b94"
}
```
{
  "pages": {
    "subsec:laser_validation": 9,
    "tab:validation_alloy_compositions": 9
  },
  "same_page": true,
  "total_pdf_pages": 21,
  "width": "single column; no font change",
  "formal_default_pdf_pending": true
}

## Exact PR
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
  "pages": 21,
  "counts": {
    "fatal": 0,
    "undefined_citations": 0,
    "undefined_references": 0,
    "duplicate_labels": 0,
    "overfull_hbox": 0,
    "underfull_hbox": 27,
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
  "pdf_sha256": "0e3f109d2002f62e8fad3068666799bcca44a2c1d0f635657891e9f82a07a6a1",
  "pdf_bytes": 65607312,
  "temporary_jobname": false
}
```
{
  "pages": {
    "subsec:laser_validation": 9,
    "tab:validation_alloy_compositions": 9
  },
  "same_page": true,
  "total_pdf_pages": 21,
  "width": "single column; no font change"
}

Normal XeLaTeX/BibTeX/XeLaTeX/XeLaTeX/latexmk engine sequence. No scientific citation change. Table4 automatic label unique; same-page placement verified through PDF destinations and rendered images. Table4 width is one column,normal inherited type size,English caption above. No caption/table overlap,clipping or large blank column. Existing warnings recorded,not suppressed.
