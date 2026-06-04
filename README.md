# Python template

A minimal Python project template using the full [Astral](https://astral.sh) toolset
(**uv**, **ruff**, **tox-uv**, **hatchling**) with **mypy** strict type checking,
**Pydantic** data validation, and **structlog** structured logging.

## Installation

```
uv tool install git+https://github.com/jfindlay/python-template
```

## Usage

```
python-template [--loud] [-v] <name>
```

| Argument | Description |
|---|---|
| `name` | Name of the person to greet (required). |
| `--loud` | Upper-case the greeting. |
| `-v`, `--verbose` | Enable debug logging to stderr. |

### Examples

```
$ python-template Alice
Hello, Alice!

$ python-template --loud Bob
HELLO, BOB!
```

## Development

See [docs/development.md](docs/development.md).

## License

GPL-3.0-or-later — see [LICENSE](LICENSE).
