# HEA_v7 Work Logging Gate

## Purpose

Ensure every substantive HEA_v7 Codex/CC task leaves a durable project trace in audit files and `manuscript/PROJECT_HANDOFF_LOG.md`.

## When to invoke

Invoke this skill at the end of every task that modifies or creates any of the following:

- manuscript text
- LaTeX files
- figures
- captions
- references / BibTeX
- model summaries
- benchmark results
- candidate-score summaries
- Pareto/profile/VC summaries
- audit packages
- planning decisions that affect manuscript structure

Also invoke when a task produces a decision that changes where a figure/result belongs, such as main text vs SI.

## Required outputs

Each completed task must have:

1. Task-specific audit directory or draft directory.
2. README / edit log with objective, files read, files modified, source data, assumptions, claim boundaries, build/check status, and protected-artifact confirmation.
3. SOURCE_TRACE_MAP.csv when numerical values, citations, ML metrics, candidate scores, or experimental quantities are used.
4. Updated `manuscript/PROJECT_HANDOFF_LOG.md`.
5. Final response that reports the handoff update path and confirms protected-artifact status.

## Required handoff update

Append one concise bullet under `## 14. Recent action log` in `manuscript/PROJECT_HANDOFF_LOG.md`.

The bullet must include:

- date;
- task name;
- files or folders created/modified;
- build/check result if relevant;
- manuscript-facing decision if any;
- protected-artifact confirmation;
- audit path.

## Failure condition

If `manuscript/PROJECT_HANDOFF_LOG.md` is not updated after a substantive task, the task is incomplete.

## Verification command

Use one of:

```bash
grep -n "Recent action log" manuscript/PROJECT_HANDOFF_LOG.md
tail -n 40 manuscript/PROJECT_HANDOFF_LOG.md
grep -n "YYYY-MM-DD" manuscript/PROJECT_HANDOFF_LOG.md | head
```

## Manuscript-facing boundaries

Do not copy audit language into manuscript prose. Keep handoff logs concise and factual. Use manuscript-facing terms in logs when possible, but preserve internal paths and protected-artifact confirmations.
