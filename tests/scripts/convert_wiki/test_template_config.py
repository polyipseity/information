"""Tests for scripts/convert_wiki/template_config.py."""

from pathlib import Path as PathlibPath
from typing import Any

import pytest

from scripts.convert_wiki.template_config import (
    _INFOBOX_CAPTION_RULES,
    _SIDEBAR_SPEC,
    _TABLE_BLOCKQUOTE_SPECS,
    _TEMPLATE_CONFIG_PATH,
    _load_table_blockquote_specs,
    _read_template_config,
    _validate_template_config,
)

"""Public API of this test module (empty: no symbols are exported)."""
__all__ = ()


def _default_path() -> PathlibPath:
    """Return the default template config path."""
    return _TEMPLATE_CONFIG_PATH


def _spec(name: str):
    """Return the blockquote spec with *name*."""
    return next(spec for spec in _TABLE_BLOCKQUOTE_SPECS if spec.name == name)


def test_navbox_spec_keeps_its_split_layout() -> None:
    """The navbox entry carries the two column groups the layout needs."""
    navbox = _spec("navbox")

    assert navbox.trigger_classes == frozenset({"navbox-inner"})
    assert navbox.required_tr_count == 2
    assert navbox.title.element == "styled_div"
    assert navbox.title.style_contains == ("font-size",)
    assert navbox.split is not None
    assert navbox.split.first_indices == (0, 2, 3, 4)
    assert navbox.split.second_indices == (5, 6, 7, 8)


def test_sidebar_spec_selects_rows_by_class() -> None:
    """The sidebar entry names the row classes of its three parts."""
    sidebar = _spec("sidebar")

    assert sidebar.trigger_classes == frozenset({"sidebar"})
    assert sidebar.required_tr_count == 3
    assert sidebar.title.row == 0
    assert sidebar.title.row_classes == frozenset({"sidebar-title"})
    assert sidebar.title.element == "first_link"
    assert sidebar.content.row == 1
    assert sidebar.content.row_classes == frozenset({"sidebar-content"})
    assert sidebar.navbar.row == 2
    assert sidebar.navbar.row_classes == frozenset({"sidebar-navbar"})
    assert sidebar.min_inner_table_rows == 3
    assert sidebar.split is None


def test_sidebar_rules_live_in_the_shape_entry() -> None:
    """One declaration drives both the shape and the row transformation."""
    sidebar = _spec("sidebar")

    assert sidebar.trigger_classes == frozenset({"sidebar"})
    assert _SIDEBAR_SPEC.trigger_classes == sidebar.trigger_classes
    assert [rule.css_class for rule in _SIDEBAR_SPEC.wrap_rules] == [
        "sidebar-heading",
        "sidebar-below",
        "sidebar-list-title-c",
    ]
    assert _SIDEBAR_SPEC.caption_class == "sidebar-caption"
    assert _SIDEBAR_SPEC.caption_tag == "i"


def test_unknown_element_strategy_is_refused() -> None:
    """An unparsable title strategy raises instead of silently degrading."""
    config = {
        "table_blockquotes": [
            {
                "name": "broken",
                "trigger_classes": ["x"],
                "required_tr_count": 1,
                "title": {"row": 0, "element": "guess"},
                "navbar": {"row": 0},
                "content": {"row": 0},
                "min_inner_table_rows": 1,
            }
        ]
    }

    with pytest.raises(ValueError, match="unknown cell element strategy"):
        _load_table_blockquote_specs(config)


def test_infobox_caption_roles_use_class_and_wrap_tag_only() -> None:
    """Each infobox caption role is keyed by cell class and wrapper tag."""
    assert [(rule.cell_class, rule.wrap_tag) for rule in _INFOBOX_CAPTION_RULES] == [
        ("infobox-above", "b"),
        ("infobox-image", None),
    ]
    assert not hasattr(_INFOBOX_CAPTION_RULES[0], "cell_tag")


@pytest.mark.parametrize(
    ("mutation", "message"),
    [
        ({"has_section_header": True}, "unknown key 'has_section_header'"),
        ({"media_tags": "figure"}, "'media_tags' must be a list of strings"),
        ({"table_blockquotes": []}, "'table_blockquotes' must not be empty"),
        ({"display_math_environments": ["a", "a"]}, "duplicate entry 'a'"),
    ],
)
def test_malformed_config_is_rejected(mutation: dict[str, Any], message: str) -> None:
    """Top-level config validation rejects malformed shape/value entries."""
    config = _read_template_config(_default_path())
    config.update(mutation)
    with pytest.raises(ValueError, match=message):
        _validate_template_config(config, source=_default_path())


def test_duplicate_table_blockquote_name_is_rejected() -> None:
    """Duplicate shape names make lookup ambiguous."""
    config = _read_template_config(_default_path())
    config["table_blockquotes"] = [
        config["table_blockquotes"][0],
        dict(config["table_blockquotes"][0]),
    ]
    with pytest.raises(ValueError, match="duplicate name 'navbox'"):
        _validate_template_config(config, source=_default_path())


def test_wrap_rule_scope_outside_allowed_values_is_rejected() -> None:
    """A wrap rule scope must be one of the supported scopes."""
    config = _read_template_config(_default_path())
    sidebar = dict(config["table_blockquotes"][1])
    sidebar["wrap_rules"] = [dict(sidebar["wrap_rules"][0], scope="row")]
    config["table_blockquotes"] = [config["table_blockquotes"][0], sidebar]
    with pytest.raises(ValueError, match="scope"):
        _validate_template_config(config, source=_default_path())


def test_unknown_cell_element_strategy_is_rejected_by_validation() -> None:
    """An unknown cell element strategy is rejected during config validation."""
    config = _read_template_config(_default_path())
    broken = dict(config["table_blockquotes"][0])
    broken["title"] = dict(broken["title"], element="guess")
    config["table_blockquotes"] = [broken, config["table_blockquotes"][1]]
    with pytest.raises(ValueError, match="unknown cell element strategy"):
        _validate_template_config(config, source=_default_path())


def test_wrap_rule_missing_tag_is_rejected() -> None:
    """A wrap rule must declare the tag it wraps with."""
    config = _read_template_config(_default_path())
    sidebar = dict(config["table_blockquotes"][1])
    rule = dict(sidebar["wrap_rules"][0])
    del rule["tag"]
    sidebar["wrap_rules"] = [rule]
    config["table_blockquotes"] = [config["table_blockquotes"][0], sidebar]
    with pytest.raises(ValueError, match="tag"):
        _validate_template_config(config, source=_default_path())


def test_missing_inline_list_classes_raises() -> None:
    """A config without inline_list_classes raises naming the missing key."""
    config = _read_template_config(_default_path())
    del config["inline_list_classes"]
    with pytest.raises(ValueError, match="missing key 'inline_list_classes'"):
        _validate_template_config(config, source=_default_path())


def test_default_jsonc_still_loads() -> None:
    """The shipped JSONC loads and validates without error."""
    config = _read_template_config(_default_path())
    _validate_template_config(config, source=_default_path())  # does not raise
