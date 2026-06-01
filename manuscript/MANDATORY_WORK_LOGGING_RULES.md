# HEA_v7 Mandatory Work Logging Rules

Every future ClaudeCode task must leave a trace.

## For every substantive task

ClaudeCode must:

1. Create a task-specific audit directory under:
   - `manuscript/workflow_audits/`
   - or `manuscript/latex/drafts/`

2. Write a short README or edit log describing:
   - task objective
   - files read
   - files modified
   - source data used
   - assumptions
   - claim boundaries
   - build/check results if relevant
   - protected-artifact confirmation

3. Create or update `SOURCE_TRACE_MAP.csv` when data, citations, ML metrics, candidate scores, or experimental quantities are used.

4. Update `manuscript/PROJECT_HANDOFF_LOG.md` after finishing the task:
   - add a bullet to `Recent action log`
   - update `Immediate next tasks` if the next gate changes
   - update status sections if manuscript/citation/data state changes

5. If no source or protected files were modified, explicitly state that in the audit and final response.

6. Never rely only on chat history for project state. Use repository files and this handoff log.
