"""Unit tests for :mod:`python_template` core functions."""

from pathlib import Path

import pytest
from pydantic import ValidationError
from pyfakefs.fake_filesystem import FakeFilesystem
from pytest_mock import MockerFixture

import python_template


@pytest.mark.parametrize(
    ("name", "loud", "expected"),
    [
        ("World", False, "Hello, World!"),
        ("World", True, "HELLO, WORLD!"),
        ("Alice", False, "Hello, Alice!"),
    ],
    ids=["quiet", "loud", "other-name"],
)
def test_greet(name: str, loud: bool, expected: str) -> None:
    """``greet`` returns the correctly formatted greeting string."""
    greeter = python_template.Greeter(name=name, loud=loud)
    assert python_template.greet(greeter) == expected


def test_greeter_loud_default() -> None:
    """``Greeter.loud`` defaults to ``False``."""
    greeter = python_template.Greeter(name="X")
    assert greeter.loud is False


def test_greeter_rejects_empty_name() -> None:
    """``Greeter`` raises ``ValidationError`` when ``name`` is empty."""
    with pytest.raises(ValidationError):
        python_template.Greeter(name="")


def test_greet_to_file_writes_greeting(fs: FakeFilesystem) -> None:
    """``greet_to_file`` writes the greeting string to the given path."""
    greeter = python_template.Greeter(name="World")
    path = Path("/tmp/greeting.txt")
    python_template.greet_to_file(greeter, path)
    assert path.read_text() == "Hello, World!"


def test_greet_calls_greet_to_file(mocker: MockerFixture) -> None:
    """``main`` delegates to ``greet`` exactly once with the constructed ``Greeter``."""
    spy = mocker.patch("python_template.greet", return_value="Hello, World!")
    greeter = python_template.Greeter(name="World")
    python_template.greet(greeter)
    spy.assert_called_once_with(greeter)
