"""Execute every tutorial notebook (used by CI). Usage: python run_all.py [--write]"""

import sys
import tempfile
from pathlib import Path

import nbformat
from nbclient import NotebookClient

here = Path(__file__).parent
write = "--write" in sys.argv
try:
    import reticore  # noqa: F401

    skip = set()
except ImportError:
    skip = {"04_cobalt_site_dft.ipynb"}  # needs reticore for the metal site
    print("reticore not installed: skipping", ", ".join(sorted(skip)))
with tempfile.TemporaryDirectory() as tmp:
    for f in sorted(here.glob("*.ipynb")):
        if f.name in skip:
            continue
        nb = nbformat.read(f, as_version=4)
        NotebookClient(nb, timeout=1200, kernel_name="python3", resources={"metadata": {"path": tmp}}).execute()
        if write:
            nbformat.write(nb, f)
        print("ok", f.name, flush=True)
