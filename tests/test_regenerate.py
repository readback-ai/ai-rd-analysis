"""Coverage gating in scripts/regenerate.py: waivers, gaps, corrupt cells."""
import sys

import pytest

sys.path.insert(0, "scripts")
import regenerate  # noqa: E402


@pytest.fixture(autouse=True)
def tmp_store(tmp_path, monkeypatch):
    monkeypatch.setenv("AIRD_DATA_DIR", str(tmp_path / "store"))
    monkeypatch.setattr(regenerate, "DRV", tmp_path / "derived")
    (tmp_path / "derived").mkdir()
    return tmp_path


def _cell(repo, rng, payload="[{}]"):
    from pipeline.ghx import cell_path
    p = cell_path("census-v2", repo, rng)
    p.write_text(payload)


def _manifest(tmp_path, repos):
    f = tmp_path / "repos.txt"
    f.write_text("\n".join(repos) + "\n")
    return f


Q2 = "2026-04-01..2026-06-30"
Q3 = "2026-07-01..2026-09-30"
Q3_MONTHS = ("2026-07-01..2026-07-31", "2026-08-01..2026-08-31",
             "2026-09-01..2026-09-30")


def test_full_quarter_cell_covers(tmp_path):
    for rng in ("2024-01-01..2024-03-31", "2025-10-01..2025-12-31",
                "2026-01-01..2026-03-31", Q2, Q3):
        _cell("o/r", rng)
    cov = regenerate.coverage_check(_manifest(tmp_path, ["o/r"]))
    assert cov["covered"] == 5 and cov["repo_periods"] == 5


def test_month_cells_cover_q3(tmp_path):
    """Q3-2026 is collected as three month cells by the monthly runbook;
    their gap-free union is the quarter's coverage."""
    for rng in ("2024-01-01..2024-03-31", "2025-10-01..2025-12-31",
                "2026-01-01..2026-03-31", Q2, *Q3_MONTHS):
        _cell("o/r", rng)
    assert regenerate.coverage_check(_manifest(tmp_path, ["o/r"]))["covered"] == 5
    for rng in ("2024-01-01..2024-03-31", "2025-10-01..2025-12-31",
                "2026-01-01..2026-03-31", Q2, *Q3_MONTHS[:2]):
        _cell("o/x", rng)
    with pytest.raises(SystemExit, match="coverage incomplete"):
        regenerate.coverage_check(_manifest(tmp_path, ["o/x"]))


def test_stage_c_collects_every_censused_quarter(tmp_path):
    """Q3-2026 was collected month by month (monthly runbook), so its
    cells are month-shaped: stage C must request those months — a
    quarter token finds no quarter-shaped cell and re-pulls the quarter."""
    calls = []
    regenerate_run = regenerate.run
    regenerate.run = lambda *a: calls.append(a)
    try:
        regenerate.stage_c(_manifest(tmp_path, ["o/r"]))
    finally:
        regenerate.run = regenerate_run
    assert [c[0] for c in calls] == ["pipeline.precount", "pipeline.census"]
    for mod, *args in calls:
        assert args[args.index("--periods") + 1:] == [
            "Q1-2024", "Q4-2025", "Q1-2026", "Q2-2026",
            "2026-07", "2026-08", "2026-09"], mod


def test_population_evidence_stops_at_population_cutoff():
    """The population is defined on evidence created on or before
    2026-06-30; quarters added to the activity frame after it extend the
    series without changing membership."""
    q2 = {"number": 1, "createdAt": "2026-05-01T00:00:00Z",
          "author": {"login": "claude[bot]", "__typename": "Bot"}}
    q3 = {"number": 2, "createdAt": "2026-08-01T00:00:00Z",
          "author": {"login": "claude[bot]", "__typename": "Bot"}}
    cells = {("o/r", Q2): [q2], ("o/r", "2026-08-01..2026-08-31"): [q3],
             ("o/r", Q3): [q3]}
    ev = regenerate.census_evidence(cells)
    assert ev == {"o": [1, 1]}


def test_partial_subwindow_does_not_cover(tmp_path):
    """A failed run's lone first sub-window must not count as coverage."""
    _cell("o/r", "2026-04-01..2026-04-09")
    with pytest.raises(SystemExit, match="coverage incomplete"):
        regenerate.coverage_check(_manifest(tmp_path, ["o/r"]))


def test_gapless_subwindows_cover_but_gappy_do_not(tmp_path):
    for rng in ("2024-01-01..2024-03-31", "2025-10-01..2025-12-31",
                "2026-01-01..2026-03-31"):
        _cell("o/r", rng)
    _cell("o/r", "2026-04-01..2026-05-15")
    _cell("o/r", "2026-05-16..2026-06-30")
    _cell("o/r", Q3)
    assert regenerate.coverage_check(_manifest(tmp_path, ["o/r"]))["covered"] == 5
    # now a repo with a hole in the middle of Q2
    _cell("o/x", "2026-04-01..2026-04-30")
    _cell("o/x", "2026-06-01..2026-06-30")
    with pytest.raises(SystemExit):
        regenerate.coverage_check(_manifest(tmp_path, ["o/x"]))


def test_corrupt_cell_is_not_coverage(tmp_path):
    _cell("o/r", Q2, payload='{"errors": [{"type": "RATE_LIMIT"}]}')
    with pytest.raises(SystemExit):
        regenerate.coverage_check(_manifest(tmp_path, ["o/r"]))


def test_bracketed_but_malformed_cell_is_not_coverage(tmp_path):
    """Review P1 regression repro: '[not valid json]' passed the structural
    head/tail proxy — coverage must validate the full JSON."""
    _cell("o/r", Q2, payload="[not valid json]")
    with pytest.raises(SystemExit):
        regenerate.coverage_check(_manifest(tmp_path, ["o/r"]))


def test_inaccessible_repos_waived_and_excluded_from_collection(tmp_path):
    (regenerate.DRV / "inaccessible_repos.txt").write_text("o/dead\n")
    cov = regenerate.coverage_check(_manifest(tmp_path, ["o/dead"]))
    assert cov["waived"] == 5 and cov["covered"] == 0
    calls = []
    regenerate_run = regenerate.run
    regenerate.run = lambda *a: calls.append(a)
    try:
        regenerate.stage_c(_manifest(tmp_path, ["o/dead", "o/alive"]))
    finally:
        regenerate.run = regenerate_run
    collectable = (regenerate.DRV / "population_repos_collectable.txt").read_text().split()
    assert collectable == ["o/alive"]


def test_monthly_update_previous_month():
    sys.path.insert(0, "scripts")
    from monthly_update import previous_month
    assert previous_month("2026-07") == "2026-06"
    assert previous_month("2026-01") == "2025-12"
