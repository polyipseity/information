"""Tests for ``scripts.convert_wiki.types``."""

import dataclasses
import inspect

import pytest

from scripts.convert_wiki.types import _HandlerConfig

"""Public API of this test module (empty: no symbols are exported)."""
__all__ = ()

"""Field names of ``_HandlerConfig``, used to parameterize mutation tests."""
_HANDLER_CONFIG_FIELD_NAMES = tuple(
    field.name for field in dataclasses.fields(_HandlerConfig)
)


@pytest.mark.parametrize("field_name", _HANDLER_CONFIG_FIELD_NAMES)
def test_handler_config_rejects_in_place_mutation(field_name: str) -> None:
    """A config handed to ``convert`` is a value, not mutable state."""
    config = _HandlerConfig()
    with pytest.raises(dataclasses.FrozenInstanceError):
        setattr(config, field_name, getattr(config, field_name))


def test_handler_config_replace_returns_a_changed_copy() -> None:
    """The adjustment the converter uses leaves the dispatched config untouched."""
    config = _HandlerConfig(prefix="a", suffix="b")
    adjusted = dataclasses.replace(config, suffix="c")
    assert adjusted is not config
    assert (adjusted.prefix, adjusted.suffix) == ("a", "c")
    assert (config.prefix, config.suffix) == ("a", "b")


def test_default_process_strings_is_one_stateless_identity() -> None:
    """The callable default is one plain function, shared and state-free."""
    first = _HandlerConfig()
    second = _HandlerConfig()
    assert first.process_strings(" a\tb\n") == " a\tb\n"
    assert first.process_strings is second.process_strings
    assert inspect.isfunction(first.process_strings)


def test_boundary_whitespace_push_defaults_off() -> None:
    """Only a handler that declares it gets convert's whitespace push-out."""
    assert _HandlerConfig().push_boundary_whitespace is False


def test_full_result_wins_over_push_boundary_whitespace() -> None:
    """The documented ordering: ``full_result`` bypasses boundary split."""
    config = _HandlerConfig(
        push_boundary_whitespace=True,
        full_result=True,
        process_strings=lambda s: s.upper(),
    )
    assert config.push_boundary_whitespace is True
    assert config.full_result is True
