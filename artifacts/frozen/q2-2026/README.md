# Frozen results: complete Q2-2026 data

This directory is a byte-for-byte copy of `artifacts/` (with the census
manifest from `data/derived/census_manifest.json`) as of commit
`7f94778` on `main`. That commit is the last state computed on the
complete Q2-2026 census:

- frame Q1-2024, Q4-2025, Q1-2026, Q2-2026; data stamp
  `detect.AS_OF = 2026-09-01T21:03:34Z`;
- every Q2-2026 window final under the w8 rule (2026-08-27 re-pull).

These are the results the paper cites. Nothing here is regenerated: the
pipeline writes `artifacts/` and never this directory, so later work on
`main` cannot change these files by accident. The git tag
`q2-2026-complete-results` marks the same commit.

The Q3-2026 extension lives permanently on the `q3-2026-update` branch
and is never merged into `main`. Its Q2-2026 figures differ slightly from
these: a 2026-12-08 regeneration on that branch lost 504 Q2 PRs that
GitHub had since deleted (15 repo-periods, documented in that branch's
`docs/METHODS.md` and `data/derived/partial_losses.tsv`).
