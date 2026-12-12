"""Shared constants and template configuration for convert_wiki.

Single source of truth for constants previously duplicated across
converter.py, pipeline.py, and table.py. Template class sets are
loaded from JSONC on first access.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path as PathlibPath
from re import Pattern
from typing import Any

import json5

"""Exported names from this module."""
__all__ = ()

"""Path to the JSONC template configuration file."""
_TEMPLATE_CONFIG_PATH = (
    PathlibPath(__file__).resolve(strict=True).parent.parent
    / "assets"
    / "convert_wiki.templates.jsonc"
)


def _load_template_config(
    path: PathlibPath | None = None,
) -> dict[str, Any]:
    """Load and return the template configuration from JSONC."""
    resolved = path or _TEMPLATE_CONFIG_PATH
    with open(resolved, "rt", encoding="UTF-8") as f:
        return json5.load(f)


"""Parsed template configuration loaded from JSONC."""
_config: dict[str, Any] = _load_template_config()

# --- Display math containers (previously in converter.py and pipeline.py) ---

"""HTML tags whose children may contain display math."""
_DISPLAY_MATH_CONTAINERS: frozenset[str] = frozenset(_config["display_math_containers"])

# --- Table formatting regexes (previously duplicated in table.py) ---

"""Regex matching Markdown table separator cells."""
_SEPARATOR_CELL_RE: Pattern[str] = re.compile(r":?-+:?")
"""Matches a leading blockquote prefix (one or more ``>`` markers, each followed by whitespace)."""
_BLOCKQUOTE_PREFIX_RE: Pattern[str] = re.compile(r"^(>\s+)+")
"""Collapse consecutive newlines into at most two."""
_CONSECUTIVE_NEWLINES_REGEX: Pattern[str] = re.compile(r"\n\n+")
"""Replace leading whitespace with non-breaking spaces."""
_CONSECUTIVE_LEADING_WHITESPACES_REGEX: Pattern[str] = re.compile(
    r"(?:^|\n)([ \t]+)", re.MULTILINE
)

# --- Template class sets (previously in converter.py) ---

"""CSS classes that render as boxed/bordered blocks."""
_BOXED_CLASSES: frozenset[str] = frozenset(_config["boxed_classes"])
"""Box-like classes whose content renders as a blockquote (excludes equation-box)."""
_BLOCKQUOTE_CLASSES: frozenset[str] = frozenset(
    c for c in _config["boxed_classes"] if c != "equation-box"
)
"""CSS classes whose content should not be reformatted."""
_OPAQUE_SPAN_CLASSES: frozenset[str] = _BOXED_CLASSES | frozenset(
    _config["opaque_span_classes_extra"]
)
"""HTML tags for embedded media (audio, video)."""
_MEDIA_TAGS: frozenset[str] = frozenset(_config["media_tags"])
"""Self-closing HTML tags that have no children."""
_ATOMIC_TAGS: frozenset[str] = frozenset(_config["atomic_tags"])
"""Block-level HTML tags that prevent inline-only classification."""
_BLOCK_TAGS: frozenset[str] = frozenset(_config["block_tags"])

# --- Display math environments (previously in converter.py) ---

"""LaTeX environment names that render as display math."""
_DISPLAY_MATH_ENVIRONMENTS: tuple[str, ...] = tuple(
    _config["display_math_environments"]
)

# --- Inline list classes (previously hardcoded "portalbox") ---

"""CSS classes that produce inline list rendering."""
_INLINE_LIST_CLASSES: frozenset[str] = frozenset(
    _config.get("inline_list_classes", ["portalbox"])
)


# --- Table blockquote specs (previously hardcoded navbox spec in table.py) ---

"""Cell element strategies a blockquote title may use."""
_CELL_ELEMENT_STRATEGIES = frozenset({"cell", "first_link", "styled_div"})


@dataclass(frozen=True)
class CellSelector:
    """Which row holds one blockquote part, and how to read it."""

    row: int
    row_classes: frozenset[str] = frozenset()
    element: str = "cell"
    style_contains: tuple[str, ...] = ()


@dataclass(frozen=True)
class ColumnSplit:
    """Column indices for a blockquote that splits into two tables."""

    first_indices: tuple[int, ...]
    second_indices: tuple[int, ...]


@dataclass(frozen=True)
class TableBlockquoteSpec:
    """One table shape that renders as a blockquote holding its inner table."""

    name: str
    trigger_classes: frozenset[str]
    required_tr_count: int
    title: CellSelector
    navbar: CellSelector
    content: CellSelector
    min_inner_table_rows: int
    split: ColumnSplit | None


def _load_cell_selector(data: dict[str, Any]) -> CellSelector:
    """Parse one blockquote part selector."""
    element = data.get("element", "cell")
    if element not in _CELL_ELEMENT_STRATEGIES:
        msg = f"unknown cell element strategy: {element!r}"
        raise ValueError(msg)
    return CellSelector(
        row=data["row"],
        row_classes=frozenset(data.get("row_classes", ())),
        element=element,
        style_contains=tuple(data.get("style_contains", ())),
    )


def _load_table_blockquote_specs(
    config: dict[str, Any],
) -> tuple[TableBlockquoteSpec, ...]:
    """Parse the table shapes that render as blockquotes."""
    specs: list[TableBlockquoteSpec] = []
    for item in config["table_blockquotes"]:
        split_data = item.get("split")
        specs.append(
            TableBlockquoteSpec(
                name=item["name"],
                trigger_classes=frozenset(item["trigger_classes"]),
                required_tr_count=item["required_tr_count"],
                title=_load_cell_selector(item["title"]),
                navbar=_load_cell_selector(item["navbar"]),
                content=_load_cell_selector(item["content"]),
                min_inner_table_rows=item["min_inner_table_rows"],
                split=(
                    ColumnSplit(
                        first_indices=tuple(split_data["first_indices"]),
                        second_indices=tuple(split_data["second_indices"]),
                    )
                    if split_data
                    else None
                ),
            )
        )
    return tuple(specs)


"""Table shapes that render as a blockquote holding their inner table."""
_TABLE_BLOCKQUOTE_SPECS: tuple[TableBlockquoteSpec, ...] = _load_table_blockquote_specs(
    _config
)


@dataclass(frozen=True)
class _CompatNavboxSpec:
    """Compatibility view of the navbox blockquote spec for table.py.

    Task 2 removes this once table.py consumes ``_TABLE_BLOCKQUOTE_SPECS``.
    """

    linear_indices: tuple[int, ...]
    angular_indices: tuple[int, ...]
    min_inner_table_rows: int
    required_outer_classes: frozenset[str]
    required_tr_count: int


_navbox_blockquote_spec = next(
    spec for spec in _TABLE_BLOCKQUOTE_SPECS if spec.name == "navbox"
)
"""Specification for Wikimedia navbox table layout (compatibility shim)."""
_NAVBOX_SPEC = _CompatNavboxSpec(
    linear_indices=(
        _navbox_blockquote_spec.split.first_indices
        if _navbox_blockquote_spec.split
        else ()
    ),
    angular_indices=(
        _navbox_blockquote_spec.split.second_indices
        if _navbox_blockquote_spec.split
        else ()
    ),
    min_inner_table_rows=_navbox_blockquote_spec.min_inner_table_rows,
    required_outer_classes=_navbox_blockquote_spec.trigger_classes,
    required_tr_count=_navbox_blockquote_spec.required_tr_count,
)


# --- Sidebar spec (previously hardcoded in table.py) ---


@dataclass(frozen=True)
class SidebarWrapRule:
    """Rule for wrapping sidebar list items in a specific tag."""

    css_class: str
    wrap_tag: str
    scope: str  # "li" or "children"


@dataclass(frozen=True)
class SidebarSpec:
    """Specification for sidebar table trigger classes and wrap rules."""

    trigger_classes: frozenset[str]
    wrap_rules: tuple[SidebarWrapRule, ...]
    caption_class: str
    caption_tag: str


def _load_sidebar_spec(shape: dict[str, Any]) -> SidebarSpec:
    """Build the sidebar spec from the shape entry that declares wrap rules."""
    wrap_rules = tuple(
        SidebarWrapRule(
            css_class=rule["class"],
            wrap_tag=rule["tag"],
            scope=rule["scope"],
        )
        for rule in shape["wrap_rules"]
    )
    return SidebarSpec(
        trigger_classes=frozenset(shape["trigger_classes"]),
        wrap_rules=wrap_rules,
        caption_class=shape["caption_class"],
        caption_tag=shape["caption_tag"],
    )


def _find_sidebar_shape(config: dict[str, Any]) -> dict[str, Any]:
    """Return the table-blockquote entry that carries the sidebar wrap rules."""
    for item in config["table_blockquotes"]:
        if "wrap_rules" in item:
            return item
    msg = "no table_blockquotes entry declares wrap_rules"
    raise ValueError(msg)


"""Specification for Wikipedia sidebar table layout."""
_SIDEBAR_SPEC: SidebarSpec = _load_sidebar_spec(_find_sidebar_shape(_config))


# --- Infobox caption rules (previously hardcoded in table.py) ---


@dataclass(frozen=True)
class InfoboxCaptionRule:
    """Rule for transforming a single infobox caption cell."""

    cell_tag: str
    cell_class: str
    wrap_tag: str | None


def _load_infobox_captions(
    config: dict[str, Any],
) -> tuple[InfoboxCaptionRule, ...]:
    """Parse infobox caption rules from configuration."""
    return tuple(
        InfoboxCaptionRule(
            cell_tag=r["cell_tag"],
            cell_class=r["cell_class"],
            wrap_tag=r.get("wrap_tag"),
        )
        for r in config.get("infobox_captions", [])
    )


"""Rules for transforming infobox caption rows."""
_INFOBOX_CAPTION_RULES: tuple[InfoboxCaptionRule, ...] = _load_infobox_captions(_config)
