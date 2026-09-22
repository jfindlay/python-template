"""Unit tests for :mod:`python_template.config`."""

from pathlib import Path

import pytest
from pyfakefs.fake_filesystem import FakeFilesystem

from python_template.config import Config, config_path, load_config


def test_config_defaults() -> None:
    """``Config`` defaults ``loud`` and ``verbose`` to ``False``."""
    config = Config()
    assert config.loud is False
    assert config.verbose is False


def test_config_path_uses_xdg_config_home(monkeypatch: pytest.MonkeyPatch) -> None:
    """``config_path`` honours ``XDG_CONFIG_HOME`` when set."""
    monkeypatch.setenv("XDG_CONFIG_HOME", "/xdg")
    assert config_path() == Path("/xdg/python-template.toml")


def test_config_path_falls_back_to_home_dot_config(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """``config_path`` falls back to ``$HOME/.config`` when ``XDG_CONFIG_HOME`` is unset."""
    monkeypatch.delenv("XDG_CONFIG_HOME", raising=False)
    monkeypatch.setattr(Path, "home", lambda: Path("/home/tester"))
    assert config_path() == Path("/home/tester/.config/python-template.toml")


def test_load_config_missing_file_returns_defaults(fs: FakeFilesystem) -> None:
    """``load_config`` returns an all-defaults ``Config`` when the file does not exist."""
    config = load_config(Path("/xdg/python-template.toml"))
    assert config == Config()


def test_load_config_reads_toml_file(fs: FakeFilesystem) -> None:
    """``load_config`` parses ``loud`` and ``verbose`` out of an existing TOML file."""
    path = Path("/xdg/python-template.toml")
    fs.create_file(path, contents="loud = true\nverbose = true\n")
    config = load_config(path)
    assert config == Config(loud=True, verbose=True)


def test_load_config_partial_file_keeps_remaining_defaults(fs: FakeFilesystem) -> None:
    """``load_config`` falls back to the field default for keys omitted from the file."""
    path = Path("/xdg/python-template.toml")
    fs.create_file(path, contents="loud = true\n")
    config = load_config(path)
    assert config == Config(loud=True, verbose=False)
