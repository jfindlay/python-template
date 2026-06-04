# Python template agent guide

See [docs/development.md](docs/development.md) for toolchain, setup, and layout.

## Commands

```
uv sync               # install all deps including dev
uvx tox -m check      # build + test + check_type + check_lint
uvx tox -e format     # auto-fix imports and formatting
```

## Code conventions

- 100-character line wrap everywhere.
- `mypy --strict`; rST docstrings on all named scopes; no types in docstrings.
- Pydantic `BaseModel` for all externally-sourced data.
- structlog for all logging; configured once in `__main__._configure_logging`.
- All mocking via `mocker` (`pytest-mock`); `unittest.mock` only for type annotations.
- Filesystem tests use the `fs` fixture (`pyfakefs`).
