"""Integration tests for the :mod:`python_template.__main__` CLI entry point."""

import os
import subprocess
import sys
from pathlib import Path


def _run(*args: str, env: dict[str, str] | None = None) -> subprocess.CompletedProcess[str]:
    """Run the package CLI as a subprocess and return the result.

    :param args: Additional command-line arguments appended after the module invocation.
    :param env: Extra environment variables to merge over the current process environment.
    :returns: Completed process with captured stdout/stderr.
    """
    full_env = {**os.environ, **env} if env is not None else None
    return subprocess.run(
        [sys.executable, "-m", "python_template", *args],
        capture_output=True,
        text=True,
        env=full_env,
    )


def test_greet_prints_to_stdout() -> None:
    """CLI prints the greeting to stdout."""
    result = _run("World")
    assert result.returncode == 0
    assert "Hello, World!" in result.stdout


def test_loud_flag_uppercases() -> None:
    """``--loud`` flag produces an upper-cased greeting."""
    result = _run("World", "--loud")
    assert result.returncode == 0
    assert "HELLO, WORLD!" in result.stdout


def test_missing_name_exits_nonzero() -> None:
    """Omitting the required ``name`` argument exits with a non-zero status."""
    result = _run()
    assert result.returncode != 0


def test_config_file_sets_loud_default(tmp_path: Path) -> None:
    """A ``loud = true`` config file at ``$XDG_CONFIG_HOME`` upper-cases the greeting."""
    (tmp_path / "python-template.toml").write_text("loud = true\n")
    result = _run("World", env={"XDG_CONFIG_HOME": str(tmp_path)})
    assert result.returncode == 0
    assert "HELLO, WORLD!" in result.stdout


def test_cli_flag_overrides_config_file(tmp_path: Path) -> None:
    """``--no-loud`` on the command line overrides a config file default of ``loud = true``."""
    (tmp_path / "python-template.toml").write_text("loud = true\n")
    result = _run("World", "--no-loud", env={"XDG_CONFIG_HOME": str(tmp_path)})
    assert result.returncode == 0
    assert "Hello, World!" in result.stdout
