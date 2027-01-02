"""
Internal configuration defaults for Numersy.

This module centralizes default configuration values used across
Numersy's numerical, symbolic, statistical, and scientific
computing utilities.

These settings are internal implementation details and are not
part of the stable public API.
"""

DEFAULT_OUTPUT = "summary"

# ---------------------------------------------------------------------
# DECIMAL POINTS
# ---------------------------------------------------------------------

DEFAULT_DECIMALS: int = 6


# ---------------------------------------------------------------------
# STATISTICS
# ---------------------------------------------------------------------


DEFAULT_CONFIDENCE_LEVEL = 0.95

DEFAULT_HISTOGRAM_BINS = "auto"


# ---------------------------------------------------------------------
# NUMERICAL TOLERANCES
# ---------------------------------------------------------------------

DEFAULT_ATOL: float = 1e-8
DEFAULT_RTOL: float = 1e-5


# ---------------------------------------------------------------------
# ARRAY DEFAULTS
# ---------------------------------------------------------------------

DEFAULT_ARRAY_COPY: bool = False