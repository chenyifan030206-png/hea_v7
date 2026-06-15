# Source Priority Rules

For future HEA_v7 work, use this priority order when facts conflict:

1. Latest source CSV / source data
2. Latest workflow audit report
3. Material pool / registry / ledger
4. Compiled PDF
5. Active `.tex`
6. Current user instruction
7. Historical chat JSON

## Application in this takeover

- `snapshot_20260608` is the active material-pool snapshot because `REPOSITORY_MANAGEMENT.md` points to it.
- 2026-06-10 workflow audits supersede older 2026-06-08 snapshot status for S4.3/S4.4 where they provide newer lineage/source packages.
- Historical ChatGPT JSON files were located in `C:\Users\user\Downloads` but were not used as factual sources.
- If active `.tex` conflicts with source/audit/registry, future work must stop and report the conflict rather than silently merge versions.
