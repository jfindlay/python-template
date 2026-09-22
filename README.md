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

## Configuration

`python-template` reads an optional TOML config file from `$XDG_CONFIG_HOME/python-template.toml`,
falling back to `$HOME/.config/python-template.toml` when `XDG_CONFIG_HOME` is unset. See
[python-template.toml.example](python-template.toml.example) for the available keys.

Defaults are resolved source code < config file < command line: a value set in the config file
overrides the built-in default, and an explicit CLI flag  always overrides the config file.

## Development

See [docs/development.md](docs/development.md).

## License

GPL-3.0-or-later — see [LICENSE](LICENSE).
