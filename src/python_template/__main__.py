"""Command-line entry point for python-template.

Parses arguments, configures structlog, and delegates to the core library.
"""

import argparse
import logging
import sys

import structlog
from rich.console import Console

import python_template


def _configure_logging(*, verbose: bool) -> None:
    """Configure structlog with stdlib integration.

    Sets up a shared processor chain for both structlog-native and stdlib-routed
    log records.  Uses ``ConsoleRenderer`` for human-readable output.

    :param verbose: When ``True``, set the root log level to ``DEBUG``; otherwise ``WARNING``.
    """
    level = logging.DEBUG if verbose else logging.WARNING
    logging.basicConfig(stream=sys.stderr, level=level)

    structlog.configure(
        processors=[
            structlog.stdlib.filter_by_level,
            structlog.stdlib.add_logger_name,
            structlog.stdlib.add_log_level,
            structlog.stdlib.PositionalArgumentsFormatter(),
            structlog.processors.TimeStamper(fmt="iso"),
            structlog.processors.StackInfoRenderer(),
            structlog.processors.format_exc_info,
            structlog.dev.ConsoleRenderer(),
        ],
        wrapper_class=structlog.stdlib.BoundLogger,
        context_class=dict,
        logger_factory=structlog.stdlib.LoggerFactory(),
        cache_logger_on_first_use=True,
    )


def _build_parser() -> argparse.ArgumentParser:
    """Build and return the argument parser.

    :returns: Configured :class:`argparse.ArgumentParser` instance.
    """
    parser = argparse.ArgumentParser(
        prog="python-template",
        description="Greet someone from the command line.",
    )
    parser.add_argument("name", help="Name of the person to greet.")
    parser.add_argument(
        "--loud",
        action="store_true",
        default=False,
        help="Upper-case the greeting.",
    )
    parser.add_argument(
        "-v",
        "--verbose",
        action="store_true",
        default=False,
        help="Enable debug logging.",
    )
    return parser


def main(*, console: Console | None = None) -> None:
    """Parse CLI arguments and print a colourised greeting.

    :param console: ``rich`` :class:`~rich.console.Console` to write to; defaults to the
        module-level console inside :func:`python_template.print_greeting`.  Exposed for testing.
    :raises SystemExit: On argument parse failure (delegated to argparse).
    """
    parser = _build_parser()
    args = parser.parse_args()

    _configure_logging(verbose=args.verbose)

    greeter = python_template.Greeter(name=args.name, loud=args.loud)
    python_template.print_greeting(greeter, console=console)


if __name__ == "__main__":  # pragma: no cover
    main()
