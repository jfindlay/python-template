"""Configuration file support for python-template.

Defines the ``Config`` model and the loader that reads the optional TOML config file from its
XDG base-directory location.  The config file supplies the middle tier of the three-tier defaults
hierarchy (source code < config file < command line): field defaults on ``Config`` are the
source-code tier, and any values present in the file override them before the CLI parser applies
its own overrides.
"""

import os
import tomllib
from pathlib import Path

from pydantic import BaseModel

_CONFIG_FILENAME = "python-template.toml"


class Config(BaseModel):
    """Application configuration, loadable from a TOML file.

    Field defaults are the source-code tier of the defaults hierarchy; values present in the
    config file override them.

    :ivar loud: Whether to upper-case the greeting.
    :ivar verbose: Whether to enable debug logging.
    """

    loud: bool = False
    verbose: bool = False


def config_path() -> Path:
    """Return the XDG-compliant location of the config file.

    :returns: ``$XDG_CONFIG_HOME/python-template.toml`` if ``XDG_CONFIG_HOME`` is set and
        non-empty, otherwise ``$HOME/.config/python-template.toml``.
    """
    xdg_config_home = os.environ.get("XDG_CONFIG_HOME")
    base = Path(xdg_config_home) if xdg_config_home else Path.home() / ".config"
    return base / _CONFIG_FILENAME


def load_config(path: Path | None = None) -> Config:
    """Load and validate the config file, defaulting to all-defaults when absent.

    :param path: Config file location; defaults to :func:`config_path`.
    :returns: ``Config`` populated from the file, falling back to field defaults for any key the
        file omits, or an all-defaults ``Config`` if the file does not exist.
    """
    target = path if path is not None else config_path()
    if not target.is_file():
        return Config()
    with target.open("rb") as config_file:
        data = tomllib.load(config_file)
    return Config(**data)
