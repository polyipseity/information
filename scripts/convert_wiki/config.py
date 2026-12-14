"""Configuration constants for the Wikipedia HTML-to-Markdown converter.

This module contains all module-level constants, regex patterns, file paths,
and the filename-rename map loader.  Pure configuration with no conversion
logic.
"""

from collections.abc import Callable, Set
from datetime import timedelta
from logging import getLogger
from os import PathLike
from pathlib import Path as PathlibPath
from re import Pattern, compile
from string import punctuation, whitespace
from sys import version
from typing import override

import json5
from aiohttp_retry import JitterRetry
from yarl import URL

"""Exported names from this module."""
__all__ = ()

"User agent string for HTTP requests."
USER_AGENT = f"convert_wiki.py/∞ (polyipseity@gmail.com) Python/{version}"

# Wikipedia configuration
"Base URL for the English Wikipedia wiki host."
_WIKI_HOST_URL = URL.build(scheme="https", host="en.wikipedia.org")
"Base URL for Wikimedia Commons API."
_COMMONS_HOST_URL = URL.build(scheme="https", host="commons.wikimedia.org")
"Maximum concurrent HTTP requests per host."
_MAX_CONCURRENT_REQUESTS_PER_HOST = 2
"Set of page titles to ignore when converting links."
_BAD_TITLES: Set[str] = frozenset({"Edit this at Wikidata"})
"Citation UI anchor titles that must never become redirect cache entries."
_CITATION_UI_TITLES: Set[str] = frozenset({"Jump up"})
"Suffix appended to page titles that do not exist."
_PAGE_DOES_NOT_EXIST_SUFFIX = " (page does not exist)"
"Mapping of Wikipedia page prefixes to their external URL formats."
_PRESERVED_PAGE_PREFIXES = {
    "Category:": f"{_WIKI_HOST_URL}/wiki/Category:{{}}",
    "File:": f"{_WIKI_HOST_URL}/wiki/File:{{}}",
    "Help:": f"{_WIKI_HOST_URL}/wiki/Help:{{}}",
    "Portal:": f"{_WIKI_HOST_URL}/wiki/Portal:{{}}",
    "Special:": f"{_WIKI_HOST_URL}/wiki/Special:{{}}",
    "Talk:": f"{_WIKI_HOST_URL}/wiki/Talk:{{}}",
    "Template:": f"{_WIKI_HOST_URL}/wiki/Template:{{}}",
    "Template talk:": f"{_WIKI_HOST_URL}/wiki/Template%20talk:{{}}",
    "Wikipedia:": f"{_WIKI_HOST_URL}/wiki/Wikipedia:{{}}",
    "b:": "https://en.wikibooks.org/wiki/{}",
    "c:": "https://commons.wikimedia.org/wiki/{}",
    "commons:": "https://commons.wikimedia.org/wiki/{}",
    "d:": "https://www.wikidata.org/wiki/{}",
    "n:": "https://en.wikinews.org/wiki/{}",
    "oeis:": "https://oeis.org/{}",
    "planetmath:": "https://planetmath.org/alphabetical.html#{}",
    "q:": "https://en.wikiquote.org/wiki/{}",
    "s:": "https://en.wikisource.org/wiki/{}",
    "v:": "https://en.wikiversity.org/wiki/{}",
    "wikibooks:": "https://en.wikibooks.org/wiki/{}",
    "wikidata:": "https://www.wikidata.org/wiki/{}",
    "wikinvest:": "https://meta.wikimedia.org/wiki/Interwiki_map/discontinued?page={}",
    "wikiversity:": "https://en.wikiversity.org/wiki/{}",
    "wikt:": "https://en.wiktionary.org/wiki/{}",
    "wiktionary:": "https://en.wiktionary.org/wiki/{}",
}


# Markdown formatting constants
"Indentation string for nested Markdown lists."
_LIST_INDENT = "    "
"Marker comment inserted between adjacent text elements that would otherwise join into one word."
_MARKDOWN_SEPARATOR = "<!-- markdown separator -->"
"""Math sign that binds tightly to the emphasis it precedes.

The ASCII plus sign is punctuation every renderer agrees on, so
``_needs_marker`` returns False for it; yet ``+_i_`` reads as one term,
and an italic marker directly after the sign has to be separated from it
or the renderer reads the sign and the marker together as a word.  Hence
the fallback check in ``_needs_separator_before``.

The five non-ASCII math signs that used to be listed here -- MINUS SIGN
U+2212, PLUS-MINUS U+00B1, MINUS-OR-PLUS U+2213, MULTIPLICATION SIGN
U+00D7 and DIVISION SIGN U+00F7 -- need no listing any more.  All five
are Unicode general category ``Sm``, so the ``P``-only predicate in
``_needs_marker`` already counts them as word material and asks for a
separator on its own.
"""
_TIGHT_MATH_SIGN_CHARACTERS = "+"
"Characters considered as separators in Markdown formatting."
_MARKDOWN_SEPARATOR_CHARACTERS = (
    f"{punctuation}{whitespace}\xa0"
    "\u2212\u00b1\u2213\u00d7\u00f7\u00b7\u22c5\u2010\u2011\u2012\u2013\u2014\u2015"
    "\u27e8\u27e9\u2329\u232a"
).translate(
    {
        ord("/"): "",
        ord("_"): "",
    }
)
"""
Separator characters for math-delimiter spacing.  Same as
``_MARKDOWN_SEPARATOR_CHARACTERS`` except the straight apostrophe (U+0027) is
excluded: an apostrophe is a word-forming character (possessives,
contractions) that must NOT be treated as an already-present separator next
to a ``$`` delimiter, otherwise ``$a$'s`` fails to render.  The emphasis
path keeps using ``_MARKDOWN_SEPARATOR_CHARACTERS`` so ``word'italic'`` is
still not split.
"""
_MATH_SEPARATOR_CHARACTERS = _MARKDOWN_SEPARATOR_CHARACTERS.replace("'", "")
"Constant mapping table column alignment specifiers to string justification methods."
_JUSTIFY_MAP: dict[str, Callable[[str, int], str]] = {
    "---": str.ljust,  # No alignment specified (renderer default, typically left)
    ":--": str.ljust,  # Explicitly left-aligned
    "--:": str.rjust,  # Right-aligned
    ":-:": str.center,  # Center-aligned
}
"""
Semantic note:

- ``---`` and ``:--`` both use ``str.ljust`` because in GFM they render
  identically (left-aligned).  The distinction is semantic-only:
  ``---`` = "no alignment specified" (renderer chooses, typically left);
  ``:--`` = "explicitly left-aligned".  Do not confuse them or try to
  make ``---`` produce a different visual alignment.

- ``--:`` = right-aligned, ``:-:`` = center-aligned.
"""


# File paths
"Data directory for auxiliary data files (rename maps, caches, etc.)."
_DATA_DIRECTORY = PathlibPath(__file__).resolve(strict=True).parent.parent / "assets"
"Directory where converted Wikipedia Markdown notes are stored."
_CONVERTED_WIKI_DIRECTORY = (
    PathlibPath(__file__).resolve(strict=True).parent.parent.parent / "general"
)
"Subdirectory for language-specific Wikipedia notes (will be made dynamic in Phase 7)."
_CONVERTED_WIKI_LANGUAGE_DIRECTORY = _CONVERTED_WIKI_DIRECTORY / "eng"
"Directory where Wikimedia Commons media archives are stored."
_ARCHIVES_COMMONS_DIRECTORY = (
    PathlibPath(__file__).resolve(strict=True).parent.parent.parent
    / "archives"
    / "Wikimedia Commons"
)
"Index file for the Wikimedia Commons media archive."
_ARCHIVES_COMMONS_INDEX = _ARCHIVES_COMMONS_DIRECTORY / "index.md"

"Filename rename map loaded from JSONC."
_NAMES_MAP_NAME = "convert_wiki"
"Name used for the names map file (``{_NAMES_MAP_NAME}.name_map.jsonc``)."


def _load_names_map(name_map_path: PathLike[str] | None = None) -> dict[str, str]:
    """Load the filename rename map from the JSONC file.

    Parameters
    ----------
    name_map_path:
        Path to the name map JSONC file.
        Defaults to ``_DATA_DIRECTORY / \"{_NAMES_MAP_NAME}.name_map.jsonc\"``.
    """
    path = PathlibPath(
        name_map_path or _DATA_DIRECTORY / f"{_NAMES_MAP_NAME}.name_map.jsonc"
    )
    try:
        with open(path, "rt", encoding="UTF-8") as f:
            loaded = json5.load(f)
    except FileNotFoundError as err:
        msg = (
            f"name map not found ({_NAMES_MAP_NAME}.name_map.jsonc): {path}. "
            "Create it with `uv run -m scripts.convert_wiki --reprocess "
            "--mapping <title> <stem>` (or restore the file)."
        )
        raise RuntimeError(msg) from err
    except (ValueError, RecursionError) as err:
        msg = f"name map is not valid JSONC: {path}"
        raise RuntimeError(msg) from err
    if not isinstance(loaded, dict):
        msg = f"name map must contain a JSON object: {path}"
        raise TypeError(msg)
    return loaded


"""Assigned at module level: loaded from JSONC only."""
_NAMES_MAP = _load_names_map()

# Redirect cache & API configuration
"Path to the redirect resolution cache file."
_REDIRECT_CACHE_PATH = _DATA_DIRECTORY / f"{_NAMES_MAP_NAME}.redirect_cache.json"
"Maximum titles per batch when querying redirects."
_API_MAX_TITLES_PER_REQUEST = 50
"TTL for the redirect cache."
_CACHE_TTL = timedelta(days=1)

"Regex for escaping special Markdown characters."
_MARKDOWN_ESCAPE_REGEX: Pattern[str] = compile(r"[#$()*<>\\[\\\]_`|]")
"Regexes mapping Wikimedia upload URLs to archive filename and path formats."
_ARCHIVE_REGEXES = {
    compile(
        r"^https://(?:upload|thumb)\.wikimedia\.org/wikipedia/[^/]*/[0-9a-f]/[0-9a-f]{2}/([^/?]*)$"
    ): ("File:{}", "../../archives/Wikimedia Commons/{}"),
    compile(
        r"^https://(?:upload|thumb)\.wikimedia\.org/wikipedia/[^/]*/thumb/[0-9a-f]/[0-9a-f]{2}/([^/?#]*)/.*$"
    ): ("File:{}", "../../archives/Wikimedia Commons/{}"),
    compile(
        r"^https://(?:upload|thumb)\.wikimedia\.org/wikipedia/[^/]*/transcoded/[0-9a-f]/[0-9a-f]{2}/([^/?#]*)/.*$"
    ): ("File:{}", "../../archives/Wikimedia Commons/{}"),
    compile(r"^https://[^\.]*.?wikipedia.org/wiki/File:([^?#]*)$"): (
        "File:{}",
        "../../archives/Wikimedia Commons/{}",
    ),
    compile(r"^https://[^\.]*.?wikipedia.org/File:([^?#]*)$"): (
        "File:{}",
        "../../archives/Wikimedia Commons/{}",
    ),
}


class _WikimediaRetry(JitterRetry):
    """Exponential retry that reads the Retry-After header from 429 responses."""

    @override
    def get_timeout(self, attempt: int, response=None) -> float:
        """Return the retry timeout, respecting Retry-After headers on 429."""
        if response is not None and response.status == 429:
            retry_after = response.headers.get("Retry-After")
            if retry_after is not None:
                try:
                    return max(float(retry_after), self._start_timeout)
                except ValueError:
                    pass
        return super().get_timeout(attempt, response)


"Module-level logger."
_logger = getLogger(__name__)
