"""Shared constants and template configuration for convert_wiki.

Single source of truth for constants previously duplicated across
converter.py, pipeline.py, and table.py. Template class sets are
loaded from JSONC on first access.
"""

from __future__ import annotations

import re
from collections.abc import Mapping, Sequence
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

"""Top-level template config keys and their schema kinds."""
_TOP_LEVEL_KEYS: dict[str, str] = {
    "boxed_classes": "set",
    "opaque_span_classes_extra": "set",
    "media_tags": "set",
    "atomic_tags": "set",
    "block_tags": "set",
    "display_math_containers": "set",
    "display_math_environments": "seq",
    "inline_list_classes": "set",
    "table_blockquotes": "shapes",
    "infobox_caption_roles": "map",
}

"""Allowed wrap-rule scopes for table blockquotes."""
_WRAP_RULE_SCOPES: frozenset[str] = frozenset({"li", "children"})


def _read_template_config(path: PathlibPath) -> dict[str, Any]:
    """Read and return the template configuration from JSONC."""
    with open(path, "rt", encoding="UTF-8") as f:
        data = json5.load(f)
    if not isinstance(data, dict):
        msg = f"template config must be a JSON object: {path}"
        raise ValueError(msg)
    return data


def _error(source: PathlibPath, message: str) -> ValueError:
    """Return a config validation error naming the source file."""
    return ValueError(f"{message} in {source}")


def _expect_str_list(value: Any, *, key: str, source: PathlibPath) -> list[str]:
    """Validate that *value* is a list of strings."""
    if not isinstance(value, list) or not all(isinstance(item, str) for item in value):
        raise _error(source, f"'{key}' must be a list of strings")
    return value


def _expect_no_duplicates(
    values: Sequence[str], *, key: str, source: PathlibPath
) -> None:
    """Reject duplicate string entries."""
    seen: set[str] = set()
    for value in values:
        if value in seen:
            raise _error(source, f"duplicate entry {value!r} in '{key}'")
        seen.add(value)


def _expect_mapping(value: Any, *, key: str, source: PathlibPath) -> dict[str, Any]:
    """Validate that *value* is a mapping."""
    if not isinstance(value, dict):
        raise _error(source, f"'{key}' must be a mapping")
    return value


def _validate_wrap_rule(rule: Any, *, source: PathlibPath) -> None:
    """Validate one sidebar wrap rule."""
    if not isinstance(rule, dict):
        raise _error(source, "'wrap_rules' entries must be mappings")
    for required in ("class", "tag", "scope"):
        if required not in rule:
            raise _error(source, f"wrap rule missing '{required}'")
    if not isinstance(rule["class"], str):
        raise _error(source, "wrap rule 'class' must be a string")
    if not isinstance(rule["tag"], str):
        raise _error(source, "wrap rule 'tag' must be a string")
    if rule["scope"] not in _WRAP_RULE_SCOPES:
        raise _error(source, f"unknown wrap rule scope {rule['scope']!r}")
    for key in rule:
        if key not in {"class", "tag", "scope"}:
            raise _error(source, f"unknown key {key!r} in wrap rule")


def _validate_cell_selector(selector: Any, *, key: str, source: PathlibPath) -> None:
    """Validate one table cell selector mapping."""
    if not isinstance(selector, dict):
        raise _error(source, f"'{key}' must be a mapping")
    if "row" not in selector:
        raise _error(source, f"'{key}' missing 'row'")
    if not isinstance(selector["row"], int):
        raise _error(source, f"'{key}.row' must be an integer")
    allowed = {"row", "row_classes", "element", "style_contains"}
    for field in selector:
        if field not in allowed:
            raise _error(source, f"unknown key {field!r} in '{key}'")
    row_classes = selector.get("row_classes")
    if row_classes is not None:
        _expect_no_duplicates(
            _expect_str_list(row_classes, key=f"{key}.row_classes", source=source),
            key=f"{key}.row_classes",
            source=source,
        )
    element = selector.get("element", "cell")
    if not isinstance(element, str):
        raise _error(source, f"'{key}.element' must be a string")
    if element not in _CELL_ELEMENT_STRATEGIES:
        raise _error(source, f"unknown cell element strategy: {element!r}")
    style_contains = selector.get("style_contains")
    if style_contains is not None:
        _expect_no_duplicates(
            _expect_str_list(
                style_contains, key=f"{key}.style_contains", source=source
            ),
            key=f"{key}.style_contains",
            source=source,
        )


def _validate_table_blockquote_shape(shape: Any, *, source: PathlibPath) -> str:
    """Validate one table-blockquote shape and return its name."""
    if not isinstance(shape, dict):
        raise _error(source, "'table_blockquotes' entries must be mappings")
    required = {
        "name",
        "trigger_classes",
        "required_tr_count",
        "title",
        "navbar",
        "content",
        "min_inner_table_rows",
    }
    allowed = required | {"split", "wrap_rules", "caption_class", "caption_tag"}
    for key in shape:
        if key not in allowed:
            raise _error(source, f"unknown key {key!r} in table_blockquotes entry")
    for key in required:
        if key not in shape:
            raise _error(source, f"table_blockquotes entry missing '{key}'")
    name = shape["name"]
    if not isinstance(name, str) or not name:
        raise _error(source, "'table_blockquotes[].name' must be a non-empty string")
    _expect_no_duplicates(
        _expect_str_list(
            shape["trigger_classes"], key="trigger_classes", source=source
        ),
        key="trigger_classes",
        source=source,
    )
    for count_key in ("required_tr_count", "min_inner_table_rows"):
        if not isinstance(shape[count_key], int):
            raise _error(source, f"'{count_key}' must be an integer")
    _validate_cell_selector(shape["title"], key="title", source=source)
    _validate_cell_selector(shape["navbar"], key="navbar", source=source)
    _validate_cell_selector(shape["content"], key="content", source=source)

    split = shape.get("split")
    if split is not None:
        if not isinstance(split, dict):
            raise _error(source, "'split' must be a mapping")
        for key in split:
            if key not in {"first_indices", "second_indices"}:
                raise _error(source, f"unknown key {key!r} in split")
        for key in ("first_indices", "second_indices"):
            if key not in split:
                raise _error(source, f"split missing '{key}'")
            values = split[key]
            if not isinstance(values, list) or not all(
                isinstance(value, int) for value in values
            ):
                raise _error(source, f"'{key}' must be a list of integers")

    wrap_rules = shape.get("wrap_rules")
    if wrap_rules is not None:
        if not isinstance(wrap_rules, list):
            raise _error(source, "'wrap_rules' must be a list")
        for rule in wrap_rules:
            _validate_wrap_rule(rule, source=source)
        for key in ("caption_class", "caption_tag"):
            if key not in shape:
                raise _error(source, f"sidebar shape missing '{key}'")
            if not isinstance(shape[key], str):
                raise _error(source, f"'{key}' must be a string")
    for key in ("caption_class", "caption_tag"):
        if key in shape and not isinstance(shape[key], str):
            raise _error(source, f"'{key}' must be a string")
    return name


def _validate_template_config(
    config: Mapping[str, Any], *, source: PathlibPath
) -> None:
    """Validate template config structure and values."""
    if not isinstance(config, dict):
        raise _error(source, "template config must be a mapping")

    for key in config:
        if key not in _TOP_LEVEL_KEYS:
            raise _error(source, f"unknown key {key!r}")

    for key, kind in _TOP_LEVEL_KEYS.items():
        if key not in config:
            raise _error(source, f"missing key '{key}'")
        value = config[key]
        if kind in {"set", "seq"}:
            values = _expect_str_list(value, key=key, source=source)
            _expect_no_duplicates(values, key=key, source=source)
        elif kind == "map":
            mapping = _expect_mapping(value, key=key, source=source)
            for map_key, map_value in mapping.items():
                if not isinstance(map_key, str):
                    raise _error(source, f"'{key}' keys must be strings")
                if not (isinstance(map_value, str) or map_value is None):
                    raise _error(source, f"'{key}' values must be strings or null")
        elif kind == "shapes":
            if not isinstance(value, list):
                raise _error(source, "'table_blockquotes' must be a list")
            if not value:
                raise _error(source, "'table_blockquotes' must not be empty")
            names: set[str] = set()
            for shape in value:
                name = _validate_table_blockquote_shape(shape, source=source)
                if name in names:
                    raise _error(
                        source, f"duplicate name {name!r} in 'table_blockquotes'"
                    )
                names.add(name)
        else:
            raise _error(source, f"unknown schema kind {kind!r} for '{key}'")


def _build_template_constants(config: Mapping[str, Any]) -> None:
    """Build module-level constants from a validated template config."""
    global _config
    global _DISPLAY_MATH_CONTAINERS
    global _BOXED_CLASSES
    global _BLOCKQUOTE_CLASSES
    global _OPAQUE_SPAN_CLASSES
    global _MEDIA_TAGS
    global _ATOMIC_TAGS
    global _BLOCK_TAGS
    global _DISPLAY_MATH_ENVIRONMENTS
    global _INLINE_LIST_CLASSES
    global _TABLE_BLOCKQUOTE_SPECS
    global _NAVBOX_SPEC
    global _SIDEBAR_SPEC
    global _INFOBOX_CAPTION_RULES

    _config = dict(config)

    _DISPLAY_MATH_CONTAINERS = frozenset(config["display_math_containers"])

    _BOXED_CLASSES = frozenset(config["boxed_classes"])
    _BLOCKQUOTE_CLASSES = frozenset(
        c for c in config["boxed_classes"] if c != "equation-box"
    )
    _OPAQUE_SPAN_CLASSES = _BOXED_CLASSES | frozenset(
        config["opaque_span_classes_extra"]
    )
    _MEDIA_TAGS = frozenset(config["media_tags"])
    _ATOMIC_TAGS = frozenset(config["atomic_tags"])
    _BLOCK_TAGS = frozenset(config["block_tags"])

    _DISPLAY_MATH_ENVIRONMENTS = tuple(config["display_math_environments"])
    _INLINE_LIST_CLASSES = frozenset(config["inline_list_classes"])

    _TABLE_BLOCKQUOTE_SPECS = _load_table_blockquote_specs(config)
    navbox_blockquote_spec = _find_named_shape(_TABLE_BLOCKQUOTE_SPECS, "navbox")
    _NAVBOX_SPEC = _CompatNavboxSpec(
        linear_indices=(
            navbox_blockquote_spec.split.first_indices
            if navbox_blockquote_spec.split
            else ()
        ),
        angular_indices=(
            navbox_blockquote_spec.split.second_indices
            if navbox_blockquote_spec.split
            else ()
        ),
        min_inner_table_rows=navbox_blockquote_spec.min_inner_table_rows,
        required_outer_classes=navbox_blockquote_spec.trigger_classes,
        required_tr_count=navbox_blockquote_spec.required_tr_count,
    )

    _SIDEBAR_SPEC = _load_sidebar_spec(_find_sidebar_shape(config))
    _INFOBOX_CAPTION_RULES = _load_infobox_captions(config)


def _load_template_config(
    path: PathlibPath | None = None,
) -> dict[str, Any]:
    """Load, validate, and apply the template configuration from JSONC."""
    resolved = path or _TEMPLATE_CONFIG_PATH
    config = _read_template_config(resolved)
    _validate_template_config(config, source=resolved)
    _build_template_constants(config)
    return config


# --- Display math containers (previously in converter.py and pipeline.py) ---

"""HTML tags whose children may contain display math."""
_DISPLAY_MATH_CONTAINERS: frozenset[str] = frozenset()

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
_BOXED_CLASSES: frozenset[str] = frozenset()
"""Box-like classes whose content renders as a blockquote (excludes equation-box)."""
_BLOCKQUOTE_CLASSES: frozenset[str] = frozenset()
"""CSS classes whose content should not be reformatted."""
_OPAQUE_SPAN_CLASSES: frozenset[str] = frozenset()
"""HTML tags for embedded media (audio, video)."""
_MEDIA_TAGS: frozenset[str] = frozenset()
"""Self-closing HTML tags that have no children."""
_ATOMIC_TAGS: frozenset[str] = frozenset()
"""Block-level HTML tags that prevent inline-only classification."""
_BLOCK_TAGS: frozenset[str] = frozenset()

# --- Display math environments (previously in converter.py) ---

"""LaTeX environment names that render as display math."""
_DISPLAY_MATH_ENVIRONMENTS: tuple[str, ...] = ()

# --- Inline list classes (previously hardcoded "portalbox") ---

"""CSS classes that produce inline list rendering."""
_INLINE_LIST_CLASSES: frozenset[str] = frozenset()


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
    config: Mapping[str, Any],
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
_TABLE_BLOCKQUOTE_SPECS: tuple[TableBlockquoteSpec, ...] = ()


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


"""Specification for Wikimedia navbox table layout (compatibility shim)."""
_NAVBOX_SPEC = _CompatNavboxSpec(
    linear_indices=(),
    angular_indices=(),
    min_inner_table_rows=0,
    required_outer_classes=frozenset(),
    required_tr_count=0,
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


def _find_sidebar_shape(config: Mapping[str, Any]) -> dict[str, Any]:
    """Return the table-blockquote entry that carries the sidebar wrap rules."""
    for item in config["table_blockquotes"]:
        if "wrap_rules" in item:
            return item
    msg = "no table_blockquotes entry declares wrap_rules"
    raise ValueError(msg)


def _find_named_shape(
    specs: Sequence[TableBlockquoteSpec], name: str
) -> TableBlockquoteSpec:
    """Return the table-blockquote spec named *name*."""
    for spec in specs:
        if spec.name == name:
            return spec
    msg = f"no table_blockquotes entry named {name!r}"
    raise ValueError(msg)


"""Specification for Wikipedia sidebar table layout."""
_SIDEBAR_SPEC: SidebarSpec = SidebarSpec(
    trigger_classes=frozenset(),
    wrap_rules=(),
    caption_class="",
    caption_tag="",
)


# --- Infobox caption rules (previously hardcoded in table.py) ---


@dataclass(frozen=True)
class InfoboxCaptionRule:
    """One infobox caption role and the wrapper its content gets."""

    cell_class: str
    wrap_tag: str | None


def _load_infobox_captions(
    config: Mapping[str, Any],
) -> tuple[InfoboxCaptionRule, ...]:
    """Build one rule per configured infobox caption role."""
    return tuple(
        InfoboxCaptionRule(cell_class=cell_class, wrap_tag=wrap_tag)
        for cell_class, wrap_tag in config["infobox_caption_roles"].items()
    )


"""Infobox caption row rules keyed by row role."""
_INFOBOX_CAPTION_RULES: tuple[InfoboxCaptionRule, ...] = ()


"""Parsed template configuration loaded from JSONC."""
_config = _read_template_config(_TEMPLATE_CONFIG_PATH)
_validate_template_config(_config, source=_TEMPLATE_CONFIG_PATH)
_build_template_constants(_config)
