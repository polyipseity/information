"""Redirect symlink reconciliation for the Wikipedia HTML-to-Markdown converter.

The ingestion path creates redirect symlinks from cached redirect data.
When Wikipedia redirects change (or pages become redirects/full articles),
those symlinks go stale.  This module reconciles the on-disk symlinks
against the live API state, without ever touching real files.
"""

from dataclasses import dataclass
from datetime import datetime, timezone
from os import PathLike

from aiohttp_retry.types import ClientType
from anyio import Path

from . import config as _cfg
from .api import _fetch_redirect_status, _load_redirect_cache, _save_redirect_cache
from .symlinks import _resolve_status_target_filename, _scan_redirect_symlinks
from .types import _RedirectInfo
from .utils import _create_redirect_symlinks, _remove_redirect_symlinks

"""Exported names from this module."""
__all__ = ()


@dataclass(frozen=True)
class _ReconcileReport:
    """Summary of a redirect reconciliation run.

    Every scanned title is counted in exactly one of *retargeted*, *failed*,
    *dangling*, *removed*, or *kept*.  ``failed`` means the symlink writer did
    not complete the retarget; a partial write is possible because two links
    are written.
    """

    scanned: int
    retargeted: int
    failed: int
    dangling: int
    removed: int
    kept: int
    changed: tuple[str, ...]


async def _resolves_to(symlink: Path, target: Path) -> bool:
    """Return whether *symlink* resolves to the same path as *target*.

    The link text may spell the target differently while naming the same
    file, so the paths are resolved before they are compared; comparing the
    text alone retargets such a link on every run.
    """
    return await symlink.resolve(strict=False) == await target.resolve(strict=False)


async def reconcile_redirect_symlinks(
    session: ClientType,
    *,
    wiki_dir: PathLike[str] | None = None,
    cache_path: PathLike[str] | None = None,
    dry_run: bool = False,
) -> _ReconcileReport:
    """Reconcile redirect symlinks in a converted wiki against the live API.

    Scans every language subdirectory of *wiki_dir* for ``*.md`` symlinks,
    probes the current status of each title (bypassing the cache), then:

    - explicit missing/invalid probe results are kept (conservative) and their
      cache entries are left as they were, because the page may return
      (partial omissions now raise earlier in the API probe),
    - titles that became full articles have their symlinks removed,
    - stale redirects are retargeted to their current target, preferring
      the final target of a redirect chain when the first hop is not
      ingested locally,
    - a redirect whose target is not on disk is skipped and counted in
      ``dangling``, since a link to nothing is worse than a stale link,
    - a retarget the symlink writer did not complete is counted in ``failed``
      instead of being reported as done; a partial write is possible because
      two links are written.

    The redirect cache is refreshed for every title the API classified so
    that subsequent ingestion stays consistent with the reconciled symlinks.
    With *dry_run*, nothing is written (no symlink changes, no cache write)
    and the report describes what would happen.

    Parameters
    ----------
    session:
        aiohttp session for API requests.
    wiki_dir:
        Converted wiki root (defaults to ``_CONVERTED_WIKI_DIRECTORY``).
    cache_path:
        Redirect cache file (defaults to ``_REDIRECT_CACHE_PATH``).
    dry_run:
        If true, report only; do not modify symlinks or the cache.
    """
    wiki_dir_path = Path(
        wiki_dir if wiki_dir is not None else _cfg._CONVERTED_WIKI_DIRECTORY
    )
    resolved_cache_path = (
        cache_path if cache_path is not None else _cfg._REDIRECT_CACHE_PATH
    )
    found = await _scan_redirect_symlinks(wiki_dir_path)
    statuses = await _fetch_redirect_status(session, [t for t, _, _ in found])
    cache = _load_redirect_cache(resolved_cache_path)
    now_iso = datetime.now(timezone.utc).isoformat()
    scanned = 0
    retargeted = 0
    failed = 0
    dangling = 0
    removed = 0
    kept = 0
    changed: list[str] = []
    for title, lang_dir, symlink in found:
        scanned += 1
        status = statuses[title]
        if status.missing:
            # Explicit missing/invalid probe result — keep (page may return).
            # The cache is left as it was: recording the title as a
            # non-redirect would let the next reprocess plan delete the
            # symlink kept here.
            kept += 1
            continue
        if status.to == title:
            # Now a full article — remove the redirect symlinks.
            removed += 1
            changed.append(title)
            if not dry_run:
                await _remove_redirect_symlinks(wiki_dir_path, lang_dir, title)
            cache[title] = _RedirectInfo(to=title, cached_at=now_iso)
            continue
        target = await _resolve_status_target_filename(
            lang_dir=lang_dir,
            status=status,
            names_map=_cfg._NAMES_MAP,
        )
        target_path = lang_dir / target
        if await _resolves_to(symlink, target_path):
            kept += 1
        elif not await target_path.exists():
            # The converted target is not on disk: a link is not written to
            # nothing.  The converter cannot apply this rule, because a later
            # page of the same batch may create the target.
            dangling += 1
            continue
        elif not dry_run and not await _create_redirect_symlinks(
            wiki_dir_path,
            lang_dir,
            title,
            target.removesuffix(".md"),
        ):
            failed += 1
        else:
            retargeted += 1
            changed.append(title)
        cache[title] = _RedirectInfo(
            to=status.to, tofragment=status.tofragment, cached_at=now_iso
        )
    if not dry_run:
        await _save_redirect_cache(cache, cache_path=resolved_cache_path)
    return _ReconcileReport(
        scanned=scanned,
        retargeted=retargeted,
        failed=failed,
        dangling=dangling,
        removed=removed,
        kept=kept,
        changed=tuple(changed),
    )
