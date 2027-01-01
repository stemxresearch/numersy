"""
NUMERSY — Numerical and Symbolic Computing in STEM
===================================================

Numersy is a comprehensive Python library for step-by-step numerical
and symbolic computing across STEM disciplines.

It provides reusable computational tools for solving mathematical
and scientific problems, exposing detailed computation procedures,
intermediate results, mathematical expressions, and structured
outputs.

Numersy is designed to make computational results accessible to
software developers, researchers, scientific application
developers and web-based computation platforms through detailed,
serializable, JSON-ready outputs.

Core Capabilities
-----------------
Numerical Computing
    Perform numerical computations involving matrices, vectors,
    numerical methods, optimization, and scientific calculations.

Symbolic Computing
    Manipulate mathematical expressions and perform symbolic
    operations involving algebra, calculus, and equations.

Statistical Computing
    Perform statistical computations, hypothesis testing,
    probability calculations, and statistical analysis.

Step-by-Step Computation
    Expose computational procedures, intermediate calculations,
    formulas, and detailed mathematical results.

Structured Computational Outputs
    Generate detailed, structured, serializable results suitable
    for JSON APIs, software applications, and scientific web
    applications.

STEM Applications
    Support mathematical and scientific computing across
    mathematics, statistics, physics, chemistry, biology,
    engineering, finance, economics, computer science, and
    other scientific disciplines.

Subpackages
-----------
mathematics
    Mathematical computations involving algebra, calculus,
    linear algebra, numerical methods, and optimization.

statistics
    Statistical and probabilistic computations, including
    descriptive statistics, inference, regression, and
    hypothesis testing.

Public API
----------
__version__
    Numersy version string.

PACKAGE_INFO
    Package metadata and information.

show_info
    Display library information and usage instructions.
"""

import importlib as _importlib
from typing import TYPE_CHECKING, Any

from ._version import __version__


# ---------------------------------------------------------------------
# STEM DISCIPLINES
# ---------------------------------------------------------------------

_SUBMODULES = (
    "mathematics",
    "statistics",
)


# ---------------------------------------------------------------------
# LAZY PUBLIC API
# ---------------------------------------------------------------------

_LAZY = {
    # PACKAGE INFORMATION
    "PACKAGE_INFO": "numersy._metadata",

    # GENERAL INFORMATION
    "show_info": "numersy._info",
}


# ---------------------------------------------------------------------
# STATIC TYPE CHECKING
# ---------------------------------------------------------------------

if TYPE_CHECKING:
    from ._metadata import PACKAGE_INFO
    from ._info import show_info


# ---------------------------------------------------------------------
# PUBLIC API
# ---------------------------------------------------------------------

__all__ = [
    "__version__",
    *_SUBMODULES,
    *sorted(_LAZY),
]


def __getattr__(name: str) -> Any:
    """
    Lazily import public subpackages.

    Parameters
    ----------
    name : str
        Name of the requested package attribute.

    Returns
    -------
    Any
        Imported subpackage or public function.

    Raises
    ------
    AttributeError
        If the requested attribute is not part of the public API.
    """
    if name in _SUBMODULES:
        value = _importlib.import_module(f"{__name__}.{name}")

    else:
        module_path = _LAZY.get(name)

        if module_path is None:
            raise AttributeError(
                f"module {__name__!r} has no attribute {name!r}"
            )

        module = _importlib.import_module(module_path)
        value = getattr(module, name)

    globals()[name] = value

    return value


def __dir__() -> list[str]:
    """
    Return public names available for introspection and tab completion.
    """
    return sorted(set(globals()) | set(__all__))