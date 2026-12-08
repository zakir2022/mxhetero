# Contributing to MXHetero

Bug reports, new MXenes or terminations, new top layers, DFT-code back ends
and pull requests are welcome.

## Reporting issues

Please open an [issue](https://github.com/zakir2022/mxhetero/issues) and include:

- the MXHetero version (`python -c "import mxhetero; print(mxhetero.__version__)"`) and Python version,
- the command or script you ran,
- a minimal structure file that reproduces the problem, if you can share it,
- the expected and actual behaviour.

## Development setup

```bash
git clone https://github.com/zakir2022/mxhetero.git
cd mxhetero
pip install ci/wheels/reticore-*.whl   # shared core, until it is on PyPI
pip install -e ".[dev]"
```

## Before opening a pull request

```bash
ruff check src tests examples
pytest -q
python docs/tutorials/run_all.py   # the tutorial notebooks
```

- Add or update tests in `tests/` for any change in behaviour.
- Committed bundles under `data/` are checked against the generators by the
  tests; regenerate them rather than editing by hand.
- State units (eV, Å) and reference states in docstrings.
- Add a line to the `Unreleased` section of `docs/changelog.md`.

Continuous integration runs the same checks on Python 3.11, 3.12 and 3.13.

## Getting help

Questions about using MXHetero are welcome as
[GitHub issues](https://github.com/zakir2022/mxhetero/issues); please search the
existing ones first. For anything you would rather not post publicly, email the
maintainer, Zakir Ullah (azazay1@gmail.com).

## Code of conduct

Everyone taking part in this project is expected to follow the
[code of conduct](CODE_OF_CONDUCT.md).
