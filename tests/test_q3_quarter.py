"""Q3-2026 as the fifth study quarter: every study, figure and collector
follows the frame's last quarter rather than a hard-coded Q2-2026."""
import sys

import pytest

from pipeline import detect, frame
from pipeline.scan_orgs import QUARTER_RANGES

Q3_MONTHS = ["2026-07", "2026-08", "2026-09"]


def test_productivity_months_follow_the_frame():
    from pipeline.studies import productivity as p
    assert list(p.QUARTER_MONTHS) == frame.PERIODS
    assert p.QUARTER_MONTHS["Q3-2026"] == Q3_MONTHS
    assert p.BASELINE_MONTHS == ["2024-01", "2024-02", "2024-03"]
    assert p.WINDOW_MONTHS[0] == "2025-10" and p.WINDOW_MONTHS[-3:] == Q3_MONTHS
    assert len(p.WINDOW_MONTHS) == 12
    assert p.END_QUARTER == "Q3-2026"
    assert p.ACTIVITY_PERIODS[-1] == ("Q3-2026", "window end")


def _row(prs, ai=0, kloc=0.0):
    return [0.0, kloc, ai, prs, prs, kloc, 0.0]


def test_active_insider_endpoint_is_the_last_quarter(monkeypatch):
    """The post endpoint is Q3-2026's own months: an author over the floor
    in Q4-2025 and Q3-2026 but silent in Q2-2026 is in the panel, and one
    active only through Q2-2026 is not."""
    from pipeline.studies import productivity as p
    qm = p.QUARTER_MONTHS
    q3_only = {m: _row(4, 0, 1.0) for m in qm["Q4-2025"] + qm["Q3-2026"]}
    q2_only = {m: _row(4, 0, 1.0) for m in qm["Q4-2025"] + qm["Q2-2026"]}
    monkeypatch.setattr(p, "_author_months_and_cohorts",
                        lambda: ({"a": q3_only, "b": q2_only},
                                 {"a": "never", "b": "never"}, {}, set()))
    out = p.active_insider_deciles(pre="Q4-2025")
    assert out[("never_ai", "submitted", "n")][0] == 1.0
    assert out[("never_ai", "submitted", "post")][4] == pytest.approx(3.0)


def test_activity_deciles_window_end_is_q3(monkeypatch):
    from pipeline.studies import productivity as p
    months = {m: _row(3) for m in p.BASELINE_MONTHS + p.WINDOW_MONTHS}
    monkeypatch.setattr(p, "_author_months_and_cohorts",
                        lambda: ({"a": months}, {"a": "never"}, {}, set()))
    out = p.activity_deciles(balanced=True)
    assert ("Q3-2026", "never_ai", "prs", "n") in out
    assert ("Q2-2026", "never_ai", "prs", "n") not in out


def test_cohort_builder_maps_q3_months_to_q3():
    """Jul-Sep 2026 belong to Q3-2026 for cohort, fleet and insider
    assignment — they are frame months, not extension months."""
    from pipeline.studies import productivity as p
    q_of = p.month_to_quarter()
    assert all(q_of[m] == "Q3-2026" for m in Q3_MONTHS)
    assert set(q_of.values()) == set(frame.PERIODS)


def test_end_quarter_note_names_the_last_quarter(monkeypatch):
    from pipeline.studies import productivity as p
    monkeypatch.setattr(detect, "AS_OF", "2026-11-25T00:00:00Z")
    assert p.end_quarter_provisionality_note() == \
        "Q3-2026 w8-deflated for Aug/Sep PRs; "
    monkeypatch.setattr(detect, "AS_OF", "2026-11-26T00:00:00Z")
    assert p.end_quarter_provisionality_note() == ""


def test_study_period_lists_are_the_frame():
    from pipeline.studies import accountability, churn
    assert accountability.PERIODS == frame.PERIODS
    assert churn.PERIODS == frame.PERIODS
    assert churn.ADOPTION_PERIODS == frame.PERIODS[1:]


def test_window_month_lists_reach_september():
    from pipeline import analyze, figstyle
    from pipeline.studies import event_study
    assert analyze.FIGURE_WINDOW_END == "2026-09"
    assert figstyle.WINDOW[-3:] == Q3_MONTHS and len(figstyle.WINDOW) == 12
    assert event_study.WINDOW[-1] == "2026-09"


def test_collector_defaults_include_q3(monkeypatch):
    """The hydration and review-mode collectors default to the frame's
    adoption-era quarters, Q3-2026 included."""
    from pipeline import pull_prs
    from pipeline.studies import review_modes
    assert pull_prs.DEFAULT_PERIODS == frame.PERIODS[1:]
    assert review_modes.DEFAULT_PERIODS == frame.PERIODS[1:]


def test_q3_is_collected_as_months():
    from pipeline.scan_orgs import collection_tokens
    assert collection_tokens(["Q2-2026", "Q3-2026"]) == \
        ["Q2-2026", *Q3_MONTHS]


def test_census_direct_leaves_q3_to_month_cells():
    """Q3-2026 is month-shaped everywhere; the direct route must not write
    a quarter-shaped Q3 cell beside the month cells."""
    from pipeline import census_direct
    assert census_direct.direct_periods() == \
        ["Q1-2024", "Q4-2025", "Q1-2026", "Q2-2026", *Q3_MONTHS]


def _pair():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from pipeline import figstyle
    return figstyle.broken_pair(plt.figure(), "t", span="quarter")


def test_quarter_series_draws_every_window_quarter():
    """The quarter panel plotted x=[0, 1, 2] against y[1:], which raises
    once the frame has a fifth quarter."""
    from pipeline import figstyle
    axl, axr = _pair()
    figstyle.quarter_series(axl, axr, [1, 2, 3, 4, 5], color="k", label="x")
    assert list(axr.lines[-1].get_xdata()) == [0, 1, 2, 3]
    assert [t.get_text() for t in axr.get_xticklabels()] == \
        ["Q4-25", "Q1-26", "Q2-26", "Q3-26"]
    fig, axl, axr = figstyle.broken_axes("y")
    assert [t.get_text() for t in axr.get_xticklabels()] == \
        ["Q4-2025", "Q1-2026", "Q2-2026", "Q3-2026"]


def test_paper_table_series_draws_five_points():
    sys.path.insert(0, "scripts")
    import plot_paper_tables
    axl, axr = _pair()
    pts = [{"value": v, "lo": v - 1, "hi": v + 1} for v in (1, 2, 3, 4, 5)]
    plot_paper_tables.series(axl, axr, pts, "x", "k")
    assert list(axr.lines[-1].get_xdata()) == [0, 1, 2, 3]


def test_q3_range_is_the_frame_end():
    assert QUARTER_RANGES[frame.PERIODS[-1]].endswith(detect.CUTOFF[:10])
