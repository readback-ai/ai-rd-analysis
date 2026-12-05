"""Study: is contributor output changing, or just contributor counts?

Three nested cuts, each killing one confound (results discussed in
results.md; PR counts and LOC are OUTPUT VOLUME PROXIES, not value):

1. decomposition: PRs = authors x PRs/author, on the balanced repo panel
   (same repos in all quarters) — separates team growth from per-person
   output. Author = distinct human PR author in the repo-quarter.
2. cohorts: incumbent (active in Q1-2024) vs newcomer per-author output —
   NOTE the incumbent series is survivor-selected; use cut 3 for
   same-person claims.
3. persistent: same person, same repo, active at both endpoints
   (Q1-2024 and END_QUARTER); their own then-vs-now output, split by whether
   they authored any AI-involved PR in 2026. Selection caveat: adopters
   were already ~2x heavier contributors in 2024 — the split is
   descriptive, not causal.

Usage:  python -m pipeline.studies.productivity --cut {decomposition,persistent}
"""
from __future__ import annotations

import argparse
import functools
import statistics
from collections import defaultdict

from pipeline.frame import PERIODS, ai_contrast_eligible, study_frame
from pipeline.scan_orgs import quarter_months

# Month lists derived from the frame: the baseline quarter, the continuous
# adoption-era window, and the endpoint quarter every then-vs-now cut uses.
QUARTER_MONTHS = {q: quarter_months(q) for q in PERIODS}
BASELINE_MONTHS = QUARTER_MONTHS[PERIODS[0]]
WINDOW_MONTHS = [m for q in PERIODS[1:] for m in QUARTER_MONTHS[q]]
END_QUARTER = PERIODS[-1]


def month_to_quarter() -> dict[str, str]:
    return {m: q for q, ms in QUARTER_MONTHS.items() for m in ms}
# VOLUME ESTIMAND NOTE (documented provisional treatment, external review
# P1): merged-LOC sums here count every w8 merge OBSERVED so far,
# including merges of not-yet-mature PRs — immature PRs that will merge
# later are missing, so trailing-quarter volume is DEFLATED (conservative
# for all growth claims) and finalizes with the AS_OF re-pulls. This
# differs from rate metrics, which are None-gated on maturity.


def per_author(granularity: str = "quarter",
               window: list[str] | None = None) -> dict:
    """(repo, period) -> login -> [prs, merged, merged_lines, ai_prs,
    submitted_lines]. granularity="month": periods are the baseline +
    window months (the monthly paper figures; see month_frame_kw)."""
    frame_kw = {} if granularity == "quarter" else month_frame_kw(window)
    out: dict = defaultdict(lambda: defaultdict(lambda: [0, 0, 0, 0, 0]))
    for f in study_frame("author", **frame_kw):
        row = out[(f.repo, f.period)][f.author]
        row[0] += 1
        row[4] += f.loc                          # submitted: no censoring
        if f.cls.ai_involved:
            row[3] += 1
        if f.cls.merged:
            row[1] += 1
            row[2] += f.loc
    return out


def decomposition() -> None:
    pa = per_author()
    panel = {r for r in {r for (r, _) in pa}
             if all((r, p) in pa for p in PERIODS)}
    print(f"balanced repo panel: {len(panel)} repos (pooled)")
    print(f"{'period':9}{'PRs':>8}{'authors':>9}{'PRs/auth':>9}"
          f"{'merged/auth':>12}{'klines/auth':>12}")
    for per in PERIODS:
        N = A = M = L = 0
        for r in panel:
            for n, m, ln, *_ in pa[(r, per)].values():
                A += 1
                N += n
                M += m
                L += ln
        print(f"{per:9}{N:>8}{A:>9}{N/A:>9.2f}{M/A:>12.2f}{L/A/1000:>12.2f}")


def persistent() -> None:
    pa = per_author()
    pairs = []
    for (repo, per) in list(pa):
        if per != "Q1-2024" or (repo, END_QUARTER) not in pa:
            continue
        for login, v24 in pa[(repo, "Q1-2024")].items():
            v26 = pa[(repo, END_QUARTER)].get(login)
            if v26:
                pairs.append((v24, v26))
    print(f"persistent same-repo authors (active Q1-2024 AND {END_QUARTER}): "
          f"{len(pairs)}")
    for label, idx in (("PRs/quarter", 0), ("merged/quarter", 1)):
        a24 = [p[0][idx] for p in pairs]
        a26 = [p[1][idx] for p in pairs]
        print(f"  {label:22} 2024 mean {statistics.mean(a24):6.2f} "
              f"median {statistics.median(a24):4.1f} | 2026 mean "
              f"{statistics.mean(a26):6.2f} median {statistics.median(a26):4.1f}")
    for label, grp in (("AI-using in 2026", [p for p in pairs if p[1][3] > 0]),
                       ("non-AI in 2026", [p for p in pairs if p[1][3] == 0])):
        if not grp:
            continue
        m24 = statistics.mean(p[0][1] for p in grp)
        m26 = statistics.mean(p[1][1] for p in grp)
        l24 = statistics.mean(p[0][2] for p in grp) / 1000
        l26 = statistics.mean(p[1][2] for p in grp) / 1000
        print(f"  {label:22} n={len(grp):5}  merged/q {m24:.2f}->{m26:.2f} "
              f"({m26 / m24:.2f}x)  klines/q {l24:.2f}->{l26:.2f} "
              f"({l26 / l24:.2f}x)")
    print("  (adopter selection caveat: AI-users were already ~2x heavier "
          "contributors in 2024; descriptive, not causal)")


def core_loc() -> None:
    """Paper point 1: merged LOC per CORE (insider) contributor, per-repo
    contributor-weighted; externals excluded from both numerator and
    denominator (their influx dilutes pooled averages)."""
    from pipeline.analyze import weighted_mean
    from pipeline.studies.slices import weights
    pa = per_author()
    w = weights()
    ins_of = defaultdict(set)
    for f in study_frame("all"):
        if f.author and f.insider:
            ins_of[(f.repo, f.period)].add(f.author)
    print(f"{'period':9}{'repos':>6}{'CW merged kLOC / core author':>30}")
    for per in PERIODS:
        pairs = []
        for (repo, p), authors in pa.items():
            if p != per:
                continue
            core = {login: v for login, v in authors.items()
                    if login in ins_of[(repo, p)]}
            if len(core) >= 2:
                mrg = sum(v[2] for v in core.values())
                pairs.append((mrg / len(core), w.get(repo, 1.0)))
        if pairs:
            print(f"{per:9}{len(pairs):>6}{weighted_mean(pairs)/1000:>30.2f}")


def merged_channel(c) -> str | None:
    """Approval channel of a merged PR, or None when not merged OR not yet
    w8-mature — channel shares depend on review/self-merge flags that are
    provisional until maturity and can move in EITHER direction (round-5
    review P1), unlike the one-sided volume deflation documented above."""
    if not (c.merged and c.w8_mature):
        return None
    if c.human_reviewed:
        return "humanRev"
    if c.ai_reviewed or c.other_bot_reviewed:
        return "botOnly"
    if c.self_merged is True:
        return "selfUnrev"
    if c.self_merged is False:
        return "otherUnrev"
    return "unknown"


def channels() -> None:
    """Paper points 2 & 5: merged LOC by approval channel (human-reviewed /
    bot-only-reviewed / self-merged unreviewed / other-merged unreviewed),
    pooled shares per quarter. Profile 'author', aligned with review_mix
    (issue #2): a user-typed-bot pipeline's LOC is automation, not human
    approval behavior."""
    ch = defaultdict(lambda: defaultdict(int))
    for f in study_frame("author"):
        k = merged_channel(f.cls)
        if k is None:
            continue
        ch[f.period][k] += f.loc
        ch[f.period]["total"] += f.loc
    print(f"{'period':9}{'merged MLOC':>12}{'humanRev%':>10}{'botOnly%':>9}"
          f"{'selfUnrev%':>11}{'otherUnrev%':>12}")
    for per in PERIODS:
        d = ch[per]
        t = d["total"] or 1
        print(f"{per:9}{t/1e6:>12.1f}{100*d['humanRev']/t:>9.1f}%"
              f"{100*d['botOnly']/t:>8.1f}%{100*d['selfUnrev']/t:>10.1f}%"
              f"{100*d['otherUnrev']/t:>11.1f}%")


def ai_split() -> None:
    """Core-contributor merged (w8) LOC split by AI involvement, CW with
    bootstrap 95% CIs. Three columns per quarter, core (insider) authors
    only, repos with >=2 core authors (same rule as --cut core):

    - noAI-author kLOC: merged kLOC per core author, restricted to authors
      with ZERO AI-tracked PRs (submitted or merged) in the repo-quarter —
      the non-adopter output level.
    - AI-user AI-PR kLOC: merged LOC arriving in AI-tracked PRs, per
      AI-USING core author (authors with >=1 AI-tracked PR in the
      repo-quarter).
    - AI-user nonAI-PR kLOC: merged LOC in the AI users' NON-AI-tracked
      PRs, per AI-using author. The last two sum to total merged kLOC per
      AI-using author; non-adopters' LOC never enters either.

    Repos need >=2 core authors; the AI-user columns additionally need >=1
    AI-using core author in the repo-quarter. Detection is a floor, so the
    split is conservative: undetected AI LOC lands in the nonAI columns."""
    from pipeline.analyze import bootstrap_ci, weighted_mean
    from pipeline.studies.slices import weights
    w = weights()
    # (repo, per) -> login -> [ai_merged_loc, nonai_merged_loc, ai_prs]
    acc: dict = defaultdict(lambda: defaultdict(lambda: [0, 0, 0]))
    ins_of = defaultdict(set)
    for f in study_frame("author"):
        if f.insider:
            ins_of[(f.repo, f.period)].add(f.author)
        row = acc[(f.repo, f.period)][f.author]
        if f.cls.ai_involved:
            row[2] += 1
        if f.cls.merged:
            row[0 if f.cls.ai_involved else 1] += f.loc

    def fmt(pairs, key):
        if not pairs:
            return "     (no AI users)"
        m = weighted_mean(pairs)
        lo, hi = bootstrap_ci(pairs, key=key)
        return f"{m:6.2f} [{lo:5.2f},{hi:5.2f}]"

    print("core-contributor merged (w8) kLOC split by AI involvement "
          "(CW, bootstrap 95% CI; floors: undetected AI counts as nonAI)")
    print("AI-user columns are per AI-USING core author and sum to their "
          "total; noAI-author LOC never enters them")
    print(f"{'period':9}{'repos':>6}{'AI-user repos':>14}"
          f"{'noAI-author kLOC':>22}{'AI-user AI-PR kLOC':>22}"
          f"{'AI-user nonAI-PR kLOC':>23}")
    for per in PERIODS:
        pa_, pb, pc = [], [], []
        for (repo, p), authors in acc.items():
            if p != per:
                continue
            core = {login: v for login, v in authors.items()
                    if login in ins_of[(repo, p)]}
            if len(core) < 2:
                continue
            wt = w.get(repo, 1.0)
            noai = [v for v in core.values() if v[2] == 0]
            if noai:
                pa_.append((sum(v[0] + v[1] for v in noai)
                            / len(noai) / 1000, wt))
            ai_users = [v for v in core.values() if v[2] > 0]
            if ai_users:
                n = len(ai_users)
                pb.append((sum(v[0] for v in ai_users) / n / 1000, wt))
                pc.append((sum(v[1] for v in ai_users) / n / 1000, wt))
        print(f"{per:9}{len(pa_):>6}{len(pb):>14}"
              f"  {fmt(pa_, f'aisplit|{per}|noai'):>20}"
              f"  {fmt(pb, f'aisplit|{per}|ai_tracked'):>20}"
              f"  {fmt(pc, f'aisplit|{per}|ai_untracked'):>21}")


ADOPTION_COHORTS = [
    ("fleet", "fleet operators: >=300 merged PRs in some quarter "
              "(assigned before the AI-timing cohorts)"),
    ("early", "early adopters: first PR with AI evidence by end of "
              "2026-02"),
    ("medium", "middle adopters: first AI evidence 2026-03..2026-04"),
    ("late", "late adopters: first AI evidence 2026-05 or later"),
    ("never", "non-adopters: no PR with AI evidence in the study period"),
]
FLEET_MIN = 300   # merged PRs in a single quarter; ~0.3% of core authors


def adoption_rows() -> dict:
    """Fixed adoption cohorts of CORE authors, tracked in calendar time.

    Cohort = author's FIRST month with an AI-tracked PR (submitted, any
    repo): early (<= 2026-02), medium (2026-03..04), late (>= 2026-05),
    never — EXCEPT authors with >= FLEET_MIN merged PRs in any single
    quarter, who form the separate FLEET cohort regardless of AI timing
    (agent-fleet / automation operators: a 45%-of-cell-LOC whale audit,
    then a population sweep, found ~43 such accounts merging 300-4,400
    PRs/quarter, roughly half with no AI markers — isolating them replaces
    top-1% trimming). Core = insider association on >=1 censused PR in any
    period.
    Per quarter x cohort, over cohort members ACTIVE that quarter (>=1 PR):
    author-level (pooled, unweighted) mean merged (w8) kLOC in AI-tracked
    PRs, in non-AI PRs, and their sum, with a seeded bootstrap 95% CI,
    MEDIAN, and top-1%-trimmed mean of the sum. Means are whale-sensitive:
    a top-5 author audit of the medium/Q2-2026 cell found 45% of cohort
    LOC from five agent-fleet accounts (thousands of merged PRs/quarter
    each, partly unmarked) — quote medians or trimmed means for
    typical-contributor claims. Caveats: the end quarter's merged LOC is
    w8-deflated while its last two months' windows are open
    (hits late adopters hardest); late adopters' pre-adoption rows are clean
    pre-adoption output; detection floors put undetected AI in nonAI.

    Returns {(period, cohort): {n, ai, nonai, total, lo, hi}}."""
    from pipeline.analyze import bootstrap_ci, weighted_mean
    acc, per_author_cohort, q_of, _fleet = _author_months_and_cohorts()
    out = {}
    for per in PERIODS:
        mons = [m for m, q in q_of.items() if q == per]
        for coh, _desc in ADOPTION_COHORTS:
            ai_v, nonai_v = [], []
            for login, coh_ in per_author_cohort.items():
                if coh_ != coh:
                    continue
                rows = [acc[login][m] for m in mons if m in acc[login]]
                if not any(r[3] for r in rows):
                    continue                       # inactive this quarter
                ai_v.append(sum(r[0] for r in rows))
                nonai_v.append(sum(r[1] for r in rows))
            tot = [(a + b, 1.0) for a, b in zip(ai_v, nonai_v)]
            if not tot:
                out[(per, coh)] = None
                continue
            lo, hi = bootstrap_ci(tot, key=f"adoption|{per}|{coh}")
            out[(per, coh)] = {
                "n": len(tot),
                "ai": sum(ai_v) / len(ai_v),
                "nonai": sum(nonai_v) / len(nonai_v),
                "total": weighted_mean(tot), "lo": lo, "hi": hi,
                "median": statistics.median(t for t, _ in tot)}
    return out


def _author_months_and_cohorts(window: list[str] | None = None):
    """Shared builder: per-author monthly activity, the fleet-operator
    set (computed once; the 'fleet' cohort is membership in it), cohort
    assignment, and the month->quarter map. Used by adoption_rows
    (quarterly table), adoption_monthly (Figure 4 series), and
    fleet_logins.

    `window` months beyond the frozen WINDOW_MONTHS extend the observed
    SERIES only, never the cohort or fleet definitions — membership and
    first-AI-month assignment are frozen with the quarters, so extending
    a figure cannot reshuffle who counts as fleet/early/late."""
    q_of = month_to_quarter()
    # login -> month -> [ai_mrg_kloc, nonai_mrg_kloc, ai_prs, prs,
    #                     mrg_prs, submitted_kloc, ai_submitted_kloc]
    acc: dict = defaultdict(
        lambda: defaultdict(lambda: [0.0, 0.0, 0, 0, 0, 0.0, 0.0]))
    insiders = set()
    extra = [m for m in (window or []) if m not in q_of]
    frame_kw = {"periods": [*q_of, *extra], "granularity": "month",
                **({"ranges": _extended_ranges()} if extra else {})}
    for f in study_frame("author", **frame_kw):
        # insider status is frozen with the quarters, like cohort and
        # fleet membership: an extension month never admits a new insider
        if f.insider and f.period in q_of:
            insiders.add(f.author)
        row = acc[f.author][f.period]
        row[3] += 1
        kloc = f.loc / 1000
        row[5] += kloc                           # submitted: no censoring
        if f.cls.ai_involved:
            row[2] += 1
            row[6] += kloc                       # AI-involved submitted
        if f.cls.merged:
            row[4] += 1
            row[0 if f.cls.ai_involved else 1] += kloc

    fleet_all = set()
    for login, months in acc.items():
        for per in PERIODS:
            mons = [m for m, q in q_of.items() if q == per]
            if sum(months.get(m, [0, 0, 0, 0, 0])[4] for m in mons) \
                    >= FLEET_MIN:
                fleet_all.add(login)
                break

    def cohort_of(login: str, months: dict) -> str:
        if login in fleet_all:      # fleet first, by membership — the
            return "fleet"          # FLEET_MIN predicate lives above only
        # frozen months only: an extension month never assigns a cohort
        first = min((m for m, v in months.items()
                     if m in q_of and v[2] > 0), default=None)
        if first is None:
            return "never"
        if first <= "2026-02":
            return "early"
        return "medium" if first <= "2026-04" else "late"

    per_author_cohort = {login: cohort_of(login, m)
                         for login, m in acc.items() if login in insiders}
    return acc, per_author_cohort, q_of, fleet_all


def adoption_quarterly(stat: str = "mean") -> dict:
    """(quarter, cohort) -> {n, submitted, sub_ai, sub_nonai, merged,
    mrg_ai, mrg_nonai} — kLOC per QUARTER-ACTIVE cohort member per
    QUARTER (the fleet_vs_nonadopters series: monthly points are noisy,
    a quarter pools three months per member). A member's quarter value is
    their TOTAL over its months; membership needs >=1 PR in the quarter.

    stat as in `adoption_monthly`: "mean" is cohort total per member,
    "median" the typical member — and medians are per FIELD, never a
    decomposition."""
    if stat not in ("mean", "median"):
        raise ValueError(f"unknown stat: {stat!r} (mean|median)")
    mid = statistics.median if stat == "median" else \
        (lambda xs: sum(xs) / len(xs))
    acc, cohort_of_login, _q_of, _fleet = _author_months_and_cohorts()
    zero = [0.0, 0.0, 0, 0, 0, 0.0, 0.0]
    out = {}
    for quarter, months in QUARTER_MONTHS.items():
        for coh, _d in ADOPTION_COHORTS:
            rows = []
            for login, coh_ in cohort_of_login.items():
                if coh_ != coh:
                    continue
                mrows = [acc[login].get(m) or zero for m in months]
                if not any(r[3] > 0 for r in mrows):
                    continue                     # not quarter-active
                rows.append([sum(r[i] for r in mrows) for i in range(7)])
            if not rows:
                continue
            out[(quarter, coh)] = {
                "n": len(rows),
                "submitted": mid([r[5] for r in rows]),
                "sub_ai": mid([r[6] for r in rows]),
                "sub_nonai": mid([r[5] - r[6] for r in rows]),
                "merged": mid([r[0] + r[1] for r in rows]),
                "mrg_ai": mid([r[0] for r in rows]),
                "mrg_nonai": mid([r[1] for r in rows])}
    return out


def adoption_monthly(stat: str = "mean",
                     window: list[str] | None = None) -> dict:
    """(month, cohort) -> {n, submitted, sub_ai, sub_nonai, merged,
    mrg_ai, mrg_nonai} — kLOC per
    quarter-ACTIVE cohort member per MONTH (the Figure 4 series: submitted
    has no censoring; merged follows the w8 rule and is provisional on
    months not yet mature — see mature-month cap in the caption).

    stat="mean" is the cohort total per member. stat="median" is the
    TYPICAL member: cohort output is heavy-tailed (a single fleet operator
    can supply half a cohort-month), so the mean describes the tail and the
    median describes membership. `n` is a member count under both.

    Medians are per FIELD and are not additive — median(submitted) is not
    median(sub_ai) + median(sub_nonai), because different members sit at
    the middle of each. Read a median panel series-by-series, never as a
    decomposition."""
    if stat not in ("mean", "median"):
        raise ValueError(f"unknown stat: {stat!r} (mean|median)")
    mid = statistics.median if stat == "median" else \
        (lambda xs: sum(xs) / len(xs))
    acc, cohort_of_login, q_of, _fleet = _author_months_and_cohorts(window)
    months = sorted({*q_of, *(window or [])})
    out = {}
    for mon in months:
        for coh, _d in ADOPTION_COHORTS:
            rows = [acc[login][mon] for login, coh_ in
                    cohort_of_login.items()
                    if coh_ == coh and acc[login].get(mon)
                    and acc[login][mon][3]]
            if not rows:
                continue
            out[(mon, coh)] = {
                "n": len(rows),
                "submitted": mid([r[5] for r in rows]),
                "sub_ai": mid([r[6] for r in rows]),
                "sub_nonai": mid([r[5] - r[6] for r in rows]),
                "merged": mid([r[0] + r[1] for r in rows]),
                "mrg_ai": mid([r[0] for r in rows]),
                "mrg_nonai": mid([r[1] for r in rows])}
    return out


def _extended_ranges() -> dict:
    """Period map covering the incremental-registry months (analyze
    owns it); a separate seam so tests can observe when it's used."""
    from pipeline.analyze import extended_quarters
    return extended_quarters()


def month_frame_kw(window: list[str] | None = None) -> dict:
    """study_frame kwargs for a monthly pass over the baseline + window
    months. Only a window reaching past the frozen WINDOW_MONTHS gets
    the extended period map: on the frozen path the default
    QUARTER_RANGES keeps group iteration order — and with it every
    seeded bootstrap draw — untouched."""
    months = BASELINE_MONTHS + (window or WINDOW_MONTHS)
    kw = {"periods": months, "granularity": "month"}
    if set(months) - {*BASELINE_MONTHS, *WINDOW_MONTHS}:
        kw["ranges"] = _extended_ranges()
    return kw


def end_quarter_provisionality_note() -> str:
    """The end quarter's w8-deflation caveat as a report caption prefix,
    empty once its windows have closed under the data stamp. Published
    captions are derived, not hard-coded, so finalization clears them
    everywhere. The last two months are the ones with open windows: a
    quarter's first month closes ~8 weeks after it ends, about when the
    quarter does."""
    from datetime import date
    from pipeline import detect
    if detect.w8_closed(detect.CUTOFF):
        return ""
    late = "/".join(date(int(m[:4]), int(m[5:]), 1).strftime("%b")
                    for m in QUARTER_MONTHS[END_QUARTER][1:])
    return f"{END_QUARTER} w8-deflated for {late} PRs; "


def month_w8_mature(mon: str) -> bool:
    """Every PR created in `mon` closed its 56-day window by the AS_OF."""
    from calendar import monthrange
    from pipeline import detect
    y, m = int(mon[:4]), int(mon[5:7])
    last = f"{mon}-{monthrange(y, m)[1]:02d}T23:59:59Z"
    return detect.w8_closed(last)


def adoption_event(max_off: int = 2, balanced: bool = True) -> dict:
    """Figure 5: the Figure 4 metrics in EVENT TIME, net of non-adopters,
    as a BALANCED PANEL.

    Each aligned author (cohort member with a first observed AI month t0
    in the window) contributes, at offset e in [-max_off..max_off], their
    month-(t0+e) values MINUS the contemporaneous NON-ADOPTER cohort mean
    for the same calendar month (difference-in-differences: secular and
    seasonal drift cancel; AI metrics are net-zero-baseline by
    construction since non-adopters have none). Inactive months count as
    zero volume, matching the event study. Offsets outside the observed
    window are skipped (unbalanced panel; n reported per offset).

    Returns {(cohort, e): {n, submitted, sub_ai, sub_nonai, merged,
    mrg_ai, mrg_nonai}} for the adopting cohorts + fleet (aligned
    members only)."""
    acc, cohort_of_login, q_of, _fleet = _author_months_and_cohorts()
    zero = [0.0, 0.0, 0, 0, 0, 0.0, 0.0]

    def metrics(row):
        return {"submitted": row[5], "sub_ai": row[6],
                "sub_nonai": row[5] - row[6],
                "merged": row[0] + row[1], "mrg_ai": row[0],
                "mrg_nonai": row[1]}

    # non-adopter mean per calendar month (the subtracted baseline) —
    # ZERO-INCLUSIVE over all non-adopter members, matching the adopter
    # side (inactive month = zero volume on BOTH sides of the difference;
    # an active-only baseline would bias pre-periods negative)
    never = [login for login, c in cohort_of_login.items() if c == "never"]
    base = {}
    for mon in WINDOW_MONTHS:
        ms = [metrics(acc[login].get(mon) or zero) for login in never] \
            or [metrics(zero)]
        base[mon] = {k: sum(m[k] for m in ms) / len(ms) for k in ms[0]}

    out = {}
    for coh in ("fleet", "early", "medium", "late"):
        aligned = {}
        for login, c in cohort_of_login.items():
            if c != coh:
                continue
            t0 = next((i for i, m in enumerate(WINDOW_MONTHS)
                       if acc[login].get(m, zero)[2] > 0), None)
            if t0 is None:
                continue
            if balanced and not (max_off <= t0
                                 < len(WINDOW_MONTHS) - max_off):
                continue                 # full [-2..+2] must be observable
            aligned[login] = t0
        for e in range(-max_off, max_off + 1):
            diffs = []
            immature = 0
            for login, t0 in aligned.items():
                i = t0 + e
                if not 0 <= i < len(WINDOW_MONTHS):
                    continue
                mon = WINDOW_MONTHS[i]
                if not month_w8_mature(mon):
                    immature += 1
                m = metrics(acc[login].get(mon) or zero)
                diffs.append({k: m[k] - base[mon][k] for k in m})
            if diffs:
                out[(coh, e)] = {"n": len(diffs),
                                 "immature_share": immature / len(diffs),
                                 **{k: sum(d[k] for d in diffs) / len(diffs)
                                    for k in diffs[0]}}
    return out


ACTIVITY_PERIODS = [(PERIODS[0], "baseline"), (PERIODS[1], "window start"),
                    (END_QUARTER, "window end")]


def activity_deciles(balanced: bool = True) -> dict:
    """(period, group, metric, series) -> deciles p10..p90, plus an "n" row.

    How ACTIVE each group is, which is what makes the AI/non-AI split
    interpretable at all: detection needs a marker inside a PR, so a
    contributor's chance of ever being detected scales with how many PRs
    they submit. Each period's row covers PERIOD-ACTIVE insiders (>=1 PR
    in that period), so the columns are different subsets — the never-AI
    median of ~1.67 PRs/month describes the displayed subset, while over
    the FIXED set of never-AI insiders the median is only ~6 window PRs
    (~8 among the window-active): modest detection opportunity for the
    group as a whole. The balanced panel's never-AI insiders sit near 7
    PRs/month — ~63 window PRs without a marker, evidence of non-use.
    Report both so the difference is visible rather than assumed.
    (Outsiders, excluded here, median ~0.33 PRs/month — one PR per
    quarter — which is why they cannot carry an AI/non-AI label at all.)

    metric: "prs" (mean PRs/month) and "kloc" (mean submitted kLOC/month).
    """
    acc, cohort_of_login, _q, fleet = _author_months_and_cohorts()
    zero = [0.0, 0.0, 0, 0, 0, 0.0, 0.0]
    periods = {p: QUARTER_MONTHS[p] for p, _desc in ACTIVITY_PERIODS}
    # INSIDERS only, the Figure 3 "core author" population: the shared
    # builder already keys its cohort map on them, and outsiders are
    # drive-by by nature, which would swamp the low deciles.
    insiders = set(cohort_of_login)
    ever = {w for w in insiders
            if any((acc[w].get(m) or zero)[2] > 0 for m in WINDOW_MONTHS)}
    pop = ([w for w in insiders
            if all((acc[w].get(m) or zero)[3] > 0 for m in WINDOW_MONTHS)]
           if balanced else list(insiders))
    pop = [w for w in pop if w not in fleet]

    def amount(who, months, metric):
        rows = [acc[who].get(m) or zero for m in months]
        idx = 3 if metric == "prs" else 5
        return sum(r[idx] for r in rows) / len(rows)

    def deciles(xs):
        xs = sorted(xs)
        if not xs:
            return [float("nan")] * 9
        return [xs[min(int(len(xs) * q / 100), len(xs) - 1)]
                for q in range(10, 100, 10)]

    out = {}
    for pname, months in periods.items():
        for gname, want in (("ever_ai", True), ("never_ai", False)):
            members = [w for w in pop if (w in ever) == want
                       and any((acc[w].get(m) or zero)[3] > 0 for m in months)]
            for metric in ("prs", "kloc"):
                vals = [amount(w, months, metric) for w in members]
                out[(pname, gname, metric, "deciles")] = deciles(vals)
                out[(pname, gname, metric, "n")] = [float(len(members))] * 9
    return out


ACTIVE_FLOOR = 10   # SUBMITTED PRs per quarter, in BOTH endpoint quarters


def active_insider_deciles(pre: str = "Q4-2025") -> dict:
    """(group, metric, series) -> deciles p10..p90 over ACTIVE INSIDERS:
    insider authors with >= ACTIVE_FLOOR PRs in BOTH `pre` (Q4-2025 or
    Q1-2024) and END_QUARTER, fleet excluded.

    The floor is what makes "never used AI" a BEHAVIOURAL claim: these
    contributors had dozens of PRs in which a marker could have appeared
    and none did — unlike low-activity authors, whose non-detection is
    mostly lack of opportunity (detection needs a marker inside a PR).

    metric: "submitted"/"merged" (kLOC per QUARTER) and "prs" (SUBMITTED
    PRs per quarter — authored, regardless of outcome; the floor counts
    the same quantity). series: "pre", "post", "ratio" — the ratio is each person's
    own post/pre, decile'd per contributor, never a ratio of deciles."""
    if pre not in ("Q4-2025", "Q1-2024"):
        raise ValueError(f"unknown pre quarter: {pre!r}")
    acc, cohort_of_login, _q, fleet = _author_months_and_cohorts()
    zero = [0.0, 0.0, 0, 0, 0, 0.0, 0.0]
    def q_amount(who, quarter, metric):
        rows = [acc[who].get(m) or zero for m in QUARTER_MONTHS[quarter]]
        if metric == "prs":
            return float(sum(r[3] for r in rows))
        return sum(r[5] if metric == "submitted" else r[0] + r[1]
                   for r in rows)

    insiders = set(cohort_of_login)
    ever = {w for w in insiders
            if any((acc[w].get(m) or zero)[2] > 0 for m in WINDOW_MONTHS)}
    panel = [w for w in insiders if w not in fleet
             and q_amount(w, pre, "prs") >= ACTIVE_FLOOR
             and q_amount(w, END_QUARTER, "prs") >= ACTIVE_FLOOR]

    def deciles(xs):
        xs = sorted(xs)
        if not xs:
            return [float("nan")] * 9
        return [xs[min(int(len(xs) * q / 100), len(xs) - 1)]
                for q in range(10, 100, 10)]

    out = {}
    for group, members in (("ever_ai", [w for w in panel if w in ever]),
                           ("never_ai", [w for w in panel if w not in ever])):
        for metric in ("submitted", "merged", "prs"):
            a = [q_amount(w, pre, metric) for w in members]
            b = [q_amount(w, END_QUARTER, metric) for w in members]
            out[(group, metric, "pre")] = deciles(a)
            out[(group, metric, "post")] = deciles(b)
            ratios = [y / x for x, y in zip(a, b) if x > 0]
            out[(group, metric, "ratio")] = deciles(ratios)
            out[(group, metric, "n")] = [float(len(members))] * 9
            # pre == 0 members have no change ratio; plots of the ratio
            # series must quote THIS sample, not the membership
            out[(group, metric, "n_ratio")] = [float(len(ratios))] * 9
    return out


PRODUCTIVE_MIN_QUARTER = 5   # submitted PRs in EVERY study quarter, and
#                              a mean of >=ACTIVE_FLOOR over all of them
_N_QUARTERS = ["zero", "one", "two", "three", "four", "five", "six"][len(PERIODS)]
INSIDER_POPULATIONS = [
    ("any", "period-active insiders (>=1 PR in the quarter)"),
    ("productive",
     f"productive panel (>={PRODUCTIVE_MIN_QUARTER} submitted PRs in every "
     f"quarter and a mean of >={ACTIVE_FLOOR}/quarter over all {_N_QUARTERS})"),
    ("panel", f"balanced panel (>=1 PR in all {_N_QUARTERS} quarters)"),
]
INSIDER_SLICES = [("all", "all"),
                  ("ever_ai", "ever used AI (detected)"),
                  ("never_ai", "never used AI (detected)")]
INSIDER_METRICS = [("submitted", "submitted kLOC / insider / quarter"),
                   ("merged", "merged (w8) kLOC / insider / quarter")]


def _median_ci(vals: list[float], draws: int, key: str) -> dict:
    """{n, median, lo, hi}: the median of `vals` with a seeded percentile
    bootstrap over persons (one stream per cell, like analyze.bootstrap_ci);
    CIs are NaN below two members."""
    import numpy as np
    from pipeline.analyze import _stream
    nan = float("nan")
    n = len(vals)
    if n == 0:
        return {"n": 0, "median": nan, "lo": nan, "hi": nan}
    arr = np.asarray(vals, dtype=float)
    med = float(np.median(arr))
    if n < 2:
        return {"n": n, "median": med, "lo": nan, "hi": nan}
    rng = np.random.default_rng(_stream(key).getrandbits(63))
    meds = np.empty(draws)
    for i in range(0, draws, 250):          # chunked: draws x n indices
        k = min(250, draws - i)
        meds[i:i + k] = np.median(arr[rng.integers(0, n, size=(k, n))],
                                  axis=1)
    lo, hi = np.percentile(meds, [2.5, 97.5])
    return {"n": n, "median": med, "lo": float(lo), "hi": float(hi)}


def _ratio_ci(vals: list[float], base: list[float], draws: int,
              key: str, paired: bool) -> dict:
    """{n, n_base, mult, lo, hi}: median(vals) / median(base) with a
    seeded percentile bootstrap. `paired`: `vals[i]` and `base[i]` are the
    same person (a fixed panel), so each draw resamples person indices
    ONCE and applies them to both quarters — a panel in which everyone
    doubles yields exactly 2x. Unpaired (membership differs between the
    quarters) resamples the two quarters independently. NaN where either
    median is undefined or the base is zero; CIs NaN below two members on
    either side."""
    import numpy as np
    from pipeline.analyze import _stream
    nan = float("nan")
    n, nb = len(vals), len(base)
    if paired and n != nb:
        raise ValueError(f"paired ratio needs aligned members: {n} vs {nb}")
    if n == 0 or nb == 0 or float(np.median(base)) == 0.0:
        return {"n": n, "n_base": nb, "mult": nan, "lo": nan, "hi": nan}
    v, b = np.asarray(vals, dtype=float), np.asarray(base, dtype=float)
    mult = float(np.median(v) / np.median(b))
    if n < 2 or nb < 2:
        return {"n": n, "n_base": nb, "mult": mult, "lo": nan, "hi": nan}
    rng = np.random.default_rng(_stream(key).getrandbits(63))
    ratios = np.empty(draws)
    for i in range(0, draws, 250):
        k = min(250, draws - i)
        iv = rng.integers(0, n, size=(k, n))
        ib = iv if paired else rng.integers(0, nb, size=(k, nb))
        ratios[i:i + k] = np.median(v[iv], axis=1) / np.median(b[ib], axis=1)
    lo, hi = np.percentile(ratios, [2.5, 97.5])
    return {"n": n, "n_base": nb, "mult": mult, "lo": float(lo),
            "hi": float(hi)}


def _insider_cells() -> dict[tuple, list[float]]:
    """(population, slice, metric, quarter) -> each member's kLOC that
    quarter — the per-PERSON values both insider figures summarize.

    Populations (fleet operators excluded from all three):
      any        — insiders with >=1 PR in the quarter (membership varies
                   by quarter: the typical active insider that quarter;
                   the only composition-inclusive series)
      panel      — insiders with >=1 PR in EVERY study quarter (a fixed
                   set: the same people throughout, hence survivor-
                   selected toward long-tenured maintainers)
      productive — panel members with >=PRODUCTIVE_MIN_QUARTER submitted
                   PRs in EVERY study quarter and a mean of >=ACTIVE_FLOOR
                   per quarter over ALL FOUR. Membership is decided once
                   and the baseline quarter counts like any other: a
                   per-quarter floor would re-select people on a quantity
                   correlated with the outcome each quarter and churn
                   those near the line (8, 12, 9 PRs), and a window-only
                   mean would admit people who ramped up during the
                   window and so overstate growth. The floor is what makes
                   never-AI a behavioural claim — dozens of PRs in which
                   a marker could have appeared, none did.
    Slices: all; ever_ai / never_ai by whether any AI-involved PR appeared
    in the window (Q4-2025..END_QUARTER — the baseline has no detectable
    channel), the split the decile studies use.
    Metrics: submitted kLOC (no censoring) and merged kLOC (w8 rule),
    pooled across every repo the person authors in.
    Insider = the Figure 3 core-author population (an insider-association
    PR in the frozen months)."""
    acc, cohort_of_login, _q, fleet = _author_months_and_cohorts()
    zero = [0.0, 0.0, 0, 0, 0, 0.0, 0.0]
    insiders = [w for w in cohort_of_login if w not in fleet]
    ever = {w for w in insiders
            if any((acc[w].get(m) or zero)[2] > 0 for m in WINDOW_MONTHS)}

    def rows(who, quarter):
        return [acc[who].get(m) or zero for m in QUARTER_MONTHS[quarter]]

    def prs(who, quarter):
        return sum(r[3] for r in rows(who, quarter))

    def kloc(who, quarter, metric):
        return sum(r[5] if metric == "submitted" else r[0] + r[1]
                   for r in rows(who, quarter))

    panel = [w for w in insiders if all(prs(w, q) > 0 for q in QUARTER_MONTHS)]
    productive = [w for w in panel
                  if all(prs(w, q) >= PRODUCTIVE_MIN_QUARTER
                         for q in QUARTER_MONTHS)
                  and sum(prs(w, q) for q in QUARTER_MONTHS)
                  / len(QUARTER_MONTHS) >= ACTIVE_FLOOR]

    def members(pop, quarter):
        if pop == "any":
            return [w for w in insiders if prs(w, quarter) > 0]
        return productive if pop == "productive" else panel

    out = {}
    for pop, _plabel in INSIDER_POPULATIONS:
        for quarter in QUARTER_MONTHS:
            base = members(pop, quarter)
            for sl, _slabel in INSIDER_SLICES:
                who = [w for w in base
                       if sl == "all" or (w in ever) == (sl == "ever_ai")]
                for metric, _mlabel in INSIDER_METRICS:
                    out[(pop, sl, metric, quarter)] = [
                        kloc(w, quarter, metric) for w in who]
    return out


def insider_medians(draws: int = 2000, cells: dict | None = None) -> dict:
    """(population, slice, metric, quarter) -> {n, median, lo, hi}: the
    MEDIAN insider author's kLOC per quarter over the _insider_cells
    populations — one number per person, no repo weighting and no
    two-stage aggregation, so "median" means the middle insider. `cells`
    lets a caller rendering several figures share one _insider_cells
    pass."""
    cells = _insider_cells() if cells is None else cells
    return {k: _median_ci(v, draws, key="insider_medians|" + "|".join(k))
            for k, v in cells.items()}


def insider_growth(draws: int = 2000, cells: dict | None = None) -> dict:
    """(population, slice, metric, quarter) -> {n, n_base, mult, lo, hi}:
    each series' median divided by ITS OWN Q1-2024 median, so every
    population and slice starts at 1.0 and the chart compares growth
    rather than levels. The baseline cell is 1.0 by construction (no
    interval); other cells carry the _ratio_ci bootstrap — PAIRED for the
    fixed panels (productive, panel: the same people in every quarter,
    in the same order in every cell) and independent for the
    period-active population, whose membership differs by quarter."""
    cells = _insider_cells() if cells is None else cells
    out = {}
    for (pop, sl, metric, quarter), vals in cells.items():
        base = cells[(pop, sl, metric, "Q1-2024")]
        if quarter == "Q1-2024":
            out[(pop, sl, metric, quarter)] = {
                "n": len(vals), "n_base": len(base),
                "mult": 1.0 if vals else float("nan"), "lo": 1.0, "hi": 1.0}
            continue
        out[(pop, sl, metric, quarter)] = _ratio_ci(
            vals, base, draws,
            key="insider_growth|" + "|".join((pop, sl, metric, quarter)),
            paired=pop != "any")
    return out


DECILE_GROUPS = [("all", "all contributors (non-fleet)"),
                 ("ever_ai", "ever used AI (detected)"),
                 ("never_ai", "never used AI (detected)"),
                 ("fleet", "fleet operators")]


def productivity_deciles(basis: str = "month") -> dict:
    """(group, metric, series) -> the 9 deciles p10..p90, over the
    BALANCED PANEL of contributors with >=1 PR in EVERY window month.

    Nobody enters or leaves mid-window, so a shift in these curves is the
    same people changing rather than the population changing. Groups are
    split by whether any AI evidence appeared in the window — "never used
    AI" means never DETECTABLY, and detection is a floor, so that group
    certainly contains undetected use, which biases against finding a gap.

    basis="month" compares the endpoint months (2025-10 vs 2026-09);
    basis="quarter" averages Oct-Dec against Jul-Sep per contributor
    first. Single months are dominated by volatility — the endpoint
    ratio spans p10 0.08x to p90 19.9x — so the quarterly basis is the
    one to read for trend.

    series: "pre", "post" (kLOC levels) and "ratio" (post/pre, computed
    PER CONTRIBUTOR then decile'd, never as a ratio of deciles)."""
    if basis not in ("month", "quarter"):
        raise ValueError(f"unknown basis: {basis!r} (month|quarter)")
    acc, cohort_of_login, _q, fleet = _author_months_and_cohorts()
    zero = [0.0, 0.0, 0, 0, 0, 0.0, 0.0]
    insiders = set(cohort_of_login)          # Figure 3 "core author" population
    pre_months = [WINDOW_MONTHS[0]] if basis == "month" else WINDOW_MONTHS[:3]
    post_months = [WINDOW_MONTHS[-1]] if basis == "month" else WINDOW_MONTHS[-3:]

    def amount(login, months, metric):
        rows = [acc[login].get(m) or zero for m in months]
        vals = [r[5] if metric == "submitted" else r[0] + r[1] for r in rows]
        return sum(vals) / len(vals)

    panel = [who for who in insiders
             if all((acc[who].get(m) or zero)[3] > 0 for m in WINDOW_MONTHS)]
    ever = {who for who in panel
            if any((acc[who].get(m) or zero)[2] > 0 for m in WINDOW_MONTHS)}
    members = {
        "all": [w for w in panel if w not in fleet],
        "ever_ai": [w for w in panel if w not in fleet and w in ever],
        "never_ai": [w for w in panel if w not in fleet and w not in ever],
        "fleet": [w for w in panel if w in fleet]}

    def deciles(xs):
        xs = sorted(xs)
        if not xs:
            return [float("nan")] * 9
        return [xs[min(int(len(xs) * q / 100), len(xs) - 1)]
                for q in range(10, 100, 10)]

    out = {}
    for group, logins in members.items():
        for metric in ("submitted", "merged"):
            pre = [amount(w, pre_months, metric) for w in logins]
            post = [amount(w, post_months, metric) for w in logins]
            ratio = [b / a for a, b in zip(pre, post) if a > 0]
            out[(group, metric, "pre")] = deciles(pre)
            out[(group, metric, "post")] = deciles(post)
            out[(group, metric, "ratio")] = deciles(ratio)
            out[(group, metric, "n")] = [float(len(logins))] * 9
            # pre == 0 members have no change ratio; plots of the ratio
            # series must quote THIS sample, not the membership
            out[(group, metric, "n_ratio")] = [float(len(ratio))] * 9
    return out


def event_by_adoption_month(max_off: int = 2, stat: str = "mean",
                            require_active: bool = True) -> dict:
    """Figure 4: per-author kLOC (six metrics: submitted/merged x
    total/AI/non-AI) at offsets [-2..+2] around first observed AI use,
    one BALANCED cohort per ADOPTION MONTH — exactly the months whose
    full window fits the data AND has passed w8 finalization at the
    AS_OF, so every plotted offset is a finalized calendar month (merged
    series final, nothing provisional). Non-fleet adopters only;
    inactive months count as zero volume. Within a cohort each offset
    maps to ONE calendar month.

    `require_active` (default) keeps only members who submitted >=1 PR in
    EVERY offset month, so each has a real pre-adoption baseline to move
    from. Without it the cohort is defined by first AI evidence alone,
    and 30-48% of members had no activity at t-2/t-1 while 0% can be
    inactive at t0 (AI evidence requires a PR) — zero-filled inactive
    months then make the step at adoption partly composition (authors
    appearing in the data) rather than the treatment being measured. Pass
    False only to quantify that difference.

    `stat` selects the per-offset statistic over cohort members, as for
    `adoption_monthly`: "mean" is the cohort total per member, "median"
    the TYPICAL adopter. Per-author volume is heavy-tailed, so the mean
    follows whoever the tail happens to be (METHODS §1d.4b). Medians are
    per METRIC and do not decompose — AI and non-AI will not sum to their
    total, because a different member sits at the middle of each.

    Returns {t0_month: {"n": int, "offsets": {e: {six metrics,
    "month": str}}}}."""
    if stat not in ("mean", "median"):
        raise ValueError(f"unknown stat: {stat!r} (mean|median)")
    mid = statistics.median if stat == "median" else \
        (lambda xs: sum(xs) / len(xs))
    acc, cohort_of_login, _q_of, _fleet = _author_months_and_cohorts()
    zero = [0.0, 0.0, 0, 0, 0, 0.0, 0.0]

    def metrics(row):
        return {"submitted": row[5], "sub_ai": row[6],
                "sub_nonai": row[5] - row[6],
                "merged": row[0] + row[1], "mrg_ai": row[0],
                "mrg_nonai": row[1]}

    by_t0: dict = defaultdict(list)
    for login, coh in cohort_of_login.items():
        if coh in ("never", "fleet"):    # fleet: 10-100x scale, Figure 5
            continue
        t0 = next((i for i, m in enumerate(WINDOW_MONTHS)
                   if acc[login].get(m, zero)[2] > 0), None)
        if t0 is None or not (max_off <= t0 < len(WINDOW_MONTHS) - max_off) \
                or not month_w8_mature(WINDOW_MONTHS[t0 + max_off]):
            continue
        if require_active and not all(
                (acc[login].get(WINDOW_MONTHS[t0 + e]) or zero)[3] > 0
                for e in range(-max_off, max_off + 1)):
            continue                     # no baseline to move from
        by_t0[t0].append(login)
    out = {}
    for t0, members in sorted(by_t0.items()):
        offsets = {}
        for e in range(-max_off, max_off + 1):
            mon = WINDOW_MONTHS[t0 + e]
            vals = [metrics(acc[login].get(mon) or zero)
                    for login in members]
            offsets[e] = {"month": mon,
                          **{k: mid([v[k] for v in vals])
                             for k in vals[0]}}
        out[WINDOW_MONTHS[t0]] = {"n": len(members), "offsets": offsets}
    return out


def adoption() -> None:
    rows = adoption_rows()
    print("merged (w8) kLOC per CORE author by fixed adoption cohort "
          "(pooled author-level means over quarter-active members; "
          "bootstrap 95% CI on total)")
    for coh, desc in ADOPTION_COHORTS:
        print(f"  {coh}: {desc}")
    print(f"{end_quarter_provisionality_note()}undetected AI counts as nonAI "
          f"(floors)")
    print(f"\n{'period':9}{'cohort':8}{'authors':>8}{'AI kLOC':>9}"
          f"{'nonAI kLOC':>11}{'total kLOC':>11}{'95% CI':>16}"
          f"{'median':>8}")
    for per in PERIODS:
        for coh, _ in ADOPTION_COHORTS:
            r = rows[(per, coh)]
            if r is None:
                print(f"{per:9}{coh:8}{'—':>8}")
                continue
            print(f"{per:9}{coh:8}{r['n']:>8}{r['ai']:>9.2f}"
                  f"{r['nonai']:>11.2f}{r['total']:>11.2f}"
                  f"   [{r['lo']:5.2f},{r['hi']:6.2f}]"
                  f"{r['median']:>8.2f}")


@functools.cache
def fleet_logins() -> set[str]:
    """ALL authors (insider or not) with >= FLEET_MIN merged PRs in some
    study quarter — the exclusion set for review-behavior figures 6-8 and
    the fleet slice in the Figure 3 companion (fleet pipelines distort
    review statistics the way they distort per-contributor means).
    Computed from the current cells via the same
    _author_months_and_cohorts pass that assigns the adoption cohorts, so
    every consumer shares one fleet definition; memoized per process
    (cache_clear() resets), no on-disk state."""
    *_rest, fleet = _author_months_and_cohorts()
    return fleet


def review_mix(by: str = "role", exclude_fleet: bool = True,
               fleet_slice: bool = False,
               granularity: str = "quarter",
               window: list[str] | None = None) -> dict:
    """Figure 6: review mix of MERGED PRs, insider vs external, per
    quarter — the substitution hypothesis (human review declining, AI/bot
    review rising). For each (period, slice in {ins, ext}): share of
    mature merged PRs (and of their capped LOC) in each approval channel
    (humanRev = reviewer!=author human review; botOnly = AI/CI bot review
    only; selfUnrev / otherUnrev = merged with no review at all).
    Mature-gated like all outcome metrics: the end quarter reflects PRs created
    early enough to close their w8 window (finalizes with AS_OF
    re-pulls). Pooled shares (repo-size weighted by construction).

    by="role": slices {ins, ext} (author association), profile 'author' —
    a Bot's NONE association must not pollute the external slice.
    by="ai": slices {ai, nonai} (PR-level AI involvement — the Figure 6
    alternative), profile 'all' + frame.ai_contrast_eligible per issue #2:
    agent-authored (layer-B) PRs belong in the ai slice, but non-AI bots
    and login-less authors must NOT enter the nonai comparison arm
    (2026-07-25 review); the ai slice is empty at the Q1-2024 baseline by
    construction.
    exclude_fleet (default): PRs authored by fleet operators are dropped.
    fleet_slice=True: fleet-authored PRs become their OWN slice ("fleet")
    instead of being dropped (Figure 3 companion).
    granularity="month": rows are keyed by calendar month over the
    baseline + window months instead of by quarter (the Figure 3
    companion; display-side callers gate to w8-final months). `window`
    overrides the frozen WINDOW_MONTHS (month_frame_kw).

    Returns {(period, slice): {n, loc, <ch>_pr, <ch>_loc ...}}."""
    fleet = fleet_logins() if (exclude_fleet or fleet_slice) else set()
    frame_kw = {} if granularity == "quarter" else month_frame_kw(window)
    agg: dict = defaultdict(lambda: defaultdict(float))
    for f in study_frame("all" if by == "ai" else "author", **frame_kw):
        if by == "ai" and not ai_contrast_eligible(f):
            continue          # bots/ghosts would swell the nonai arm
        is_fleet = f.author in fleet
        if is_fleet and not fleet_slice:
            continue
        ch = merged_channel(f.cls)
        if ch is None:
            continue                 # unmerged or w8-immature
        if is_fleet:
            sl = "fleet"
        else:
            sl = ("ai" if f.cls.ai_involved else "nonai") if by == "ai" \
                else ("ins" if f.cls.insider else "ext")
        d = agg[(f.period, sl)]
        d["n"] += 1
        d["loc"] += f.loc
        d[f"{ch}_pr"] += 1
        d[f"{ch}_loc"] += f.loc
    out = {}
    for key, d in agg.items():
        row = {"n": int(d["n"]), "loc": d["loc"]}
        for ch in ("humanRev", "botOnly", "selfUnrev", "otherUnrev"):
            row[f"{ch}_pr"] = d[f"{ch}_pr"] / d["n"] if d["n"] else 0.0
            row[f"{ch}_loc"] = d[f"{ch}_loc"] / d["loc"] if d["loc"] else 0.0
        out[key] = row
    return out


def review_mix_table() -> None:
    print("review mix of MERGED PRs (mature-gated, pooled, FLEET-OPERATOR "
          "authors excluded): PR share / LOC share per approval channel")
    print("humanRev = reviewer!=author human review; botOnly = AI/CI bot "
          "only; selfUnrev/otherUnrev = merged unreviewed")
    for by, slices in (("role", ("ins", "ext")), ("ai", ("ai", "nonai"))):
        rows = review_mix(by)
        print(f"\n--- sliced by {'author role' if by == 'role' else 'PR AI involvement'} ---")
        print(f"{'period':9}{'slice':6}{'merged':>8}{'humanRev':>16}"
              f"{'botOnly':>16}{'selfUnrev':>16}{'otherUnrev':>16}")
        for per in PERIODS:
            for sl in slices:
                r = rows.get((per, sl))
                if not r:
                    continue
                cells = "".join(
                    f"  {100 * r[ch + '_pr']:5.1f}/{100 * r[ch + '_loc']:5.1f}%"
                    for ch in ("humanRev", "botOnly", "selfUnrev",
                               "otherUnrev"))
                print(f"{per:9}{sl:6}{r['n']:>8}{cells}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--cut", choices=["decomposition", "persistent",
                                      "core", "channels", "aisplit",
                                      "adoption", "reviewmix"],
                    default="decomposition")
    a = ap.parse_args()
    {"decomposition": decomposition, "persistent": persistent,
     "core": core_loc, "channels": channels, "aisplit": ai_split,
     "adoption": adoption, "reviewmix": review_mix_table}[a.cut]()


if __name__ == "__main__":
    main()
