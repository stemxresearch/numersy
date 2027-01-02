"""
Statistical configuration registries and resolution utilities.

This module defines the supported statistical categories, statistical
measures, data quality checks, outlier detection methods, visualization
types, quantile methods, and transformation methods used throughout
NUMERSY's statistical functionality.

It also provides functions for resolving requested statistical
categories and individual measures using the generic registry
resolution utility.
"""

from collections.abc import Iterable
from typing import Final

from numersy._core.registry import resolve_registry

from ._types import StatisticsLiteral


# ============================================================
# Statistical Categories and Measures
# ============================================================

STATISTICS_REGISTRY: Final[dict[str, tuple[str, ...]]] = {
    "location": (
        "mean",
        "mean_ci",
        "median",
        "median_ci",
        "mode",
        "geometric_mean",
        "harmonic_mean",
        "weighted_mean",
        "trimmed_mean",
        "winsorized_mean",
        "midrange",
    ),

    "position": (
        "minimum",
        "maximum",
        "quartiles",
        "deciles",
        "percentiles",
        "quantiles",
        "quintiles",
        "tertiles",
        "five_number",
    ),

    "dispersion": (
        "range",
        "population_variance",
        "sample_variance",
        "variance_ci",
        "population_standard_deviation",
        "sample_standard_deviation",
        "standard_deviation_ci",
        "coefficient_of_variation",
        "standard_error_of_mean",
        "interquartile_range",
        "quartile_deviation",
        "sum_of_squared_deviations",
        "relative_range",
        "relative_standard_deviation",
        "variance_to_mean_ratio",
        "mean_absolute_deviation",
        "median_absolute_deviation",
    ),

    "shape": (
        "skewness",
        "adjusted_skewness",
        "bowley_skewness",
        "kelly_skewness",
        "pearson_skewness",
        "kurtosis",
        "excess_kurtosis",
        "symmetry",
    ),

    "frequency": (
        "frequency_distribution",
        "relative_frequency",
        "cumulative_frequency",
    ),
}


STATISTICS_CATEGORY_NAMES: Final[tuple[str, ...]] = tuple(
    STATISTICS_REGISTRY
)


STATISTICS_MEASURE_NAMES: Final[frozenset[str]] = frozenset(
    measure
    for measures in STATISTICS_REGISTRY.values()
    for measure in measures
)


# ============================================================
# Data Quality
# ============================================================

DATA_QUALITY_REGISTRY: Final[frozenset[str]] = frozenset({
    "missing",
    "duplicate",
    "infinite",
    "zero",
    "negative",
    "positive",
})


# ============================================================
# Outlier Detection
# ============================================================

OUTLIER_REGISTRY: Final[frozenset[str]] = frozenset({
    "outliers_iqr",
    "outliers_extreme_iqr",
    "outliers_z_score",
    "outliers_modified_z_score",
})

# ============================================================
# Data Distribution
# ============================================================

DISTRIBUTION_REGISTRY: Final[frozenset[str]] = frozenset({
    "normality",
    "skewness_test",
    "kurtosis_test",
    "shapiro_wilk",
    "dagostino_pearson",
    "jarque_bera",
})

# ============================================================
# Visualization
# ============================================================

VISUALIZATION_REGISTRY: Final[frozenset[str]] = frozenset({
    "histogram",
    "box_plot",
    "qq_plot",
    "ecdf_plot",
    "freq_polygon",
    "density_plot",
    "stem_leaf_plot",
    "dot_plot",
    "violin_plot",
})


# ============================================================
# Quantile and Percentile Methods
# ============================================================

QUANTILE_METHOD_REGISTRY: Final[frozenset[str]] = frozenset({
    "linear",
    "lower",
    "higher",
    "midpoint",
    "nearest",
})

# ============================================================
# Mathematical Transformation Methods
# ============================================================

TRANSFORMATION_METHOD_REGISTRY: Final[frozenset[str]] = frozenset({
    "linear",
    "logarithmic",
    "exponential",
})


# ============================================================
# Resolution Utilities
# ============================================================

def resolve_statistics(
    requested: Iterable[StatisticsLiteral] | StatisticsLiteral | None,
) -> tuple[str, ...]:
    """
    Resolve statistical categories and individual measures.

    Expands requested statistical categories into their corresponding
    individual measures using STATISTICS_REGISTRY. Individual measure
    names are retained as requested.

    Duplicate measures are removed while preserving their first
    occurrence order.

    This function delegates category expansion, item validation,
    and duplicate removal to the generic resolve_registry utility.

    Parameters
    ----------
    requested : Iterable[StatisticsLiteral], StatisticsLiteral, or None
        Statistical categories and/or individual measure names.

        Supported categories are defined in STATISTICS_REGISTRY.
        Supported individual measures are defined in
        STATISTICS_MEASURE_NAMES.

        A single category or measure can also be supplied as a string.

        If None is supplied, an empty tuple is returned.

    Returns
    -------
    tuple[str, ...]
        Resolved individual statistical measures, with duplicates
        removed and their first occurrence order preserved.

    Raises
    ------
    TypeError
        If requested is not None, a string, or an iterable of strings.

        Also raised if any item in the iterable is not a string.

    ValueError
        If an unknown statistical category or measure is supplied.

    
    Examples
    --------
    Expand statistical categories:

    >>> resolve_statistics(["location", "dispersion"])
    (
        'mean', 'mean_ci', 'median', 'median_ci', 'mode',
        'geometric_mean', 'harmonic_mean', 'weighted_mean',
        'trimmed_mean', 'winsorized_mean', 'midrange',
        'range', 'population_variance', 'sample_variance',
        'variance_ci', 'population_standard_deviation',
        'sample_standard_deviation', 'standard_deviation_ci',
        'coefficient_of_variation', 'standard_error_of_mean',
        'interquartile_range', 'quartile_deviation',
        'sum_of_squared_deviations', 'relative_range',
        'relative_standard_deviation', 'variance_to_mean_ratio',
        'mean_absolute_deviation', 'median_absolute_deviation'
    )

    Request individual statistical measures:

    >>> resolve_statistics(["mean", "median", "skewness"])
    ('mean', 'median', 'skewness')

    Supply a single category:

    >>> resolve_statistics("location")
    (
        'mean', 'mean_ci', 'median', 'median_ci', 'mode',
        'geometric_mean', 'harmonic_mean', 'weighted_mean',
        'trimmed_mean', 'winsorized_mean', 'midrange'
    )

    Combine categories and individual measures:

    >>> resolve_statistics(["location", "skewness", "dispersion"])
    (
        'mean', 'mean_ci', 'median', 'median_ci', 'mode',
        'geometric_mean', 'harmonic_mean', 'weighted_mean',
        'trimmed_mean', 'winsorized_mean', 'midrange',
        'skewness', 'range', 'population_variance',
        'sample_variance', 'variance_ci',
        'population_standard_deviation',
        'sample_standard_deviation', 'standard_deviation_ci',
        'coefficient_of_variation', 'standard_error_of_mean',
        'interquartile_range', 'quartile_deviation',
        'sum_of_squared_deviations', 'relative_range',
        'relative_standard_deviation', 'variance_to_mean_ratio',
        'mean_absolute_deviation', 'median_absolute_deviation'
    )

    Remove duplicate measures while preserving order:

    >>> resolve_statistics([
    ...     "location", "mean", "dispersion", "population_variance"
    ... ])
    (
        'mean', 'mean_ci', 'median', 'median_ci', 'mode',
        'geometric_mean', 'harmonic_mean', 'weighted_mean',
        'trimmed_mean', 'winsorized_mean', 'midrange',
        'range', 'population_variance', 'sample_variance',
        'variance_ci', 'population_standard_deviation',
        'sample_standard_deviation', 'standard_deviation_ci',
        'coefficient_of_variation', 'standard_error_of_mean',
        'interquartile_range', 'quartile_deviation',
        'sum_of_squared_deviations', 'relative_range',
        'relative_standard_deviation', 'variance_to_mean_ratio',
        'mean_absolute_deviation', 'median_absolute_deviation'
    )

    Return an empty tuple when no measures are requested:

    >>> resolve_statistics(None)
    ()

    Raise an error for an unsupported measure:

    >>> resolve_statistics(["location", "invalid_measure"])
    ValueError: Unknown category or item: 'invalid_measure'

    Notes
    -----
    This function provides a statistics-specific interface to the
    generic registry resolution utility.

    Category expansion is performed using STATISTICS_REGISTRY.
    Individual measure validation is performed using
    STATISTICS_MEASURE_NAMES.

    The function does not perform statistical calculations. It only
    resolves and standardizes requested measures for subsequent
    processing by the statistical computation engine.
    """
    return resolve_registry(
        requested=requested,
        registry=STATISTICS_REGISTRY,
        valid_items=STATISTICS_MEASURE_NAMES,
    )