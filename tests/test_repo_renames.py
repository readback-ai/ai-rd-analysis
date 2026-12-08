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


def test_bug_date_search_uses_the_current_name(monkeypatch):
    """Finding: the Q3-2026 churn bug-date pull left every cell of the
    renamed repos MISSING — its issue search queried the population name."""
    from pipeline.studies import churn
    seen = []
    monkeypatch.setattr(churn, "_search_count",
                        lambda q: seen.append(q) or 0)
    assert churn.search_issue_days(OLD, RNG) == []
    assert seen and all(q.startswith(f"repo:{NEW} ") for q in seen)


def test_bug_count_pull_uses_the_current_name(monkeypatch):
    """Finding: the Q3-2026 churn bug-count pull queried renamed repos by
    their population name, which search answers with 422."""
    from pipeline.studies import churn
    cell = {"repo": OLD, "per": "Q3-2026", "rng": RNG}
    seen, frozen = [], []
    monkeypatch.setattr(churn, "bug_cells", lambda *a, **k: [cell])
    monkeypatch.setattr(churn, "_load_jsonl", lambda p: [])
    monkeypatch.setattr(churn, "reconcile",
                        lambda cells, rows, key, val: ({}, list(cells), 0))
    monkeypatch.setattr(churn, "bugs_fingerprint", lambda *a: "fp")
    monkeypatch.setattr(churn, "_stamp_denominators", lambda *a: None)
    monkeypatch.setattr(churn, "_freeze",
                        lambda data, mani, rows, fp, n: frozen.append(rows))
    monkeypatch.setattr(churn, "rest_count",
                        lambda q, **k: seen.append(q) or 4)
    monkeypatch.setattr(churn.time, "sleep", lambda s: None)
    churn.pull_bugs({}, {}, ["Q3-2026"], pace=0)
    assert seen == [f"repo:{NEW} is:issue label:{churn.BUG_LABEL} "
                    f"created:{RNG}"]
    assert frozen[-1][0]["repo"] == OLD and frozen[-1][0]["bugs"] == 4


def test_scoped_branch_count_uses_the_current_name(monkeypatch):
    """Finding: GraphQL search answers `repo:old/name` with issueCount 0
    and no error, so the Q3-2026 layer-C scan silently counted renamed
    in-scope repos as having no branch PRs."""
    from pipeline import branch_scan
    seen = []

    def fake(query, variables, path, expect):
        seen.append(query)
        return {"a0": {"issueCount": 5}}
    monkeypatch.setattr(branch_scan, "graphql_nodes", fake)
    assert branch_scan._scoped_cell_count([OLD], "claude/", RNG) == 5
    assert f"repo:{NEW} " in seen[0] and f"repo:{OLD} " not in seen[0]


def test_scoped_branch_sample_keeps_renamed_repo_prs(monkeypatch, tmp_path):
    """Finding: the scoped branch-PR sample queried renamed repos by their
    population name (GraphQL search silently returns nothing) and its
    in-scope filter compared the returned current name against population
    names, dropping the repo's PRs."""
    from pipeline import branch_scan, pull_prs
    import json
    monkeypatch.setattr(branch_scan, "load",
                        lambda p: {("ray-project", "Q3-2026", "claude/"): 1})
    monkeypatch.setitem(pull_prs.QUARTER_RANGES, "Q3-2026", RNG)
    seen = []

    def fake(query, variables, path, expect):
        seen.append(variables["q"])
        return [{"number": 9, "createdAt": "2026-07-02T00:00:00Z",
                 "repository": {"nameWithOwner": NEW}}]
    monkeypatch.setattr(pull_prs, "graphql_nodes", fake)
    monkeypatch.setattr(pull_prs.time, "sleep", lambda s: None)
    pull_prs.sample_branch_prs("claude/", tmp_path / "scan.tsv",
                               tmp_path / "out", ["Q3-2026"],
                               in_scope={"ray-project": {OLD}})
    assert seen and f"repo:{NEW}" in seen[0] and f"repo:{OLD}" not in seen[0]
    cell = json.loads((tmp_path / "out" / "ray-project__Q3-2026.json")
                      .read_text())
    assert [p["number"] for p in cell["prs"]] == [9]
    assert cell["prs"][0]["repository"]["nameWithOwner"] == OLD
