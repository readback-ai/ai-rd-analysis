"""House style for the paper figures — the single home for conventions
that were previously copied across the 11 scripts/plot_*.py files
(architecture review 2026-07-22, candidate 2).

Vocabulary (CONTEXT.md): the study window is the broken x-axis — the
Q1-2024 detector-validity baseline sits ~7 quarters before the continuous
Q4-2025..Q3-2026 window, so every time-series figure is a left/right
panel pair joined by axis-break marks. The end quarter's outcome metrics
are w8-provisional until its windows close under the AS_OF, marked by the
standard shaded band.

Importing this module selects the Agg backend; scripts use its `plt`.
"""
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from pipeline.analyze import CENSUSED_QUARTERS  # noqa: E402

# SVG element ids are salted per process unless the salt is pinned; with
# the timestamp suppressed in save(), that makes an SVG re-render of an
# unchanged figure byte-identical.
matplotlib.rcParams["svg.hashsalt"] = "ai-rd-analysis"

# monthly-figure x domains (fig5, A1): the Q1-2024 baseline months and the
# continuous Oct-2025..Sep-2026 window
BASELINE = ["2024-01", "2024-02", "2024-03"]
WINDOW = ["2025-10", "2025-11", "2025-12", "2026-01", "2026-02", "2026-03",
          "2026-04", "2026-05", "2026-06", "2026-07", "2026-08", "2026-09"]
# the quarter panel's right-hand quarters (the frame minus its baseline)
WINDOW_QUARTERS = CENSUSED_QUARTERS[1:]

# dark/light hue pairs for two-slice contrasts (dark = the highlighted
# slice: core / AI-involved / fleet)
PAIR_BLUE = ("#1f77b4", "#8ec1e8")
PAIR_ORANGE = ("#d95f02", "#fdbf6f")
PAIR_RED = ("#c11b1b", "#f79c9c")

# the six per-contributor LOC series shared by figures 2-comp/5/A1/A2:
# color = outcome (blue submitted, green merged), linestyle = AI split
# (solid total, dashed non-AI, dotted AI-involved)
LOC_SERIES = [
    ("submitted", "tab:blue", "-", "submitted total"),
    ("sub_nonai", "tab:blue", "--", "submitted non-AI"),
    ("sub_ai", "tab:blue", ":", "submitted AI-involved"),
    ("merged", "tab:green", "-", "merged total (w8)"),
    ("mrg_nonai", "tab:green", "--", "merged non-AI"),
    ("mrg_ai", "tab:green", ":", "merged AI-involved"),
]

_CHANNELS6 = [("humanRev", "human-reviewed", PAIR_BLUE),
              ("botOnly", "bot-only reviewed", PAIR_ORANGE),
              ("selfUnrev", "self-merged unreviewed", PAIR_RED)]


def paired_series6(dark, light):
    """The fig6 six-series list: {humanRev, botOnly, selfUnrev} x
    {dark, light} as (channel, slice_key, color, label) tuples. `dark` /
    `light` are (slice_key, slice_label) pairs — six SOLID lines in
    paired hues because a dashed-vs-solid split is invisible on the
    isolated Q1-2024 points."""
    return [(ch, key, color, f"{chlab} ({lab})")
            for ch, chlab, pair in _CHANNELS6
            for key, lab, color in ((dark[0], dark[1], pair[0]),
                                    (light[0], light[1], pair[1]))]


def break_kw(markersize=9):
    """Axis-break tick marks (the diagonal cut glyphs)."""
    return dict(marker=[(-1, -0.5), (1, 0.5)], markersize=markersize,
                linestyle="none", color="k", mec="k", mew=1, clip_on=False)


def _break_marks(axl, axr, markersize=9):
    kw = break_kw(markersize)
    for ax, x in ((axl, 1), (axr, 0)):
        ax.plot([x], [0], transform=ax.transAxes, **kw)
        ax.plot([x], [1], transform=ax.transAxes, **kw)


def broken_pair(subfig, title, span="quarter", window=None,
                month_marks=False):
    """Left/right broken-axis panel pair inside a subfigure, shared y.

    span="quarter": Q1-24 at x=0 on the left; Q4-25..Q2-26 at x=0..2 on
    the right (fig6/7/8).
    span="month": BASELINE months on the left; on the right the `window`
    month list (default WINDOW; the fig3 companion passes only its
    w8-final months) with labeled ticks at each quarter start and the last month (fig3
    companion, fig5, A1). month_marks=True labels EVERY plotted month
    on both panels instead (replacing the sparse tick set and the Q1-24
    baseline label)."""
    axl, axr = subfig.subplots(
        1, 2, sharey=True,
        gridspec_kw={"width_ratios": [1, 3], "wspace": 0.08})
    if span == "quarter":
        axl.set_xlim(-0.5, 0.5)
        axl.set_xticks([0], ["Q1-24"])
        axr.set_xlim(-0.4, len(WINDOW_QUARTERS) - 0.6)
        axr.set_xticks(range(len(WINDOW_QUARTERS)),
                       [q[:3] + q[-2:] for q in WINDOW_QUARTERS])
    elif span == "month":
        window = WINDOW if window is None else list(window)
        axl.set_xlim(-0.5, len(BASELINE) - 0.5)
        axr.set_xlim(-0.5, len(window) - 0.5)
        if month_marks:
            axl.set_xticks(range(len(BASELINE)),
                           [m[2:7] for m in BASELINE], fontsize=8)
            axr.set_xticks(range(len(window)),
                           [m[2:7] for m in window], fontsize=8)
        else:
            axl.set_xticks([1], ["Q1-24"])
            ticks = sorted(set(range(0, len(window), 3))
                           | {len(window) - 1})
            axr.set_xticks(ticks, [window[i][2:7] for i in ticks],
                           fontsize=8)
    else:
        raise ValueError(f"unknown span {span!r}")
    axl.spines.right.set_visible(False)
    axr.spines.left.set_visible(False)
    axr.tick_params(left=False)
    _break_marks(axl, axr)
    axl.set_title(title, fontsize=10, loc="left")
    return axl, axr


def broken_axes(ylabel: str):
    """Whole-figure broken-axis variant (paper figures 2/3): full-length
    quarter labels. Figures carry no caption — the paper supplies it in
    text, and artifacts/data/<figure>.csv carries the panel labels."""
    fig, (axl, axr) = plt.subplots(
        1, 2, sharey=True, figsize=(8, 4.5),
        gridspec_kw={"width_ratios": [1, 4], "wspace": 0.06})
    axl.set_xlim(-0.5, 0.5)
    axl.set_xticks([0], ["Q1-2024"])
    axr.set_xlim(-0.4, len(WINDOW_QUARTERS) - 0.6)
    axr.set_xticks(range(len(WINDOW_QUARTERS)), WINDOW_QUARTERS)
    axl.spines.right.set_visible(False)
    axr.spines.left.set_visible(False)
    axr.tick_params(left=False)
    _break_marks(axl, axr, markersize=12)
    axl.set_ylabel(ylabel)
    return fig, axl, axr


def quarter_series(axl, axr, y, color, label=None, ms=(4, 3), **kw):
    """Plot a frame-length series across a quarter broken_pair: the
    Q1-2024 point on the left panel (unlabeled), the window quarters on
    the right."""
    axl.plot([0], y[:1], marker="o", ms=ms[0], color=color, **kw)
    axr.plot(range(len(y) - 1), y[1:], marker="o", ms=ms[1], color=color,
             label=label, **kw)


def month_series(axl, axr, vals_baseline, vals_window, color, ls="-",
                 label=None):
    """Plot a monthly series across a month broken_pair: baseline values
    on the left panel (unlabeled), window values on the right — one x
    position per value, so it fits whatever window the pair was built
    with."""
    axl.plot(range(len(vals_baseline)), vals_baseline, marker="o", ms=2.5,
             ls=ls, color=color)
    axr.plot(range(len(vals_window)), vals_window, marker="o", ms=2.5,
             ls=ls, color=color, label=label)


def shade_span(ax, lo, hi, label=None):
    """The provisional-data band: w8 windows still open at the AS_OF, so
    merged outcomes there are floors until the re-pull."""
    return ax.axvspan(lo, hi, color="0.85", alpha=0.5, zorder=0,
                      label=label)


def shade_end_partial(axr, label=None):
    """End-quarter band on a quarter broken_pair right panel: the last
    quarter's slot, whose w8 windows close last.

    Returns None once the end quarter's windows have closed under the data
    stamp: a finalized quarter must stop being shaded and labelled
    provisional without editing every figure."""
    from pipeline import detect
    if detect.w8_closed(detect.CUTOFF):
        return None
    last = len(WINDOW_QUARTERS) - 1
    label = label or f"{WINDOW_QUARTERS[-1][:2]} partial (w8 windows open)"
    return shade_span(axr, last - 0.4, last + 0.4, label)


def shade_provisional(axr, window,
                      label="w8 windows open (merged provisional)"):
    """Band over the trailing `window` months whose w8 windows are still
    open at the AS_OF — the monthly analogue of shade_end_partial.
    Provisional months are a suffix of the window (maturity is monotone
    in time), so one span covers them.

    Returns None once every month has finalized under the data stamp: a
    matured month must stop being shaded and labelled provisional
    without editing every figure."""
    from pipeline.studies.productivity import month_w8_mature
    prov = [i for i, m in enumerate(window) if not month_w8_mature(m)]
    if not prov:
        return None
    return shade_span(axr, prov[0] - 0.5, prov[-1] + 0.5, label)


def window_of(table) -> list:
    """The month window a monthly figdata.Table was built over, from its
    own x_labels: renders re-derive the window instead of resolving it
    again, so --from-table replays a committed CSV faithfully regardless
    of the registry (or --through) at render time."""
    panel = table.panels()[0]
    series = table.series_in(panel)[0]
    return [r["x_label"] for r in table.points(panel, series)
            if r["x_label"] not in BASELINE]


def broken_axes_month(ylabel: str, window):
    """Whole-figure broken-axis variant on a MONTH domain (the monthly
    twins of paper figures 2/3): baseline months on the left, the given
    window months on the right, every month labeled. Width scales with
    the window so an extended axis doesn't crush the labels. Figures
    carry no caption — the paper supplies it in text."""
    width = max(8.0, 0.75 * len(window) + 3)
    fig, (axl, axr) = plt.subplots(
        1, 2, sharey=True, figsize=(width, 4.5),
        gridspec_kw={"width_ratios": [1, 4], "wspace": 0.06})
    axl.set_xlim(-0.5, len(BASELINE) - 0.5)
    axl.set_xticks(range(len(BASELINE)), [m[2:7] for m in BASELINE],
                   fontsize=8)
    axr.set_xlim(-0.5, len(window) - 0.5)
    axr.set_xticks(range(len(window)), [m[2:7] for m in window], fontsize=8)
    axl.spines.right.set_visible(False)
    axr.spines.left.set_visible(False)
    axr.tick_params(left=False)
    _break_marks(axl, axr, markersize=12)
    axl.set_ylabel(ylabel)
    return fig, axl, axr


def cell(rows, per, sl, key, scale=1):
    """Zero-denominator suppression, unified (candidate-2 divergence): an
    absent (period, slice) cell is undefined — never a plotted zero — and
    an AI-conditioned rate is undefined at the Q1-2024 baseline (the
    quarter or any of its months) even if a stray detector false positive
    creates a tiny cell (the guard plot_fig3_comp_audits.py had and the
    fig6 twins lacked)."""
    if sl == "ai" and (per == "Q1-2024" or per in BASELINE):
        return None
    v = rows.get((per, sl), {}).get(key)
    return None if v is None else scale * v


def save(fig, path, formats=("png",)):
    """House export: 200 dpi, tight bbox, provenance line on stdout.

    Every requested format is written from the SAME figure object, so a
    PNG and an SVG of one figure cost one render and cannot disagree."""
    stem = pathlib.Path(path).with_suffix("")
    for fmt in formats:
        out = stem.with_suffix(f".{fmt}")
        # SVG carries a dc:date of the moment it was written; drop it so
        # the file is a function of the figure alone
        kw = {"metadata": {"Date": None}} if fmt == "svg" else {}
        fig.savefig(out, dpi=200, bbox_inches="tight", **kw)
        print(f"wrote {out}")
