"""Python template package.

Provides the core ``Greeter`` model and ``greet`` and ``greet_to_file`` functions used by the
CLI entry point.
"""

from pathlib import Path

import structlog
from pydantic import BaseModel, field_validator
from rich.console import Console
from rich.text import Text

log: structlog.stdlib.BoundLogger = structlog.get_logger()
_console: Console = Console()


class Greeter(BaseModel):
    """Validated configuration for a greeting operation.

    :ivar name: The recipient's name.
    :ivar loud: Whether to upper-case the greeting.
    """

    name: str
    loud: bool = False

    @field_validator("name")
    @classmethod
    def name_must_not_be_empty(cls, value: str) -> str:
        """Reject blank names.

        :param value: Raw ``name`` field value.
        :returns: The validated name.
        :raises ValueError: When ``value`` is empty or whitespace-only.
        """
        if not value.strip():
            raise ValueError("name must not be empty")
        return value


def greet(greeter: Greeter) -> str:
    """Format a greeting string from a ``Greeter`` config.

    :param greeter: Validated greeting configuration.
    :returns: The formatted greeting string.
    """
    message = f"Hello, {greeter.name}!"
    if greeter.loud:
        message = message.upper()
    log.debug("greeting_formatted", name=greeter.name, loud=greeter.loud)
    return message


def greet_to_file(greeter: Greeter, path: Path) -> None:
    """Write a greeting to a file.

    :param greeter: Validated greeting configuration.
    :param path: Destination file path; created or overwritten.
    """
    path.write_text(greet(greeter))


def print_greeting(greeter: Greeter, *, console: Console | None = None) -> None:
    """Print a colourised greeting to the terminal via ``rich``.

    Loud greetings are rendered in bold red; quiet greetings in bold green.

    :param greeter: Validated greeting configuration.
    :param console: ``rich`` :class:`~rich.console.Console` to write to; defaults to the
        module-level console.
    """
    target = console if console is not None else _console
    style = "bold red" if greeter.loud else "bold green"
    text = Text(greet(greeter), style=style)
    target.print(text)
    log.debug("greeting_printed", name=greeter.name, loud=greeter.loud)
