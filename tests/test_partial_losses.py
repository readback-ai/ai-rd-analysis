"""Documented partial losses: Q2-2026 repo-periods whose PRs were deleted
on GitHub after collection and whose cached copies were lost at the
2026-12-08 regeneration. Their stored cells are final; the census must
neither fail them nor touch them, and the manifest must disclose them."""
import json
import sys

import pytest

from pipeline import census, ghx, partial_losses, precount
from pipeline.scan_orgs import QUARTER_RANGES

sys.path.insert(0, "scripts")
import regenerate  # noqa: E402

Q2 = QUARTER_RANGES["Q2-2026"]


@pytest.fixture(autouse=True)
def store(tmp_path, monkeypatch):
    monkeypatch.setenv("AIRD_DATA_DIR", str(tmp_path / "store"))
    f = tmp_path / "partial_losses.tsv"
    f.write_text("# repo\tperiod\tprecount\tretained\tnote\n"
                 "o/r\tQ2-2026\t40\t30\tdeleted upstream\n")
    monkeypatch.setattr(partial_losses, "PARTIAL_LOSSES_FILE", f)
    monkeypatch.setattr(partial_losses, "_cache", None)
    monkeypatch.setattr(census.time, "sleep", lambda s: None)
    from pipeline import census_direct
    monkeypatch.setattr(census_direct, "classify_searchability",
                        lambda repo: "searchable")
    monkeypatch.setattr(regenerate, "DRV", tmp_path / "derived")
    (tmp_path / "derived").mkdir()
    return tmp_path


def _no_network(monkeypatch):
    def boom(*a, **k):
        raise AssertionError("a documented partial loss must not be pulled")
    monkeypatch.setattr(census, "graphql_nodes", boom)
    monkeypatch.setattr(precount, "rest_count", boom)


def test_partial_loss_reports_stored_prs_without_pulling(monkeypatch, capsys):
    """Finding: 15 Q2-2026 repo-periods lost PRs (deleted on GitHub, cache
    lost at the 2026-12-08 regeneration) and failed every later census,
    blocking regeneration."""
    ghx.cell_path(census.STAGE, "o/r", "2026-04-01..2026-05-15").write_text(
        json.dumps([{"number": i} for i in range(20)]))
    ghx.cell_path(census.STAGE, "o/r", "2026-05-01..2026-06-30").write_text(
        json.dumps([{"number": i} for i in range(15, 30)]))
    ghx.cell_path("precount", "o/r", "Q2-2026").write_text(
        json.dumps({"total": 40}))
    _no_network(monkeypatch)
    assert census.census_repo_period("o/r", "Q2-2026", k=10) == 30
    assert "HEAL" not in capsys.readouterr().err


def test_undocumented_period_still_fails_its_deficit(monkeypatch):
    """Finding (same): the waiver covers only listed repo-periods."""
    ghx.cell_path(census.STAGE, "o/x", Q2).write_text(
        json.dumps([{"number": i} for i in range(30)]))
    ghx.cell_path("precount", "o/x", "Q2-2026").write_text(
        json.dumps({"total": 40}))
    monkeypatch.setattr(
        census, "graphql_nodes",
        lambda q, v, p, expect: {"nodes": [{"number": 1}],
                                 "pageInfo": {"hasNextPage": False}})
    assert census.census_repo_period("o/x", "Q2-2026", k=10) is None


def test_manifest_discloses_partial_losses(store):
    """Finding (same): the census manifest must report the documented
    losses alongside coverage."""
    for rng in ("2024-01-01..2024-03-31", "2025-10-01..2025-12-31",
                "2026-01-01..2026-03-31", Q2, "2026-07-01..2026-09-30"):
        ghx.cell_path("census-v2", "o/r", rng).write_text("[{}]")
    repos = store / "repos.txt"
    repos.write_text("o/r\n")
    cov = regenerate.coverage_check(repos)
    assert cov["covered"] == 5
    assert cov["partial_loss_repo_periods"] == 1
    assert cov["partial_loss_prs"] == 10
