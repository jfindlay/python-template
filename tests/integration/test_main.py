"""Integration tests for the :mod:`python_template.__main__` CLI entry point."""

import subprocess
import sys


def _run(*args: str) -> subprocess.CompletedProcess[str]:
    """Run the package CLI as a subprocess and return the result.

    :param args: Additional command-line arguments appended after the module invocation.
    :returns: Completed process with captured stdout/stderr.
    """
    return subprocess.run(
        [sys.executable, "-m", "python_template", *args],
        capture_output=True,
        text=True,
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
