"""
Optional dependency loading utilities.

Provides reusable utilities for importing optional third-party
dependencies and generating consistent installation guidance.
"""

from importlib import import_module
from types import ModuleType
from typing import Any


def require_dependency(
    package: str,
    *,
    import_name: str | None = None,
    feature: str | None = None,
    install_name: str | None = None,
) -> ModuleType:
    """
    Import an optional dependency or raise an informative error.

    Parameters
    ----------
    package : str
        Distribution package name used for installation.

    import_name : str, optional
        Module name used for importing. Defaults to package.

    feature : str, optional
        Functionality requiring the dependency.

    install_name : str, optional
        Package name used in installation instructions.
        Defaults to package.

    Returns
    -------
    ModuleType
        Imported module.

    Raises
    ------
    ImportError
        If the optional dependency is unavailable.
        
    Examples
    --------
    from numersy._core.dependencies import require_dependency

    require_dependency(
        "SciPy",
        import_name="scipy.stats",
        feature="Distribution tests",
    )
    
    require_dependency(
        "NumPy",
        import_name="numpy",
        feature="Numerical computations",
    )
    
    require_dependency(
        "Pandas",
        import_name="pandas",
        feature="DataFrame operations",
    )
    
    """
    module_name = import_name or package
    installation_name = install_name or package

    try:
        return import_module(module_name)

    except ImportError as exc:
        message = (
            f"{feature or 'This functionality'} requires "
            f"{package}."
        )

        message += (
            f" Install it with: pip install {installation_name}"
        )

        raise ImportError(message) from exc