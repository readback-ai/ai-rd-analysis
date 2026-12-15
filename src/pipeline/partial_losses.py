"""Documented partial losses: repo-periods whose stored cells hold fewer
PRs than were collected, because the PRs were deleted on GitHub and the
store's copies of them are gone.

Such a repo-period can never again reach its recorded precount, so the
census treats its stored cells as final: it reports what they hold and
never re-pulls or heals the period (a re-pull could only lose more). The
PRs that survive keep counting; the loss is disclosed in
`partial_losses.tsv` and docs/METHODS.md.
"""
from __future__ import annotations

from pathlib import Path

PARTIAL_LOSSES_FILE = Path("data/derived/partial_losses.tsv")

_cache: dict[tuple[str, str], dict] | None = None


def partial_losses() -> dict[tuple[str, str], dict]:
    """(repo, period) -> {"precount": int, "retained": int}."""
    global _cache
    if _cache is None:
        out: dict[tuple[str, str], dict] = {}
        if PARTIAL_LOSSES_FILE.is_file():
            for ln in PARTIAL_LOSSES_FILE.read_text().splitlines():
                if not ln.strip() or ln.startswith("#"):
                    continue
                repo, period, precount, retained = ln.split("\t")[:4]
                out[(repo, period)] = {"precount": int(precount),
                                       "retained": int(retained)}
        _cache = out
    return _cache


def is_partial_loss(repo: str, period: str) -> bool:
    return (repo, period) in partial_losses()
