"""Renamed or transferred population repos: GitHub search does not follow
renames (`repo:old/name` answers 422), so the census, precount and the
searchability probe must query the repo's current name while every cell
stays keyed by the population name.

Finding: the Q3-2026 census failed for five repos renamed or transferred
after the Q2 collection (e.g. ray-project/kuberay ->
kuberay-project/kuberay); their search precounts cached 0 and the direct
fallback refused their >2,000-PR histories."""
import pytest

from pipeline import census, census_direct, precount, repo_names
from pipeline.ghx import cell_path

OLD, NEW = "ray-project/kuberay", "kuberay-project/kuberay"
RNG = "2026-07-01..2026-07-31"


@pytest.fixture(autouse=True)
def renames(tmp_path, monkeypatch):
    monkeypatch.setenv("AIRD_DATA_DIR", str(tmp_path / "store"))
    f = tmp_path / "repo_renames.tsv"
    f.write_text("# population_name\tcurrent_name\n"
                 f"{OLD}\t{NEW}\n")
    monkeypatch.setattr(repo_names, "RENAMES_FILE", f)
    monkeypatch.setattr(repo_names, "_cache", None)
    monkeypatch.setattr(census.time, "sleep", lambda s: None)
    monkeypatch.setattr(precount.time, "sleep", lambda s: None)


def test_search_name_maps_renamed_repos_only():
    assert repo_names.search_name(OLD) == NEW
    assert repo_names.search_name("openai/codex") == "openai/codex"


def test_pull_cell_searches_the_current_name_and_keys_the_old(monkeypatch):
    seen = []

    def fake(query, variables, path, expect):
        seen.append(variables["q"])
        return {"nodes": [{"number": 1}], "pageInfo": {"hasNextPage": False}}
    monkeypatch.setattr(census, "graphql_nodes", fake)
    nodes, cached = census.pull_cell(OLD, RNG)
    assert nodes == [{"number": 1}] and not cached
    assert seen and all(q.startswith(f"repo:{NEW} ") for q in seen)
    assert cell_path(census.STAGE, OLD, RNG).exists()


def test_precount_queries_use_the_current_name(monkeypatch):
    rest, gql = [], []
    monkeypatch.setattr(precount, "rest_count",
                        lambda q, **k: rest.append(q) or 7)
    assert precount.ensure_precount(OLD, "2026-07") == 7
    assert rest[-1].startswith(f"repo:{NEW} ")
    assert precount.get_precount(OLD, "2026-07") == 7

    def fake_gql(query, variables, path, expect):
        gql.append(query)
        return {"a0": {"issueCount": 3}}
    monkeypatch.setattr(precount, "graphql_nodes", fake_gql)
    assert precount.batch_counts([(OLD, "2026-08")]) == 1
    assert f"repo:{NEW} " in gql[-1] and f"repo:{OLD} " not in gql[-1]

    monkeypatch.setattr(precount, "rest_count",
                        lambda q, **k: rest.append(q) or 0)
    precount.write_precount(OLD, "2026-09", 0)
    precount.confirm_zero_precount(OLD, "2026-09")
    assert rest[-1].startswith(f"repo:{NEW} ")


def test_searchability_probe_uses_the_current_name(monkeypatch):
    seen = []
    monkeypatch.setattr(census_direct, "search_error",
                        lambda q: seen.append(q) or None)
    monkeypatch.setattr(census_direct, "_SEARCHABILITY", {})
    assert census_direct.classify_searchability(OLD) == "searchable"
    assert seen == [f"repo:{NEW} is:pr"]
