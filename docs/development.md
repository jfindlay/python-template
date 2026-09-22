# Development guide

## Toolchain

| Tool | Role |
|---|---|
| [uv](https://docs.astral.sh/uv/) | Virtual-env creation, dependency resolution, package installation. |
| [ruff](https://docs.astral.sh/ruff/) | Linting (pycodestyle, pyflakes, pyupgrade, bugbear, …) and formatting. |
| [mypy](https://mypy.readthedocs.io/) | Static type checking in strict mode. |
| [tox-uv](https://github.com/tox-dev/tox-uv) | Test-matrix runner; each env is a fresh uv-managed venv. |
| [hatchling](https://hatch.pypa.io/latest/config/build/) | PEP 517/518 build backend. |
| [hatch-vcs](https://github.com/ofek/hatch-vcs) | Derives the package version from git tags. |
| [pytest](https://docs.pytest.org/) | Test runner. |
| [pytest-cov](https://pytest-cov.readthedocs.io/) | Coverage measurement; enforces 100% branch coverage. |
| [pytest-mock](https://pytest-mock.readthedocs.io/) | `mocker` fixture for all mocking (no direct `unittest.mock` use). |
| [pyfakefs](https://pytest-pyfakefs.readthedocs.io/) | Fake filesystem via the `fs` fixture. |

## Setup

```
git clone https://github.com/jfindlay/python-template
cd python-template
uv sync
```

`uv sync` creates `.venv/` and installs the runtime dependencies, the project itself, and the `dev`
dependency group (pytest, pytest-mock, pytest-cov, pyfakefs, mypy, ruff).  The test and lint tools
are available in the project venv after `uv sync`; tox provisions its own envs from the same
`[dependency-groups]` table.

## Formatting the codebase

```
uvx tox -m format
```

Runs `fix_format`.  Individual environments:

```
uvx tox -e fix_format    # ruff check --fix + ruff format
```

## Running the code analysis suite

```
uvx tox -m check
```

Runs, in order: `build`, `test`, `check_type`, `check_lint`.  Individual environments:

```
uvx tox -e test          # pytest + coverage
uvx tox -e check_type    # mypy strict
uvx tox -e check_lint    # ruff check + ruff format --check
```

## Versioning

Versions are derived from git tags via `hatch-vcs`.  To cut a release:

```
git tag -a v1.0.0 -m "v1.0.0"
```

## Code conventions

- **Line length**: 100 characters everywhere, including comments and docstrings.
- **Types**: `mypy --strict`; all public scopes fully annotated.
- **Docstrings**: rST format on all named scopes (packages, modules, classes, functions).  No
  types in docstrings — the code is fully typed.  Use `:param:`, `:returns:`, `:raises:`,
  `:ivar:`, `:cvar:`.
- **Data models**: Pydantic `BaseModel` for all externally-sourced data (CLI args, files, IPC).
  Validators live on the model; business logic does not.
- **Logging**: structlog throughout.  Configured once in `__main__._configure_logging`; never
  reconfigured elsewhere.
- **Config file**: `tomllib` only (never `tomli`).  Logging and CLI defaults follow the standard
  three-tier hierarchy, least to most priority: source code (`Config` field defaults) < config
  file (`$XDG_CONFIG_HOME/python-template.toml`) < command line.

## Testing conventions

- **Mocking**: always via the `mocker` fixture (`pytest-mock`).  Import `unittest.mock` only
  for type annotations, gated under `TYPE_CHECKING`.
- **Filesystem**: any test that touches the filesystem uses the `fs` fixture (`pyfakefs`).
- **Coverage**: 100% branch coverage enforced; `pytest --cov` runs in the `test` tox env.
- **Layout**: `tests/unit/` for inner contracts; `tests/integration/` for external boundaries
  (subprocess, real filesystem when pyfakefs is not appropriate, network).

## Project layout

```
src/python_template/
    __init__.py     Greeter model, greet(), greet_to_file()
    __main__.py     CLI entry point: argument parsing and logging setup
    config.py       Config model and XDG config file loader

tests/
    conftest.py              shared fixtures
    unit/test_core.py        unit tests for core functions; mocker + fs fixture demos
    unit/test_main.py        unit tests for __main__; mocker + monkeypatch
    unit/test_config.py      unit tests for config.py; fs fixture + monkeypatch
    integration/test_main.py CLI subprocess tests, including config file precedence

docs/
    development.md  this file

python-template.toml.example    documented example of the config file format
```
