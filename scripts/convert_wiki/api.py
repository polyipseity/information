"""MediaWiki API interaction for redirect resolution and image metadata.

Provides functions for batch-resolving Wikipedia redirects and fetching
image description metadata from Wikimedia Commons.
"""

import json
import warnings
from collections.abc import Iterable, Mapping, MutableMapping
from contextlib import suppress
from datetime import datetime, timezone
from os import PathLike

from aiohttp_retry.types import ClientType
from anyio import Path, to_thread
from bs4 import BeautifulSoup, Tag
from yarl import URL

from . import config as _cfg
from .converter import WikiHtmlConverter
from .types import _ApiResponse, _RedirectInfo, _RedirectStatus
from .utils import _get_image_filename, _unique_temp_name

"""Exported names from this module."""
__all__ = ()


def _collect_link_titles(html: Tag) -> set[str]:
    """Collect all link titles that need redirect resolution."""
    titles = set[str]()
    for a in html.find_all("a", title=True):
        if _is_citation_ui_anchor(a):
            continue
        classes = frozenset(a.get_attribute_list("class"))
        # Skip links that do not need (or cannot have) redirect resolution
        if {"mw-file-description", "mw-selflink"} & classes:
            continue
        if "extiw" in classes:
            continue
        if "new" in classes:
            continue
        title = str(a["title"])
        if not title:
            continue
        if title in _cfg._BAD_TITLES:
            continue
        if title in _cfg._CITATION_UI_TITLES:
            continue
        if any(title.startswith(prefix) for prefix in _cfg._PRESERVED_PAGE_PREFIXES):
            continue
        titles.add(title)
    return titles


def _is_citation_ui_anchor(anchor: Tag) -> bool:
    """Return whether *anchor* is Wikipedia citation jump-back UI."""
    if anchor.find_parent(class_="mw-cite-backlink") is not None:
        return True
    rel = str(anchor.get("rel", ""))
    if "mw:referencedBy" in rel:
        return True
    title = str(anchor.get("title", ""))
    return title in _cfg._CITATION_UI_TITLES


def _collect_image_filenames(html: Tag) -> set[str]:
    """Collect all media file titles from the HTML tree.

    Returns a set of ``File:XXX`` titles (e.g. ``File:Modernphysicsfields.svg``).
    Covers images (``<img>``), videos (``<video>``), and audio players
    (``<a class="mw-tmh-play">``) so every media embed is eligible for an
    ``image_metadata`` description.
    """
    filenames: set[str] = set()
    for img in html.find_all("img"):
        if filename := _get_image_filename(img):
            filenames.add(f"File:{filename}")
    for video in html.find_all("video"):
        if filename := _get_image_filename(video):
            filenames.add(f"File:{filename}")
    for audio in html.find_all("a", class_="mw-tmh-play"):
        if filename := _get_image_filename(audio):
            filenames.add(f"File:{filename}")
    return filenames


def _load_redirect_cache(
    cache_path: PathLike[str],
) -> dict[str, _RedirectInfo]:
    """Load the redirect cache, respecting TTL.

    Parameters
    ----------
    cache_path:
        Path to the cache JSON file.
    """
    try:
        with open(cache_path, "r", encoding="UTF-8") as f:
            data = json.load(f)
        if not isinstance(data, dict):
            return {}
        now = datetime.now(timezone.utc)
        unpacked: dict[str, _RedirectInfo] = {}
        for k, v in data.items():
            if not (isinstance(k, str) and isinstance(v, dict)):
                continue
            to = v.get("to", k)
            tofragment = v.get("tofragment", "")
            if not (isinstance(to, str) and isinstance(tofragment, str)):
                continue
            cached_at_str = str(v.get("cached_at", ""))
            try:
                cached_at = datetime.fromisoformat(cached_at_str)
            except ValueError:
                continue  # malformed/missing → skip
            # A hand-edited timestamp may lack an offset; read it as UTC so the
            # TTL comparison below cannot raise and drop the whole cache.
            if cached_at.tzinfo is None:
                cached_at = cached_at.replace(tzinfo=timezone.utc)
            if now - cached_at.astimezone(timezone.utc) > _cfg._CACHE_TTL:
                continue  # expired
            unpacked[k] = _RedirectInfo(
                to=to, tofragment=tofragment, cached_at=cached_at_str
            )
        return unpacked
    except (FileNotFoundError, json.JSONDecodeError, OSError):
        return {}


def _write_redirect_cache(
    path: PathLike[str], data: Mapping[str, Mapping[str, str]]
) -> None:
    """Encode *data* and write it to *path*; runs in a worker thread."""
    with open(path, "w", encoding="UTF-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


async def _save_redirect_cache(
    cache: MutableMapping[str, _RedirectInfo],
    cache_path: PathLike[str],
) -> None:
    """Atomically save the redirect cache.

    The encode and the write run in a worker thread, so a batch query in
    flight keeps progressing while the cache is written.

    Parameters
    ----------
    cache:
        Redirect info by page title.
    cache_path:
        Path to the cache JSON file.
    """
    data = {
        k: {
            "to": v.to,
            "tofragment": v.tofragment,
            "cached_at": v.cached_at or datetime.now(timezone.utc).isoformat(),
        }
        for k, v in cache.items()
    }
    resolved_path = Path(cache_path)
    tmp = resolved_path.with_name(_unique_temp_name(resolved_path.name))
    try:
        await to_thread.run_sync(_write_redirect_cache, tmp, data)
        await tmp.replace(resolved_path)
    except BaseException:
        with suppress(FileNotFoundError):
            await tmp.unlink()
        raise


async def _api_request(
    session: ClientType,
    params: dict[str, str | int],
    host: URL = _cfg._WIKI_HOST_URL,
) -> _ApiResponse:
    """Make a MediaWiki API request. Retry handled by RetryClient session.

    Raises
    ------
    ValueError:
        The transport reported HTTP 4xx/5xx, or the body carries an API
        ``error`` object (a 200 status does not mean the query succeeded).
    """
    url = URL.build(
        scheme=host.scheme,
        host=str(host.host),
        path="/w/api.php",
        query=params,
    )
    async with session.get(url) as req:
        if req.status >= 400:
            raise ValueError(f"API error: HTTP {req.status} for {url}")
        body = await req.json()
    if (error := body.get("error")) is not None:
        code = error.get("code")
        info = error.get("info")
        parts = [str(part) for part in (code, info) if part is not None]
        detail = ": ".join(parts)
        msg = f"API error: {detail}" if detail else "API error"
        raise ValueError(msg)
    return body


async def _resolve_redirects(
    session: ClientType,
    titles: set[str],
    cache: MutableMapping[str, _RedirectInfo],
    cache_path: PathLike[str],
) -> MutableMapping[str, _RedirectInfo]:
    """Resolve redirects for uncached titles via batched API queries.

    Results are merged into *cache*, keyed by the canonical title the API
    answers with, and persisted to disk atomically.  The returned mapping is
    keyed by the requested titles, so callers resolve the spelling they asked
    for.  A title the API does not answer stays uncached — the next run
    queries it again — and is counted in a single warning.

    Parameters
    ----------
    cache_path:
        Path to persist the updated cache.
    """
    uncached = titles - cache.keys()
    lookups = {title: cache[title] for title in titles if title in cache}
    if not uncached:
        return lookups

    titles_list = list(uncached)
    now_iso = datetime.now(timezone.utc).isoformat()
    unanswered: list[str] = []
    for i in range(0, len(titles_list), _cfg._API_MAX_TITLES_PER_REQUEST):
        batch = titles_list[i : i + _cfg._API_MAX_TITLES_PER_REQUEST]
        params: dict[str, str | int] = {
            "format": "json",
            "formatversion": 2,
            "action": "query",
            "titles": "|".join(batch),
            "redirects": "",
        }
        result = await _api_request(session, params)
        query_body = result.get("query") or {}
        normalized_map = {
            n["from"]: n["to"] for n in query_body.get("normalized") or []
        }
        redirects_by_from = {r["from"]: r for r in query_body.get("redirects") or []}
        pages_by_title = {p.get("title", ""): p for p in query_body.get("pages") or []}
        # Every ``redirects`` entry is an answer, including chain intermediates
        # that were not requested themselves.
        for from_title, entry in redirects_by_from.items():
            cache[from_title] = _RedirectInfo(
                to=entry.get("to", from_title),
                tofragment=entry.get("tofragment", ""),
                cached_at=now_iso,
            )
        for title in batch:
            canonical = normalized_map.get(title, title)
            if canonical in redirects_by_from:
                lookups[title] = cache[canonical]
            elif canonical in pages_by_title:
                info = _RedirectInfo(to=canonical, cached_at=now_iso)
                cache[canonical] = info
                lookups[title] = info
            else:
                # A truncated or partial response leaves the title unproven;
                # caching it as a non-redirect would hide that permanently.
                unanswered.append(title)
                continue
            if canonical != title:
                cache.pop(title, None)
    if unanswered:
        warnings.warn(
            "unanswered redirect titles "
            f"({len(unanswered)}): {sorted(unanswered)!r}; "
            "left uncached so the next run queries them again",
            UserWarning,
            stacklevel=2,
        )
    await _save_redirect_cache(cache, cache_path=cache_path)
    return lookups


def _resolve_chain_terminal(first_hop: str, redirect_from_to: Mapping[str, str]) -> str:
    """Return the terminal target of a redirect chain.

    Walks the ``redirects`` entries from *first_hop*, following each ``to``
    to the next ``from``, until reaching a title that is not itself a
    redirect source.  Returns *first_hop* when the chain cannot be extended
    (single-hop or an unresolved target).
    """
    seen = set[str]()
    current = first_hop
    while current in redirect_from_to and current not in seen:
        seen.add(current)
        current = redirect_from_to[current]
    return current


async def _fetch_redirect_status(
    session: ClientType,
    titles: Iterable[str],
) -> dict[str, _RedirectStatus]:
    """Probe the live redirect status of each title, bypassing the cache.

    This is cache-independent: it always queries the API (no TTL
    short-circuit) and neither reads nor writes the redirect cache.
    Results are keyed by the original (sent) title.

    Each sent title ``T`` is canonicalized via ``query.normalized`` before
    classification, because both ``redirects[].from`` and ``pages[].title``
    use the canonical (capitalized) form.  It is then classified as:

    - a redirect (entry present in ``query.redirects``) — ``to`` is the
      first hop and ``final_to`` is the chain terminal,
    - a full article (entry present in ``query.pages`` without
      ``missing``/``invalid``),
    - missing or invalid — a page entry explicitly marked ``missing`` or
      ``invalid``, conservatively reported as missing.

    Raises
    ------
    ValueError:
        The response carries no ``query`` object, or a requested title is
        absent from both ``redirects`` and ``pages`` despite a present
        ``query`` object.  A missing query or an omitted title is no answer
        (for example a truncated/partial response), not a confirmed missing
        page.  Raising avoids recording a false wiki fact and avoids
        reconcile/cache mutation on an unclassified title.
    """
    statuses: dict[str, _RedirectStatus] = {}
    titles_list = list(dict.fromkeys(titles))
    for i in range(0, len(titles_list), _cfg._API_MAX_TITLES_PER_REQUEST):
        batch = titles_list[i : i + _cfg._API_MAX_TITLES_PER_REQUEST]
        params: dict[str, str | int] = {
            "format": "json",
            "formatversion": 2,
            "action": "query",
            "titles": "|".join(batch),
            "redirects": "",
        }
        result = await _api_request(session, params)
        query_body = result.get("query")
        if query_body is None:
            msg = (
                "API error: no query object in the response for "
                f"{len(batch)} requested titles"
            )
            raise ValueError(msg)
        normalized_map = {
            n["from"]: n["to"] for n in query_body.get("normalized") or []
        }
        redirect_entries = {r["from"]: r for r in query_body.get("redirects") or []}
        redirect_from_to = {
            from_title: r.get("to", from_title)
            for from_title, r in redirect_entries.items()
        }
        pages_by_title = {p.get("title", ""): p for p in query_body.get("pages") or []}
        for title in batch:
            canonical = normalized_map.get(title, title)
            if canonical in redirect_from_to:
                entry = redirect_entries[canonical]
                first_hop = redirect_from_to[canonical]
                statuses[title] = _RedirectStatus(
                    to=first_hop,
                    tofragment=entry.get("tofragment", ""),
                    final_to=_resolve_chain_terminal(first_hop, redirect_from_to),
                )
                continue
            page = pages_by_title.get(canonical)
            if page is None:
                msg = (
                    "API error: no page or redirect entry for requested title "
                    f"{title!r} (canonical {canonical!r}) in a present query object"
                )
                raise ValueError(msg)
            if page.get("missing") or page.get("invalid"):
                statuses[title] = _RedirectStatus(to=title, missing=True)
            else:
                statuses[title] = _RedirectStatus(to=title)
    return statuses


async def _resolve_image_metadata(
    session: ClientType,
    filenames: set[str],
    *,
    names_map: Mapping[str, str] | None = None,
) -> dict[str, str]:
    """Fetch image description metadata from Wikimedia Commons API.

    Returns a mapping of ``File:XXX`` titles to their ``ImageDescription``
    text.  Files without descriptions or with API errors are omitted.
    """
    if not filenames:
        return {}

    result: dict[str, str] = {}
    titles_list = list(filenames)

    for i in range(0, len(titles_list), _cfg._API_MAX_TITLES_PER_REQUEST):
        batch = titles_list[i : i + _cfg._API_MAX_TITLES_PER_REQUEST]
        params: dict[str, str | int] = {
            "format": "json",
            "formatversion": 2,
            "action": "query",
            "prop": "imageinfo",
            "titles": "|".join(batch),
            "iiprop": "extmetadata",
        }
        api_result = await _api_request(session, params, host=_cfg._COMMONS_HOST_URL)

        if (query_body := api_result.get("query")) is None:
            continue

        for page in query_body.get("pages") or []:
            title = page.get("title", "")
            imageinfo = page.get("imageinfo") or []
            if not imageinfo:
                continue
            extmetadata = imageinfo[0].get("extmetadata") or {}
            description_obj = extmetadata.get("ImageDescription") or {}
            if description_value := description_obj.get("value", ""):
                # Commons API returns HTML — convert through the converter
                # pipeline to produce proper Markdown formatting.  Strip
                # ``title`` attributes from ``<a>`` tags first so the
                # converter treats them as external links (preserving the
                # original ``href`` URL) rather than resolving them as
                # internal Wikipedia interwiki links.
                fragment = BeautifulSoup(
                    f"<div>{description_value}</div>", "html.parser"
                )
                for a_tag in fragment.find_all("a"):
                    if a_tag.has_attr("title"):
                        del a_tag["title"]

                desc_converter = WikiHtmlConverter(names_map=names_map)
                desc = fragment.div
                if desc is not None:
                    converted = desc_converter.convert(
                        desc,
                        out_to_archive=set(),
                        redirect_map={},
                        refs=False,
                    )
                    result[title] = converted.strip()

    return result
