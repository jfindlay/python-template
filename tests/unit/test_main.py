"""Unit tests for :mod:`python_template.__main__`."""

import logging
from io import StringIO

import pytest
from pytest_mock import MockerFixture
from rich.console import Console

import python_template.__main__ as main_mod


def test_build_parser_defaults() -> None:
    """``_build_parser`` produces a parser whose defaults match the spec."""
    parser = main_mod._build_parser()
    args = parser.parse_args(["Alice"])
    assert args.name == "Alice"
    assert args.loud is False
    assert args.verbose is False


def test_build_parser_flags() -> None:
    """``_build_parser`` accepts ``--loud`` and ``--verbose``."""
    parser = main_mod._build_parser()
    args = parser.parse_args(["Bob", "--loud", "--verbose"])
    assert args.loud is True
    assert args.verbose is True


@pytest.mark.parametrize(
    ("verbose", "expected_level"),
    [(False, logging.WARNING), (True, logging.DEBUG)],
    ids=["warning", "debug"],
)
def test_configure_logging_level(mocker: MockerFixture, verbose: bool, expected_level: int) -> None:
    """``_configure_logging`` passes the correct log level to ``basicConfig``."""
    mock_basic = mocker.patch("python_template.__main__.logging.basicConfig")
    main_mod._configure_logging(verbose=verbose)
    mock_basic.assert_called_once_with(stream=mocker.ANY, level=expected_level)


def test_main_prints_greeting(monkeypatch: pytest.MonkeyPatch) -> None:
    """``main`` prints a colourised greeting for the given name."""
    buf = StringIO()
    console = Console(file=buf, highlight=False, markup=False)
    monkeypatch.setattr("sys.argv", ["python-template", "World"])
    main_mod.main(console=console)
    assert "Hello, World!" in buf.getvalue()


def test_main_loud(monkeypatch: pytest.MonkeyPatch) -> None:
    """``main`` upper-cases the greeting when ``--loud`` is given."""
    buf = StringIO()
    console = Console(file=buf, highlight=False, markup=False)
    monkeypatch.setattr("sys.argv", ["python-template", "World", "--loud"])
    main_mod.main(console=console)
    assert "HELLO, WORLD!" in buf.getvalue()
