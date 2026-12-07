"""Population name -> current GitHub name for renamed or transferred repos.

A repo keeps its population name (the name it had when the population was
frozen) as its identity everywhere: cell keys, manifests, weights. GitHub's
search index does not follow renames — `repo:old/name` answers 422 — so
search queries go to the current name, listed in `repo_renames.tsv`
(tab-separated `population_name<TAB>current_name`, `#` comments). The
object API (GraphQL `repository`, REST `repos/`) follows renames itself and
needs no mapping.
"""
from __future__ import annotations

from pathlib import Path

RENAMES_FILE = Path("data/derived/repo_renames.tsv")
_cache: dict[str, str] | None = None


def renames() -> dict[str, str]:
    global _cache
    if _cache is None:
        out: dict[str, str] = {}
        if RENAMES_FILE.exists():
            for line in RENAMES_FILE.read_text().splitlines():
                if not line.strip() or line.startswith("#"):
                    continue
                old, new = line.split("\t")[:2]
                out[old.strip()] = new.strip()
        _cache = out
    return _cache


def search_name(repo: str) -> str:
    """The name GitHub search knows the repo by."""
    return renames().get(repo, repo)
