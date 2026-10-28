# Build QA

Fresh formal source fully compiled to audit-local temporary PDF; default formal PDF remains reader-locked and has NOT been updated.

## Formal source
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
        "C:\\Users\\user\\Desktop\\科研小论文\\hea_v7\\manuscript\\workflow_audits\\s35_final_sync_20261028\\.local_backups\\formal_compiled_pending.pdf",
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
  "pending_pdf_sha256": "4c76809f385263baede67141064f8a1070bf2fed8e9fb8d9be35a352f12a7788"
}
```

## Exact PR2 source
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
  "pdf_sha256": "6ad1ccc9eba4d78caf11aef79870b91bd6000ac8ebb868a2c71c0697b5e68605",
  "pdf_bytes": 65607281,
  "temporary_jobname": false
}
```

Baseline formal warning counts: overfullhbox0/underfullhbox19/overfullvbox2. Prior PR1:1/28/2, including0.22649pt in the old S3.5 placeholder; new PR2:0/27/2. No new overfull boxes. No global font/margin/style changes. Engine conversion warnings about preexisting page.1/page.2 anchors are distinct from duplicate labels; they predate this task. No bibliography source, keys/order or equation numbers changed. Default formal PDF reader lock is explicitly recorded; temporary output is not called the updated default until unlocked.
