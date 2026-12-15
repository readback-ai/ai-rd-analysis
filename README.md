# AI-Assisted Development Practices at Leading AI Organizations

An empirical study of how the organizations building AI use AI to build
software — measured from public GitHub metadata over 224 leading AI
organizations (179 full-org + 45 repo-scoped; 2,135 repositories) across
five quarters: Q1-2024 baseline, Q4-2025, Q1-2026, Q2-2026, Q3-2026.
**Study cutoff: 2026-09-30** — the quarterly frame's last PR-creation
date; the population stays frozen at 2026-06-30.

> **Branch `q3-2026-update`** extends the study through Q3-2026 and is
> never merged into `main`. The paper cites the Q2-2026 results on `main`
> (`artifacts/frozen/q2-2026/`, tag `q2-2026-complete-results`); Q2
> figures on this branch differ slightly because 504 Q2 PRs that GitHub
> has since deleted are no longer in the store (METHODS §1).

 Outcome events inside a PR's 8-week window count even
when they fall after the cutoff, and the monthly extensions (METHODS
§1c) collect PRs created in later months; classification metadata is
pinned as close to the cutoff as the API allows (see METHODS §0).

## Abstract

We construct a population of leading AI organizations from third-party
sources (LF AI & Data landscape, Hugging Face hub rankings, GitHub AI topics,
TechCrunch's 2025 $100M+ AI funding list), enumerate their public
repositories with detectable AI-tool activity, and census pull requests in
five quarters spanning the agentic-coding transition. AI involvement is
detected in three independent layers: commit-forensic markers (co-author
trailers, generation footers, tool author/committer identities incl. a
committer-identity audit), agent bot authorship, and agent branch-naming
conventions; all per-PR events (merges, closes, reviews) follow an 8-week
window from PR creation, so mature classifications are immutable under
data refreshes. Findings (contributor-weighted unless noted): the primary
metric is AI INVOLVEMENT — the union of the three layers per PR — which
rose from 0% (Q1-2024) to 17.0% [15.2,18.7] of submitted PRs by Q2-2026
and 20.2% [18.3,22.1] by Q3-2026 (pooled 19.6%; commit markers alone
15.1%); AI-involved PRs carry 26.1% of submitted and 25.1% of merged LOC.
A balanced-panel sensitivity (19.3%) shows the growth is adoption, not
cohort composition; the single potential overcount (weak branch
prefixes) is bounded two-sided at 0.09pp. Adoption is led by private
companies (24.3%) over community (18.6%) and public (14.1%). Volume:
merged LOC per core contributor grew ×4.50 (7.1 → 31.7 kLOC/quarter, CW;
×2.81 through Q2). Through Q2 the growth came entirely from AI-adopting
authors while non-adopters stayed flat; in Q3 non-adopters' output also
rose (6.2 → 12.1 kLOC), consistent with undetected usage or a general
Q3 effect. Event-time analysis shows a discontinuity at each author's
first AI evidence on a flat pre-trend, in both their AI-marked AND
unmarked output (the undetected-usage signature). A new production mode
emerged: 52 "fleet operator" accounts merging ≥300 PRs/quarter (~542
kLOC/author cohort mean in Q3-2026), mostly unmarked, isolated as their
own cohort. Review: human attention per merged line fell 64% (insiders
−68%) while human-review coverage of merged PRs held (~69–74%) and
responsiveness to explicit human review asks shows no trend (75–84%
across quarters; the unweighted share of an equal-probability sample,
fleet-excluded, clean lane), with AI-involved PRs responding at parity.
All rates are floors: squash-merge strips markers, and default local CLI
usage is structurally undetectable.

**Full results: [`artifacts/results.md`](artifacts/results.md) (regenerated) · metrics reference: [`docs/METRICS.md`](docs/METRICS.md) · working log: [`artifacts/v2_results.md`](artifacts/v2_results.md) ·
Methodology: [`docs/METHODS.md`](docs/METHODS.md) · **code review guide: [`docs/CODE_GUIDE.md`](docs/CODE_GUIDE.md)****

Generated report: [`artifacts/report_generated.md`](artifacts/report_generated.md)
(19 sections, quarterly; monthly twin `report_monthly.md`). Figures:
`artifacts/ai_usage.png` (traceable AI usage), `artifacts/core_loc.png`
(merged LOC per insider contributor),
`artifacts/insider_medians_productive.png` (the median insider's kLOC per
quarter, person-level, over the productive panel; `_active` and `_panel`
siblings for the period-active and balanced-panel populations, and
`insider_medians_growth_*` twins normalizing each series to its own
Q1-2024 median), `artifacts/adoption_cohorts.png` (adoption cohorts incl.
fleet).

## How to verify the three claims that matter

| question | where |
|---|---|
| How is data collected? | `src/pipeline/` stages 0–3c (below); every stage checkpoints raw cells to `$AIRD_DATA_DIR` and is idempotent/resumable |
| How is the population defined? | [`src/pipeline/org_set.py`](src/pipeline/org_set.py) + METHODS §1: five rules (candidates → quality → AI-developer identity → evidence → scope) + one override table. Inputs in `data/sources/`, outputs in `data/derived/population.tsv` |
| How is AI contribution & review detected? | [`src/pipeline/detect.py`](src/pipeline/detect.py) — the single home: three detection layers + review classification |
| How are metrics created? | [`src/pipeline/analyze.py`](src/pipeline/analyze.py) (census metrics, weighting, bootstrap CIs) and [`src/pipeline/studies/layers.py`](src/pipeline/studies/layers.py) (exact cross-layer decomposition) |
| How are orgs classified for appendix cuts? | METHODS §1b: developer-of-AI groups (topics-only + published adjudications in `data/sources/org_overrides.tsv`) and org-type (`data/sources/org_type.tsv`: public/private/community, ownership as-of cutoff) |

## Pipeline

| stage | module | what it does |
|---|---|---|
| 0 | `pipeline.org_set` | the five population rules over `data/sources/` -> `data/derived/population.tsv` |
| 1 | `pipeline.scan_orgs` | org-level AI-evidence scan (commit-marker search) |
| 2 | `pipeline.enum_repos` | repo enumeration inside AI-active orgs (keep rule: ≥5 marker commits or ≥0.1% of PRs) |
| 3a | `pipeline.precount` | batch PR-count denominators (aliased GraphQL) |
| 3b | `pipeline.census` | PR census: commits, reviews, sizes, authorship, headRefName, mergedBy |
| 3c | `pipeline.branch_scan` | branch-prefix PR counts per org×quarter (layer C) |
| — | `pipeline.pull_prs` | targeted hydration (mergedBy, comment authors, commit dates) + branch-PR sampling |
| 4 | `pipeline.analyze` | per-repo rates → contributor-weighted means + bootstrap CIs |
| 5 | `pipeline.studies.layers` | exact per-PR layered decomposition (B > A > C disjoint; union = ai_involved) |
| studies | `pipeline.studies.*` | one analysis = one module: paper figures, productivity/adoption cohorts, attention, fates, event study, responsiveness (equal-probability sample for rates, HT-weighted PPS sample for LOC share), slices, layer-C precision |
| figures | `scripts/plot_all.py` (all), `scripts/plot_*.py` (one each) | each figure's plotted points -> `artifacts/data/<figure>.csv`, then the image is rendered from that table |
| monthly | `scripts/monthly_update.py` | incremental month ingestion (provisional-month revision + persistent month registry; `--revise-only` finalizes the revision window without collecting a partial target month) |
| monthly (scheduled) | `scripts/run_monthly_update.sh` | waits for a w8 finalization instant (`--at`), runs the update, logs to `data/derived/` |

## Reproduction

```bash
uv sync
uv run pytest -q
uv run python -m pipeline.org_set --verify   # population reconciliation
# The raw census store ($AIRD_DATA_DIR) is not in this repo (large; contains
# commit metadata) — available on request; analyze/studies FAIL loudly
# without it rather than printing empty reports. With the store present:
uv run python scripts/regenerate.py          # full pipeline -> artifacts/report_generated.md
PYTHONPATH=src uv run python scripts/report.py --granularity month   # monthly twin
PYTHONPATH=src uv run python scripts/plot_all.py                     # every figure
                                                                     # + artifacts/data/*.csv
# re-render from the committed tables (no census store needed):
PYTHONPATH=src uv run python scripts/plot_all.py --from-tables --format png,svg
```

To review the code, start with [`docs/CODE_GUIDE.md`](docs/CODE_GUIDE.md) —
reading order, module tour, invariants, and a claim → module map.

Collection from scratch is ~36h wall-clock (GitHub API rate-limit bound) via
stages 0→5 in order; every stage resumes from checkpoints after interruption.

## Data & caveats (short form)

Population is prominence-selected (leading AI orgs), so findings describe
practices *at these organizations*, not GitHub at large; the Q1-2024
same-repo baseline is the temporal control. Detection is evidence-based and
therefore a floor. Weighting is contributor-weighted throughout (repo-size
gradients make pooled/equal-weight rates differ; see v2_results §7). Full
caveats in `docs/METHODS.md`.
