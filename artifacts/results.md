# Results — AI-assisted development at leading AI organizations
Q3-2026 EXTENSION (branch `q3-2026-update`): every number below is from
`artifacts/report_generated.md`, produced end-to-end by the pipeline at
this commit — study cutoff 2026-09-30, data stamp `AS_OF`
2026-12-07T13:40:16Z (every quarter, Q3-2026 included, is w8-mature),
population frozen at 2026-06-30. Complete census (single store), w8 event
windows on fates AND reviews, maturity-gated outcome metrics, marker set
incl. the committer-identity audit additions, manifest-bound two-design
responsiveness samples (equal-probability for rates, PPS-by-LOC + HT for
LOC shares), study-frame eligibility profiles (agent-authored PRs count
in the AI-contrast review-behavior series, fleet excluded; non-AI bots
and login-less authors are excluded from the nonAI comparison arm),
window-scoped contributor weights, seeded 2,000-draw CIs.

> The paper cites the Q2-2026 results on `main`
> (`artifacts/frozen/q2-2026/`, tag `q2-2026-complete-results`). The Q2
> rows here differ slightly from those: 504 Q2 PRs that GitHub has since
> deleted are no longer in the store (15 repo-quarters, METHODS §1
> "Q2-2026 partial losses"), `microsoft/onnxruntime` is collected again,
> and the later `AS_OF` makes every Q2 PR w8-mature.

> Caption: Q1-2024 rows are a detector-validity check and review-practice
> baseline, not an AI-usage estimate — no detectable channel existed yet,
> while autocomplete-era assistance was already widespread and invisible.
> All rates are floors, with one quantified two-sided exception (§3).

## Population
224 organizations = 179 full-org + 45 repo-scoped; 2,135 repositories.
Stable under uniform census-derived evidence (stage-E convergence check).

## 1. Headline series (contributor-weighted, % of PRs)

| period | repos | **AI involved (primary)** | AI code (markers) | human rev (mature, ≠author) | AI review | merged (w8) | self-merged |
|---|---|---|---|---|---|---|---|
| Q1-2024 | 464 | 0.0 | 0.0 | 57.7 [50.7,63.9] | 0.8 | 75.6 | 53.8 |
| Q4-2025 | 823 | 3.0 [2.4,3.7] | 2.0 | 60.2 [55.6,64.0] | 24.2 | 72.0 | 51.9 |
| Q1-2026 | 1008 | 10.3 [9.1,11.7] | 8.7 | 55.0 [51.0,58.5] | 27.9 | 66.8 | 52.5 |
| Q2-2026 | 1152 | 17.0 [15.2,18.7] | 13.8 | 53.3 [50.0,56.5] | 26.2 | 63.3 | 53.0 |
| Q3-2026 | 1018 | **20.2 [18.3,22.1]** | 15.1 | **51.8 [48.6,54.9]** | 26.0 | 61.4 | 49.6 |

Figure 2 companions (CW): by Q3-2026, 20.5% of MERGED (w8, mature) PRs
are AI-involved (16.4% in Q2); AI-involved PRs carry 26.1% of submitted
and 25.1% of merged LOC (22.8% and 20.6% in Q2).

Q3-2026 has fewer qualifying repos (1,018 vs 1,152): 62 repos were
deleted from GitHub after Q2 (METHODS §1), and a repo qualifies in a
quarter only with enough PRs that quarter. The balanced panel (§3) is the
composition-controlled read.

## 2. Layered decomposition (pooled; disjoint, B>A>C)

| period | PRs | A markers | B agent-authored | C branch-only | **union** |
|---|---|---|---|---|---|
| Q1-2024 | 72,272 | 0.00 | 0.00 | 0.00 | **0.00** |
| Q4-2025 | 134,065 | 2.62 | 0.97 | 0.26 | **3.85** |
| Q1-2026 | 197,854 | 9.65 | 1.21 | 0.99 | **11.84** |
| Q2-2026 | 284,626 | 13.35 | 0.44 | 3.48 | **17.27** |
| Q3-2026 | 352,095 | 13.44 | 1.11 | 5.01 | **19.56** |

Q3 growth comes from agent-authored PRs (B) and agent branches (C); the
commit-marker layer (A) held at ~13.4%.

## 3. Robustness (all in the generated report)
- **Balanced panel** (313 repos qualifying in all five quarters): Q3-2026
  19.3 [15.9,22.5] vs 20.2 cross-section; Q2-2026 15.7 vs 17.0 —
  adoption growth, not composition.
- **Two-sided bound** (weak-prefix indeterminates incl. droid/): 20.20 vs
  20.11 in Q3-2026 — **0.09pp** (0.10pp in Q2).
- Marker set includes the committer-identity audit additions (OpenHands,
  agent@cursor.com, vetted homegrown agents); identity needles match only
  author/committer fields (METHODS §2).

## 4. Slices (Q3-2026, CW ai_involved)
private 24.3 [21.7,26.9] > AI-majority 21.5 > AI-heavy 19.3 ≈ community
18.6 > repo-scoped 15.0 ≈ public 14.1. Every slice rose from Q2 except
public (13.6 → 14.1, flat within CI). Human-review level still follows
governance (public 59.9 ≈ community 56.4 > private 45.3) while the CW
series declined ~6pp from baseline (57.7 → 51.8). Full tables incl.
self-merge and reviewer profiles in the report.

## 5. Volume: output per core contributor (report §§ Fig 3, 12–14)
- **Merged (w8) kLOC per core (insider) author, CW**: 7.06 → 10.62 →
  11.13 → 19.85 → **31.74** = **×4.50** [Q3 CI 18.60,52.61] (Figure 3).
  The Q3 interval is wide: a few high-volume repos dominate it.
- **AI-split (aisplit)**: through Q2-2026 non-adopting core authors were
  FLAT (7.06 → 6.19 kLOC) while AI-using authors reached ~31.1 kLOC
  (8.93 in AI-tracked PRs + 22.18 in their non-AI PRs). **In Q3-2026
  non-adopters rose too**, to 12.05 [8.15,17.07] kLOC; AI-using authors
  reached ~70 kLOC (15.33 AI-tracked + 54.90 [15.45,130.45] non-AI, the
  latter driven by a few outliers). The "growth is driven entirely by
  adopters" reading holds through Q2 only. Non-adopters are defined by
  having NO detected AI evidence, so their Q3 rise is consistent with
  undetected usage as well as with a general Q3 effect; the data do not
  separate the two.

## 6. Adoption cohorts & event alignment (Figures 4–5, A1–A2)
- Fixed cohorts by first AI evidence — fleet (≥300 merged PRs/quarter,
  assigned first) / early (≤2026-02) / middle (2026-03..04) / late
  (≥2026-05) / non-adopters. Merged kLOC per core author, pooled (A1):
  early 11.2 → 24.9 (Q2) → 31.3 (Q3); middle 8.5 → 19.7 → 29.7; late
  5.5 → 12.2 → 18.7; non-adopters 3.7 → 5.1 → 7.8. Every adopting cohort
  steps up in its own adoption window; non-adopters' growth concentrates
  in Q3 (see §5). The 2024 baseline gradient (early > middle > late >
  never) is quantified adopter selection.
- **Figure 4** (pooled balanced event panel, first AI use 2025-12..2026-04,
  raw levels) and **Figure A2** (per-cohort, net of non-adopters): a t0
  discontinuity in submitted kLOC/month (early 4.5 → 12.6, middle
  3.5 → 9.9), settling at ~7.6–9.4 through t+2; the NON-AI series jumps
  at t0 in every cohort (early 4.5 → 8.8, middle 3.5 → 5.7) — the
  undetected-usage signature under constant composition. t0 partly
  reflects ascertainment; the plateau-vs-pre-period comparison is the
  conservative estimate. All alignable adopters (2,416, unbalanced):
  merged kLOC/month 2.5–3.8 before t0, 8.0 at t0, 8.7–11.4 through t+4.
- **Fleet operators** (Figure 5, vs the non-adopter control): 52 accounts
  in Q3-2026 (54 in Q2); cohort-mean merged output 541.7 kLOC/author
  [371.9,737.8] in Q3 (373.5 in Q2; 47.0 in Q1-2024), of which 123.5 is
  in AI-tracked PRs — most fleet output stays unmarked. A production
  mode reported as its own cohort, never averaged into per-contributor
  claims.

## 7. Review attention & responsiveness (report §§16–18)
- Human comments per merged kLOC (bot-clean, mature PRs): 3.86 → 1.76
  (Q2) → **1.39** (Q3; −64% pooled; insiders 3.41 → 1.09, −68%) — the
  decline continues within every fixed PR-size band above 10 lines.
  Merged-PR human-review coverage holds (m_hum_rev 68.5–73.5% CW across
  all five quarters; 71.3% in Q3).
- Responsiveness to explicit human asks (CLEAN lane = no AI reviewer,
  identified; fleet-excluded; responded% is the unweighted share of an
  equal-probability sample, post-ask LOC share the HT ratio over the
  PPS-by-LOC sample): CLEAN-lane responded% shows no trend — 79.6%
  (Q1-2024) → 79.3% → 75.1% → 84.4% → 81.5% (Q3-2026), each on 157–372
  PRs. The AI lane now clears the n≥20 floor in Q1, Q2 and Q3 and
  responds at the same rate as non-AI in each (Q3: 82.8%, n=29, vs
  81.2%; Q2: 83.3% vs 84.6%).
  - **No directional AI claim on post-ask volume.** The AI lane's
    post-ask LOC share (Q2 64.4%, Q3 46.0%) sits below the non-AI lane's
    (71.6%, 68.3%) but on 51–58 PPS draws per quarter; the earlier
    small-lane readings in both directions were artifacts of lane size.
  - Samples were redrawn for this extension under the current frame
    (both designs, 1,200 PRs per quarter). Unit nonresponse 0.5% (EQ, 31
    PRs) / 0.5% (PPS, 27 PRs), all PRs deleted or repos removed after
    the census (incl. the 504 Q2 losses above). GitHub serves at most 250
    commits per PR; such records are analyzed on their first 250 commits
    against those commits' LOC (METHODS §5).
- Triage at matched horizons (w8, pooled; agent-authored PRs count in
  all/AI/nonAI, non-AI bots and login-less authors excluded from every
  arm; fleet-operator authors excluded; ins/ext remain human-authored, so
  all = ins + ext + agent-authored, footnoted per quarter in the report):
  merged 75.4 → 52.1 (Q2) → **50.0** (Q3) with limbo 6.4 → 22.0 — the
  decline is concentrated in EXTERNAL PRs (ext merged 72.7 → 40.6 while
  insiders hold 81.5 → 76.5). AI-involved PRs, at parity with non-AI in
  Q2 (54.5% vs 51.6%), now merge MORE often (56.3% vs 48.2% in Q3).

## 8. Superseded analyses
`artifacts/v2_results.md` is the working log of interim analyses on
interim populations; re-derive before citing.
