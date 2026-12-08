# Releasing MXHetero

## One-time setup

1. **PyPI:** on pypi.org, add a pending trusted publisher for the project `mxhetero`:
   owner `zakir2022`, repository `mxhetero`, workflow `release.yml`, environment `pypi`.
   In the GitHub repository settings, create the environment `pypi` (Settings → Environments).
2. **Zenodo:** sign in at zenodo.org with GitHub and switch on the `zakir2022/mxhetero`
   repository (Account → GitHub). Each GitHub release then gets a DOI, and Zenodo reads the
   metadata from `CITATION.cff`. Add the DOI badge to `README.md` and the `doi` field to
   `CITATION.cff` after the first release.
3. **Read the Docs (optional):** import the repository at readthedocs.org; the configuration
   is in `.readthedocs.yaml`.

## Each release

1. Make sure CI on `main` is green.
2. Set the version in `src/mxhetero/__init__.py` and `CITATION.cff` (`version` and
   `date-released`), and add a `## [X.Y.Z] - YYYY-MM-DD` section to `docs/changelog.md`.
3. Check: `python scripts/check_release.py vX.Y.Z`.
4. Commit, then tag and push: `git tag -a vX.Y.Z -m "MXHetero X.Y.Z" && git push origin vX.Y.Z`.

The `Release` workflow checks the versions, builds and tests the wheel, uploads to PyPI and
creates the GitHub release with notes from the changelog, which also triggers the Zenodo DOI.
The calculation bundles in `data/` are not in the PyPI package; they are in the repository
and in the Zenodo archive of each release.
