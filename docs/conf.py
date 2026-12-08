"""Sphinx configuration for the MXHetero manual."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import mxhetero  # noqa: E402

project = "MXHetero"
author = "Zakir Ullah"
copyright = "2026, Zakir Ullah"
release = mxhetero.__version__
version = release

extensions = [
    "myst_nb",
    "sphinx.ext.autodoc",
    "sphinx.ext.napoleon",
    "sphinx.ext.mathjax",
    "sphinx.ext.viewcode",
]
myst_enable_extensions = ["dollarmath", "colon_fence", "deflist"]
nb_execution_mode = "off"  # notebooks are stored executed; CI re-runs them
exclude_patterns = ["_build", "**.ipynb_checkpoints", "tutorials/make_notebooks.py", "tutorials/run_all.py"]
autodoc_member_order = "bysource"
autodoc_typehints = "description"
napoleon_numpy_docstring = True

html_theme = "furo"
html_title = f"MXHetero {release}"
html_static_path = ["_static"]
