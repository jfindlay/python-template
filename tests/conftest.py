"""Shared fixtures for the python-template test suite."""

import pytest

import python_template


@pytest.fixture()
def greeter() -> python_template.Greeter:
    """Return a default :class:`~python_template.Greeter` instance for use in tests.

    :returns: ``Greeter`` with ``name="World"`` and ``loud=False``.
    """
    return python_template.Greeter(name="World")
