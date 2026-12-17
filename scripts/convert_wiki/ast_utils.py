"""Mistune AST utility functions for the convert_wiki pipeline.

Provides shared helpers for manipulating Markdown text via mistune's
AST representation, used by ``pipeline.py`` and any refactored modules
that replace fragile regex/string-based post-processing steps.

The core pattern shared by all functions:

1. Parse original Markdown *text* with ``_MISTUNE_PARSER`` to get an AST
   token list.
2. Walk/inspect the AST using helpers here to identify structural features
   (adjacent blockquotes, table dimensions, etc.).
3. Patch the *original text* directly — do not reconstruct from the AST
   (mistune's tokens carry no source-position metadata).

This is the same approach taken by ``md_postprocess._separate_block_math``.
"""

import re
from collections.abc import Callable, Generator, Iterable, Sequence
from typing import Any

import mistune
from mistune.plugins.math import math as _mistune_math
from mistune.plugins.math import math_in_list as _mistune_math_in_list
from mistune.plugins.math import math_in_quote as _mistune_math_in_quote
from mistune.plugins.table import table as _mistune_table

"""Exported names from this module."""
__all__ = (
    "_MISTUNE_PARSER",
    "_walk_tokens",
    "_find_top_level_adjacent",
    "_replace_pipes_outside_math",
    "_all_math_ranges",
    "_all_code_span_ranges",
    "_span_ranges",
    "_is_in_span",
    "_find_table_blocks",
    "_find_link_destination_ranges",
    "_collect_md_link_urls",
    "_split_block_math_range",
    "_parse_inline_link_destination",
)

# ---------------------------------------------------------------------------
# Shared parser
# ---------------------------------------------------------------------------

"""Mistune AST parser configured with math and table plugins.

Use via ``_MISTUNE_PARSER.parse(text: str) -> tuple[list[dict], Any]``.
The first return value is the top-level token list; the second is the
render state (kept for future extensibility but typically unused).
"""
_MISTUNE_PARSER: mistune.Markdown = mistune.create_markdown(
    renderer="ast",
    plugins=[
        _mistune_math,
        _mistune_math_in_list,
        _mistune_math_in_quote,
        _mistune_table,
    ],
)


def _walk_tokens(
    tokens: Iterable[dict[str, Any]],
    token_type: str | None = None,
    *,
    _depth: int = 0,
    _parents: tuple[dict[str, Any], ...] = (),
) -> Generator[tuple[dict[str, Any], int, tuple[dict[str, Any], ...]], None, None]:
    """Recursively yield ``(token, depth, parents)`` for each token.

    When *token_type* is given, only tokens whose ``type`` equals
    *token_type* are yielded.

    Parameters
    ----------
    tokens:
        An iterable of mistune AST dict tokens.
    token_type:
        Optional type filter (e.g. ``"block_quote"``, ``"table"``).
    _depth:
        Current recursion depth (internal, do not pass).
    _parents:
        Chain of ancestor tokens (internal, do not pass).

    Yields
    ------
    (token, depth, parents)
        *token* is the AST dict, *depth* is the nesting level (0 =
        top-level), and *parents* is the chain of ancestor tokens from
        outermost to innermost.
    """
    for token in tokens:
        if token_type is None or token["type"] == token_type:
            yield (token, _depth, _parents)
        children: list[dict[str, Any]] | None = token.get("children")
        if children is not None:
            yield from _walk_tokens(
                children,
                token_type,
                _depth=_depth + 1,
                _parents=_parents + (token,),
            )


# ---------------------------------------------------------------------------
# Adjacency detection
# ---------------------------------------------------------------------------


def _find_top_level_adjacent(
    tokens: Sequence[dict[str, Any]],
    token_type: str,
    *,
    ignore_types: frozenset[str] = frozenset({"blank_line"}),
) -> list[tuple[int, int]]:
    """Find indices of adjacent top-level *token_type* pairs.

    Two tokens of *token_type* are considered adjacent when there are no
    intervening tokens of any other type except those in *ignore_types*.

    Parameters
    ----------
    tokens:
        Top-level token list from mistune.
    token_type:
        Type to search for (e.g. ``"block_quote"``).
    ignore_types:
        Token types that may appear between adjacent pairs without
        breaking adjacency (default: only ``blank_line``).

    Returns
    -------
    list[tuple[int, int]]
        List of ``(first_index, second_index)`` pairs for consecutive
        adjacent groups.  For a group of N consecutive tokens, returns
        N-1 pairs covering all adjacent pairs in order.

    Examples
    --------
    >>> tokens = [
    ...     {"type": "block_quote"},
    ...     {"type": "blank_line"},
    ...     {"type": "block_quote"},
    ... ]
    >>> _find_top_level_adjacent(tokens, "block_quote")
    [(0, 2)]
    """
    # Collect indices of target tokens, then check there are only
    # ignore_types between them.
    target_indices: list[int] = []
    for i, tok in enumerate(tokens):
        if tok["type"] == token_type:
            target_indices.append(i)

    result: list[tuple[int, int]] = []
    for k in range(len(target_indices) - 1):
        first = target_indices[k]
        second = target_indices[k + 1]
        # Check everything between first+1 .. second-1 is ignore_types.
        _all_ignored = True
        for j in range(first + 1, second):
            if tokens[j]["type"] not in ignore_types:
                _all_ignored = False
                break
        if _all_ignored:
            result.append((first, second))

    return result


# ---------------------------------------------------------------------------
# Text patching
# ---------------------------------------------------------------------------


def _split_block_math_range(text: str, start: int, end: int) -> list[tuple[int, int]]:
    """Split one block-math range at any ``$$`` delimiter inside it.

    mistune reads ``$$a$$ | $$b$$`` on a single line as one block-math token,
    so the cell boundary between the two expressions falls inside the mapped
    range and ``table_markdown._smart_split_row`` would miss it.  Splitting
    the matched content on ``$$`` restores the real spans: the odd-indexed
    segments are math, the even-indexed ones are the text between them.
    """
    segments = text[start:end].split("$$")
    ranges: list[tuple[int, int]] = []
    offset = start
    for index, segment in enumerate(segments):
        if index % 2 == 0 and segment:
            ranges.append((offset, offset + len(segment)))
        offset += len(segment) + 2
    return ranges


def _span_ranges(
    text: str,
    token_types: frozenset[str],
    transform: Callable[[str, int, int], list[tuple[int, int]]] | None = None,
) -> list[tuple[int, int]]:
    """Return byte ranges of matching tokens in *text*.

    Parses *text* with ``_MISTUNE_PARSER``, walks the AST for tokens whose
    type is in *token_types*, and maps each token's raw text back to its byte
    position in *text*.  When *transform* is given, it receives ``(text,
    start, end)`` for each match and may split the mapped range; otherwise the
    mapped range is returned as-is.

    Returns an empty list if no matching tokens are found or parsing fails.
    """
    parse_result, _state = _MISTUNE_PARSER.parse(text)
    del _state
    if isinstance(parse_result, str):
        return []

    raws: list[str] = [
        token["raw"]
        for token, _depth, _parents in _walk_tokens(parse_result)
        if token.get("type") in token_types and token.get("raw") is not None
    ]
    if not raws:
        return []

    ranges: list[tuple[int, int]] = []
    pos = 0
    for raw in raws:
        found = text.find(raw, pos)
        if found >= 0:
            end = found + len(raw)
            if transform is None:
                ranges.append((found, end))
            else:
                ranges.extend(transform(text, found, end))
            pos = end
    return ranges


def _all_math_ranges(text: str) -> list[tuple[int, int]]:
    """Return byte ranges of all math spans (inline and block) in *text*.

    Parses *text* with ``_MISTUNE_PARSER``, walks the AST for
    ``inline_math`` and ``block_math`` tokens, and maps each token's
    raw text back to its byte position in *text*.  A block-math token that
    swallowed further ``$$`` delimiters is split back into its real spans.

    Returns an empty list if no math is found or parsing fails.
    """
    return _span_ranges(
        text, frozenset({"inline_math", "block_math"}), _split_block_math_range
    )


def _all_code_span_ranges(text: str) -> list[tuple[int, int]]:
    """Return byte ranges of all code span tokens in *text*.

    Parses *text* with ``_MISTUNE_PARSER`` and walks the AST for
    ``codespan`` tokens, mapping each to its byte position.

    Returns an empty list if no code spans are found or parsing fails.
    """
    return _span_ranges(text, frozenset({"codespan"}), None)


def _is_in_span(pos: int, ranges: list[tuple[int, int]]) -> bool:
    """Check if *pos* falls within any ``(start, end)`` range."""
    for start, end in ranges:
        if start <= pos < end:
            return True
    return False


def _replace_pipes_outside_math(text: str) -> str:
    """Replace ``|`` with ``&#124;`` outside math and with ``\\vert`` inside math.

    Uses mistune AST to correctly identify math boundaries, unlike the
    previous regex approach which could misidentify math in edge cases.
    """
    math_ranges = _all_math_ranges(text)
    if not math_ranges:
        return text.replace("\\|", "|").replace("|", "&#124;")

    # Build result by alternating non-math and math segments.
    parts: list[str] = []
    prev_end = 0
    for start, end in math_ranges:
        parts.append(text[prev_end:start].replace("\\|", "|").replace("|", "&#124;"))
        parts.append(re.sub(r"(?<!\\)\|", r"\\vert ", text[start:end]))
        prev_end = end
    parts.append(text[prev_end:].replace("\\|", "|").replace("|", "&#124;"))

    return "".join(parts)


def _find_table_blocks(text: str) -> list[tuple[int, int]]:
    """Return byte ranges of top-level pipe-table blocks in *text*.

    Scans contiguous ``|``-prefixed lines, skips fenced code blocks, and
    keeps blocks that mistune parses as a GFM table. Validation avoids
    false positives where pipes appear but mistune does not parse a table.
    """
    lines = text.split("\n")
    starts: list[int] = []
    pos = 0
    for line in lines:
        starts.append(pos)
        pos += len(line) + 1

    fenced: list[tuple[int, int]] = []
    fence_char = ""
    fence_len = 0
    fence_start = -1
    for i, line in enumerate(lines):
        stripped = line.lstrip(" ")
        if fence_start < 0:
            match = re.match(r"(`{3,}|~{3,})", stripped)
            if match:
                fence_char = match.group(1)[0]
                fence_len = len(match.group(1))
                fence_start = i
        else:
            close = re.match(
                rf"({re.escape(fence_char)}{{{fence_len},}})\s*$", stripped
            )
            if close:
                fenced.append((starts[fence_start], starts[i] + len(lines[i])))
                fence_start = -1
    if fence_start >= 0:
        fenced.append((starts[fence_start], len(text)))

    def in_fence(offset: int) -> bool:
        """Return True when *offset* falls inside a fenced code block."""
        return any(start <= offset < end for start, end in fenced)

    result: list[tuple[int, int]] = []
    i = 0
    while i < len(lines):
        if lines[i].startswith("|") and not in_fence(starts[i]):
            j = i
            while (
                j < len(lines) and lines[j].startswith("|") and not in_fence(starts[j])
            ):
                j += 1
            block = "\n".join(lines[i:j])
            parsed, _state = _MISTUNE_PARSER.parse(block)
            del _state
            if not isinstance(parsed, str) and any(
                token.get("type") == "table" for token in parsed
            ):
                result.append((starts[i], starts[j - 1] + len(lines[j - 1])))
            i = j
        else:
            i += 1
    return result


def _parse_inline_link_destination(text: str, start: int) -> tuple[str, int] | None:
    """Parse a markdown link destination starting at *start* (after ``](``).

    Returns ``(destination, end_index)`` where *end_index* is the position
    after the closing ``)``, or ``None`` when unterminated.
    """
    depth = 0
    index = start
    while index < len(text):
        char = text[index]
        if char == "(":
            depth += 1
        elif char == ")":
            if depth == 0:
                return text[start:index], index + 1
            depth -= 1
        index += 1
    return None


def _find_link_destination_ranges(text: str) -> list[tuple[int, int, str]]:
    """Return ``(dest_start, dest_end, destination)`` for each ``](...)`` link."""
    ranges: list[tuple[int, int, str]] = []
    search_from = 0
    while True:
        opener = text.find("](", search_from)
        if opener < 0:
            break
        dest_start = opener + 2
        parsed = _parse_inline_link_destination(text, dest_start)
        if parsed is None:
            break
        destination, end_index = parsed
        ranges.append((dest_start, end_index - 1, destination))
        search_from = end_index
    return ranges


def _collect_md_link_urls(parse_result: list[dict[str, Any]]) -> list[str]:
    """Collect markdown link URLs from a mistune AST in document order."""
    urls: list[str] = []
    for token, _depth, _parents in _walk_tokens(parse_result, "link"):
        attrs = token.get("attrs")
        if not isinstance(attrs, dict):
            continue
        url = attrs.get("url")
        if isinstance(url, str):
            urls.append(url)
    return urls
