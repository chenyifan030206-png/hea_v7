# Build QA

Default formal PDF updated and checked.

## Formal source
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
  "pdf_sha256": "e9c01bf5528f9a16f5ecebc465acff7589944f5129059eb29b8baf60ecc97abb",
  "pdf_bytes": 72789073,
  "temporary_jobname": false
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
