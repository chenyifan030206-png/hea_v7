# GitHub publication verification

Initial audit commit `d3cd86616bcfed342d8b7924a253c4558dc9b4a7` was fast-forward pushed to `codex/s44-literature-pool-workflow-20261109`, the existing PR42 head branch. The follow-up commit adds the final verification record and fuller already-read Gao/Schultz method context; no extra literature search or scientific source edit.

GitHub tree verification for the initial upload: 3,129 pre-existing blobs outside the explicitly permitted pool/audit/handoff/index scope remained identical. All uploaded expected blob IDs matched the GitHub actual tree. PR42 remained open, Draft, and unmerged. Original local HEAD/index remained unchanged; 930 protected local files passed SHA256 before/after verification.

GitHub Checks API returned zero check runs and the Status API returned `pending` with zero statuses. This means **no reported CI check**, not CI success. CSV rectangularity, 14 DOI uniqueness, preservation of the original seven pool rows, Python syntax, nine draft-only BibTeX entries, and protection checks actually ran locally and passed. No new official manuscript compilation was authorized or performed.

Final head SHA and repeated remote tree verification are reported in the PR42 completion comment and task delivery. No force-push or merge was used. The read-only literature cache and credentials are not in the uploaded tree.
