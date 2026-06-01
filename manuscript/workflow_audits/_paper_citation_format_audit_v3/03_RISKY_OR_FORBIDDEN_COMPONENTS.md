# 03_RISKY_OR_FORBIDDEN_COMPONENTS.md — Unsafe Upstream Components

## Excluded from HEA_v7 (not installed, not imported)

### Active literature search with auto-insertion
**Reason:** Would bypass HEA_v7 evidence gates. Searching for literature and auto-inserting citations would add unverified references to manuscript prose.

### Automatic prose rewrite
**Reason:** Would violate Introduction structural integrity and claim boundaries. Prose changes must be explicitly authorized per-sentence.

### Automatic BibTeX generation without verification
**Reason:** Would risk fabricated metadata. All BibTeX entries must be verified against publisher/Crossref/DOI before addition.

### Upstream scripts (`download_citation_assets.py`, `render_citation_previews.py`)
**Reason:** Executable scripts from external repos cannot be trusted without security review. Citation preview rendering is not needed for HEA_v7 workflow.

### Provider wrappers
**Reason:** AI-provider wrappers that change assistant behavior would bypass HEA_v7 project boundaries defined in CLAUDE.md.

### Insecure fallback downloads (`--allow-insecure-fallback`)
**Reason:** Security risk. All downloads must be over HTTPS with verified sources.

### LaTeX preview generation scripts
**Reason:** Not needed. HEA_v7 uses xelatex → bibtex → xelatex → xelatex build cycle controlled through VS Code LaTeX Workshop.

### Generic domain-search templates
**Reason:** Would add irrelevant literature outside FeCoNiCrAlTi / laser-cladding / multi-objective screening scope.

### Full repo active skill installation
**Reason:** Would run uncontrolled behaviors. The full skill package would override HEA_v7-specific rules and boundaries.

### Any rule conflicting with HEA_v7 project files
**Specifically conflicts with:**
- `CLAUDE.md` — protected boundaries, forbidden terms, data lookup rule
- `PROJECT_HANDOFF_LOG.md` — VC mainline, old-route prohibition
- Citation-evidence audit findings — full-text verification requirements
- `HEA_V7_FORBIDDEN_AND_ALLOWED_CLAIM_LANGUAGE.md` — claim strength ladder

## Previous v2 excluded components (consistent with v3)

| Component | v2 status | v3 status |
|---|---|---|
| Executable citation asset download scripts | EXCLUDED | EXCLUDED |
| Citation preview rendering scripts | EXCLUDED | EXCLUDED |
| Large preview PDFs/PNGs/TeX examples | EXCLUDED | EXCLUDED |
| AI-provider wrappers | EXCLUDED | EXCLUDED |
| Auto-BibTeX/auto-citation workflows | EXCLUDED | EXCLUDED |
