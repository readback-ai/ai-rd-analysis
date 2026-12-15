"""Regenerate the study on the clean population (pipeline.org_set).

Staged, resumable driver — every stage is checkpointed by the underlying
modules, so rerunning after interruption is safe and cheap.

  A. enum_strata      AI-topic repos of repo-scoped orgs -> strata_repos.tsv
  B. population repos full-org members' censused repos + strata repos
                      -> data/derived/population_repos.txt
  C. precount+census  fill cells for repos never censused (5 quarters)
  D. contributors     core-contributor weights for new repos
  E. convergence      recompute census-based evidence; re-run org_set; if
                      the population changed, LOOP back to A (bounded) so new
                      members are collected before reporting
  F. report           analyze + layers + slices written to
                      artifacts/report_generated.md, plus a census manifest

Run:  PYTHONPATH=src python scripts/regenerate.py
"""
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, "src")
from pipeline.org_set import DRV, population  # noqa: E402

ENV = None  # inherit


def run(mod: str, *args: str) -> None:
    r = subprocess.run([sys.executable, "-m", mod, *args])
    if r.returncode != 0:
        raise SystemExit(f"{mod} failed")


def stage_a() -> None:
    print("=== A: strata repo enumeration ===", flush=True)
    run("pipeline.enum_strata")


REPO_RE = __import__("re").compile(r"[\w.-]+/[\w.-]+")


def stage_b() -> Path:
    """Assemble the canonical repo manifest with validation: every entry is
    owner/repo-shaped, every org traces to population.tsv, and classification
    coverage (org_type) is complete (external review finding 5)."""
    print("=== B: population repo list ===", flush=True)
    full = set(population(scope="full"))
    scoped = set(population(scope="repo"))
    censused = (DRV / "fullorg_repos.txt").read_text().split()
    repos = {r for r in censused if r.split("/")[0] in full}
    n_full = len(repos)
    strata_done = set()
    for ln in (DRV / "strata_repos.tsv").read_text().splitlines():
        f = ln.split("\t")
        if len(f) == 3 and f[1] == "DONE":
            strata_done.add(f[0])
        elif len(f) == 3 and f[0] in scoped:
            repos.add(f[1])
    unfinished = scoped - strata_done
    if unfinished:
        raise SystemExit(f"strata enumeration missing DONE for: "
                         f"{sorted(unfinished)[:5]} — rerun pipeline.enum_strata")
    bad = [r for r in repos if not REPO_RE.fullmatch(r)]
    if bad:
        raise SystemExit(f"malformed repo entries: {bad[:5]}")
    orphans = {r.split("/")[0] for r in repos} - full - scoped
    if orphans:
        raise SystemExit(f"repos from orgs outside population.tsv: {sorted(orphans)[:5]}")
    types = {ln.split("\t")[0].lower()
             for ln in (Path("data/sources/org_type.tsv").read_text().splitlines())
             if ln.strip() and not ln.startswith("#")}
    untyped = {o for o in full | scoped if o.lower() not in types}
    if untyped:
        raise SystemExit(f"population orgs missing org_type rows: {sorted(untyped)[:5]}")
    out = DRV / "population_repos.txt"
    out.write_text("\n".join(sorted(repos)) + "\n")
    print(f"population repos: {len(repos)} ({n_full} full-org + "
          f"{len(repos) - n_full} strata-only)", flush=True)
    return out


def inaccessible() -> set[str]:
    p = DRV / "inaccessible_repos.txt"
    return set(p.read_text().split()) if p.exists() else set()


# Population evidence (METHODS §1 R4) is windowed to PR creation on or
# before this date. Quarters added to the activity frame after it extend
# the series; they do not change who is in the population.
POPULATION_CUTOFF = "2026-06-30"


def collection_periods() -> list[str]:
    """Period tokens covering every censused quarter, as collected."""
    from pipeline.analyze import CENSUSED_QUARTERS
    from pipeline.scan_orgs import collection_tokens
    return collection_tokens(CENSUSED_QUARTERS)


def stage_c(repos_file: Path) -> None:
    """Collect cells for the manifest MINUS documented-inaccessible repos —
    those stay in the population (coverage waives them) but must not be
    retried forever nor checkpointed as fake zero-PR observations."""
    print("=== C: precount + census gap fill ===", flush=True)
    skip = inaccessible()
    todo = [r for r in repos_file.read_text().split() if r not in skip]
    filtered = DRV / "population_repos_collectable.txt"
    filtered.write_text("\n".join(todo) + "\n")
    print(f"collecting {len(todo)} repos ({len(skip)} documented "
          f"inaccessible, waived)", flush=True)
    periods = collection_periods()
    run("pipeline.precount", "--repos", str(filtered), "--periods", *periods)
    run("pipeline.census", "--repos", str(filtered), "--periods", *periods)


def stage_d(repos_file: Path) -> None:
    """Window-scoped contributor weights (Q4-2025..Q3-2026 active core
    committers; pipeline.contributors). Fails nonzero on pull failures."""
    print("=== D: contributor weights (window-scoped) ===", flush=True)
    run("pipeline.contributors", "--repos", str(repos_file),
        "--out", str(DRV / "repo_contributors_window.csv"))


def census_evidence(cells) -> dict[str, list[int]]:
    """org -> [AI-evidence PRs, PRs] over the census quarters that end on
    or before POPULATION_CUTOFF (R4's census-derived evidence source)."""
    from pipeline.analyze import group_by_period
    from pipeline.detect import (MARKERS, pr_agent_author, pr_ai_tools,
                                 pr_branch_tool)
    from pipeline.scan_orgs import QUARTER_RANGES
    quarters = {q: r for q, r in QUARTER_RANGES.items()
                if r.split("..")[1] <= POPULATION_CUTOFF}
    ev: dict[str, list[int]] = {}
    for (repo, _), prs in group_by_period(cells, quarters).items():
        org = repo.split("/")[0].lower()
        e, t = ev.setdefault(org, [0, 0])
        for p in prs:
            t += 1
            if pr_ai_tools(p, MARKERS) or pr_agent_author(p) or pr_branch_tool(p):
                e += 1
        ev[org] = [e, t]
    return ev


def stage_e() -> bool:
    print("=== E: evidence convergence check ===", flush=True)
    from pipeline.analyze import load_cells
    ev = census_evidence(load_cells())
    json.dump(ev, (DRV / "census_org_evidence.json").open("w"))
    before = set(population())
    run("pipeline.org_set")
    after = set(population())
    if before != after:
        print(f"population changed on uniform evidence: "
              f"+{sorted(after - before)} -{sorted(before - after)} — "
              f"looping to collect new members", flush=True)
        return False
    print("population stable under uniform census evidence", flush=True)
    return True


def _index_cells() -> dict[str, list[tuple]]:
    """ONE pass over the census-v2 store: repo -> [(start, end)] spans of
    VALID cells. Every cell is validated through read_cell (full JSON parse)
    — a bracket-shaped but malformed file must not count as coverage
    (review P1 regression). This stays linear in the store (the earlier bug
    was ~8.5k repeated directory globs, not the per-cell parse); census
    writes cells atomically, so torn writes cannot exist as .json files."""
    from datetime import date

    from pipeline.ghx import cell_path, decode_cell_stem, read_cell
    store = cell_path("census-v2", "x", "y").parent
    index: dict[str, list[tuple]] = {}
    for f in store.glob("*.json"):
        parts = decode_cell_stem(f.stem)
        if len(parts) != 2 or read_cell(f, list) is None:
            continue
        try:
            a, b = (date.fromisoformat(x) for x in parts[1].split(".."))
        except ValueError:
            continue
        index.setdefault(parts[0], []).append((a, b))
    for spans in index.values():
        spans.sort()
    return index


def _quarter_covered(spans: list[tuple], rng: str) -> bool:
    """True iff the repo's valid-cell spans union to the full quarter with no
    gaps (a lone first sub-window from a failed run must not count)."""
    from datetime import date, timedelta
    q_start, q_end = (date.fromisoformat(x) for x in rng.split(".."))
    cursor = q_start
    for a, b in spans:                       # sorted by start
        if a > q_end or b < q_start:
            continue
        if max(a, q_start) > cursor:
            return False                     # gap
        cursor = max(cursor, min(b, q_end) + timedelta(days=1))
        if cursor > q_end:
            return True
    return cursor > q_end


def coverage_check(repos_file: Path) -> dict:
    """Cell coverage over the manifest; FAIL unless every repo-period has
    gap-free valid-cell coverage or its repo is documented inaccessible."""
    from pipeline.analyze import CENSUSED_QUARTERS
    from pipeline.scan_orgs import QUARTER_RANGES
    skip = inaccessible()
    repos = repos_file.read_text().split()
    index = _index_cells()
    missing = []
    covered = waived = 0
    for repo in repos:
        spans = index.get(repo, [])
        for per in CENSUSED_QUARTERS:
            if repo in skip:
                waived += 1
            elif _quarter_covered(spans, QUARTER_RANGES[per]):
                covered += 1
            else:
                missing.append((repo, per))
    total = len(repos) * len(CENSUSED_QUARTERS)
    if missing:
        raise SystemExit(f"census coverage incomplete: {len(missing)} "
                         f"repo-periods missing and not documented "
                         f"inaccessible, e.g. {missing[:5]}")
    from pipeline.partial_losses import partial_losses
    losses = {key: v for key, v in partial_losses().items()
              if key[0] in repos and key[1] in CENSUSED_QUARTERS}
    return {"repo_periods": total, "covered": covered, "waived": waived,
            "documented_inaccessible_repos": len(skip),
            "partial_loss_repo_periods": len(losses),
            "partial_loss_prs": sum(max(v["precount"] - v["retained"], 0)
                                    for v in losses.values())}


def stage_f(repos_file: Path) -> None:
    """Coverage-gate, then generate the canonical quarterly report via
    scripts/report.py (single source of the report layout), plus the hashed
    census manifest."""
    print("=== F: report artifact ===", flush=True)
    import hashlib
    coverage = coverage_check(repos_file)
    print(f"coverage: {coverage}", flush=True)
    sys.path.insert(0, "scripts")
    from report import generate
    generate("quarter", Path("artifacts/report_generated.md"), repos_file)
    manifest = {
        "population_repos": hashlib.sha256(
            repos_file.read_bytes()).hexdigest()[:16],
        "population": hashlib.sha256(
            (DRV / "population.tsv").read_bytes()).hexdigest()[:16],
        "repos": len(repos_file.read_text().split()),
        "coverage": coverage,
    }
    (DRV / "census_manifest.json").write_text(json.dumps(manifest, indent=1))
    print("wrote artifacts/report_generated.md + census_manifest.json",
          flush=True)


def backup_store() -> None:
    """Snapshot the data store before any stage can delete or overwrite a
    cell (scripts/backup_store.sh); a failed snapshot stops the run."""
    print("=== backup: data store snapshot ===", flush=True)
    r = subprocess.run(["scripts/backup_store.sh", "regenerate"])
    if r.returncode != 0:
        raise SystemExit("data store backup failed; nothing was regenerated")


if __name__ == "__main__":
    backup_store()
    for _round in range(3):            # fixed-point loop on the population
        stage_a()
        repos = stage_b()
        stage_c(repos)
        stage_d(repos)
        if stage_e():
            break
    else:
        raise SystemExit("population did not converge in 3 rounds")
    repos = stage_b()
    stage_f(repos)
    print("=== REGENERATION COMPLETE ===", flush=True)
