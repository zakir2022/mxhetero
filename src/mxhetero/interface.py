"""Coincidence-lattice search and strain split (``reticore.interface``).

The algorithm lives in reticore, shared by every tool in the family. When
reticore >= 0.2 is not installed, the bundled copy in
``mxhetero._interface`` (identical code) is used instead. Changes to the
algorithm go into reticore first.
"""

try:
    from reticore.interface import *  # noqa: F403
    from reticore.interface import (
        __all__,  # noqa: F401
        _max_principal,  # noqa: F401
    )

    BACKEND = "reticore"
except ImportError:  # pragma: no cover - exercised only without reticore
    from ._interface import *  # noqa: F403
    from ._interface import (
        __all__,  # noqa: F401
        _max_principal,  # noqa: F401
    )

    BACKEND = "mxhetero"
