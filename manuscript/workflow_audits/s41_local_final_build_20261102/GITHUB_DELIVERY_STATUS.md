# GitHub delivery verification and inherited CI failure

Implementation commit: `6eca0ed2949c8d8f7b20c5a639924616e0ff7b3b`, independent Draft PR19 stacked on PR18. No PR merged.

The GitHub tree contains the correct Git LFS pointer for the actual20-page54,890,384-byte PDF. A fresh independent download through GitHub's official LFS batch/download protocol produced identical bytes and SHA256 `8f42b92e345c3dd04d1c01b2432b574c943b68fb1e3fe865db7b5a33df24aeef`. This is actual resolved remote content, not merely a pointer-size check. Download storage received no GitHub credential; the credential was confined to the GitHub LFS batch endpoint. The first generic `git lfs fetch` attempt tried hydrating unrelated promised blobs in the partial-clone store; only this task's stalled helper children were stopped, then the single-object protocol succeeded. Original working HEAD/index unchanged.

## Actual initial CI outcomes

- **S41 local formal build audit: SUCCESS** — https://github.com/chenyifan030206-png/hea_v7/actions/runs/41372616037
- **Literature integration checks: FAILURE** — https://github.com/chenyifan030206-png/hea_v7/actions/runs/41372615997

The failing job's real log is archived in `CI_INHERITED_FAILURE.log`. Its first failure is `validate_integration.py` line9: the older Ch1–3 `EXPECTED_PROTECTED_SCOPE.json` still expects the pre-PR18 Results file hash. It raises `AssertionError: manuscript/latex/sections/04_results_discussion.tex`. `INHERITED_CI_BASELINE_MISMATCH.csv` independently shows that the reviewed PR18 parent already differs from this historical expected hash, while the child has the same normalized scientific source as PR18. This is not a failed formal XeLaTeX build or an unauthorized4.2+ edit.

No historical audit manifest or old CI guard was rewritten, disabled or bypassed simply to get a green result. A separately approved policy-aware baseline migration is needed. This task therefore does **not** report all CI green. Node20 deprecation/Ubuntu runner-migration notices are separate infrastructure warnings, not the failed assertion's cause.

Remote figure/caption divergence remains as registered separately. The actual formal PDF upload is verified; the inherited global CI and four-path source alignment are explicit unresolved issues. A documentation-only closure commit may follow this implementation commit; the PDF pointer/object remains unchanged and latest-head CI must be read separately, not inferred from these initial runs.
