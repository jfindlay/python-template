"""Command-line entry point for python-template.

Parses arguments, configures structlog, and delegates to the core library.
"""

import argparse
import logging
import sys

import structlog
from rich.console import Console

import python_template
from python_template.config import Config, load_config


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
        action=argparse.BooleanOptionalAction,
        default=False,
        help="Whether to upper-case the greeting.",
    )
    parser.add_argument(
        "-v",
        "--verbose",
        action=argparse.BooleanOptionalAction,
        default=False,
        help="Whether to enable debug logging.",
    )
    return parser


def main(*, console: Console | None = None, config: Config | None = None) -> None:
    """Parse CLI arguments and print a colourised greeting.

    :param console: ``rich`` :class:`~rich.console.Console` to write to; defaults to the
        module-level console inside :func:`python_template.print_greeting`.  Exposed for testing.
    :param config: Parsed :class:`~python_template.config.Config`; defaults to
        :func:`~python_template.config.load_config`.  Exposed for testing.
    :raises SystemExit: On argument parse failure (delegated to argparse).
    """
    resolved_config = config if config is not None else load_config()
    parser = _build_parser()
    parser.set_defaults(loud=resolved_config.loud, verbose=resolved_config.verbose)
    args = parser.parse_args()

    _configure_logging(verbose=args.verbose)

    greeter = python_template.Greeter(name=args.name, loud=args.loud)
    python_template.print_greeting(greeter, console=console)


if __name__ == "__main__":  # pragma: no cover
    main()
